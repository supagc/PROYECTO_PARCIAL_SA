# Actividad 1 — Memoria explicativa: Arquitectura empresarial de la Plataforma SRM

> **Autoría:** Roberto Calvillo (P1). Las capas de negocio, aplicación, datos y tecnología, la vista integrada y el modelo maestro son de P1. Las secciones de motivación, objetivos y migración son de Susana (P2) y están en `memoria-p2-estrategia-migracion.md`; aquí se resume cómo se enlazan con ellas.
> **Modelo:** `srm-modelo-maestro.archimate` (ArchiMate 3.1, Archi 5.12). Exportación: `srm-modelo-maestro.exchange.xml`.
> **Vistas:** `01-estrategia-motivacion.png` · `02-capa-negocio.png` · `03-capa-aplicacion.png` · `04-capa-datos.png` · `05-capa-tecnologia.png` · `06-capas-integradas.png` · `07-plan-migracion.png`

---

## 1. Alcance y decisiones generales

El modelo describe a **La Organización, S.A.**, un e-commerce tipo marketplace con catálogo, logística y bodegas. La **Plataforma SRM** se ubica en la capa de aplicación, junto a los demás sistemas del ecosistema: Tienda en línea, Pasarela de pagos, ERP, WMS, Almacén de datos y BI, y SIEM. Cubre el ciclo de abastecimiento, desde la inscripción del proveedor hasta la conciliación de su factura. **La contabilización y el pago de facturas quedan fuera del SRM**: siguen en el Sistema Financiero (ERP), que recibe la información por la integración `INT-04`.

Tres decisiones rigen todo el modelo:

1. **Un solo modelo maestro.** Las 7 vistas son proyecciones de un único repositorio de elementos. Un proceso, un módulo o un nodo existe una sola vez y aparece en varias vistas. Por eso la trazabilidad entre capas son relaciones reales del modelo y no coincidencias de nombre entre dibujos.
2. **Vocabulario canónico.** Módulos, procesos, roles, entidades e integraciones usan literalmente los nombres de `glosario.md`. Son los mismos de la cadena de valor (Actividad 2), los BPMN (Actividad 3) y la arquitectura 4+1 (Actividad 4).
3. **Tecnología igual a la vista física 4+1.** La capa de tecnología reproduce el despliegue definido por P5 (AWS, EKS, RDS Multi-AZ con réplica de lectura, ElastiCache, S3). Así los cinco estilos de la Actividad 5 parten de la misma infraestructura.
4. **Nada inventado.** Siguiendo el criterio de trazabilidad del curso (Clase 14: todo lo que aparece en el despliegue debe tener respaldo en los modelos anteriores), cada pod, nodo y rol del modelo sale de un entregable del equipo: el RFP, el glosario, los BPMN de P3 o la vista física de P5. Lo que no tiene respaldo está declarado como supuesto en la sección 9.

---

## 2. Capa de negocio (vista 02)

**Actores y roles.** Hay dos actores: *La Organización, S.A.* y la *Empresa proveedora*, que es externa. La organización asigna los 7 roles internos del RFP: Aprobador, Comprador, Bodega, Área solicitante, Administrador de la plataforma, Auditoría y consulta, y Analista de datos. La empresa proveedora asume el rol *Proveedor*. Se separaron actor y rol porque una misma persona de la organización puede tener varios roles, y el control de acceso del SRM (`RF-01.8`, RBAC) se define por rol y no por persona.

**Roles asignados a cada proceso = carriles del BPMN.** La relación *assignment* rol → proceso se tomó de las piscinas y carriles de los BPMN de P3: en P1, P2 y P3 participan el Comprador, el Aprobador y el Proveedor (este último como piscina externa: se inscribe en P1, recibe la invitación en P2 y presenta su oferta en P3). El carril *Sistema* no es un rol de negocio: corresponde a los servicios de aplicación de la capa 03. Para P4–P6 se usaron los roles del glosario (Comprador y Aprobador en P4, Bodega en P5, Proveedor en P6) hasta que estén sus BPMN.

