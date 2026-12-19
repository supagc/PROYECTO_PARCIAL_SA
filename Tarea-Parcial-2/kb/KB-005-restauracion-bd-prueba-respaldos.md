# KB-005. Restauración de la base de datos y prueba semestral de respaldos

| Campo | Valor |
|---|---|
| Tipo | Procedimiento operativo |
| Estado | Vigente |
| Fecha de revisión | 2026-12-17 |
| Propietario | Dueño de servicio de plataforma, Operación Cloud/SRE (ET) |
| Alcance | PostgreSQL RDS Multi-AZ de producción (CI-011) y trabajo de respaldo [CI-JOB-BKP]. Aplica también a la prueba en el ambiente de pruebas. |
| Fuente | RNF-09, RNF-10, RNF-17, Vista Física 4+1 (Fase 1), Vínculos CMS (CI-011, [CI-JOB-BKP]) |
| Palabras clave | respaldo, restauración, backup, RTO, RPO, PostgreSQL, RDS, DRP, continuidad, RNF-09, RNF-10 |

## Síntomas o contexto

Se usa ante pérdida o daño de datos y en la prueba de restauración, que el RFP pide al menos cada [6] meses (RNF-10). Los objetivos son recuperar el servicio en un máximo de [4 h] y perder como máximo [1 h] de datos (RNF-09). Son valores propuestos por el RFP y no resultados comprobados. Si la base de datos cambia sola a su copia de respaldo, no hace falta restaurar y solo se verifican las conexiones.

## Pasos o decisión

1. Se declara el incidente, se avisa a Empresa de Negocio, S.A. y se anota la hora de inicio para medir el tiempo de recuperación.
2. Se elige el punto de restauración a partir del último respaldo cifrado (RNF-10), de modo que no se pierdan más de [1 h] de datos. El detalle técnico de restaurar a un momento exacto queda por definir con el equipo de plataforma [Pendiente].
3. La restauración se hace en una instancia nueva, sin reemplazar la de producción [propuesto]. Se valida contando las versiones de oferta y los comprobantes, y comparando el código de verificación de cada archivo con el guardado en Amazon S3 (CI-012) [propuesto].
4. Con la aprobación del dueño del servicio de plataforma, se conectan las aplicaciones a la instancia restaurada.
5. Se registra el tiempo total, se compara con las [4 h] y se documentan las desviaciones.
6. La prueba periódica se repite en el ambiente de pruebas (RNF-17) con datos ficticios y se guarda la evidencia. El RFP no define cada cuánto se hacen los respaldos [Pendiente].

## Verificación

Las aplicaciones funcionan sobre la instancia restaurada, y el tiempo de recuperación y la pérdida de datos obtenidos quedan registrados y comparados con [4 h] y [1 h].

## Escalamiento

Dueño de servicio de plataforma, Operación Cloud/SRE (ET), responsable de SER-002.

## Servicios y CI vinculados

| ID servicio | ID CI | Justificación |
|---|---|---|
| SER-002 | CI-011 | Instancia que se restaura o en la que se verifica el cambio a la copia de respaldo. |
| SER-002 | [CI-JOB-BKP] | Origen de los respaldos cifrados que se restauran. |
| SER-007 | CI-012 | El código de verificación de los archivos se compara con el guardado en el almacenamiento de objetos. |

## Historial de revisiones

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2026-12-17 | Creación. |

> Los valores entre [corchetes] son propuestos. Pendiente y Supuesto indican datos que el RFP no especifica. Los casos, fechas y números de evento o de solicitud de cambio son datos ficticios, consistentes con la hoja Casos ITIL. Los pasos que no provienen de un caso son propuesta del equipo.
