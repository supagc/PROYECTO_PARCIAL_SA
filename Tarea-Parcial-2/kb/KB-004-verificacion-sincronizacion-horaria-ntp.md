# KB-004. Verificación de la sincronización horaria NTP (UTC-6)

| Campo | Valor |
|---|---|
| Tipo | Procedimiento operativo |
| Estado | Vigente |
| Fecha de revisión | 2026-12-17 |
| Propietario | Dueño de servicio de plataforma, Infraestructura Cloud (ET) |
| Alcance | Servidores que ejecutan Svc Eventos (CI-006) y Svc Subastas (CI-007) dentro del clúster EKS (CI-013). |
| Fuente | RF-04.3, RNF-13, RNF-06, Vista Física 4+1 (Fase 1), Vínculos CMS ([CI-NTP]) |
| Palabras clave | NTP, reloj, diferencia de hora, deriva, hora oficial, UTC-6, cierre estricto, servidores, nodos, RNF-13 |

## Síntomas o contexto

Se ejecuta antes de los eventos con cierre programado, después de reiniciar servidores o cuando se sospecha que el reloj está desajustado. El cierre estricto depende de un reloj único sincronizado por NTP en la hora de Guatemala (UTC-6), y la hora del servidor es la única referencia para abrir, cerrar y ordenar las ofertas (RF-04.3 y RNF-13). El RFP no define cómo verificarlo ni la diferencia permitida, por lo que ambos son propuesta del equipo.

## Pasos o decisión

1. En cada servidor del clúster que ejecuta Svc Eventos y Svc Subastas se consulta el estado de la sincronización NTP y la diferencia de su reloj con la hora oficial.
2. Se compara esa diferencia con el máximo propuesto de [1 s]. El RFP no fija este número.
3. Si se supera, el servidor deja de atender cierres de eventos, se corrige la sincronización y se mide de nuevo [propuesto].
4. Si la diferencia continúa, se escala al dueño del servicio de sincronización horaria y el servidor permanece fuera de servicio.
5. Se registra el resultado y la nueva fecha de verificación del CI de sincronización horaria [CI-NTP] en la CMDB.
6. Si la diferencia pudo afectar un cierre ya procesado, se abre un caso de problema y se conserva la bitácora de auditoría (RNF-06) para revisar las versiones aceptadas cerca de T.

## Verificación

Todos los servidores tienen una diferencia de [1 s] o menos y la fecha de verificación de [CI-NTP] está actualizada.

## Escalamiento

Dueño de servicio de plataforma, Infraestructura Cloud (ET), responsable de SER-003.

## Servicios y CI vinculados

| ID servicio | ID CI | Justificación |
|---|---|---|
| SER-003 | [CI-NTP] | Servicio y CI que se verifican con este procedimiento (RNF-13). |
| SER-001 | CI-013 | Los servidores del clúster son donde se mide la diferencia de hora. |
| SER-010 | CI-006 | El cierre estricto de ofertas usa la hora del servidor. |

## Historial de revisiones

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2026-12-17 | Creación. |

> Los valores entre [corchetes] son propuestos. Pendiente y Supuesto indican datos que el RFP no especifica. Los casos, fechas y números de evento o de solicitud de cambio son datos ficticios, consistentes con la hoja Casos ITIL. Los pasos que no provienen de un caso son propuesta del equipo.
