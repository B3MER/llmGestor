const fs = require("fs");
const path = require("path");

function findNodeModulesPaths(rootDir, maxDepth = 3) {
  const results = [];
  function walk(dir, depth) {
    if (depth > maxDepth) return;
    let entries;
    try {
      entries = fs.readdirSync(dir, { withFileTypes: true });
    } catch {
      return;
    }
    for (const entry of entries) {
      if (!entry.isDirectory()) continue;
      if (entry.name === "node_modules") {
        results.push(path.join(dir, "node_modules"));
      } else if (!entry.name.startsWith(".") && entry.name !== "android" && entry.name !== "ios") {
        walk(path.join(dir, entry.name), depth + 1);
      }
    }
  }
  walk(rootDir, 0);
  results.push("/usr/local/lib/node_modules", "/usr/lib/node_modules");
  return results;
}

function loadTypeScript(projectRoot) {
  const searchPaths = findNodeModulesPaths(projectRoot);
  try {
    const tsPath = require.resolve("typescript", { paths: searchPaths });
    return require(tsPath);
  } catch {
    return null;
  }
}

function getLine(sourceFile, node) {
  return sourceFile.getLineAndCharacterOfPosition(node.getStart(sourceFile)).line + 1;
}

function getCalleeName(ts, expr) {
  if (ts.isIdentifier(expr)) return expr.text;
  if (ts.isPropertyAccessExpression(expr)) return expr.name.text;
  return "";
}

function containsIdentifierMatching(ts, node, predicate) {
  let found = false;
  function visit(n) {
    if (found) return;
    if (ts.isIdentifier(n) && predicate(n.text)) {
      found = true;
      return;
    }
    ts.forEachChild(n, visit);
  }
  visit(node);
  return found;
}

function collectIdentifiers(ts, node) {
  const ids = new Set();
  function visit(n) {
    if (ts.isIdentifier(n)) {
      ids.add(n.text);
    }
    ts.forEachChild(n, visit);
  }
  visit(node);
  return ids;
}

function extractQueryKeyString(ts, node) {
  if (!node) return "unknown";
  if (ts.isStringLiteral(node) || ts.isNoSubstitutionTemplateLiteral(node)) {
    return node.text;
  }
  if (ts.isArrayLiteralExpression(node) && node.elements.length > 0) {
    const parts = [];
    for (const el of node.elements) {
      if (ts.isStringLiteral(el) || ts.isNoSubstitutionTemplateLiteral(el)) {
        parts.push(el.text);
      }
    }
    if (parts.length > 0) return parts[0];
    return node.elements[0].getText();
  }
  if (ts.isObjectLiteralExpression(node)) {
    for (const prop of node.properties) {
      if (ts.isPropertyAssignment(prop) && ts.isIdentifier(prop.name) && prop.name.text === "queryKey") {
        return extractQueryKeyString(ts, prop.initializer);
      }
    }
  }
  return node.getText().slice(0, 60);
}

function extractQueryKeyVars(ts, node) {
  const vars = new Set();
  if (!node) return vars;
  if (ts.isArrayLiteralExpression(node)) {
    node.elements.forEach((el, idx) => {
      if (idx === 0 && (ts.isStringLiteral(el) || ts.isNoSubstitutionTemplateLiteral(el))) {
        return;
      }
      if (ts.isIdentifier(el)) {
        vars.add(el.text);
      } else if (ts.isPropertyAccessExpression(el)) {
        vars.add(el.name.text);
      } else if (ts.isObjectLiteralExpression(el)) {
        for (const p of el.properties) {
          if (ts.isShorthandPropertyAssignment(p)) {
            vars.add(p.name.text);
          } else if (ts.isPropertyAssignment(p) && ts.isIdentifier(p.name)) {
            vars.add(p.name.text);
          }
        }
      }
    });
  }
  return vars;
}

function evalStaleTime(ts, node) {
  if (!node) return null;
  if (ts.isNumericLiteral(node)) {
    return Number(node.text);
  }
  if (ts.isBinaryExpression(node) && node.operatorToken.kind === ts.SyntaxKind.AsteriskToken) {
    const left = evalStaleTime(ts, node.left);
    const right = evalStaleTime(ts, node.right);
    if (left !== null && right !== null) return left * right;
  }
  return null;
}

