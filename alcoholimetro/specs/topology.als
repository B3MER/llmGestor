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
one sig View_jornadas_puntoAvanzada_AvanzadaInicial_tsx extends ScreenView {}
one sig View_jornadas_puntoAvanzada_AvanzadaInicial_web_tsx extends ScreenView {}
one sig View_jornadas_serviciosPersonal_ServiciosInicial_tsx extends ScreenView {}
one sig View_jornadas_serviciosPersonal_ServiciosInicial_web_tsx extends ScreenView {}
one sig View_jornadas_puntoIncidencias_IncidenciasInicial_tsx extends ScreenView {}
one sig View_jornadas_puntoIncidencias_IncidenciasInicial_web_tsx extends ScreenView {}
one sig View_jornadas_Comunes_AlcoholimetroServicioHeader_tsx extends ScreenView {}
one sig View_jornadas_puntoGestion_GestionInicial_tsx extends ScreenView {}
one sig View_jornadas_puntoGestion_GestionInicial_web_tsx extends ScreenView {}

one sig EventEmitter {
    emitsOnGlobal: set DomainEvent,
    emitsOnCommission: set DomainEvent
}

abstract sig DomainEvent {}
one sig Ev_adscripcion extends DomainEvent {}
one sig Ev_cargo extends DomainEvent {}
one sig Ev_color extends DomainEvent {}
one sig Ev_marca extends DomainEvent {}
one sig Ev_regimen_propiedad extends DomainEvent {}
one sig Ev_submarca extends DomainEvent {}
one sig Ev_tipo_uso_vehiculo extends DomainEvent {}
one sig Ev_servicio extends DomainEvent {}
one sig Ev_servicio_clave extends DomainEvent {}
one sig Ev_tipo_identificacion extends DomainEvent {}
one sig Ev_tipo_licencia extends DomainEvent {}
one sig Ev_juzgado_civico extends DomainEvent {}
one sig Ev_ministerio_publico extends DomainEvent {}
one sig Ev_deposito_vehicular extends DomainEvent {}
one sig Ev_nacion extends DomainEvent {}
one sig Ev_estado extends DomainEvent {}
one sig Ev_municipio extends DomainEvent {}
one sig Ev_colonia extends DomainEvent {}
one sig Ev_zona extends DomainEvent {}
one sig Ev_codigo_postal extends DomainEvent {}
one sig Ev_sexo extends DomainEvent {}
one sig Ev_complexion extends DomainEvent {}
one sig Ev_tez extends DomainEvent {}
one sig Ev_tipo_parentesco extends DomainEvent {}
one sig Ev_rol_personal extends DomainEvent {}
one sig Ev_estatus_vehiculo extends DomainEvent {}
one sig Ev_permisos extends DomainEvent {}
one sig Ev_grupos extends DomainEvent {}
one sig Ev_profile extends DomainEvent {}
one sig Ev_inventario extends DomainEvent {}
one sig Ev_personal extends DomainEvent {}
one sig Ev_unidad extends DomainEvent {}
one sig Ev_jornada extends DomainEvent {}
one sig Ev_jornada_comision extends DomainEvent {}
one sig Ev_jornada_personal extends DomainEvent {}
one sig Ev_jornada_personal_apoyo extends DomainEvent {}
one sig Ev_jornada_incidencia extends DomainEvent {}
one sig Ev_jornada_resumen extends DomainEvent {}
one sig Ev_jornada_incidencia_transporte extends DomainEvent {}
one sig Ev_jornada_conductor extends DomainEvent {}
one sig Ev_jornada_vehiculo_ciudadano extends DomainEvent {}
one sig Ev_jornada_prueba extends DomainEvent {}
one sig Ev_jornada_remision extends DomainEvent {}
one sig Ev_jornada_ontario extends DomainEvent {}
one sig Ev_jornada_designado extends DomainEvent {}
one sig Ev_system_settings extends DomainEvent {}

fact RuntimeConfig {
    MobileClient.keepsTabsMounted = False
    WebClient.keepsTabsMounted = True
    GlobalBroadcast in WebClient.subscribed
    some cc: CommissionChannel | cc in WebClient.subscribed
    Ev_jornada in EventEmitter.emitsOnGlobal
    Ev_jornada in EventEmitter.emitsOnCommission
    Ev_jornada_comision in EventEmitter.emitsOnGlobal
    Ev_jornada_comision in EventEmitter.emitsOnCommission
    Ev_jornada_personal in EventEmitter.emitsOnCommission
    Ev_jornada_personal_apoyo in EventEmitter.emitsOnCommission
    Ev_jornada_incidencia in EventEmitter.emitsOnCommission
    Ev_jornada_incidencia_transporte in EventEmitter.emitsOnCommission
    Ev_jornada_conductor in EventEmitter.emitsOnCommission
    Ev_jornada_vehiculo_ciudadano in EventEmitter.emitsOnCommission
    Ev_jornada_prueba in EventEmitter.emitsOnCommission
    Ev_jornada_remision in EventEmitter.emitsOnCommission
    Ev_jornada_ontario in EventEmitter.emitsOnCommission
    Ev_jornada_designado in EventEmitter.emitsOnCommission
    Ev_system_settings in EventEmitter.emitsOnCommission
    View_jornadas_puntoAvanzada_AvanzadaInicial_tsx.runtime = MobileClient
    View_jornadas_puntoAvanzada_AvanzadaInicial_tsx.hasFocusGuard = True
    View_jornadas_puntoAvanzada_AvanzadaInicial_web_tsx.runtime = WebClient
    View_jornadas_puntoAvanzada_AvanzadaInicial_web_tsx.hasFocusGuard = True
    View_jornadas_serviciosPersonal_ServiciosInicial_tsx.runtime = MobileClient
    View_jornadas_serviciosPersonal_ServiciosInicial_tsx.hasFocusGuard = True
    View_jornadas_serviciosPersonal_ServiciosInicial_web_tsx.runtime = WebClient
    View_jornadas_serviciosPersonal_ServiciosInicial_web_tsx.hasFocusGuard = True
    View_jornadas_puntoIncidencias_IncidenciasInicial_tsx.runtime = MobileClient
    View_jornadas_puntoIncidencias_IncidenciasInicial_tsx.hasFocusGuard = True
    View_jornadas_puntoIncidencias_IncidenciasInicial_web_tsx.runtime = WebClient
    View_jornadas_puntoIncidencias_IncidenciasInicial_web_tsx.hasFocusGuard = True
    View_jornadas_Comunes_AlcoholimetroServicioHeader_tsx.runtime = MobileClient
    View_jornadas_Comunes_AlcoholimetroServicioHeader_tsx.hasFocusGuard = False
    View_jornadas_puntoGestion_GestionInicial_tsx.runtime = MobileClient
    View_jornadas_puntoGestion_GestionInicial_tsx.hasFocusGuard = True
    View_jornadas_puntoGestion_GestionInicial_web_tsx.runtime = WebClient
    View_jornadas_puntoGestion_GestionInicial_web_tsx.hasFocusGuard = True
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

check TopologySafe for 57
