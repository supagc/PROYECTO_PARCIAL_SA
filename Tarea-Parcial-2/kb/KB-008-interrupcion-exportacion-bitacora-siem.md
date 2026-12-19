# KB-008. Interrupción de la exportación de bitácora al SIEM (INT-07)

| Campo | Valor |
|---|---|
| Tipo | Solución temporal |
| Estado | Vigente |
| Fecha de revisión | 2026-12-17 |
| Propietario | Oficial de seguridad de TI (ET) |
| Alcance | Exportación de bitácoras de seguridad y auditoría (INT-07). |
| Fuente | RNF-06, INT-07, RF-01.11, Glosario Fase 1, Vínculos CMS ([CI-EXP-SIEM]) |
| Palabras clave | SIEM, bitácora, auditoría, exportación, INT-07, retención, alerta, ingesta |

## Síntomas o contexto

Se usa cuando los registros de auditoría dejan de llegar al SIEM de la organización, que es el sistema que centraliza y analiza los registros de seguridad, o llegan con retraso. La bitácora debe ser inalterable, conservarse al menos [5] años y exportarse al SIEM (RNF-06 e INT-07). El RFP no define cómo recuperar la exportación. Los pasos son propuesta del equipo.

## Pasos o decisión

1. Se verifica el estado del exportador [CI-EXP-SIEM], la conexión con el SIEM y las credenciales.
2. Se confirma que la bitácora inalterable de la plataforma sigue registrando eventos. La exportación es una copia y no el único registro (RNF-06).
3. Se reinicia el exportador y se reenvían los eventos desde el último confirmado, sin duplicarlos [Supuesto: la bitácora conserva una marca del último evento exportado].
4. Si la interrupción supera [30 min], se escala al equipo del SIEM de la organización, que es un tercero.
5. Se documenta el periodo en que los registros no llegaron al SIEM (hora de inicio y de fin) para auditoría.

## Verificación

Los eventos del periodo aparecen en el SIEM y su cantidad coincide con la de la bitácora local.

## Escalamiento

Oficial de seguridad de TI (ET), responsable de SER-004, y equipo del SIEM de la organización (tercero).

## Servicios y CI vinculados

| ID servicio | ID CI | Justificación |
|---|---|---|
| SER-004 | [CI-EXP-SIEM] | Servicio y CI afectados por la interrupción de la exportación. |

## Historial de revisiones

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2026-12-17 | Creación. |

> Los valores entre [corchetes] son propuestos. Pendiente y Supuesto indican datos que el RFP no especifica. Los casos, fechas y números de evento o de solicitud de cambio son datos ficticios, consistentes con la hoja Casos ITIL. Los pasos que no provienen de un caso son propuesta del equipo.