**Funciones de negocio = cadena de valor.** Los seis procesos se agrupan en las mismas actividades de la cadena de Porter de la Actividad 2:

| Función de negocio (actividad de la cadena de valor) | Procesos que la componen |
|---|---|
| Abastecimiento y relación con proveedores (soporte) | P1 Inscripción de proveedores, P2 Publicación de eventos, P3 Adjudicación de eventos, P4 Emisión de órdenes de compra |
| Logística de entrada (primaria) | P5 Recepción de productos en bodega |
| Infraestructura de la empresa (soporte) | P6 Recepción de facturas |

**Secuencia del ciclo.** P1 entrega proveedores aprobados a P2 (relación *flow*): un proveedor solo puede ser invitado a un evento si está homologado. P2 → P3 → P4 → P5 se encadenan con relaciones *triggering*, y P5 pasa a P6 las entregas registradas que P6 necesita para conciliar. Tres eventos de negocio disparan el ciclo:

- *Necesidad de abastecimiento registrada*, originada por el Área solicitante, inicia P2.
- *Cierre del evento (reloj NTP)* inicia P3. Corresponde al temporizador de cierre estricto del BPMN P3 y al requisito `RNF-13`.
- *Factura FEL recibida* inicia P6.

**Servicios y objetos de negocio.** Cada proceso realiza un servicio de negocio: Homologación de proveedores, Abastecimiento competitivo, Formalización de compras, Recepción y almacenamiento, y Conciliación de facturas. Los objetos de negocio siguen el hilo documental del RFP (`RF-07`): Expediente de proveedor → Solicitud de evento → Oferta del proveedor → Acta de adjudicación → Orden de compra y Contrato → Documento de entrega a bodega → Factura FEL. Las relaciones de acceso indican quién crea cada documento (*write*) y quién solo lo consulta (*read*). Por ejemplo, P4 crea la orden de compra, y P5 y P6 la leen para recibir y conciliar.

---

## 3. Capa de aplicación (vista 03)

**La Plataforma SRM se compone de 8 módulos**, de `RF-01 Autenticación y acceso` a `RF-08 Reportería e información`. Se modelaron como *application components* y no como funciones porque cada módulo es una unidad que se despliega y se versiona por separado. Es la misma unidad que la vista de desarrollo 4+1 y los cinco estilos de la Actividad 5 reacomodan (paquete en el monolito, servicio en microservicios, etc.).

**Interfaces.** El SRM expone tres interfaces:

- *Portal web SRM*: web responsiva (`RNF-19`), usada por todos los roles operativos.
- *API REST SRM*: OpenAPI, OAuth 2.0 y webhooks (`RNF-18`), usada por el Analista de datos y por las integraciones.
- *Canal de subastas en tiempo real*: WebSocket (`RF-05`), usado por el Proveedor durante las subastas.

**Servicios de aplicación.** Cada módulo realiza un servicio de aplicación, y ese servicio sirve a los procesos de negocio que lo usan:

| Servicio de aplicación | Módulo que lo realiza | Procesos o roles a los que sirve |
|---|---|---|
| Servicio de autenticación y acceso | RF-01 | P1 (registro y SSO) |
| Servicio de gestión de proveedores | RF-02 | P1 |
| Servicio de categorías | RF-03 | P1, P2 (invitados por categoría) |
| Servicio de eventos y adjudicación | RF-04 | P2, P3, P4 |
| Servicio de subastas en tiempo real | RF-05 | P3 |
| Servicio de recepción y existencias | RF-06 | P5 |
| Servicio de documentos y conciliación | RF-07 | P4, P5, P6 |
| Servicio de reportería | RF-08 | Analista de datos, Auditoría y consulta |

**Integraciones.** Las nueve integraciones del RFP se modelaron como relaciones con nombre entre el módulo responsable y el sistema externo:

