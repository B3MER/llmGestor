---- MODULE concurrency ----
EXTENDS Naturals

CONSTANTS MaxMutations, MaxFanoutPerMutation, AllOfflineFallbacksPresent

VARIABLES mutations, webGets, offlineOk

Init ==
    /\ mutations = 0
    /\ webGets = 0
    /\ offlineOk = AllOfflineFallbacksPresent

MutateOnline ==
    /\ mutations < MaxMutations
    /\ mutations' = mutations + 1
    /\ webGets' = webGets + MaxFanoutPerMutation
    /\ UNCHANGED offlineOk

Next == MutateOnline

AtMostOneGetPerMutation ==
    webGets <= mutations

OfflineNeverDropped ==
    offlineOk = TRUE

====
