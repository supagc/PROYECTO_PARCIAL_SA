# Actividad 3 · Procesos del SRM

Esta sección cubre P1 a P3, a cargo de Pakal (Persona 3). El equipo integra aquí las descripciones de P4 a P6 para el informe final.

Los tres BPMN describen los procesos en Camunda Desktop Modeler. El proceso ejecutable y la captura de la instancia completada se integran con el aporte de la Persona 4. Ver [validación e integración](coordinacion/integracion-persona-3.md).
 
## P1 · Inscripción de proveedores

**Actores.** Comprador, proveedor, sistema y aprobador. El comprador puede solicitar una invitación. El proveedor captura y corrige datos y documentos. El sistema controla estados y validaciones. Los aprobadores revisan los documentos por nivel.

**Entradas.** Invitación o solicitud de autorregistro, país e identificador fiscal, datos maestros, tipo de proveedor, categoría y expediente documental.

**Salidas.** ID interno único e inmutable, historial de datos y versiones, expediente revisado y estado Aprobado cuando completa todos los niveles. Un expediente observado vuelve al proveedor para corrección. El flujo de mensaje «Observaciones del expediente» muestra la comunicación a la piscina externa.

**Reglas.** El par país-identificador fiscal es único. Se valida el NIT nacional o el registro del proveedor extranjero. Los datos bancarios se enmascaran y restringen. Los documentos requeridos dependen del tipo de proveedor y la categoría. Se comprueban formato, tamaño, vigencia y malware. Un evento de error de borde contempla el fallo técnico del analizador y activa un reintento, mientras un resultado de archivo inseguro sigue la decisión del expediente. La revisión respeta la segregación de funciones. El proveedor corrige y reenvía conservando su ID. Un control periódico independiente gestiona alertas y la suspensión cuando aplique. Bloqueado es un estado administrativo del catálogo del RFP, posterior al flujo de alta.

| RFP | Cobertura visible o documentada en el modelo |
|---|---|
| RF-02.1–02.3 | Dos formas de alta, ID interno, validación fiscal y protección de datos maestros. |
| RF-02.4–02.6 | Catálogo documental, controles paralelos de documentos y archivos, versiones y control periódico de vigencia. |
| RF-02.7–02.10 | Estados y reproceso, niveles de aprobación, restricción de elegibilidad y bitácora. |

## P2 · Publicación de eventos

**Actores.** Comprador, sistema, aprobador y proveedor como receptor de la convocatoria.

**Entradas.** Tipo de evento, plantilla, categorías, ítems o lotes, documentos, criterios, modalidad de convocatoria, monto y fechas.

**Salidas.** Evento publicado y programado, comunicación a los participantes elegibles y evento abierto automáticamente. Si se deniega la autorización, termina sin publicar.

**Reglas.** Se selecciona una plantilla según el tipo RFI, RFQ o licitación/RFP. El sistema valida las fechas y filtra a los proveedores aprobados según modalidad. La tarea de reglas de negocio fija `tipoDecision = PUBLICACION` y usa el monto en GTQ para determinar el nivel de autorización. El reloj del servidor sincronizado por NTP determina la apertura. Las fechas se presentan en la zona horaria de Guatemala.

| RFP | Cobertura visible o documentada en el modelo |
|---|---|
| RF-04.1–04.2 | Plantillas por tipo y datos obligatorios del evento. |
| RF-04.3–04.4 | Fechas, apertura automática, modalidades y proveedores elegibles. |
| RF-04.14 y RNF-13 | Autorización por monto antes de publicar y hora única de servidor. |

## P3 · Adjudicación de eventos

**Actores.** Proveedor, comprador, sistema y aprobador. Los ajustes del evento llegan como solicitudes de usuarios autorizados.

**Entradas.** Evento abierto, fecha de cierre, ofertas y sus versiones, solicitudes de ajuste, preguntas, criterios y ponderaciones de evaluación.

**Salidas.** Ofertas oficiales, comparativo, resolución aprobada o desierta, acta de adjudicación cuando aplica, notificaciones y datos para la emisión de la orden de compra tras una adjudicación autorizada.

**Reglas.** Durante la ventana se aceptan cargas, cambios y retiros permitidos, con control de hora al registrar la operación. El cierre automático interrumpe la ventana. Al llegar la hora límite se rechazan modificaciones para cualquier usuario. Se conserva el historial y se emite un acuse por versión. La última versión vigente al cierre es oficial. Las ofertas permanecen confidenciales hasta ese momento y se registra la apertura. Los ajustes requieren autorización y motivo, se auditan y se notifican. Las respuestas se publican a los invitados sin identificar a quien preguntó. El comparativo cubre ítem, lote y total, con evaluación ponderada técnica y comercial. Antes de adjudicar se aplica la autorización por monto. La tarea fija `tipoDecision = ADJUDICACION`. Se entrega una referencia al Número de evento y a las versiones oficiales para emitir la Orden de compra o el Contrato que corresponda. El RFP contempla adjudicación total, parcial, por ítem o lote y declaración de evento desierto con motivo.

| RFP | Cobertura visible o documentada en el modelo |
|---|---|
| RF-04.5–04.8 | Corte por hora, registro inmutable de versiones, acuse y confidencialidad. |
| RF-04.9–04.10 | Ajustes autorizados con motivo, bitácora, avisos y respuestas anónimas. |
| RF-04.11–04.13 | Comparativo, ponderación, acta o resultado desierto y notificaciones. |
| RF-04.14–04.15 y RNF-13 | Autorización antes de adjudicar, salida para orden de compra y hora única. |

## Decisiones de modelado que debe conocer el equipo

- El cierre usa el reloj del servidor sincronizado por NTP y un temporizador de borde; el Servicio de Eventos valida la hora en cada escritura para rechazar acciones tardías aunque el motor todavía esté procesando el temporizador. Si se amplía el plazo, el flujo finaliza la ventana anterior y entra a una nueva con la fecha actualizada.
- El BPMN ilustra el flujo de negocio. La recepción concurrente y segura de ofertas, las integraciones y el sellado en servidor se implementan en la arquitectura de la plataforma. En suspensión, una reanudación autorizada corresponde a la administración del evento.
- El plazo del control de vencimientos y los umbrales monetarios se tratan como parámetros. El intervalo diario del control se incluyó como ejemplo.