- *Serving* cuando el sistema externo presta un servicio al SRM: `INT-01` Active Directory/Entra ID y `INT-02` Google para el SSO de RF-01, `INT-03` Correo y SMS, `INT-05` BPM, `INT-08` SAT e `INT-09` Firma electrónica.
- *Flow* cuando hay transferencia de datos: `INT-04` con el ERP en ambos sentidos (OC, recepciones y facturas conciliadas de ida; estado de pago de regreso), `INT-06` hacia BI e `INT-07` hacia el SIEM.

Así se ve qué módulo es dueño de cada integración: por ejemplo, toda la conversación con el ERP sobre documentos pasa por RF-07.

---

## 4. Capa de datos (vista 04)

Se distinguen **objetos de negocio**, que son lo que el negocio entiende, por ejemplo el *Expediente de proveedor*, y **objetos de datos**, que son las entidades del modelo conceptual del RFP, por ejemplo *Proveedor*. Cada objeto de datos **realiza** su objeto de negocio. El *Evento* realiza tanto la Solicitud de evento como el Acta de adjudicación, porque el acta se guarda como parte del evento adjudicado.

**Un solo módulo escribe cada entidad.** Ninguna entidad tiene dos módulos con acceso de escritura, salvo *Oferta*, que se explica abajo. Proveedor pertenece a RF-02, Familia/Subfamilia/Producto a RF-03, Evento a RF-04, Entrega a bodega, Ubicación y Existencias a RF-06, y Orden de compra, Contrato y Factura a RF-07. RF-08 solo **lee** (Evento, Orden de compra, Factura, Existencias), lo que corresponde a la réplica de solo lectura que pide el RFP para BI (`RF-08.5`). Esta regla es la que después permite separar la base de datos por servicio en el estilo de microservicios sin conflictos de escritura.

**Oferta con versiones.** *Oferta* es parte de *Evento* y de *Subasta* (relación de agregación), y la escriben RF-04 y RF-05 según el mecanismo de compra. Su clave es Evento + Proveedor + número de versión (glosario §5): cada nueva cotización antes del cierre crea una versión nueva y no sobrescribe la anterior. Esto sostiene el requisito de trazabilidad y el rechazo estricto de ofertas después del cierre.

Además se modeló la *Bitácora de auditoría*, que escribe RF-01. Es la base de `RNF-06`: bitácora inalterable, con retención de 5 años y exportable al SIEM.

---

## 5. Capa de tecnología (vista 05)

La vista reproduce la **vista física 4+1 de P5**. El usuario accede desde su navegador por Internet (HTTPS, TLS 1.2+). Dentro de la nube de AWS (VPC multi-AZ), un *Application Load Balancer* entrega el tráfico a un clúster Kubernetes (EKS) con dos namespaces:

- `srm-frontend`: Ingress Controller Nginx y el frontend React.
- `srm-backend`: el API Gateway (NestJS) y un pod por servicio: Auth Service, Svc Proveedores, Svc Catálogo, Svc Eventos, Svc Subastas, Svc Inventario, Svc Documentos y Svc Reportería. Son los servicios que lista la vista física de P5 en `actividad-4-arquitectura-4mas1/README.md`.

Los datos están en servicios gestionados: RDS PostgreSQL Multi-AZ, una **réplica de lectura** de RDS, ElastiCache Redis para el pub/sub de subastas y Amazon S3 para documentos. La réplica viene de la tabla de trazabilidad de P5 (`RF-08.4`): Svc Reportería se conecta solo a ella, de modo que las consultas pesadas de BI no frenan las compras en la base transaccional.