function getObjectProp(ts, obj, name) {
  if (!obj || !ts.isObjectLiteralExpression(obj)) return null;
  for (const prop of obj.properties) {
    if (ts.isPropertyAssignment(prop) && ts.isIdentifier(prop.name) && prop.name.text === name) {
      return prop.initializer;
    }
    if (ts.isMethodDeclaration(prop) && ts.isIdentifier(prop.name) && prop.name.text === name) {
      return prop;
    }
    if (ts.isShorthandPropertyAssignment(prop) && prop.name.text === name) {
      return prop.name;
    }
  }
  return null;
}

function resolveCallbackNode(ts, callNode, localFns) {
  for (const arg of callNode.arguments) {
    if (ts.isArrowFunction(arg) || ts.isFunctionExpression(arg)) {
      return arg;
    }
    if (ts.isIdentifier(arg) && localFns && localFns[arg.text]) {
      return localFns[arg.text];
    }
  }
  return null;
}

function unwrapMemoizedFn(ts, node) {
  let current = node;
  while (current && ts.isCallExpression(current)) {
    const cname = getCalleeName(ts, current.expression);
    if ((cname === "useCallback" || cname === "useMemo") && current.arguments.length > 0) {
      current = current.arguments[0];
    } else {
      break;
    }
  }
  return current;
}

function collectLocalFunctions(ts, blockNode) {
  const fns = {};
  function walk(n) {
    if (ts.isVariableDeclaration(n) && ts.isIdentifier(n.name) && n.initializer) {
      const unwrapped = unwrapMemoizedFn(ts, n.initializer);
      if (ts.isArrowFunction(unwrapped) || ts.isFunctionExpression(unwrapped)) {
        fns[n.name.text] = unwrapped;
      }
    } else if (ts.isFunctionDeclaration(n) && n.name) {
      fns[n.name.text] = n;
    }
    ts.forEachChild(n, walk);
  }
  walk(blockNode);
  return fns;
}

function hasFocusGuardInNode(ts, node) {
  return containsIdentifierMatching(
    ts,
    node,
    (name) => name === "isFocused" || name === "focused" || name === "isScreenFocused"
  );
}

function isRefetchTypeNone(ts, callNode) {
  if (!callNode.arguments.length) return false;
  const arg0 = callNode.arguments[0];
  if (ts.isObjectLiteralExpression(arg0)) {
    const rt = getObjectProp(ts, arg0, "refetchType");
    if (rt && ts.isStringLiteral(rt) && rt.text === "none") {
      return true;
    }
  }
  return false;
}

function extractInvalidations(ts, node) {
  const keys = [];
  function visit(n) {
    if (ts.isCallExpression(n)) {
      const cname = getCalleeName(ts, n.expression);
      if ((cname === "invalidateQueries" || cname === "refetchQueries") && !isRefetchTypeNone(ts, n)) {
        const key = n.arguments.length > 0 ? extractQueryKeyString(ts, n.arguments[0]) : "unknown";
        keys.push(key);
      }
    }
    ts.forEachChild(n, visit);
  }
  visit(node);
  return keys;
}

