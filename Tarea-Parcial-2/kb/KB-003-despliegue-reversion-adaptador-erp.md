# KB-003. Despliegue y reversión del adaptador ERP (INT-04)

| Campo | Valor |
|---|---|
| Tipo | Procedimiento operativo |
| Estado | Vigente |
| Fecha de revisión | 2026-12-16 |
| Propietario | Gestor de cambios / CAB, Empresa Tecnológica, S.A. |
| Alcance | Adaptador INT-04 en producción y pruebas. Servicios de emisión de órdenes de compra y de conciliación de facturas. |
| Fuente | CAS-003, CAS-004, INT-04, RF-04.15, RF-07.3 a RF-07.5, RNF-09, RNF-17, RNF-20, Glosario Fase 1 |
| Palabras clave | ERP, INT-04, adaptador, despliegue, reversión, rollback, cambio, RFC, versión, orden de compra, factura |

## Síntomas o contexto

Se aplica al cambio de versión del adaptador del sistema financiero (INT-04), que conecta la plataforma con el ERP. El caso de referencia es la solicitud de cambio RFC-2026-019 (dato ficticio), de [v2.3.0] a [v2.4.0], por un nuevo campo de referencia fiscal o de póliza pedido por Finanzas [Supuesto]. El cambio afecta el envío de órdenes de compra (RF-04.15) y de facturas conciliadas (RF-07.3 a RF-07.5). La contabilización y el pago siguen en el ERP de la organización.

## Pasos o decisión

1. Se consulta el Panel B de Vista impacto CMS con el CI-015 para ver los servicios y los CI que dependen del adaptador.
2. El Gestor de cambios / CAB de Empresa Tecnológica, S.A. aprueba la solicitud y se registra quién la aprobó y cuándo.
3. Se elige un periodo sin eventos ni subastas programados (RNF-20) y se confirma en el calendario de eventos.
4. Se respalda la configuración y se conserva la versión [v2.3.0] del adaptador para poder volver a ella.
5. Se instala [v2.4.0] primero en el ambiente de pruebas (RNF-17) y se hacen pruebas básicas de funcionamiento, por ejemplo enviar una orden de compra de prueba [propuesto].
6. Se pasa a producción dentro del periodo elegido y se vigila durante [15 min] la tasa de error de INT-04.
7. Si las pruebas fallan o la tasa de error supera [2 %] en [15 min], se vuelve a la versión [v2.3.0] y a la configuración respaldada, se reactiva la cola de reintentos sin perder mensajes y se avisa a Empresa de Negocio, S.A. El plan es consistente con la pérdida máxima de datos de [1 h] (RNF-09).
8. El Gestor de configuración actualiza el CI-015 con la versión [v2.4.0] y la fecha de verificación, y este artículo se revisa con los pasos de la nueva versión.

## Verificación

Las pruebas son correctas, la tasa de error de INT-04 se mantiene bajo [2 %] y el CI-015 queda con la versión y la fecha de verificación nuevas (CAS-004).

## Escalamiento

Gestor de cambios / CAB, Empresa Tecnológica, S.A., y Finanzas de Empresa de Negocio, S.A. cuando el fallo es del ERP.

## Servicios y CI vinculados

| ID servicio | ID CI | Justificación |
|---|---|---|
| SER-011 | CI-015 | El artículo guía el cambio de versión del adaptador (CAS-003). |
| SER-016 | CI-009 | La emisión de órdenes de compra depende del adaptador y se prueba en las pruebas básicas. |
| SER-018 | CI-015 | El envío de facturas conciliadas depende del adaptador (CAS-003). |

## Historial de revisiones

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | [Supuesto] 2026-12-12 | Creación para el adaptador en [v2.3.0]. La fecha es supuesta porque el caso solo documenta la revisión. |
| 1.1 | 2026-12-16 | Revisión tras CAS-003 con los pasos de despliegue y reversión de [v2.4.0] (nuevo campo de referencia fiscal o de póliza [Supuesto]). |

> Los valores entre [corchetes] son propuestos. Pendiente y Supuesto indican datos que el RFP no especifica. Los casos, fechas y números de evento o de solicitud de cambio son datos ficticios, consistentes con la hoja Casos ITIL. Los pasos que no provienen de un caso son propuesta del equipo.