**De la aplicación a la tecnología.** Cada pod tiene asignado un *artefacto* (la imagen de contenedor), y ese artefacto realiza el módulo de aplicación. El esquema `srm_db` en RDS realiza los objetos de datos, y el bucket `srm-documentos` en S3 realiza Contrato y Factura (los PDF y XML FEL). Así cada módulo tiene una ruta explícita hasta el nodo donde corre. La correspondencia es uno a uno: RF-01 → Auth Service, RF-02 → Svc Proveedores, RF-03 → Svc Catálogo, RF-04 → Svc Eventos, RF-05 → Svc Subastas, RF-06 → Svc Inventario, RF-07 → Svc Documentos y RF-08 → Svc Reportería.

**Servicios de tecnología y requisitos no funcionales.** Cada servicio de tecnología responde a un requisito no funcional concreto:

| Servicio de tecnología | Nodo que lo realiza | Requisito que justifica |
|---|---|---|
| Balanceo de carga y terminación TLS | Application Load Balancer | `RNF-02` (TLS 1.2+), `RNF-08` (99,5 % / 99,9 %) |
| Orquestación de contenedores con autoescalado | Clúster EKS | `RNF-12` (picos de carga al cierre de eventos y subastas) |
| BD relacional Multi-AZ con respaldos (RPO ≤ 1 h) | RDS PostgreSQL | `RNF-09` (RTO ≤ 4 h, RPO ≤ 1 h), `RNF-10` (respaldos cifrados) |
| Caché y pub/sub en tiempo real | ElastiCache Redis | `RF-05` (subastas en tiempo real, anti-sniping) |
| Almacenamiento de objetos cifrado (AES-256) | Amazon S3 | `RNF-02` (cifrado en reposo) |
| Sincronización de tiempo NTP (UTC-6) | Clúster EKS | `RNF-13` (reloj único para apertura y cierre de eventos) |
| Réplica de lectura para analítica | RDS PostgreSQL (réplica de lectura) | `RF-08.4`, `RF-08.5` (consultas de BI sin afectar la operación) |

---

## 6. Vista de capas integradas (vista 06): trazabilidad

La vista 06 apila cuatro franjas: motivación, negocio, aplicación y tecnología. Las columnas de la franja de aplicación están alineadas con las de tecnología: cada servicio queda sobre su módulo, el módulo sobre su artefacto y el artefacto sobre su pod. La trazabilidad se lee de arriba hacia abajo:

| Proceso | Capability (P2) | Servicio de aplicación | Módulo | Pod / nodo |
|---|---|---|---|---|
| P1 Inscripción de proveedores | Gestión de Proveedores y Categorías | Gestión de proveedores; Categorías; Autenticación y acceso | RF-02, RF-03, RF-01 | Svc Proveedores, Svc Catálogo, Auth Service → RDS, S3 |
| P2 Publicación de eventos | Abastecimiento Competitivo | Eventos y adjudicación; Categorías | RF-04, RF-03 | Svc Eventos, Svc Catálogo → RDS |
| P3 Adjudicación de eventos | Abastecimiento Competitivo | Eventos y adjudicación; Subastas en tiempo real | RF-04, RF-05 | Svc Eventos, Svc Subastas → RDS, Redis, NTP |
| P4 Emisión de órdenes de compra | Abastecimiento Competitivo | Eventos y adjudicación; Documentos y conciliación | RF-04, RF-07 | Svc Eventos, Svc Documentos → RDS, S3 |
| P5 Recepción de productos en bodega | Control de Bodegas, Documentos y Conciliación | Recepción y existencias; Documentos y conciliación | RF-06, RF-07 | Svc Inventario, Svc Documentos → RDS |
| P6 Recepción de facturas | Control de Bodegas, Documentos y Conciliación | Documentos y conciliación | RF-07 | Svc Documentos → RDS, S3 |

