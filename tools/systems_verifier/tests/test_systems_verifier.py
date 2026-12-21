import os
import sys
import tempfile
import unittest

VERIFIER_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if VERIFIER_ROOT not in sys.path:
    sys.path.insert(0, VERIFIER_ROOT)

from orchestrator import verify_project
from rules import (
    no_broadcast_amplification,
    no_double_fetch_on_focus,
    no_dual_trigger_echo,
    no_lost_update,
    no_n_plus_one_and_unbounded,
    no_optimistic_drift,
    no_request_race,
    no_silent_offline_drop,
    no_thundering_herd,
    no_transient_param_cascade,
    no_unprotected_listener,
    pre_commit_ws_race,
)
from schema_validator import validate_ir


class SystemsVerifierTests(unittest.TestCase):
    def _base_ir(self) -> dict:
        return {
            "schema_version": "1.1.0",
            "project_root": "/tmp/synthetic_repo",
            "capabilities": {
                "has_frontend_lifecycle": True,
                "has_realtime_ws": True,
                "has_backend_orm": True,
            },
            "screen_lifecycle": [],
            "client_resilience": {
                "has_http_refresh_interceptor": True,
                "single_flight_refresh": True,
                "ws_dedup_subscribe": True,
            },
            "realtime_channels": [],
            "mutations_and_locks": [],
            "data_queries": [],
        }

    def test_ir_schema_validates_base_ir(self) -> None:
        errors = validate_ir(self._base_ir())
        self.assertEqual(errors, [])

    def test_frontend_rules_detect_antipatterns(self) -> None:
        ir = self._base_ir()
        ir["screen_lifecycle"].append({
            "view": "src/ScreenA.tsx",
            "declarative_queries": [{
                "resource_key": "items",
                "enabled_on_focus": True,
                "stale_time_ms": None,
                "param_deps": ["filterId"],
                "uses_abort_signal": False,
                "key_covers_params": False,
                "line": 10,
            }],
            "imperative_refetches": [{
                "resource_key": "items",
                "trigger": "focus_effect",
                "line": 20,
            }],
            "param_sync_effects": [{
                "target_var": "filterId",
                "line": 30,
            }],
            "focus_guarded_listeners": False,
            "ws_listeners": [
                {"event": "ev_a", "invalidates": ["items"], "has_focus_guard": False, "line": 40},
                {"event": "ev_b", "invalidates": ["items"], "has_focus_guard": True, "line": 45},
            ],
            "offline_mutations": [{
                "resource": "saveItem",
                "has_offline_fallback": False,
                "line": 50,
            }],
            "form_mutations": [{
                "method": "PATCH",
                "uses_dirty_fields": False,
                "has_error_rollback": False,
                "line": 60,
            }],
        })
        ir["client_resilience"] = {
            "has_http_refresh_interceptor": True,
            "single_flight_refresh": False,
            "ws_dedup_subscribe": False,
        }

        self.assertEqual(len(no_double_fetch_on_focus.evaluate(ir)), 1)
        self.assertEqual(len(no_transient_param_cascade.evaluate(ir)), 1)
        self.assertEqual(len(no_request_race.evaluate(ir)), 1)
        self.assertEqual(len(no_unprotected_listener.evaluate(ir)), 1)
        self.assertEqual(len(no_thundering_herd.evaluate(ir)), 2)
        self.assertEqual(len(no_optimistic_drift.evaluate(ir)), 2)
        self.assertEqual(len(no_dual_trigger_echo.evaluate(ir)), 1)
        self.assertEqual(len(no_silent_offline_drop.evaluate(ir)), 1)

    def test_backend_and_ws_rules_detect_antipatterns(self) -> None:
        ir = self._base_ir()
        ir["realtime_channels"] = [
            {"source": "a.py:save", "event": "item_changed", "scope": "global", "in_on_commit": False, "line": 12},
            {"source": "b.py:save", "event": "item_changed", "scope": "scoped", "in_on_commit": True, "line": 22},
        ]
        ir["mutations_and_locks"] = [
            {"handler": "views.py:ItemViewSet.perform_update", "uses_row_lock": False, "validates_version": False, "line": 30},
        ]
        ir["data_queries"] = [
            {"endpoint": "views.py:ItemViewSet", "has_pagination": False, "eager_relations": []},
        ]

        self.assertEqual(len(no_broadcast_amplification.evaluate(ir)), 1)
        self.assertEqual(len(pre_commit_ws_race.evaluate(ir)), 1)
        self.assertEqual(len(no_lost_update.evaluate(ir)), 1)
        db_findings = no_n_plus_one_and_unbounded.evaluate(ir)
        self.assertEqual({f["rule"] for f in db_findings}, {"no_unbounded_query", "no_n_plus_one"})

    def test_python_and_ts_adapters_and_formal_bridge(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            py_path = os.path.join(tmp, "views.py")
            with open(py_path, "w", encoding="utf-8") as f:
                f.write(
                    "from django.db import transaction\n"
                    "from rest_framework import viewsets\n"
                    "class SampleViewSet(viewsets.ModelViewSet):\n"
                    "    queryset = object()\n"
                    "    def perform_update(self, serializer):\n"
                    "        emit_ws('scoped', 'id', 'updated')\n"
                )
            ts_path = os.path.join(tmp, "Screen.tsx")
            with open(ts_path, "w", encoding="utf-8") as f:
                f.write(
                    "import { useCallback } from 'react';\n"
                    "export function Screen() {\n"
                    "  useQuery({ queryKey: ['items'], enabled: isFocused });\n"
                    "  useFocusEffect(useCallback(() => {\n"
                    "    queryClient.refetchQueries({ queryKey: ['items'] });\n"
                    "  }, []));\n"
                    "  return null;\n"
                    "}\n"
                )

            report = verify_project(tmp, run_formal=True)
            self.assertIn(report["summary"], ("FAIL", "FLOOR_MISSING"))
            self.assertEqual(report["errors"], [])
            if report["summary"] == "FAIL":
                self.assertIn("db_analyzer", report["formal_engines"])
                self.assertNotEqual(report["formal_engines"]["db_analyzer"]["status"], "SKIPPED_NO_MODEL")
                rule_names = {item["rule"] for item in report["findings"]}
                self.assertIn("pre_commit_ws_race", rule_names)
                self.assertIn("no_lost_update", rule_names)
                self.assertIn("no_unbounded_query", rule_names)
                self.assertIn("no_n_plus_one", rule_names)
                if "typescript" not in report["floor_missing"]:
                    self.assertIn("no_double_fetch_on_focus", rule_names)

    def test_lambda_on_commit_and_inherited_locks_and_flat_catalogs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            py_path = os.path.join(tmp, "app.py")
            with open(py_path, "w", encoding="utf-8") as f:
                f.write(
                    "from django.db import models, transaction\n"
                    "from rest_framework import serializers, viewsets\n"
                    "class FlatModel(models.Model):\n"
                    "    name = models.CharField(max_length=50)\n"
                    "class FlatSerializer(serializers.ModelSerializer):\n"
                    "    class Meta:\n"
                    "        model = FlatModel\n"
                    "        fields = '__all__'\n"
                    "class BaseProtectedViewSet(viewsets.ModelViewSet):\n"
                    "    pagination_class = object()\n"
                    "    def update(self, request, *args, **kwargs):\n"
                    "        with transaction.atomic():\n"
                    "            obj = self.get_object()\n"
                    "            obj.__class__.objects.select_for_update().filter(pk=obj.pk).first()\n"
                    "            if getattr(obj, 'update_at', None) != request.data.get('update_at'):\n"
                    "                return 409\n"
                    "            return self.perform_update(None)\n"
                    "    def perform_update(self, serializer):\n"
                    "        return None\n"
                    "class FlatCatalogViewSet(BaseProtectedViewSet):\n"
                    "    queryset = FlatModel.objects.all()\n"
                    "    serializer_class = FlatSerializer\n"
                    "    def perform_update(self, serializer):\n"
                    "        transaction.on_commit(lambda: _emit_after_commit())\n"
                    "class SummaryViewSet(viewsets.ViewSet):\n"
                    "    queryset = FlatModel.objects.all()\n"
                    "    def list(self, request):\n"
                    "        total = self.queryset.count()\n"
                    "        return {'total': total}\n"
                    "def _emit_after_commit():\n"
                    "    emit_ws('scoped', '1', 'flat', 'updated')\n"
                )
            report = verify_project(tmp, run_formal=False)
            self.assertEqual(report["errors"], [])
            rule_names = [f["rule"] for f in report["findings"]]
            self.assertNotIn("pre_commit_ws_race", rule_names)
            self.assertNotIn("no_lost_update", rule_names)
            self.assertNotIn("no_n_plus_one", rule_names)
            self.assertNotIn("no_unbounded_query", rule_names)

    def test_dual_trigger_echo_ignores_independent_sources_and_catches_same_source(self) -> None:
        ir = self._base_ir()
        ir["realtime_channels"] = [
            {"source": "a.py:ViewA.create", "event": "res_a:created", "scope": "scoped", "in_on_commit": True, "line": 10},
            {"source": "b.py:ViewB.create", "event": "res_b:created", "scope": "scoped", "in_on_commit": True, "line": 20},
        ]
        ir["screen_lifecycle"].append({
            "view": "src/Summary.tsx",
            "declarative_queries": [],
            "imperative_refetches": [],
            "param_sync_effects": [],
            "focus_guarded_listeners": True,
            "ws_listeners": [
                {"event": "res_a", "invalidates": ["summary"], "has_focus_guard": True, "line": 10},
                {"event": "res_b", "invalidates": ["summary"], "has_focus_guard": True, "line": 12},
            ],
            "offline_mutations": [],
            "form_mutations": [],
        })
        self.assertEqual(no_dual_trigger_echo.evaluate(ir), [])

        ir["realtime_channels"].append(
            {"source": "a.py:ViewA.create", "event": "res_b:updated", "scope": "scoped", "in_on_commit": True, "line": 11}
        )
        self.assertEqual(len(no_dual_trigger_echo.evaluate(ir)), 1)

    def test_child_form_delegates_onsuccess_offline_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            child_path = os.path.join(tmp, "ChildForm.tsx")
            with open(child_path, "w", encoding="utf-8") as f:
                f.write(
                    "export default function ChildForm({ onSuccess }: { onSuccess?: () => void }) {\n"
                    "  const mutation = useMutation({\n"
                    "    mutationFn: async (v: any) => v,\n"
                    "    onSuccess: () => { onSuccess?.(); },\n"
                    "  });\n"
                    "  return null;\n"
                    "}\n"
                )
            parent_path = os.path.join(tmp, "ParentView.tsx")
            with open(parent_path, "w", encoding="utf-8") as f:
                f.write(
                    "import ChildForm from './ChildForm';\n"
                    "export default function ParentView() {\n"
                    "  return (\n"
                    "    <ChildForm\n"
                    "      onSuccess={() => {\n"
                    "        if (ws.readyState !== 1) queryClient.invalidateQueries({ queryKey: ['items'] });\n"
                    "      }}\n"
                    "    />\n"
                    "  );\n"
                    "}\n"
                )
            report = verify_project(tmp, run_formal=False)
            if "typescript" not in report["floor_missing"]:
                self.assertEqual(report["errors"], [])
                rule_names = [f["rule"] for f in report["findings"]]
                self.assertNotIn("no_silent_offline_drop", rule_names)

    def test_no_lost_update_excludes_raise_only_and_keeps_check_then_create(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            py_path = os.path.join(tmp, "views.py")
            with open(py_path, "w", encoding="utf-8") as f:
                f.write(
                    "from rest_framework import viewsets\n"
                    "from rest_framework.decorators import action\n"
                    "class GuardedSingletonViewSet(viewsets.ModelViewSet):\n"
                    "    pagination_class = object()\n"
                    "    queryset = object()\n"
                    "    def destroy(self, request, *args, **kwargs):\n"
                    "        raise ValueError('not allowed')\n"
                    "    @action(detail=True, methods=['post'])\n"
                    "    def activate(self, request, pk=None):\n"
                    "        if User.objects.filter(pk=pk).exists():\n"
                    "            return None\n"
                    "        User.objects.create_user(username='x')\n"
                    "        return None\n"
                )
            report = verify_project(tmp, run_formal=False)
            self.assertEqual(report["errors"], [])
            lost_update_locs = [
                f["location"] for f in report["findings"] if f["rule"] == "no_lost_update"
            ]
            self.assertNotIn("views.py:GuardedSingletonViewSet.destroy", lost_update_locs)
            self.assertIn("views.py:GuardedSingletonViewSet.activate", lost_update_locs)

    def test_base_mixin_and_pure_sql_aggregate_excluded_from_n_plus_one(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            py_path = os.path.join(tmp, "views.py")
            with open(py_path, "w", encoding="utf-8") as f:
                f.write(
                    "from django.db import models\n"
                    "from rest_framework import viewsets\n"
                    "class Parent(models.Model):\n"
                    "    name = models.CharField(max_length=20)\n"
                    "class Child(models.Model):\n"
                    "    parent = models.ForeignKey(Parent, on_delete=models.CASCADE)\n"
                    "class BaseMixinViewSet(viewsets.ModelViewSet):\n"
                    "    def list(self, request, *args, **kwargs):\n"
                    "        return []\n"
                    "class PureAggregateSummaryViewSet(viewsets.ViewSet):\n"
                    "    queryset = Child.objects.all()\n"
                    "    def list(self, request):\n"
                    "        total = Child.objects.aggregate(c=models.Count('id'))\n"
                    "        names = list(Child.objects.values_list('parent__name', flat=True))\n"
                    "        return {'total': total, 'names': names}\n"
                    "class HybridAggregateWithOrmLoopViewSet(viewsets.ViewSet):\n"
                    "    queryset = Child.objects.all()\n"
                    "    def list(self, request):\n"
                    "        total = Child.objects.aggregate(c=models.Count('id'))\n"
                    "        items = [c.parent.name for c in Child.objects.all()]\n"
                    "        return {'total': total, 'items': items}\n"
                )
            report = verify_project(tmp, run_formal=False)
            self.assertEqual(report["errors"], [])
            n_plus_one_locs = [
                f["location"] for f in report["findings"] if f["rule"] == "no_n_plus_one"
            ]
            self.assertNotIn("views.py:BaseMixinViewSet", n_plus_one_locs)
            self.assertNotIn("views.py:PureAggregateSummaryViewSet", n_plus_one_locs)
            self.assertIn("views.py:HybridAggregateWithOrmLoopViewSet", n_plus_one_locs)


if __name__ == "__main__":
    unittest.main()
