module compiled_topology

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
    hasFocusGuard: one Bool
}
one sig View_AvanzadaInicial_tsx extends ScreenView {}
one sig View_AvanzadaInicial_web_tsx extends ScreenView {}
one sig View_ServiciosInicial_tsx extends ScreenView {}
one sig View_ServiciosInicial_web_tsx extends ScreenView {}
one sig View_IncidenciasInicial_tsx extends ScreenView {}
one sig View_IncidenciasInicial_web_tsx extends ScreenView {}
one sig View_GestionInicial_tsx extends ScreenView {}
one sig View_GestionInicial_web_tsx extends ScreenView {}

one sig EventEmitter {
    emitsOnGlobal: set DomainEvent,
    emitsOnCommission: set DomainEvent
}

abstract sig DomainEvent {}
one sig Ev_jornada extends DomainEvent {}
one sig Ev_jornada_comision extends DomainEvent {}
one sig Ev_jornada_personal extends DomainEvent {}
one sig Ev_jornada_personal_apoyo extends DomainEvent {}
one sig Ev_jornada_incidencia extends DomainEvent {}
one sig Ev_jornada_incidencia_transporte extends DomainEvent {}
one sig Ev_jornada_conductor extends DomainEvent {}
one sig Ev_jornada_vehiculo_ciudadano extends DomainEvent {}
one sig Ev_jornada_prueba extends DomainEvent {}
one sig Ev_jornada_remision extends DomainEvent {}
one sig Ev_jornada_ontario extends DomainEvent {}
one sig Ev_jornada_designado extends DomainEvent {}

fact RuntimeConfig {
    MobileClient.keepsTabsMounted = False
    WebClient.keepsTabsMounted = True
    GlobalBroadcast in WebClient.subscribed
    some cc: CommissionChannel | cc in WebClient.subscribed
    Ev_jornada in EventEmitter.emitsOnGlobal
    Ev_jornada in EventEmitter.emitsOnCommission
    Ev_jornada_comision in EventEmitter.emitsOnGlobal
    Ev_jornada_comision in EventEmitter.emitsOnCommission
    View_AvanzadaInicial_tsx.runtime = MobileClient
    View_AvanzadaInicial_tsx.hasFocusGuard = True
    View_AvanzadaInicial_web_tsx.runtime = WebClient
    View_AvanzadaInicial_web_tsx.hasFocusGuard = True
    View_ServiciosInicial_tsx.runtime = MobileClient
    View_ServiciosInicial_tsx.hasFocusGuard = True
    View_ServiciosInicial_web_tsx.runtime = WebClient
    View_ServiciosInicial_web_tsx.hasFocusGuard = True
    View_IncidenciasInicial_tsx.runtime = MobileClient
    View_IncidenciasInicial_tsx.hasFocusGuard = True
    View_IncidenciasInicial_web_tsx.runtime = WebClient
    View_IncidenciasInicial_web_tsx.hasFocusGuard = True
    View_GestionInicial_tsx.runtime = MobileClient
    View_GestionInicial_tsx.hasFocusGuard = True
    View_GestionInicial_web_tsx.runtime = WebClient
    View_GestionInicial_web_tsx.hasFocusGuard = True
}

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

check TopologySafe for 22