**Ejemplo de lectura completa (P3 Adjudicación de eventos).** El cierre del evento lo dispara el evento de negocio *Cierre del evento (reloj NTP)*. P3 usa el *Servicio de eventos y adjudicación*, que realiza `RF-04 Gestión de eventos`. Ese módulo lo realiza el artefacto `srm-eventos`, que corre en el pod *Svc Eventos* del clúster EKS. El clúster presta el servicio de *Sincronización NTP* y, junto con RDS Multi-AZ, realiza el requisito de P2 *RNF-08/09/13: disponibilidad 99,9 % en cierres, RTO ≤ 4 h, RPO ≤ 1 h, reloj NTP*. P3 a su vez realiza la capability *Abastecimiento Competitivo*. Esa capability realiza el curso de acción *Adoptar Plataforma SRM*, que realiza el resultado *Ciclo compra-entrega ≤ 10 días hábiles*, y ese resultado realiza el objetivo OE-5 (ahorro ≥ 8 %). Así, un requisito técnico del RFP queda conectado sin saltos con un objetivo de negocio medible.

La reportería sigue la misma lógica: *Servicio de reportería* → `RF-08` → `srm-reporteria` → *Svc Reportería* → réplica de lectura de RDS.

Los requisitos de seguridad (*RNF-01/02/06*) los realizan `RF-01 Autenticación y acceso` (SSO, MFA, RBAC y bitácora) y el almacenamiento cifrado de S3.

---

## 7. Enlace con motivación, estrategia y migración (P2)

Las vistas 01 y 07 de P2 están en el mismo modelo maestro y se enlazan con las capas de P1 por relaciones explícitas:

- **Capabilities.** Las realizan los procesos de negocio, como muestra la tabla de la sección 6. `RF-01` y `RF-08` realizan la capability *Seguridad, Auditoría y Reportería Autoservicio*.
- **Curso de acción.** *Adoptar Plataforma SRM integrada al ecosistema e-commerce y ERP* lo realiza el componente *Plataforma SRM*.
- **Recurso.** *Infraestructura Cloud HA multi-zona* se asocia con la ubicación *AWS Cloud / VPC (multi-AZ)* de la capa de tecnología.
- **Migración.** El *Plateau 3 (objetivo)* se compone de la Plataforma SRM completa. Los paquetes de trabajo de P2 corresponden a los módulos de P1: WP-2 implanta RF-01 a RF-03, WP-3 implanta RF-04 a RF-07, WP-4 construye las integraciones `INT-01` a `INT-09` de la vista 03, y WP-5 implanta RF-08.

---

## 8. Validación del modelo

- El modelo maestro se validó contra el esquema oficial *ArchiMate 3.1 Open Exchange* (`archimate3_Diagram.xsd`).
- Las 327 relaciones del modelo (272 de P1 y 55 de P2) se revisaron contra la tabla de relaciones permitidas de Archi 5.12 (`relationships.xml`): ninguna es inválida.
- Se verificó que no hay vistas vacías, elementos que no aparezcan en alguna vista, elementos duplicados ni elementos anidados sin relación que los justifique.
- El modelo se importó sin errores en Archi 5.12 (166 elementos, 7 vistas) y desde ahí se exportaron las 7 vistas.

## 9. Supuestos y pendientes

- **Sincronización con P5 (resuelta).** La versión anterior del modelo tenía *Svc Documentos* y *Svc Reportería* como supuestos. La vista física de P5 ya los incluye en su descripción, junto con *Svc Catálogo* y la réplica de lectura, y el modelo se alineó con ella. El PNG de la vista física de P5 todavía muestra solo cinco pods; conviene que P5 lo actualice para que dibujo y texto coincidan.
- **Flujos con Tienda en línea y WMS.** Los flujos `RF-06 → Tienda en línea` (disponibilidad de existencias) y `RF-06 → WMS` (entregas y ubicaciones) no los fija el RFP. Se proponen como supuesto del ecosistema e-commerce porque sostienen el objetivo OE-3 (disponibilidad de inventario).
- **Procesos P4 a P6.** Los BPMN de P1–P3 ya se verificaron contra el modelo (nombres y roles). Los de P4–P6 todavía no están en el repositorio; el modelo usa los nombres, requisitos y roles del glosario y habrá que revisar los carriles cuando P4 los suba.
