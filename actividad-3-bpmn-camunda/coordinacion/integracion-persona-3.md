# Integración y validación de los procesos P1 a P3

## Archivos de la Persona 3

- `P1-inscripcion-proveedores.bpmn`, `P2-publicacion-eventos.bpmn` y `P3-adjudicacion-eventos.bpmn`.
- `aprobacion-por-monto.dmn`, exportaciones en `imagenes/` y texto en `descripciones-procesos.md`.
- `plantillas/plantilla-piscinas-srm.bpmn` es material de coordinación. Cuenta como plantilla y se excluye del conteo de los seis procesos.
- El registro de prompts y ajustes está en `anexo-ia/pakal-p3.md`, en la raíz del repositorio.

## Cómo interpretar los avisos de Camunda Desktop Modeler

Los BPMN de P1 a P3 son descriptivos y se guardaron con `isExecutable="false"`. Con Camunda 8 como plataforma, el panel **Problems** puede mostrar «One <Process> must be <Executable>» para ese archivo. Es una condición del despliegue y el archivo se puede abrir y editar. Marcar la piscina como ejecutable por sí solo deja pendientes las implementaciones de servicios, condiciones y mensajes. El requisito grupal se cumple desplegando y completando un proceso de los seis. Francisco (Persona 4) integra esa evidencia según Notion.

El aviso **Cannot connect to the Camunda 8 instance** corresponde a la conexión local seleccionada, **c8run (local)**. Se necesita una instancia de Camunda 8 Run iniciada y accesible para desplegar o ejecutar. La validación de lectura del modelo y la edición se realizan en Desktop Modeler.

## Contrato de la DMN para Francisco

| Campo | Entrada o salida | Convención |
|---|---|---|
| ID de decisión | Referencia | `aprobacion_por_monto_srm` |
| `tipoDecision` | Texto | `PUBLICACION`, `ADJUDICACION` u `ORDEN_COMPRA` |
| `montoGTQ` | Número | Monto expresado en quetzales antes de evaluar |
| `nivelAprobacion` | Texto | `NIVEL_1`, `NIVEL_2`, `NIVEL_3` o `REVISION_REQUERIDA` |

Se usa la política `UNIQUE` porque los rangos monetarios de cada tipo válido son disjuntos. La combinación de tipos válidos con un monto inválido tiene su propia regla. La última regla cubre tipos desconocidos. Los umbrales Q5,000 y Q25,000 son ilustrativos. El RFP pide configurabilidad. Si el resultado requiere revisión, se debe corregir o validar el dato antes de avanzar.

En P2 y P3 el tipo ya se fija en el mapeo de la tarea de reglas de negocio de Camunda 8. Para P4, la tarea debe usar `ORDEN_COMPRA`, mantener `montoGTQ` en el contexto y guardar la salida en `nivelAprobacion`. Si el equipo usa otra política, debe mantener las entradas y la salida acordadas o actualizar todos los procesos que reutilizan la decisión.

## Cómo probar Q12,000 en el motor

1. Iniciar Camunda 8 Run y confirmar la conexión del Modeler.
2. Abrir y desplegar `aprobacion-por-monto.dmn` en esa instancia.
3. En PowerShell, ejecutar lo siguiente con la configuración local predeterminada. También se puede enviar el mismo JSON al endpoint con Postman.

```powershell
$body = @{
  decisionDefinitionId = 'aprobacion_por_monto_srm'
  variables = @{
    tipoDecision = 'ORDEN_COMPRA'
    montoGTQ = 12000
  }
} | ConvertTo-Json -Depth 4

Invoke-RestMethod -Method Post `
  -Uri 'http://localhost:8080/v2/decision-definitions/evaluation' `
  -ContentType 'application/json' -Body $body | ConvertTo-Json -Depth 8
```

El resultado esperado es `NIVEL_2`, regla 2. El importe se escribe como número entero sin separadores. Si la conexión usa otro host o autenticación, se usa la configuración de ese motor. La prueba DMN y la evidencia de una **instancia BPMN completada** son verificaciones diferentes.

| Caso de la regla | Resultado comprobado con FEEL |
|---|---|
| `PUBLICACION`, Q0 | `NIVEL_1` |
| `ADJUDICACION`, Q5,000 | `NIVEL_1` |
| `ORDEN_COMPRA`, Q5,000.01 | `NIVEL_2` |
| `PUBLICACION` y `ORDEN_COMPRA`, Q12,000 | `NIVEL_2` en ambos |
| `ADJUDICACION`, Q25,000 | `NIVEL_2` |
| `ORDEN_COMPRA`, Q25,000.01 | `NIVEL_3` |
| Monto negativo o ausente | `REVISION_REQUERIDA` |
| Tipo desconocido o ausente | `REVISION_REQUERIDA` |

**Evidencia actual.** Pakal abrió los tres BPMN y la DMN en Camunda Desktop Modeler 5.54.0, con plataforma 8.8. La DMN muestra **No problems found**. La puesta en marcha del motor y la ejecución final se documentan cuando se realicen. En la versión de repositorio se repitió la importación y la lectura de las reglas FEEL. Los once casos de la tabla anterior aplicaron una regla cada uno y produjeron el valor esperado.

## Salidas que consume el equipo

| Origen | Consumidor | Datos o regla |
|---|---|---|
| P1 · Inscripción de proveedores | P2, ArchiMate y cadena de valor | ID interno de proveedor y estado `Aprobado` para elegibilidad. |
| P2 · Publicación de eventos | P3 y vista 4+1 | Número de evento, período de apertura/cierre y modalidad. La autorización por monto precede a la publicación. El reloj de servidor sincronizado por NTP determina la apertura. |
| P3 · Adjudicación de eventos | P4 · Emisión de órdenes de compra | Número de evento, ID de adjudicación, acta, ID interno del ganador por ítem o lote, Número de versión oficial, ítems, cantidades, precios y moneda. Solo una adjudicación autorizada habilita P4. |
| P3 · Adjudicación de eventos | 4+1 y cadena de valor | Rechazo de acciones desde el corte, versión oficial por proveedor, apertura auditada y aprobación antes de adjudicar (`RF-04.14`). |

Para la secuencia de eventos de 4+1, el alta del evento conserva un estado previo a la apertura. El temporizador habilita las ofertas a la hora autorizada. Antes de adjudicar se controla de nuevo el monto. Así se conserva la coherencia con RF-04.3, RF-04.14 y RNF-13.

## Mensaje para el equipo

> Ya tengo los modelos P1 a P3, la DMN, las imágenes, las descripciones y la plantilla. Francisco, te comparto el contrato para Camunda 8.8. El ID es `aprobacion_por_monto_srm`. Para la demo de orden de compra, usa `tipoDecision = ORDEN_COMPRA` y `montoGTQ = 12000`. El resultado esperado es `NIVEL_2`. La evidencia grupal es la instancia BPMN completada en Operate.
