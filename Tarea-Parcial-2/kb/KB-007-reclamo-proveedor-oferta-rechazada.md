# KB-007. Reclamo de un proveedor por oferta rechazada o sin comprobante de recepción

| Campo | Valor |
|---|---|
| Tipo | Procedimiento operativo |
| Estado | Vigente |
| Fecha de revisión | 2026-12-17 |
| Propietario | Mesa de servicio / Operación SRE, Empresa Tecnológica, S.A. |
| Alcance | Eventos cerrados o en curso. Proveedores como usuarios externos del portal. |
| Fuente | RF-04.5, RF-04.7, RF-04.8, RNF-06, INT-03, Actividad 5 (comprobante de recepción y cierre estricto) |
| Palabras clave | reclamo, proveedor, oferta, rechazo, comprobante de recepción, código de verificación, bitácora, cierre, confidencialidad |

## Síntomas o contexto

Un proveedor afirma que envió su cotización antes del cierre, pero recibió un rechazo o no recibió su comprobante de recepción. Después del cierre no hay excepciones para ningún usuario (RF-04.5). El RFP define las reglas de cierre y de comprobante, pero no el trámite de reclamos. Este procedimiento es propuesta del equipo.

## Pasos o decisión

1. Se identifican el evento, el proveedor y las versiones en cuestión, y se abre una solicitud en la Mesa de servicio.
2. Se consultan el comprobante de la versión (número de versión, fecha, hora y código de verificación de los archivos, RF-04.7) y la bitácora de auditoría (RNF-06).
3. Se compara la fecha y hora del comprobante con la hora de cierre T (UTC-6). Si existe una versión con comprobante anterior a T, la oferta es válida: se confirma al proveedor y se reenvía el comprobante por correo (INT-03).
4. Si no existe una versión y el intento figura después de T, se informa el rechazo según RF-04.5. No se hacen excepciones.
5. Si hay indicios de reloj desajustado o de una falla durante el pico, se abre un incidente (KB-001) y un problema, y se verifica el reloj con KB-004.
6. No se muestra a nadie el contenido de otras ofertas antes del cierre (RF-04.8).

## Verificación

La solicitud se cierra con una respuesta documentada al proveedor y con la referencia al comprobante o a la bitácora.

## Escalamiento

Comprador de Empresa de Negocio, S.A., para comunicar el resultado, y Mesa de servicio / Operación SRE, Empresa Tecnológica, S.A., si hay una falla técnica.

## Servicios y CI vinculados

| ID servicio | ID CI | Justificación |
|---|---|---|
| SER-010 | CI-006 | Origen del comprobante, de las versiones y de la hora de cierre que se consultan. |
| SER-013 | [CI-INT-NOTIF] | Canal para reenviar el comprobante al proveedor (INT-03). |
| SER-004 | [CI-EXP-SIEM] | La bitácora de auditoría se consulta como evidencia (RNF-06). |

## Historial de revisiones

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2026-12-17 | Creación. |

> Los valores entre [corchetes] son propuestos. Pendiente y Supuesto indican datos que el RFP no especifica. Los casos, fechas y números de evento o de solicitud de cambio son datos ficticios, consistentes con la hoja Casos ITIL. Los pasos que no provienen de un caso son propuesta del equipo.
