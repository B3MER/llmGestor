module alcoholimetro_topology

abstract sig Canal {}
one sig GlobalBroadcast extends Canal {}
sig ComisionCanal extends Canal {}

abstract sig Casa {
    subscribed: set Canal,
    keepsMounted: one Bool
}
one sig CasaMovil, CasaWeb extends Casa {}

abstract sig Bool {}
one sig True, False extends Bool {}

sig Caja {
    casa: one Casa,
    listens: set Canal,
    hasFocusGuard: one Bool
}

one sig Repartidor {
    emitsOnGlobal: set Event,
    emitsOnComision: set Event
}

sig Event {}

pred NoDuplicateBroadcast {
    all e: Event |
        not (e in Repartidor.emitsOnGlobal and e in Repartidor.emitsOnComision and
             some c: Casa | GlobalBroadcast in c.subscribed and some cc: ComisionCanal | cc in c.subscribed)
}

pred NoUnprotectedHiddenBox {
    all b: Caja |
        b.casa.keepsMounted = True implies b.hasFocusGuard = True
}

assert TopologySafe {
    NoDuplicateBroadcast and NoUnprotectedHiddenBox
}

check TopologySafe for 4
