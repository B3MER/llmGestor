---- MODULE concurrency ----
EXTENDS Naturals

CONSTANTS MaxMutations

VARIABLES
    mutations,
    wsEventsPending,
    webGets,
    mobileOfflineFallbacks,
    wsConnected

Init ==
    /\ mutations = 0
    /\ wsEventsPending = 0
    /\ webGets = 0
    /\ mobileOfflineFallbacks = 0
    /\ wsConnected = TRUE

MutateOnline ==
    /\ mutations < MaxMutations
    /\ wsConnected = TRUE
    /\ mutations' = mutations + 1
    /\ wsEventsPending' = wsEventsPending + 1
    /\ UNCHANGED <<webGets, mobileOfflineFallbacks, wsConnected>>

WebConsumeWs ==
    /\ wsEventsPending > 0
    /\ wsEventsPending' = wsEventsPending - 1
    /\ webGets' = webGets + 1
    /\ UNCHANGED <<mutations, mobileOfflineFallbacks, wsConnected>>

DropWs ==
    /\ wsConnected = TRUE
    /\ wsConnected' = FALSE
    /\ UNCHANGED <<mutations, wsEventsPending, webGets, mobileOfflineFallbacks>>

MutateOffline ==
    /\ mutations < MaxMutations
    /\ wsConnected = FALSE
    /\ mutations' = mutations + 1
    /\ mobileOfflineFallbacks' = mobileOfflineFallbacks + 1
    /\ UNCHANGED <<wsEventsPending, webGets, wsConnected>>

Next == MutateOnline \/ WebConsumeWs \/ DropWs \/ MutateOffline

AtMostOneGetPerMutation ==
    webGets <= mutations

OfflineNeverDropped ==
    (wsConnected = FALSE) => (mobileOfflineFallbacks + webGets <= mutations)

====
