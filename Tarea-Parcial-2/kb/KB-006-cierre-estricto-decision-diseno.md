# KB-006. Cierre estricto: hora del servidor y verificación en la base principal

| Campo | Valor |
|---|---|
| Tipo | Lección aprendida |
| Estado | Vigente |
| Fecha de revisión | 2026-12-17 |
| Propietario | Dueño de servicio de aplicaciones SRM (ET) |
| Alcance | Gestión de eventos y gestión de documentos. La regla aplica a los cinco estilos arquitectónicos evaluados en la Actividad 5. |
| Fuente | Actividad 5 (diagramas de secuencia y recomendación), RF-04.5, RF-04.6, RF-04.8, RNF-13 |
| Palabras clave | cierre estricto, transacción, hora del servidor, BD principal, caché, réplica, versión, comprobante de recepción, diseño, RF-04.5 |

## Síntomas o contexto

Decisión de diseño de la Actividad 5 que se adopta aquí como práctica operativa. El RFP exige rechazar toda carga, cambio o retiro después de la hora de cierre, sin excepción para ningún usuario (RF-04.5). La forma de lograrlo es propuesta del equipo y no requisito del RFP.

## Pasos o decisión

1. La decisión de cierre se toma en Gestión de eventos. En una sola operación de la base de datos principal se verifica que la hora del servidor al confirmar la carga sea anterior al cierre y se registra una nueva versión sin sobrescribir las anteriores (RF-04.6).
2. La hora usada es la del servidor, sincronizada por NTP (RNF-13). No se usa la hora del navegador ni la de la memoria temporal.
3. La memoria temporal (caché) y la copia de solo consulta de la base de datos no validan el cierre ni se usan para escribir. Las ofertas no se guardan en caché, así su contenido no es visible antes del cierre (RF-04.8).
4. Si el cierre ocurre mientras se cargan archivos, la operación se deshace, se descartan los archivos y se rechaza la carga.
5. Como lección, una degradación no se corrige pasando la validación a la caché ni a la copia de consulta. Al aumentar las copias de la aplicación, la verificación sigue en la base principal. Por eso el análisis de CAS-002 incluye las conexiones a PostgreSQL (KB-002).

## Verificación

Cada versión aceptada tiene un comprobante de recepción con fecha y hora anteriores a T, y ninguna versión aparece con fecha y hora posteriores a T.

## Escalamiento

Dueño de servicio de aplicaciones SRM (ET) y Gestor de cambios / CAB, Empresa Tecnológica, S.A., ante cualquier propuesta de modificar la regla.

## Servicios y CI vinculados

| ID servicio | ID CI | Justificación |
|---|---|---|
| SER-010 | CI-006 | En este CI se aplica la regla de cierre y el versionado. |
| SER-003 | [CI-NTP] | Fuente de la hora oficial que usa la regla (RNF-13). |
| SER-002 | CI-011 | La verificación del cierre se hace en la base principal y no en la copia de consulta. |
| SER-007 | CI-012 | Los archivos se descartan si el cierre ocurre durante la carga. |

## Historial de revisiones

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2026-12-17 | Creación a partir de la Actividad 5. |

> Los valores entre [corchetes] son propuestos. Pendiente y Supuesto indican datos que el RFP no especifica. Los casos, fechas y números de evento o de solicitud de cambio son datos ficticios, consistentes con la hoja Casos ITIL. Los pasos que no provienen de un caso son propuesta del equipo.
