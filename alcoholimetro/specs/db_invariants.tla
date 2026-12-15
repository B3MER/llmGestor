---- MODULE db_invariants ----
CONSTANTS HasNonConstantGrowth, HasUnboundedScan, HasHttpError
VARIABLES linearFound, unboundedFound, httpErrorFound
Init == /\ linearFound = HasNonConstantGrowth /\ unboundedFound = HasUnboundedScan /\ httpErrorFound = HasHttpError
Next == UNCHANGED <<linearFound, unboundedFound, httpErrorFound>>
AllEndpointsConstantTime == linearFound = FALSE
NoUnboundedTableScans == unboundedFound = FALSE
AllEndpointsProfiled == httpErrorFound = FALSE
====
