# Actividad 4 — Arquitectura 4+1 de Kruchten

## Vista escenarios 
Esta es la vista "+1" del modelo 4+1. Su propósito es validar y unificar las tres vistas anteriores mediante la ilustración de flujos de trabajo reales del usuario final (casos de uso).

Elementos clave identificados:
* Flujos de negocio completos: Visualizar Cadena (Prod -> Cotiz -> OC -> Fact -> Entrega).
* Interacciones de usuario: 
  * Consultar Expediente Único de Compra
  * Mostrar estado "En revisión"
  * Consultar documentos pendientes.


Se adapta a los requerimientos porque proporciona trazabilidad directa con las necesidades del stakeholder (interesado). No basta con tener servicios bien diseñados (Vista Lógica) o rápidos (Vista de Procesos); la arquitectura debe demostrar que soporta el flujo completo de negocio. Esta vista prueba que la combinación de los servicios de inventario, subastas y seguridad permite al usuario final ejecutar tareas críticas (como seguir la cadena de suministro o revisar documentos pendientes) de manera fluida y lógica.

- Archivo editable: [vista_escenarios.drawio](./Vista%20Escenario/Vista-Escenarios.png)
- Archivo exportado: [vista_escenarios.svg](./Vista%20Escenario/Vista-Escenarios.svg)

![Vista de Escenarios](./Vista%20Escenario/Vista-Escenarios.svg)

## Vista logica
Esta vista se centra en los requerimientos funcionales del sistema. Muestra la descomposición del sistema en componentes, servicios y sus responsabilidades, sin entrar en detalles de implementación o concurrencia.

Elementos clave identificados:
* Servicios: 
  * Svc Inventario
  * Svc Proveedores
  * Svc Reportería.
* Componentes transversales: Enrutamiento y Seguridad, Gestionar Datos Maestros (NIT, Cuentas, etc.).
* Funcionalidades de negocio: RF-06 Gestión de operaciones y bodegas, Evaluar Ofertas (Cuadro Comparativo), Configurar MFA (TOTP/FIDO2).
Por qué se adapta a los requerimientos:

Se adapta a los requerimientos  porque garantiza la cohesión y el bajo acoplamiento. Al separar claramente el manejo de inventario, proveedores y reportería, el sistema cumple con el principio de responsabilidad única. Esto permite que los requerimientos funcionales (como gestionar una subasta o aprobar un proveedor) se implementen de manera modular, facilitando futuras ampliaciones o cambios en las reglas de negocio sin afectar al sistema completo.

- Archivo editable: [vista_logica.drawio](./Vista%20Logica/vista-logica.png)
- Archivo exportado: [vista_logica.svg](./Vista%20Logica/vista-logica.svg)

![Vista logica ](./Vista%20Logica/vista-logica.svg)

## Vista desarrollo
Esta vista muestra la organización del software desde la perspectiva del programador. Se enfoca en módulos, bibliotecas, paquetes y unidades de despliegue, definiendo cómo se estructura el código fuente.

La arquitectura se divide en 4 capas lógicas:
* Presentación (Frontend): Portal unificado con React.
* API Gateway: Enrutador y validador de tokens (NestJS).
* Servicios de Negocio (Backend): Separados por dominios (Autenticación, Proveedores, Eventos, Subastas, Inventario, Reportería).
* Infraestructura y Datos: Bases de datos PostgreSQL, Broker de mensajes (Redis/RabbitMQ para subastas en tiempo real) y Almacenamiento (S3/MinIO para documentos).

Elementos clave identificados:
* Unidades de despliegue/módulos: 
  * Servicio Subastas
  * Servicio Inventario
  * Portal de proveedores
  * Gestión de operaciones y bodegas.
* Componentes de soporte: Validar credenciales, Consultar roles y permisos, Verificar dependencias.

Se adapta a los requerimientos porque satisface los requerimientos de mantenibilidad, escalabilidad técnica y trabajo en equipo. Al agrupar las funcionalidades en "CDU" (Componentes de Despliegue o Unidades) y servicios bien definidos, se facilita la integración continua (CI/CD), las pruebas unitarias y la asignación de tareas a diferentes equipos de desarrollo. Además, la inclusión explícita de Verificar dependencias y Validar credenciales muestra un enfoque proactivo en la seguridad y la calidad del código.

- Archivo editable: [vista_desarrollo.drawio](./Vista%20Desarollo/vista-desarrollo.png)
- Archivo exportado: [vista_desarrollo.svg](./Vista%20Desarollo/vista-desarrollo.svg)

![Vista de desarrollo](./Vista%20Desarollo/vista-desarrollo.svg)



