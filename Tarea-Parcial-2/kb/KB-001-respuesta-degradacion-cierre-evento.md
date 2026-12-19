# KB-001. Respuesta a degradación en el cierre de evento

| Campo | Valor |
|---|---|
| Tipo | Solución temporal |
| Estado | Vigente |
| Fecha de revisión | 2026-12-14 |
| Propietario | Mesa de servicio / Operación SRE, Empresa Tecnológica, S.A. |
| Alcance | Servicio de recepción de ofertas y subastas (SER-010). Svc Eventos (CI-006), API Gateway (CI-002) y cola de mensajes [CI-BROKER]. Solo eventos abiertos. |
| Fuente | CAS-001, RNF-08, RNF-09, RNF-11, RNF-12, RNF-13, RF-04.5, RF-04.7, RF-04.9, Vista Física 4+1 (Fase 1) |
| Palabras clave | cierre, evento, degradación, lentitud, timeouts, picos de carga, escalado, copias del servicio, oferta, incidente, comprobante de recepción, EVT-2026-0412, RNF-12 |

## Síntomas o contexto

Se usa cuando, pocos minutos antes del cierre de un evento, el sistema responde con lentitud o deja de responder al recibir una versión de oferta. Más del 5 % de las solicitudes tarda más de [3 s] (RNF-11) y el proveedor no recibe su comprobante de recepción (RF-04.7). En el caso de referencia (CAS-001, dato ficticio) la alerta se dio a falta de [12 min] para el cierre del evento EVT-2026-0412, por un pico de proveedores que cargaban su última versión (RNF-12).

## Pasos o decisión

1. Se identifican el evento, la hora de cierre (T) y los proveedores afectados, y se abre el caso de incidente en Casos ITIL.
2. Se verifica que el reloj de los servidores coincida con la hora de Guatemala (UTC-6) mediante la sincronización NTP (RNF-13). La diferencia máxima propuesta es de [1 s], porque el RFP no fija un valor. Si la diferencia es mayor, se aplica primero KB-004.
3. Se determina si hace falta restaurar la base de datos. En CAS-001 no fue necesario, por lo que no se activaron los objetivos del RNF-09 (recuperar el servicio en [4 h] y perder como máximo [1 h] de datos) y solo se aumentó la capacidad.
4. Como solución temporal, se pasa de [2 a 6] copias de Svc Eventos (CI-006) y del API Gateway (CI-002), y se da prioridad a las colas de mensajes [CI-BROKER]. Falta confirmar en Elementos CI si ese servicio es Redis o Redis y RabbitMQ.
5. Se confirma que los proveedores siguen recibiendo su comprobante de recepción, con número de versión, fecha, hora y código de verificación de los archivos (RF-04.7), y que el rechazo posterior al cierre sigue activo (RF-04.5).
6. No se usa la memoria temporal (caché) ni la copia de solo consulta de la base de datos para validar el cierre (KB-006). Si se necesita más plazo, solo un usuario autorizado puede ampliarlo antes de T, con motivo, bitácora y aviso a los invitados (RF-04.9).
7. Se avisa a Empresa de Negocio, S.A. y se abre el caso de problema CAS-002 para buscar la causa (KB-002). La búsqueda de la causa se mantiene separada de la restauración.

## Verificación

El tiempo de respuesta vuelve al límite de [3 s] durante [10 min] y todas las versiones quedan registradas con su comprobante hasta T. La meta es [99,9 %] de disponibilidad durante el evento (RNF-08).

## Escalamiento

Si la degradación continúa, se escala al Gestor de problemas / Arquitectura Cloud, Empresa Tecnológica, S.A. (CAS-002), en coordinación con el Comprador de Empresa de Negocio, S.A.

## Servicios y CI vinculados

| ID servicio | ID CI | Justificación |
|---|---|---|
| SER-010 | CI-006 | Servicio y CI afectados por la degradación en el cierre (CAS-001). |
| SER-010 | [CI-BROKER] | Las colas de mensajes se revisan y priorizan durante la restauración. |
| SER-001 | CI-002 | El API Gateway se amplía junto con Svc Eventos para absorber el pico. |
| SER-001 | CI-013 | El aumento de copias se ejecuta sobre el clúster EKS. |
| SER-003 | [CI-NTP] | Se verifica la hora oficial antes de actuar sobre el cierre (RNF-13). |

## Historial de revisiones

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2026-12-14 | Creación a partir de CAS-001 (incidente en el cierre de EVT-2026-0412, dato ficticio). |

> Los valores entre [corchetes] son propuestos. Pendiente y Supuesto indican datos que el RFP no especifica. Los casos, fechas y números de evento o de solicitud de cambio son datos ficticios, consistentes con la hoja Casos ITIL. Los pasos que no provienen de un caso son propuesta del equipo.
