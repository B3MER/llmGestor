---- MODULE concurrency_fanout ----
EXTENDS Naturals
CONSTANTS MaxMutations, MaxFanoutPerMutation
VARIABLES mutations, webGets
Init == /\ mutations = 0 /\ webGets = 0
MutateOnline ==
    /\ mutations < MaxMutations
    /\ mutations' = mutations + 1
    /\ webGets' = webGets + MaxFanoutPerMutation
Next == MutateOnline
AtMostOneGetPerMutation == webGets <= mutations
====
