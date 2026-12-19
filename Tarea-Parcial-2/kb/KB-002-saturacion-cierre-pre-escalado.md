# KB-002. Saturación recurrente al cierre: aumentar la capacidad antes de cada evento

| Campo | Valor |
|---|---|
| Tipo | Lección aprendida |
| Estado | Vigente |
| Fecha de revisión | 2026-12-15 |
| Propietario | Gestor de problemas / Arquitectura Cloud, Empresa Tecnológica, S.A. |
| Alcance | Eventos con cierre programado. Svc Eventos (CI-006), API Gateway (CI-002), clúster EKS (CI-013) y cola de mensajes [CI-BROKER]. |
| Fuente | CAS-002, RNF-08, RNF-12, RNF-17, RNF-20, Vista Física 4+1 (Fase 1) |
| Palabras clave | saturación, cierre, pre-escalado, HPA, autoescalado, capacidad, problema, error conocido, picos de carga, RNF-12 |

## Síntomas o contexto

Después de restaurar el servicio en CAS-001, el análisis del problema (CAS-002, dato ficticio) encontró saturación repetida en los últimos [10 min] de los eventos (RNF-12). Se revisaron el uso de CPU y memoria, las conexiones a PostgreSQL y la cola de mensajes [CI-BROKER]. La causa es un supuesto del equipo [Supuesto]. El aumento automático de capacidad reacciona tarde ante los picos (umbral propuesto de [80 %] y espera de [5 min] entre ajustes) y no existe un aumento anticipado. El caso quedó como Error conocido.

## Pasos o decisión

1. Se programa un aumento anticipado de capacidad [30 min] antes de cada cierre, según la hora de cierre del calendario de eventos.
2. Antes de los eventos con muchos proveedores invitados se hace una prueba de carga en el ambiente de pruebas (RNF-17) con la cantidad esperada de participantes [propuesto]. El RFP pide demostrar los picos de cierre con pruebas de carga (RNF-12).
3. Los cambios en los umbrales del aumento automático se tramitan como solicitud de cambio y se aplican fuera de los periodos de eventos y subastas (RNF-20). No se modifican durante un cierre.
4. La restauración inmediata sigue el procedimiento de KB-001. Esta lección solo trata la prevención.

## Verificación

En el siguiente cierre, el tiempo de respuesta se mantiene dentro de [3 s] sin aumentar la capacidad a mano. El problema pasa de Error conocido a cerrado cuando esto se cumple en [2] eventos seguidos [propuesto].

## Escalamiento

Gestor de problemas / Arquitectura Cloud, Empresa Tecnológica, S.A. Si el aumento anticipado no basta, el Dueño de servicio de aplicaciones SRM (ET).

## Servicios y CI vinculados

| ID servicio | ID CI | Justificación |
|---|---|---|
| SER-010 | CI-006 | CI en el que se observó la saturación repetida (CAS-002). |
| SER-010 | [CI-BROKER] | La cola de mensajes se mide en el análisis de la causa. |
| SER-001 | CI-013 | El aumento anticipado se programa sobre el clúster EKS. |

## Historial de revisiones

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2026-12-15 | Creación al cerrar la investigación de CAS-002 (dato ficticio). |

> Los valores entre [corchetes] son propuestos. Pendiente y Supuesto indican datos que el RFP no especifica. Los casos, fechas y números de evento o de solicitud de cambio son datos ficticios, consistentes con la hoja Casos ITIL. Los pasos que no provienen de un caso son propuesta del equipo.
