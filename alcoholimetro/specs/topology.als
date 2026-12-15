module alcoholimetro_topology

abstract sig Channel {}
one sig GlobalBroadcast extends Channel {}
sig CommissionChannel extends Channel {}

abstract sig ClientRuntime {
    subscribed: set Channel,
    keepsTabsMounted: one Bool
}
one sig MobileClient, WebClient extends ClientRuntime {}

abstract sig Bool {}
one sig True, False extends Bool {}

sig ScreenView {
    runtime: one ClientRuntime,
    listens: set Channel,
    hasFocusGuard: one Bool
}

one sig EventEmitter {
    emitsOnGlobal: set DomainEvent,
    emitsOnCommission: set DomainEvent
}

sig DomainEvent {}

pred NoDuplicateBroadcast {
    all e: DomainEvent |
        not (e in EventEmitter.emitsOnGlobal and e in EventEmitter.emitsOnCommission and
             some c: ClientRuntime | GlobalBroadcast in c.subscribed and some cc: CommissionChannel | cc in c.subscribed)
}

pred NoUnprotectedMountedScreen {
    all s: ScreenView |
        s.runtime.keepsTabsMounted = True implies s.hasFocusGuard = True
}

assert TopologySafe {
    NoDuplicateBroadcast and NoUnprotectedMountedScreen
}

check TopologySafe for 4