function analyzeFile(ts, sourceFile, relPath) {
  const declarativeQueries = [];
  const imperativeRefetches = [];
  const paramSyncEffects = [];
  const wsListeners = [];
  const offlineMutations = [];
  const formMutations = [];

  const fileText = sourceFile.getFullText();
  const hasFocusContext =
    fileText.includes("useIsFocused") ||
    fileText.includes("useFocusEffect") ||
    fileText.includes("isFocused");

  const fileHasDirtyFields =
    fileText.includes("dirtyFields") ||
    fileText.includes("getDirtyFields") ||
    fileText.includes("modifiedFields");

  let hasHttpRefreshInterceptor = false;
  let singleFlightRefresh = false;
  let wsDedupSubscribe = false;

  if (fileText.includes("interceptors.response.use") && fileText.includes("401")) {
    hasHttpRefreshInterceptor = true;
    if (
      fileText.includes("refreshPromise") ||
      fileText.includes("isRefreshing") ||
      fileText.includes("failedQueue") ||
      fileText.includes("pendingRefresh") ||
      fileText.includes("refreshQueue")
    ) {
      singleFlightRefresh = true;
    }
  }

  if (
    (fileText.includes("onopen") || fileText.includes("subscribe")) &&
    (fileText.includes("new Set") ||
      fileText.includes("new Map") ||
      fileText.includes("alreadySubscribed") ||
      fileText.includes("subscribed"))
  ) {
    wsDedupSubscribe = true;
  }

  const jsxOnSuccessVerified = [];
  const componentNames = new Set([path.basename(relPath, path.extname(relPath))]);

  function hasOfflineFallbackInText(text) {
    return (
      text.includes("readyState") ||
      text.includes("invalidateQueries") ||
      text.includes("refetchQueries") ||
      text.includes("setQueryData") ||
      text.includes("isConnected")
    );
  }

  function delegatesToOnSuccessProp(ts, node) {
    let found = false;
    function walk(n) {
      if (found) return;
      if (ts.isCallExpression(n)) {
        const cname = getCalleeName(ts, n.expression);
        if (cname === "onSuccess") {
          found = true;
          return;
        }
      }
      ts.forEachChild(n, walk);
    }
    walk(node);
    return found;
  }

  function visitNode(node, effectKind, localFns) {
    if (
      effectKind &&
      (ts.isArrowFunction(node) || ts.isFunctionExpression(node) || ts.isFunctionDeclaration(node))
    ) {
      ts.forEachChild(node, (child) => visitNode(child, null, localFns));
      return;
    }

    if (ts.isFunctionDeclaration(node) && node.name && /^[A-Z]/.test(node.name.text)) {
      componentNames.add(node.name.text);
    }

    if (ts.isJsxOpeningElement(node) || ts.isJsxSelfClosingElement(node)) {
      const tag = node.tagName.getText(sourceFile);
      if (node.attributes && node.attributes.properties) {
        for (const attr of node.attributes.properties) {
          if (
            ts.isJsxAttribute(attr) &&
            attr.name &&
            attr.name.text === "onSuccess" &&
            attr.initializer &&
            ts.isJsxExpression(attr.initializer) &&
            attr.initializer.expression
          ) {
            const expr = attr.initializer.expression;
            let exprText = expr.getText(sourceFile);
            if (ts.isIdentifier(expr) && localFns && localFns[expr.text]) {
              exprText = localFns[expr.text].getText(sourceFile);
            }
            if (hasOfflineFallbackInText(exprText)) {
              jsxOnSuccessVerified.push(tag);
            }
          }
        }
      }
    }

    if (ts.isCallExpression(node)) {
      const callee = getCalleeName(ts, node.expression);

      if (callee === "useFocusEffect" || callee === "useEffect") {
        const nextKind = callee === "useFocusEffect" ? "focus_effect" : "effect";
        let cb = node.arguments[0];
        if (cb) {
          cb = unwrapMemoizedFn(ts, cb);
          if (ts.isIdentifier(cb) && localFns && localFns[cb.text]) {
            cb = localFns[cb.text];
          }
          const body =
            ts.isArrowFunction(cb) || ts.isFunctionExpression(cb) || ts.isFunctionDeclaration(cb)
              ? cb.body || cb
              : cb;
          const effectFns = { ...localFns, ...collectLocalFunctions(ts, body) };
          visitNode(body, nextKind, effectFns);
        }
        return;
      }

      if (callee === "useQuery" || callee === "useInfiniteQuery" || callee === "useSuspenseQuery") {
        const opts = node.arguments[0];
        if (opts && ts.isObjectLiteralExpression(opts)) {
          const qkNode = getObjectProp(ts, opts, "queryKey");
          const qfNode = getObjectProp(ts, opts, "queryFn");
          const enabledNode = getObjectProp(ts, opts, "enabled");
          const staleNode = getObjectProp(ts, opts, "staleTime");
          const refetchOnFocusNode = getObjectProp(ts, opts, "refetchOnWindowFocus");

          const resourceKey = extractQueryKeyString(ts, qkNode);
          const keyVars = extractQueryKeyVars(ts, qkNode);

          let enabledOnFocus = false;
          if (enabledNode) {
            enabledOnFocus = hasFocusGuardInNode(ts, enabledNode);
          } else if (refetchOnFocusNode && refetchOnFocusNode.kind === ts.SyntaxKind.TrueKeyword) {
            enabledOnFocus = true;
          }

          let usesAbortSignal = false;
          const fnParams = new Set();
          if (qfNode) {
            usesAbortSignal = containsIdentifierMatching(ts, qfNode, (n) => n === "signal");
            const paramsProp = findParamsObject(ts, qfNode);
            if (paramsProp) {
              for (const p of paramsProp.properties) {
                if (ts.isShorthandPropertyAssignment(p)) {
                  fnParams.add(p.name.text);
                } else if (ts.isPropertyAssignment(p) && ts.isIdentifier(p.name)) {
                  fnParams.add(p.name.text);
                }
              }
            }
          }

          const allParamDeps = Array.from(new Set([...keyVars, ...fnParams]));
          const keyCoversParams =
            fnParams.size === 0 ||
            Array.from(fnParams).every((p) => keyVars.has(p));

          declarativeQueries.push({
            resource_key: resourceKey,
            enabled_on_focus: enabledOnFocus,
            stale_time_ms: evalStaleTime(ts, staleNode),
            param_deps: allParamDeps,
            uses_abort_signal: usesAbortSignal,
            key_covers_params: keyCoversParams,
            line: getLine(sourceFile, node),
          });
        }
      }

      if (
        effectKind &&
        (callee === "refetchQueries" || callee === "invalidateQueries" || callee === "refetch") &&
        !isRefetchTypeNone(ts, node)
      ) {
        const rk =
          callee === "refetch" && ts.isPropertyAccessExpression(node.expression)
            ? node.expression.expression.getText()
            : node.arguments.length > 0
            ? extractQueryKeyString(ts, node.arguments[0])
            : "unknown";
        imperativeRefetches.push({
          resource_key: rk,
          trigger: effectKind,
          line: getLine(sourceFile, node),
        });
      }

      if (effectKind === "effect" && /^set[A-Z]/.test(callee)) {
        const rawVar = callee.slice(3);
        const targetVar = rawVar.charAt(0).toLowerCase() + rawVar.slice(1);
        paramSyncEffects.push({
          target_var: targetVar,
          line: getLine(sourceFile, node),
        });
      }

      const cbArg = effectKind ? resolveCallbackNode(ts, node, localFns) : null;
      if (
        effectKind &&
        cbArg &&
        (callee === "onResource" || callee === "addEventListener" || callee === "onMessage" || callee === "subscribe" || callee === "on")
      ) {
        let eventName = callee;
        if (node.arguments.length > 0 && ts.isStringLiteral(node.arguments[0])) {
          eventName = node.arguments[0].text;
        }
        const invalidates = extractInvalidations(ts, cbArg);
        let hasGuard = effectKind === "focus_effect";
        if (!hasGuard) {
          hasGuard = hasFocusGuardInNode(ts, cbArg);
        }
        if (!hasGuard) {
          let parent = node.parent;
          while (parent && !ts.isCallExpression(parent)) {
            if (ts.isBlock(parent)) {
              hasGuard = hasFocusGuardInNode(ts, parent);
              if (hasGuard) break;
            }
            parent = parent.parent;
          }
        }
        wsListeners.push({
          event: eventName,
          invalidates,
          has_focus_guard: hasGuard,
          line: getLine(sourceFile, node),
        });
      }

      if (callee === "useMutation") {
        const opts = node.arguments[0];
        if (opts && ts.isObjectLiteralExpression(opts)) {
          const onSuccess = getObjectProp(ts, opts, "onSuccess");
          const onMutate = getObjectProp(ts, opts, "onMutate");
          const onError = getObjectProp(ts, opts, "onError");
          const mutFn = getObjectProp(ts, opts, "mutationFn");

          let resource = "mutation";
          if (ts.isVariableDeclaration(node.parent) && ts.isIdentifier(node.parent.name)) {
            resource = node.parent.name.text;
          }

          let hasOfflineFallback = false;
          let delegatesOnSuccess = false;
          if (onSuccess) {
            const onSuccessText = onSuccess.getText();
            hasOfflineFallback = hasOfflineFallbackInText(onSuccessText);
            if (!hasOfflineFallback) {
              delegatesOnSuccess = delegatesToOnSuccessProp(ts, onSuccess);
            }
          }

          offlineMutations.push({
            resource,
            has_offline_fallback: hasOfflineFallback,
            delegates_on_success: delegatesOnSuccess,
            line: getLine(sourceFile, node),
          });

          if (mutFn) {
            const mutText = mutFn.getText();
            if (mutText.includes(".patch(") || mutText.includes("'PATCH'") || mutText.includes('"PATCH"')) {
              const hasRollback =
                !onMutate ||
                (Boolean(onError) &&
                  (onError.getText().includes("setQueryData") || onError.getText().includes("rollback")));
              formMutations.push({
                method: "PATCH",
                uses_dirty_fields: fileHasDirtyFields,
                has_error_rollback: hasRollback,
                line: getLine(sourceFile, node),
              });
            }
          }
        }
      }
    }

    ts.forEachChild(node, (child) => visitNode(child, effectKind, localFns));
  }

  function findParamsObject(ts, node) {
    let found = null;
    function walk(n) {
      if (found) return;
      if (
        ts.isPropertyAssignment(n) &&
        ts.isIdentifier(n.name) &&
        n.name.text === "params" &&
        ts.isObjectLiteralExpression(n.initializer)
      ) {
        found = n.initializer;
        return;
      }
      ts.forEachChild(n, walk);
    }
    walk(node);
    return found;
  }

  const fileLocalFns = collectLocalFunctions(ts, sourceFile);
  visitNode(sourceFile, null, fileLocalFns);

  const hasContent =
    declarativeQueries.length > 0 ||
    imperativeRefetches.length > 0 ||
    paramSyncEffects.length > 0 ||
    wsListeners.length > 0 ||
    offlineMutations.length > 0 ||
    formMutations.length > 0;

  let focusGuardedListeners = true;
  if (wsListeners.length > 0 && (hasFocusContext || declarativeQueries.length > 0)) {
    focusGuardedListeners = wsListeners.every((l) => l.has_focus_guard);
  }

  return {
    hasHttpRefreshInterceptor,
    singleFlightRefresh,
    wsDedupSubscribe,
    componentNames: Array.from(componentNames),
    jsxOnSuccessVerified,
    screen: hasContent
      ? {
          view: relPath,
          declarative_queries: declarativeQueries,
          imperative_refetches: imperativeRefetches,
          param_sync_effects: paramSyncEffects,
          focus_guarded_listeners: focusGuardedListeners,
          ws_listeners: wsListeners,
          offline_mutations: offlineMutations,
          form_mutations: formMutations,
        }
      : null,
  };
}

