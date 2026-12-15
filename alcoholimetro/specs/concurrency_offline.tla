---- MODULE concurrency_offline ----
EXTENDS Naturals
CONSTANTS AllOfflineFallbacksPresent
VARIABLES offlineOk
Init == offlineOk = AllOfflineFallbacksPresent
Next == UNCHANGED offlineOk
OfflineNeverDropped == offlineOk = TRUE
====