## Vista procesos
Esta vista aborda los requerimientos no funcionales relacionados con la concurrencia, sincronización, comunicación y rendimiento del sistema. Muestra cómo los componentes lógicos interactúan entre sí a lo largo del tiempo (flujos de secuencia).

Elementos clave identificados:
* Flujos de secuencia: 1.2 Consultar productos y clases de tamaño, 1.4 Sugerir ubicación compatible (RF-06.4), 1.5 Mostrar ubicación sugerida.
* Eventos en tiempo real: 2.6 Broadcast nueva mejor oferta.
* Estrategias de datos: 3.1 Replica de lectura (Read-Only).

Se adapta a los requerimientos porque resuelve desafíos de rendimiento y consistencia. Por ejemplo, el uso de una Replica de lectura (Read-Only) indica que la arquitectura está preparada para manejar alta concurrencia en consultas sin bloquear la base de datos principal. El Broadcast nueva mejor oferta demuestra que el sistema cumple con requerimientos de tiempo real (esencial en un portal de subastas), garantizando que todos los participantes reciban actualizaciones instantáneas.

- Archivo editable: [vista_procesos.drawio](./Procesos/vista-procesos.png)
- Archivo exportado: [vista_procesos.svg](./Procesos/vista-procesos.svg)

![Vista de Procesos - FilmStars](./Procesos/vista-procesos.svg)

## Vista fisica
Esta vista muestra la organización del software desde la perspectiva del programador. Se enfoca en módulos, bibliotecas, paquetes y unidades de despliegue, definiendo cómo se estructura el código fuente. En este caso, detalla la arquitectura de microservicios de la Plataforma SRM (Supplier Relationship Management), desglosando sus capas, servicios de negocio, infraestructura y los flujos de interacción (CDU).

Elementos clave identificados:
Unidades de despliegue/módulos:
* Capa de Presentación: Portal SRM (React + Vite).
* Enrutamiento y Seguridad: API Gateway (NestJS) y Servicio Auth (JWT / SSO).
* Servicios de Negocio (NestJS):
  * Svc Proveedores
  * Svc Catálogo
  * Svc Eventos
  * Svc Subastas (WebSocket)
  * Svc Inventario
  * Svc Documentos
  * Svc Reportería
* Módulos de Casos de Uso (CDU) detallados en secuencias:
  * CDU 01: Autenticación y acceso
  * CDU 02: Portal de proveedores
  * CDU 03: Gestión de categorías
  * CDU 04: Gestión de eventos
  * CDU 05: Gestión de subastas
  * CDU 06: Gestión de operaciones y bodegas
  * CDU 07: Gestión de documentos
  * CDU 08: Reportería e información

Componentes de soporte:
* Mensajería y Comunicación: Broker (Redis/RabbitMQ) para eventos asíncronos y conexiones en tiempo real (WebSockets).
* Persistencia y Almacenamiento: PostgreSQL (RDS Multi-AZ en AWS), Object Storage (S3/MinIO) para la gestión documental.
* Servicios Externos: Google / Azure AD (Proveedor de Identidad), Servidor NTP (crítico para la trazabilidad de tiempo en eventos y subastas), SIEM / Data Warehouse (para auditoría y reportería).
* Funciones Transversales / Lógica de Soporte: Validar credenciales, Consultar roles y permisos (RBAC), Verificar dependencias, Analizar antimalware (RF-02.5), Aplicar seguridad a nivel de Fila/Columna.

Se adapta a los requerimientos porque satisface los requerimientos de mantenibilidad, escalabilidad técnica y trabajo en equipo. Al agrupar las funcionalidades en "CDU" (Casos de Uso / Unidades de Despliegue) y servicios  definidos (como *Svc Subastas*, *Svc Inventario*, *Svc Proveedores*), se facilita la integración continua (CI/CD), las pruebas unitarias y la asignación de tareas a diferentes equipos de desarrollo. 

Además, la inclusión explícita de componentes de soporte como el *Broker* para mensajería, el *Servidor NTP* para garantizar la integridad temporal en las subastas, y funciones transversales como *Verificar dependencias* y *Validar credenciales* (con MFA y SSO), muestra la preocupación por mantener la seguridad, la resiliencia y la calidad del código. El uso de servicios gestionados (como AWS RDS Multi-AZ y S3) refuerza la alta disponibilidad y la escalabilidad de la plataforma a nivel empresarial.

La vista física representa la distribución de los entornos de despliegue
- Archivo editable: [vista_fisica.drawio](./Fisica/vista-fisica.png)
- Archivo exportado: [vista_fisica.svg](./Fisica/vista-fisica.svg)

![Vista Fisica ](./Fisica/vista-fisica.svg)
