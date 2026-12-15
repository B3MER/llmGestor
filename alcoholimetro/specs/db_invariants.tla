---- MODULE db_invariants ----
CONSTANTS HasNonConstantGrowth, HasUnboundedScan
VARIABLES linearFound, unboundedFound
Init == /\ linearFound = HasNonConstantGrowth /\ unboundedFound = HasUnboundedScan
Next == UNCHANGED <<linearFound, unboundedFound>>
AllEndpointsConstantTime == linearFound = FALSE
NoUnboundedTableScans == unboundedFound = FALSE
====
