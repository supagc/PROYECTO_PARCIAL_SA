Software Avanzado · Proyecto SRM

Gestión de servicios de TI en un holding

Tarea grupal · Valor propuesto de 100 puntos

Caso y objetivo
El Holding Group está integrado por Empresa Tecnológica, S.A., que opera y brinda soporte a la plataforma SRM, y Empresa de Negocio, S.A., que dirige el abastecimiento y consume el servicio. Los proveedores comerciales utilizan el portal como usuarios externos. El equipo deberá construir y demostrar un sistema de información de gestión de servicios basado en el Proyecto SRM Fase 1 y en el RFP.

Usen los ocho módulos RF-01 a RF-08 para comprobar cobertura. Partan de los seis procesos BPMN de la Fase 1 y de las integraciones del RFP. Identifiquen con referencias RF, RNF o INT las decisiones que se apoyen en el RFP. Marquen los valores entre corchetes como propuestos y los datos sin especificar como pendientes o supuestos del equipo.

1. Catálogo de servicios por capa
Registren al menos 12 servicios, con un mínimo de tres por capa. Cada ficha debe indicar ID, capa, nombre, resultado esperado, proveedor, consumidor, dueño, horario, criticidad, canal de solicitud o soporte, objetivo de servicio medible, dependencias y referencia al RFP. Cubran el ciclo desde alta de proveedor hasta conciliación de factura. Pueden agrupar varios módulos bajo un servicio si justifican la relación.

Plataforma tecnológica. Capacidades de infraestructura, como disponibilidad de la plataforma, respaldo y restauración o sincronización horaria.

Arquitectura de datos. Servicios de gestión de datos maestros, custodia documental, calidad o exportación de datos.

Arquitectura de aplicaciones. Capacidades ofrecidas por el SRM y sus integraciones, como recepción de ofertas, validación de identidad o intercambio con el ERP.

Arquitectura de negocio. Resultados que consume Empresa de Negocio, S.A., como habilitar proveedores, adjudicar compras o conciliar facturas.

2. Catálogo de aplicaciones
Inventaríen el SRM y las aplicaciones internas y externas que sostienen el alcance, con al menos seis registros. Distingan las aplicaciones de los módulos internos. Registren propietario funcional, responsable técnico, estado, ambientes, datos gestionados, interfaces y servicios soportados. Incluyan una matriz que vincule cada módulo RF-01 a RF-08 con sus servicios y aplicaciones.

3. CMDB y CMS
La CMDB registra los elementos de configuración (CI) y sus dependencias. El CMS utiliza esa información y la conecta con servicios, aplicaciones y registros operativos para consultar configuración e impacto. En Excel pueden implementar ambos dentro del mismo libro.

Registren al menos 16 CI de cuatro clases, por ejemplo componentes de aplicación, instancias de bases de datos, servicios de infraestructura e interfaces. Consignen ID, clase, nombre, versión o configuración, ambiente, estado, responsable, criticidad y fecha de verificación. Registren al menos 15 relaciones dirigidas y tipificadas. Documenten el sentido de cada tipo, por ejemplo «A depende de B» o «A se ejecuta en B».

Construyan una vista del CMS que permita partir de un servicio y localizar las aplicaciones, los CI y sus dependencias. Agreguen una bitácora de casos operativos vinculada mediante identificadores. Expliquen quién aprueba, actualiza y verifica los registros tras un cambio. Incluyan una verificación de identificadores duplicados y referencias inexistentes.

4. Base de conocimiento del SKMS
El Sistema de Gestión del Conocimiento del Servicio (SKMS) integra información del CMS, catálogos y conocimiento operativo para apoyar decisiones. Construyan un repositorio indexado con al menos seis artículos que el equipo pueda consultar por servicio, CI o palabra clave. Incluyan procedimientos operativos, soluciones temporales y lecciones aprendidas. Cada artículo debe tener ID, título, síntomas o contexto, pasos o decisión, alcance, fuente, propietario, estado y fecha de revisión. Pueden guardar el contenido en la hoja o enlazar archivos incluidos en la entrega.

5. Prácticas ITIL y demostración
Para gestión del catálogo, niveles de servicio, solicitudes, incidentes, problemas, habilitación del cambio, configuración del servicio y conocimiento, indiquen qué dispara la práctica, quién actúa, qué registro produce y cómo se verifica el resultado. Representen el flujo que conecta a las dos empresas y aclaren los escalados hacia terceros.

Incidente durante el cierre de una licitación. Identifiquen el servicio, el CI afectado, los servicios dependientes, el responsable y el artículo del SKMS que guía la respuesta. Distingan la restauración inmediata de la investigación de la causa.

Cambio en la integración con el ERP. Identifiquen dependencias, evalúen el impacto, registren la aprobación y el plan de reversión, y muestren el cambio de versión del CI y la revisión del artículo relacionado.

Usen como referencias, según el escenario, las ventanas de disponibilidad (RNF-08), recuperación (RNF-09), picos de carga (RNF-12), reloj del servidor (RNF-13) y la integración financiera (INT-04). Demuestren la trazabilidad con datos ficticios y capturas o consultas reproducibles.

Entrega y evaluación
Entreguen el libro Excel o una exportación editable de la base, una vista integrada de las cuatro capas y un informe breve con el reparto de responsabilidades, los supuestos y la evidencia de los dos escenarios. Si usan IA, incluyan los prompts y las correcciones realizadas, como en la Fase 1.