function main() {
  const raw = fs.readFileSync(0, "utf-8");
  const payload = JSON.parse(raw);
  const projectRoot = payload.project_root;
  const files = payload.files || [];

  const ts = loadTypeScript(projectRoot);
  if (!ts) {
    process.stdout.write(
      JSON.stringify({
        status: "FLOOR_MISSING",
        missing: ["typescript"],
        screen_lifecycle: [],
        client_resilience: {
          has_http_refresh_interceptor: false,
          single_flight_refresh: false,
          ws_dedup_subscribe: false,
        },
        errors: [],
      })
    );
    process.exit(2);
  }

  const screenLifecycle = [];
  const screenMeta = [];
  const verifiedParentTargets = new Set();
  const errors = [];
  let hasHttpRefreshInterceptor = false;
  let singleFlightRefresh = false;
  let wsDedupSubscribe = false;

  for (const filePath of files) {
    let content;
    try {
      content = fs.readFileSync(filePath, "utf-8");
    } catch (err) {
      errors.push({
        file: path.relative(projectRoot, filePath),
        line: 0,
        message: String(err),
      });
      continue;
    }

    const scriptKind = filePath.endsWith(".tsx") ? ts.ScriptKind.TSX : ts.ScriptKind.TS;
    const sourceFile = ts.createSourceFile(filePath, content, ts.ScriptTarget.Latest, true, scriptKind);
    const relPath = path.relative(projectRoot, filePath);

    if (sourceFile.parseDiagnostics && sourceFile.parseDiagnostics.length > 0) {
      const diag = sourceFile.parseDiagnostics[0];
      const pos = sourceFile.getLineAndCharacterOfPosition(diag.start || 0);
      errors.push({
        file: relPath,
        line: pos.line + 1,
        message: ts.flattenDiagnosticMessageText(diag.messageText, " "),
      });
      continue;
    }

    const res = analyzeFile(ts, sourceFile, relPath);
    if (res.hasHttpRefreshInterceptor) hasHttpRefreshInterceptor = true;
    if (res.singleFlightRefresh) singleFlightRefresh = true;
    if (res.wsDedupSubscribe) wsDedupSubscribe = true;
    for (const target of res.jsxOnSuccessVerified) {
      verifiedParentTargets.add(target);
    }
    if (res.screen) {
      screenLifecycle.push(res.screen);
      screenMeta.push(res.componentNames);
    }
  }

  for (let i = 0; i < screenLifecycle.length; i++) {
    const screen = screenLifecycle[i];
    const compNames = screenMeta[i];
    const parentVerified = compNames.some((name) => verifiedParentTargets.has(name));
    for (const mut of screen.offline_mutations) {
      if (!mut.has_offline_fallback && mut.delegates_on_success && parentVerified) {
        mut.has_offline_fallback = true;
      }
      delete mut.delegates_on_success;
    }
  }

  process.stdout.write(
    JSON.stringify({
      status: "OK",
      missing: [],
      screen_lifecycle: screenLifecycle,
      client_resilience: {
        has_http_refresh_interceptor: hasHttpRefreshInterceptor,
        single_flight_refresh: singleFlightRefresh,
        ws_dedup_subscribe: wsDedupSubscribe,
      },
      errors,
    })
  );
}

main();
