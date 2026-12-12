# Proyecto Software Asistido por IA — Fase 1: Plataforma SRM

**Curso:** Software Avanzado  
**Caso de Estudio:** La Organización, S.A. (E-commerce tipo Amazon — Plataforma SRM)  
**Fecha de entrega:** Sábado 12 de diciembre de 2026 

**Repositorio:** https://github.com/supagc/PROYECTO_PARCIAL_SA/tree/main

---

## Integrantes y Roles

| # | Integrante | Rol en el proyecto | Entregables principales |
|---|---|---|---|
| 1 | **Roberto Enrique Calvillo Hernández** | Persona 1 — Arquitecto empresarial | Actividad 1: Capas de Negocio, Aplicación, Datos, Tecnología, Vista Integrada, modelo maestro `.archimate`/`.exchange.xml` y memoria |
| 2 | **Susana Paola González Contreras** | Persona 2 — Coordinación, estrategia y cadena de valor | Fase 0 (`glosario.md`, `common.puml`, estructura), Actividad 1 (Motivación/Estrategia y Migración), Actividad 2 (Cadena de Valor), Fase 6 (Informe final, Anexo IA consolidado y `.zip`) |
| 3 | **Pakal B’alam Rodriguez Espantzay** | Persona 3 — Modelador de procesos BPMN I y DMN | Actividad 3: Plantilla BPMN, procesos P1–P3, tabla DMN `aprobacion-por-monto.dmn` y descripciones P1–P3 |
| 4 | **Francisco Javier Cetino Méndez** | Persona 4 — Modelador de procesos BPMN II y Ejecución | Actividad 3: Entorno Camunda 8.8, procesos P4–P6, despliegue + ejecución de instancia completada (`Completed`) y fichas P4–P6 |
| 5 | **Kimberly Julissa Estupe Chen** | Persona 5 — Arquitecto de software 4+1 | Actividad 4: Vistas de Escenarios, Lógica, Desarrollo, Procesos y Física (`.svg`/`.png`), tabla de trazabilidad y explicaciones |
| 6 | **Velveth Nayely Pérez Yas** | Persona 6 — Arquitecto de estilos de software | Actividad 5: Cinco estilos arquitectónicos (Monolítica, Microservicios, Hexagonal, Tres capas y Cebolla), diagramas de componentes/secuencia, tabla comparativa y recomendación |

---

## Índice

1. [Actividad 1 — Arquitectura Empresarial en ArchiMate](#actividad-1--arquitectura-empresarial-en-archimate)
2. [Actividad 2 — Cadena de Valor (Modelo de Porter)](#actividad-2--cadena-de-valor-modelo-de-porter)
3. [Actividad 3 — Modelado BPMN y DMN en Camunda](#actividad-3--modelado-bpmn-y-dmn-en-camunda)
4. [Actividad 4 — Arquitectura 4+1 del SRM](#actividad-4--arquitectura-41-del-srm)
5. [Actividad 5 — Cinco Estilos Arquitectónicos para el SRM](#actividad-5--cinco-estilos-arquitectónicos-para-el-srm)
6. [Anexo A — Registro Consolidado de Uso y Validación de IA](#anexo-a--registro-consolidado-de-uso-y-validación-de-ia)

---

<div style="page-break-after: always;"></div>

# Actividad 1 — Arquitectura Empresarial en ArchiMate

> **Modelo fuente:** `actividad-1-archimate/srm-modelo-maestro.archimate` (ArchiMate 3.1, Archi 5.12) y `actividad-1-archimate/srm-modelo-maestro.exchange.xml` (166 elementos, 327 relaciones validadas, 0 relaciones ilegales, 7 vistas).

## 1.1 Alcance y decisiones generales

El modelo describe a La Organización, S.A., un e-commerce tipo marketplace con catálogo, logística y bodegas. La Plataforma SRM se ubica en la capa de aplicación junto a los demás sistemas del ecosistema: Tienda en línea, Pasarela de pagos, Sistema Financiero (ERP), WMS, Almacén de datos y BI, y SIEM. Cubre el ciclo completo de abastecimiento desde el alta del proveedor hasta la conciliación documental de facturas. La contabilización y el pago de facturas quedan fuera del alcance del SRM y permanecen en el ERP (`INT-04`).

Decisiones rectoras:
1. **Un solo modelo maestro:** Las 7 vistas son proyecciones de un único repositorio de elementos, por lo que la trazabilidad entre capas son relaciones reales del modelo.
2. **Vocabulario canónico:** Todos los módulos (`RF-01`–`RF-08`), procesos (`P1`–`P6`), roles, entidades e integraciones (`INT-01`–`INT-09`) siguen exactamente `glosario.md`.
3. **Tecnología alineada a la Vista Física 4+1:** La capa de tecnología reproduce el despliegue en AWS (ALB, EKS multi-AZ, pods NestJS, RDS PostgreSQL Multi-AZ + réplica de lectura, ElastiCache Redis, Amazon S3).

## 1.2 Estrategia, Motivación y Objetivos Estratégicos Medibles (Vista 01)

La arquitectura responde a tres *drivers*: (1) eficiencia y reducción de costos de abastecimiento, (2) continuidad de surtido en el *marketplace*, y (3) cumplimiento normativo (Resolución JM-104-2021 y Régimen FEL de la SAT) y transparencia. El diagnóstico (*Assessment*) evidencia que el esquema actual en hojas de cálculo y gestor documental interno genera duplicidad de registros, lentitud en aprobaciones y baja trazabilidad.

Se definieron dos cursos de acción (*Adoptar Plataforma SRM integrada al ecosistema e-commerce y ERP* y *Habilitar analítica autoservicio e integración continua con BI/DWH*), materializados en cuatro capacidades de negocio y respaldados por presupuesto TCO a 5 años, equipo multidisciplinario e infraestructura Cloud HA multi-zona.

### Objetivos estratégicos e indicadores medibles (5 KPIs)

| ID | Objetivo estratégico | Indicador medible (KPI) | Meta | Módulos / RNF habilitadores |
|---|---|---|---|---|
| **OE-1** | Reducir el tiempo de ciclo de abastecimiento (solicitud → recepción) | Días hábiles promedio desde creación del evento hasta recepción en bodega | **-35 %** en 12 meses (≤ 10 días hábiles) | `RF-04`, `RF-06`, `RNF-08`, `RNF-13` |
| **OE-2** | Garantizar la integridad y vigencia del padrón de proveedores | % de proveedores activos con expediente completo, vigente y aprobado | **100 %** (0 participantes con documentos vencidos) | `RF-02` (`RF-02.6`, `RF-02.9`), `RF-01` |
| **OE-3** | Aumentar la disponibilidad de producto en bodegas para el *marketplace* | % de SKUs críticos con existencias sobre punto de reorden | **≥ 98 %** (quiebres de stock < 2 %) | `RF-03`, `RF-06` (`RF-06.8`, `RF-06.9`) |
| **OE-4** | Eliminar riesgos fiscales y errores en facturación de compras | % de facturas procesadas con conciliación a tres vías y sin duplicados FEL | **100 %** conciliadas y trazables en SIEM | `RF-07` (`RF-07.3`, `RF-07.4`), `RNF-06` |
| **OE-5** | Incrementar el ahorro directo en adquisiciones estratégicas | % de ahorro real adjudicado frente al precio de referencia histórico | **≥ 8 %** anual en categorías licitadas | `RF-04`, `RF-05` (subastas), `RF-08` |

![Vista 01 — Motivación y Estrategia](../actividad-1-archimate/01-estrategia-motivacion.png)

## 1.3 Capa de Negocio (Vista 02)

Se modelan dos actores (*La Organización, S.A.* y *Empresa proveedora*) y los roles RBAC del RFP (`Aprobador`, `Comprador`, `Bodega`, `Área solicitante`, `Administrador de la plataforma`, `Auditoría y consulta`, `Analista de datos` y `Proveedor`). Los 6 procesos de negocio coinciden exactamente con los procesos BPMN (`P1`–`P6`) y se agrupan en las funciones de negocio de la Cadena de Valor:
* **Abastecimiento y relación con proveedores:** `P1` → `P2` → `P3` → `P4`.
* **Logística de entrada:** `P5 Recepción de productos en bodega`.
* **Infraestructura de la empresa:** `P6 Recepción de facturas`.

Tres eventos disparan el ciclo: *Necesidad de abastecimiento registrada* (P2), *Cierre del evento por reloj NTP* (P3, `RNF-13`) y *Factura FEL recibida* (P6).

![Vista 02 — Capa de Negocio](../actividad-1-archimate/02-capa-negocio.png)

## 1.4 Capa de Aplicación (Vista 03)

La **Plataforma SRM** se descompone en los 8 módulos (`RF-01` a `RF-08`) como *application components* independientes, expuestos mediante tres interfaces: *Portal web SRM* (`RNF-19`), *API REST SRM* (`RNF-18`, OpenAPI/OAuth 2.0/webhooks) y *Canal de subastas en tiempo real* (WebSocket, `RF-05`). Las 9 integraciones del RFP se modelan diferenciando *Serving* (`INT-01` AD/Entra ID, `INT-02` Google, `INT-03` Correo/SMS, `INT-05` BPM, `INT-08` SAT, `INT-09` Firma electrónica) y *Flow* (`INT-04` ERP en dos vías, `INT-06` BI/DWH, `INT-07` SIEM).

![Vista 03 — Capa de Aplicación](../actividad-1-archimate/03-capa-aplicacion.png)

## 1.5 Capa de Datos (Vista 04)

Cada objeto de negocio (*Expediente de proveedor*, *Solicitud de evento*, *Oferta*, *Orden de compra*, *Factura FEL*, etc.) es realizado por su objeto de datos conceptual del RFP. Se aplica la regla de **escritor único por entidad** (excepto *Oferta*, escrita por `RF-04` y `RF-05` con versionado inmutable `Evento + Proveedor + Versión`). `RF-08` únicamente realiza lecturas (alineado a la réplica de solo lectura para BI), y `RF-01` escribe la *Bitácora de auditoría* inalterable (`RNF-06`, retención 5 años).

![Vista 04 — Capa de Datos](../actividad-1-archimate/04-capa-datos.png)

## 1.6 Capa de Tecnología (Vista 05)

Reproduce la Vista Física 4+1 en AWS (VPC Multi-AZ): *Application Load Balancer* (TLS 1.2+, `RNF-02`), clúster Kubernetes *EKS* con `srm-frontend` (Nginx + React) y `srm-backend` (API Gateway NestJS + los 8 pods de servicio), *RDS PostgreSQL Multi-AZ* (RTO ≤ 4 h, RPO ≤ 1 h, `RNF-09`), **réplica de lectura** exclusiva para `Svc Reportería` (`RF-08.4`), *ElastiCache Redis* (WebSocket/Pub-Sub para subastas `RF-05`), *Amazon S3* cifrado con AES-256 para documentos/FEL (`RNF-02`) y sincronización *NTP* en UTC-6 (`RNF-13`).

![Vista 05 — Capa de Tecnología](../actividad-1-archimate/05-capa-tecnologia.png)

## 1.7 Vista de Capas Integradas y Trazabilidad (Vista 06)

| Proceso | Capability | Servicio de aplicación | Módulo | Pod / Nodo |
|---|---|---|---|---|
| **P1** Inscripción de proveedores | Gestión de Proveedores y Categorías | Gestión de proveedores; Categorías; Autenticación y acceso | `RF-02`, `RF-03`, `RF-01` | Svc Proveedores, Svc Catálogo, Auth Service → RDS, S3 |
| **P2** Publicación de eventos | Abastecimiento Competitivo | Eventos y adjudicación; Categorías | `RF-04`, `RF-03` | Svc Eventos, Svc Catálogo → RDS |
| **P3** Adjudicación de eventos | Abastecimiento Competitivo | Eventos y adjudicación; Subastas en tiempo real | `RF-04`, `RF-05` | Svc Eventos, Svc Subastas → RDS, Redis, NTP |
| **P4** Emisión de órdenes de compra | Abastecimiento Competitivo | Eventos y adjudicación; Documentos y conciliación | `RF-04`, `RF-07` | Svc Eventos, Svc Documentos → RDS, S3 |
| **P5** Recepción de productos en bodega | Control de Bodegas, Documentos y Conciliación | Recepción y existencias; Documentos y conciliación | `RF-06`, `RF-07` | Svc Inventario, Svc Documentos → RDS |
| **P6** Recepción de facturas | Control de Bodegas, Documentos y Conciliación | Documentos y conciliación | `RF-07` | Svc Documentos → RDS, S3 |

![Vista 06 — Capas Integradas](../actividad-1-archimate/06-capas-integradas.png)

## 1.8 Plan de Secuenciación y Migración (Vista 07)

La migración se estructura en **4 *plateaus*** a lo largo de **24 semanas (~6 meses)**, incluyendo explícitamente la **Implantación de la Plataforma SRM** y los requerimientos `RI-01` a `RI-12` del RFP:
* **Plateau 0 (Actual / Baseline):** Hojas de cálculo y gestor documental interno sin integración con ERP/SIEM.
* **Plateau 1 (Transición 1 — Mes 2):** Core SRM (`RF-01`, `RF-02`, `RF-03`) y base histórica depurada y migrada (`RI-04`, `RI-05`).
* **Plateau 2 (Transición 2 — Mes 4):** Ciclo transaccional completo (`RF-04`, `RF-05`, `RF-06`, `RF-07`) + 9 integraciones API (`INT-01`–`INT-09`).
* **Plateau 3 (Objetivo — Mes 6):** Reportería BI (`RF-08`), pruebas UAT/carga/pentest (`RI-06`), capacitación (`RI-07`, `RI-08`) y soporte 7x24 (`RI-11`).

| WP | Paquete de trabajo | Plateau | Duración | Dependencias | Entregables principales | Ref. RFP |
|---|---|---|---|---|---|---|
| **WP-1** | Descubrimiento, arquitectura, seguridad y ambientes | Plateau 1 | 4 sem | Inicio | Plan maestro, diseño técnico, ambientes Dev/QA/Prod (`RNF-17`) | `RI-01`–`RI-03` |
| **WP-2** | **Implantación SRM Core** (`RF-01`–`RF-03`) y migración de datos | Plateau 1 | 6 sem | `WP-1` | Portal activo, SSO/MFA, padrón depurado, catálogo y existencias | `RI-04`, `RI-05` |
| **WP-3** | **Implantación SRM Transaccional** (`RF-04`–`RF-07`) | Plateau 2 | 6 sem | `WP-2` | Eventos NTP, subastas WebSocket, bodegas 8 niveles y conciliación FEL | `RF-04`–`RF-07` |
| **WP-4** | Integraciones API con ecosistema (`INT-01`–`INT-09`) | Plateau 2 | 4 sem *(paralelo)* | `WP-2` | Conectores OpenAPI/OAuth 2.0 con AD, Google, ERP, SIEM, BI, SAT, Firma | `INT-01`–`INT-09` |
| **WP-5** | Reportería BI (`RF-08`), UAT, carga al cierre y *pentest* | Plateau 3 | 4 sem | `WP-3`, `WP-4` | 6 reportes base + BI, acta UAT, informe de carga y penetración | `RI-06`, `RNF-03`, `RNF-12` |
| **WP-6** | Capacitación por rol, *onboarding*, salida y estabilización | Plateau 3 | 4 sem | `WP-5` | Materiales por rol, guías a proveedores, puesta en marcha y soporte 7x24 | `RI-07`–`RI-11` |

![Vista 07 — Plan de Migración y Secuenciación](../actividad-1-archimate/07-plan-migracion.png)

---

<div style="page-break-after: always;"></div>

# Actividad 2 — Cadena de Valor (Modelo de Porter)

> **Fuente editable:** `actividad-2-cadena-valor/cadena-valor-srm.puml` · **Imagen:** `actividad-2-cadena-valor/cadena-valor-srm.png`

## 2.1 Ubicación del SRM en La Organización, S.A.

La **Plataforma SRM** actúa como habilitador central en la actividad de soporte de **Abastecimiento y relación con proveedores** (`RF-02`, `RF-03`, `RF-04`, `RF-05`, `RF-07`) y se extiende de forma directa sobre las actividades primarias de **Logística de entrada** y **Operaciones y bodegas** (`RF-06`, `RF-07`). De manera transversal, aporta seguridad e identidades en **Tecnología y desarrollo** (`RF-01`, `RF-08`) y control fiscal/auditoría en **Infraestructura de la empresa** (`RF-07`, `RF-08`), mientras la contabilización y el pago permanecen en el ERP (`INT-04`).

![Cadena de Valor de Porter — La Organización, S.A.](../actividad-2-cadena-valor/cadena-valor-srm.png)

## 2.2 Actividades, Procesos Clave y Sistemas Habilitadores

| Tipo | Actividad | Propósito | Procesos clave | Capacidad / Sistema habilitador | Cobertura SRM |
|---|---|---|---|---|---|
| **Soporte** | **Infraestructura de la empresa** | Gobierno corporativo, finanzas, cumplimiento (JM-104-2021) y auditoría. | Contabilización y pago, conciliación a tres vías, auditoría y analítica ejecutiva. | `ERP` (`INT-04`), `SIEM` (`INT-07`), `BI` (`INT-06`), `Plataforma SRM`. | **Parcial:** `RF-07` (FEL), `RF-08` (reportería). |
| **Soporte** | **Gestión del talento humano** | Atraer, capacitar y administrar el personal interno y sus accesos. | Reclutamiento, capacitación por rol, altas/bajas. | Sistema RRHH, `Active Directory / Entra ID` (`INT-01`). | **Indirecta:** provisión de roles (`RF-01.9`). |
| **Soporte** | **Tecnología y desarrollo** | Operar la plataforma digital con alta disponibilidad, seguridad y trazabilidad. | Identidades (SSO/MFA/RBAC), integraciones API/webhooks, cloud HA (99,9 %) y BI. | Infraestructura Cloud, `Plataforma SRM`, `Tienda en línea`, `API Gateway`, `BI/DWH`. | **Transversal:** `RF-01`, `RF-08`. |
| **Soporte** | **Abastecimiento y relación con proveedores** | Asegurar proveedores confiables, precios competitivos y contratación transparente. | Alta y homologación, categorías, eventos RFI/RFQ/RFP, subastas, adjudicación y OC/contratos. | **`Plataforma SRM`**, `BPM` (`INT-05`), `Firma electrónica` (`INT-09`), `SAT` (`INT-08`). | **CORE:** `RF-02`, `RF-03`, `RF-04`, `RF-05`, `RF-07`. |
| **Primaria** | **Logística de entrada** | Recibir, verificar y registrar físicamente bienes contra orden de compra. | Recepción contra OC, entregas parciales, diferencias, ubicación por tamaño y documento de entrega. | **`Plataforma SRM`** (`RF-06`, `RF-07`), captura móvil/QR. | **CORE:** `RF-06`, `RF-07`. |
| **Primaria** | **Operaciones y bodegas** | Resguardar inventario con exactitud física y disponibilidad continua. | Jerarquía de 8 niveles, existencias/kardex, conteos cíclicos, valuación, semáforo y reorden. | **`Plataforma SRM`** (`RF-06`, `RF-03`), `WMS`. | **CORE:** `RF-06`, `RF-03`. |
| **Primaria** | **Logística de salida y entrega** | Preparar pedidos del *marketplace* y entregarlos al cliente final. | *Picking*, *packing*, despacho y última milla. | `WMS`, paquetería/transporte. | Fuera de SRM. |
| **Primaria** | **Marketing y ventas** | Exhibir el catálogo y concretar ventas en línea. | Catálogo público, precios, promociones, carrito y cobro. | `Tienda en línea`, `Pasarela de pagos`. | Fuera de SRM. |
| **Primaria** | **Servicio al cliente** | Garantizar satisfacción postventa y resolución de incidencias. | Soporte, devoluciones, garantías y seguimiento. | `CRM`, mesa de ayuda. | Fuera de SRM. |

## 2.3 Generación de Margen y Ventaja Competitiva

1. **Reducción del costo de adquisición:** Subastas configurables (`RF-05`) y cuadros comparativos (`RF-04`) reducen el costo unitario frente al precio de referencia.
2. **Disponibilidad continua de inventario:** El catálogo (`RF-03`) conectado al semáforo de stock y alertas de reorden (`RF-06.8`/`RF-06.9`) minimiza quiebres de inventario.
3. **Mitigación de riesgos fiscales y operativos:** Expediente único vigente (`RF-02.6`), reloj NTP (`RNF-13`), detección de facturas FEL duplicadas (`RF-07.4`) y conciliación a tres vías (`RF-07.3`).
4. **Agilidad basada en datos:** Reportería autoservicio y analítica BI (`RF-08`) para medir ahorros, tiempos de ciclo y desempeño de proveedores.

## 2.4 Relación Cadena de Valor ↔ Procesos BPMN (Actividad 3)

| Actividad de la Cadena de Valor | Tipo | Proceso BPMN (Actividad 3) | Requerimientos RFP |
|---|---|---|---|
| **Abastecimiento y relación con proveedores** | Soporte | **P1.** `Inscripción de proveedores` | `RF-02.1` – `RF-02.10` |
| **Abastecimiento y relación con proveedores** | Soporte | **P2.** `Publicación de eventos` | `RF-04.1` – `RF-04.4`, `RF-04.14` |
| **Abastecimiento y relación con proveedores** | Soporte | **P3.** `Adjudicación de eventos` | `RF-04.5` – `RF-04.13` |
| **Abastecimiento y relación con proveedores** | Soporte | **P4.** `Emisión de órdenes de compra` | `RF-04.15`, `RF-07.6` |
| **Logística de entrada** *(impacta Operaciones y bodegas)* | Primaria | **P5.** `Recepción de productos en bodega` | `RF-06.4` – `RF-06.6` |
| **Infraestructura de la empresa** *(cierre documental)* | Soporte | **P6.** `Recepción de facturas` | `RF-07.3` – `RF-07.5` |

---

<div style="page-break-after: always;"></div>

# Actividad 3 — Modelado BPMN y DMN en Camunda

> **Plataforma de ejecución:** Camunda 8.8 (`zeebe:`) con plantilla estandarizada de dos piscinas (`Proveedor` externa y `Organización / SRM` con 4 carriles: `Comprador`, `Sistema`, `Aprobador` y `Bodega`).  
> **Fuentes editables:** `actividad-3-bpmn-camunda/` (6 `.bpmn` + `aprobacion-por-monto.dmn`).

## 3.1 Tabla de Decisión DMN — Aprobación por Monto (`aprobacion_por_monto_srm`)

Reutilizada en **P2 (Publicación)**, **P3 (Adjudicación)** y **P4 (Emisión de OC)** mediante las variables `tipoDecision` y `montoGTQ`:
* `montoGTQ` en `[0..5000]` → `NIVEL_1` (aprobación automática / directa).
* `montoGTQ` en `(5000..25000]` → `NIVEL_2` (revisión manual del Aprobador).
* `montoGTQ > 25000` → `NIVEL_3` (aprobación gerencial).
* `montoGTQ < 0` o `null` → `REVISION_REQUERIDA`.

![Tabla DMN — Aprobación por monto](../actividad-3-bpmn-camunda/imagenes/aprobacion-por-monto.png)

## 3.2 Proceso P1 — Inscripción de proveedores (`RF-02.1` a `RF-02.10`)

* **Actores:** Comprador, Proveedor, Sistema y Aprobador.
* **Entradas:** Invitación o autorregistro, país e identificador fiscal (NIT/Registro Internacional), datos maestros, tipo de proveedor, categoría y expediente documental.
* **Salidas:** `ID interno de proveedor` único e inmutable, historial de versiones, expediente revisado y estado `Aprobado` (o flujo de observaciones hacia la piscina externa del Proveedor para reproceso).
* **Reglas y excepciones:** Unicidad del par país-identificador fiscal; enmascaramiento de datos bancarios; validación paralela de formato, vigencia y antimalware (con evento de error de borde ante fallo técnico del analizador); segregación de funciones; control periódico independiente de vencimientos y suspensión automática.

![P1 — Inscripción de proveedores](../actividad-3-bpmn-camunda/imagenes/P1-inscripcion-proveedores.png)

## 3.3 Proceso P2 — Publicación de eventos (`RF-04.1` a `RF-04.4`, `RF-04.14`)

* **Actores:** Comprador, Sistema, Aprobador y Proveedor (receptor de invitación).
* **Entradas:** Tipo de evento (RFI/RFQ/RFP), plantilla, categorías, ítems/lotes, documentos, criterios, modalidad de convocatoria, monto en GTQ y fechas.
* **Salidas:** Evento publicado, notificaciones a proveedores aprobados y apertura automática por temporizador NTP (o cierre sin publicar si se deniega autorización).
* **Reglas:** Filtro automático de proveedores en estado `Aprobado`; evaluación por monto vía DMN (`tipoDecision = PUBLICACION`); reloj único del servidor NTP (UTC-6 Guatemala).

![P2 — Publicación de eventos](../actividad-3-bpmn-camunda/imagenes/P2-publicacion-eventos.png)

## 3.4 Proceso P3 — Adjudicación de eventos (`RF-04.5` a `RF-04.13`)

* **Actores:** Proveedor, Comprador, Sistema y Aprobador.
* **Entradas:** Evento abierto, fecha de cierre, versiones de ofertas, preguntas, criterios y ponderaciones.
* **Salidas:** Ofertas oficiales (última versión vigente al cierre), cuadro comparativo, acta de adjudicación (o declaratoria de desierto con motivo), notificaciones y referencia para emitir OC en P4.
* **Reglas y excepciones:** Temporizador de borde de cierre estricto sincronizado por NTP; rechazo absoluto post-cierre; confidencialidad de ofertas hasta apertura auditada; acuse con hash por versión; respuestas anónimas a todos los invitados; autorización por monto vía DMN (`tipoDecision = ADJUDICACION`).

![P3 — Adjudicación de eventos](../actividad-3-bpmn-camunda/imagenes/P3-adjudicacion-eventos.png)

## 3.5 Proceso P4 — Emisión de órdenes de compra (`RF-04.15`, `RF-07.6`)

* **Actores:** Sistema, Aprobador, Comprador y Proveedor (piscina externa).
* **Entradas:** Disparador *Adjudicación confirmada* (desde P3), acta de adjudicación, líneas/precios, `tipoDecision = "ORDEN_COMPRA"` y `montoGTQ`.
* **Salidas:** Orden de Compra oficial numerada, aprobada, firmada y enviada al proveedor (*OC emitida*, habilita P5 y P6).
* **Reglas y excepciones:** Invoca la DMN `aprobacion_por_monto_srm`; firma obligatoria previa al envío; si el Aprobador observa o rechaza (`aprobada = false`), el Comprador ajusta el borrador y reingresa a la evaluación DMN.

![P4 — Emisión de órdenes de compra](../actividad-3-bpmn-camunda/imagenes/202006716_P4-emision-oc_v1_2026-12-10.png)

## 3.6 Proceso P5 — Recepción de productos en bodega (`RF-06.4` a `RF-06.6`)

* **Actores:** Proveedor (piscina externa), Bodega, Comprador y Sistema.
* **Entradas:** Llegada de mercadería y guía de remisión, `numeroOC` vigente y variables `tieneDiferencias`, `entregaCompleta`.
* **Salidas:** Existencias actualizadas, ubicación asignada por tamaño, Documento de entrega oficial al proveedor y acta de incidencia (si aplica).
* **Reglas y excepciones:** Cotejo obligatorio contra OC; regla de negocio `asignacion_ubicacion_bodega` por clase de tamaño; subproceso expandido *Gestión de diferencias en recepción* escalado al Comprador si `tieneDiferencias = true`; bucle de entregas parciales con evento intermedio de mensaje *Esperar entrega remanente* correlacionado por `numeroOC` hasta `entregaCompleta = true`.

![P5 — Recepción de productos en bodega](../actividad-3-bpmn-camunda/imagenes/202006716_P5-recepcion-bodega_v1_2026-12-10.png)

## 3.7 Proceso P6 — Recepción de facturas (`RF-07.3` a `RF-07.5`)

* **Actores:** Proveedor (piscina externa), Sistema y Comprador.
* **Entradas:** Factura FEL (XML y PDF), OC aprobada (P4), Documento de entrega (P5) y variables `felValida`, `conciliada`, `dentroTolerancia`.
* **Salidas:** Factura FEL conciliada y autorizada para envío al ERP financiero (`INT-04`) o evento de fin de error `ERR_FEL_01` (*Factura rechazada*).
* **Reglas y excepciones:** Validación estructural FEL y detección de duplicados por UUID; conciliación automática a tres vías (OC–Bodega–FEL); ante diferencias (`conciliada = false`), subproceso expandido *Tratamiento de diferencias de facturación* donde el Comprador aprueba tolerancia de redondeo o exige Nota de Crédito FEL antes de revalidar.

![P6 — Recepción de facturas FEL](../actividad-3-bpmn-camunda/imagenes/202006716_P6-recepcion-facturas_v1_2026-12-10.png)

## 3.8 Evidencia de Despliegue y Ejecución en Camunda 8.8 (Proceso P4 + DMN)

Se desplegó y ejecutó una instancia completa del proceso **P4 (Emisión de órdenes de compra)** integrado con la tabla de decisión **DMN `aprobacion_por_monto_srm`**, completando las tareas humanas en **Tasklist** y verificando el estado final **`Completed`** en **Camunda Operate**:

![Evidencia Camunda — Evaluación DMN](../actividad-3-bpmn-camunda/imagenes/202006716_evidencia-dmn-P4_v1_2026-12-11.png)

![Evidencia Camunda — Tasklist](../actividad-3-bpmn-camunda/imagenes/202006716_evidencia-tasklist-P4_v1_2026-12-11.png)

![Evidencia Camunda — Operate (Instancia Completed)](../actividad-3-bpmn-camunda/imagenes/202006716_evidencia-operate-P4_v1_2026-12-11.png)

---

<div style="page-break-after: always;"></div>

# Actividad 4 — Arquitectura 4+1 del SRM

> **Fuentes editables vectoriales (`.svg`) e imágenes (`.png`):** `actividad-4-arquitectura-4mas1/` y `Trazabilidad.csv`.

## 4.1 Vista de Escenarios (+1)

Valida y unifica las cuatro vistas restantes mediante los flujos clave del usuario final y casos de uso críticos: aprobar proveedor, cotizar y versionar antes del cierre, adjudicar, recibir en bodega y conciliar factura, garantizando trazabilidad del expediente único de compra (`Producto → Cotización → OC → Contrato → Entrega → Factura`).

![Vista de Escenarios (+1)](../actividad-4-arquitectura-4mas1/Vista%20Escenario/Vista-Escenarios.png)

## 4.2 Vista Lógica

Descompone funcionalmente el SRM en dominios y servicios con alta cohesión y bajo acoplamiento: `Auth Service`, `Svc Proveedores`, `Svc Catálogo`, `Svc Eventos`, `Svc Subastas`, `Svc Inventario`, `Svc Documentos` y `Svc Reportería`, junto con capacidades transversales de enrutamiento, RBAC, MFA (`TOTP/FIDO2`) y gestión de datos maestros (NIT, cuentas bancarias enmascaradas).

![Vista Lógica](../actividad-4-arquitectura-4mas1/Vista%20Logica/vista-logica.png)

## 4.3 Vista de Desarrollo

Organiza el código fuente en cuatro capas lógicas y módulos desacoplados para facilitar CI/CD, pruebas unitarias y desarrollo en paralelo:
1. **Presentación (Frontend):** Portal unificado en React + Vite.
2. **API Gateway:** Enrutador y validador de tokens JWT/SSO (NestJS).
3. **Servicios de Negocio (Backend):** Módulos por dominio (`RF-01` a `RF-08`) estructurados por Casos de Uso (CDU 01–CDU 08).
4. **Infraestructura y Datos:** PostgreSQL, Broker de mensajes (Redis/RabbitMQ) y almacenamiento de objetos (S3/MinIO).

![Vista de Desarrollo](../actividad-4-arquitectura-4mas1/Vista%20Desarollo/vista-desarrollo.png)

## 4.4 Vista de Procesos

Aborda concurrencia, sincronización temporal y rendimiento: flujos de secuencia de recepción con sugerencia automática de ubicación por tamaño (`RF-06.4`), difusión en tiempo real (*Broadcast*) de ofertas en subastas vía WebSockets/Redis (`RF-05.14`), cierre estricto por reloj NTP (`RNF-13`) y aislamiento de consultas analíticas mediante réplica de solo lectura (`RF-08.4`).

![Vista de Procesos — Plataforma SRM](../actividad-4-arquitectura-4mas1/Procesos/vista-procesos.png)

## 4.5 Vista Física

Detalla la topología de despliegue en la nube (AWS VPC Multi-AZ): balanceador de carga (*ALB* con TLS 1.2+), clúster *EKS* separando `srm-frontend` y `srm-backend`, *RDS PostgreSQL Multi-AZ* con réplica de lectura para BI, *ElastiCache Redis* para mensajería/WebSockets, *Amazon S3* cifrado (AES-256) para expedientes y FEL, servidor *NTP* institucional (UTC-6) e integraciones externas (`Google`, `Azure AD`, `SIEM`, `Data Warehouse`).

![Vista Física](../actividad-4-arquitectura-4mas1/Fisica/vista-fisica.png)

## 4.6 Vista Consolidada 4+1

![Vista Consolidada 4+1](../actividad-4-arquitectura-4mas1/Vista4+1/Vista4+1.png)

## 4.7 Tabla de Trazabilidad de Requisitos del RFP (13 Requisitos)

| ID Requisito | Requisito del RFP | Tipo | Decisión arquitectónica | Vista(s) | Justificación |
|---|---|---|---|---|---|
| **RF-01.1 / 01.2** | SSO con Google (OIDC) y Active Directory (SAML/OIDC) | RF — Seguridad | API Gateway + `Auth Service` como *Federated Identity Broker*. | Lógica / Física | Centraliza validación delegando identidad a proveedores confiables sin almacenar contraseñas corporativas. |
| **RF-01.5 / 01.6** | MFA obligatorio para roles privilegiados (TOTP/FIDO2) | RF — Seguridad | Módulo MFA en `Auth Service` validando segundo factor previo a emitir JWT. | Lógica / Procesos | Protege funciones críticas incluso ante compromiso de credenciales SSO. |
| **RF-02.5** | Carga de documentos con versionado y antimalware | RF — Seguridad | Almacenamiento en `Amazon S3` (versionado nativo), metadatos/hashes en PostgreSQL y escaneo asíncrono (ClamAV). | Desarrollo / Física | Evita degradar la BD relacional con binarios pesados y previene carga de malware. |
| **RF-02.7 / 02.8** | Flujo de aprobación multinivel y segregación de funciones | RF — Operación | Máquina de estados en `Svc Proveedores` validando que solicitante ≠ aprobador. | Lógica / Escenarios | Garantiza control interno y previene colusión en el alta de proveedores. |
| **RF-04.3 / RNF-13** | Cierre estricto con zona horaria Guatemala (UTC-6) y reloj único NTP | RNF — Tiempo | Sincronización NTP a nivel de nodos Kubernetes (`EKS`) como única referencia de tiempo en `Svc Eventos` y `Svc Subastas`. | Física / Procesos | Evita disputas legales en cierres al segundo; la hora del servidor es la única verdad. |
| **RF-04.6** | Historial inmutable de versiones de cotización | RF — Operación | Entidad `Oferta` versionada (`Evento + Proveedor + Versión`) sin sobrescritura. | Lógica / Desarrollo | Asegura auditabilidad completa y determinación inequívoca de la oferta oficial al cierre. |
| **RF-05.11 / 05.14** | *Anti-sniping* y actualización en tiempo real | RNF — Rendimiento | WebSockets bidireccionales + Redis Pub/Sub para *broadcast* de ofertas. | Lógica / Física | Garantiza latencia baja y escalabilidad ante múltiples postores concurrentes. |
| **RF-06.4** | Sugerencia automática de ubicación por clase de tamaño | RF — Operación | Regla de asignación en `Svc Inventario` cruzando tamaño del producto con capacidad de ubicación (8 niveles). | Lógica / Procesos | Optimiza espacio en bodega e impide estibar productos incompatibles. |
| **RF-06.12** | Valuación de inventario (Costo promedio / PEPS) | RF — Operación | Vistas materializadas y procesos *batch* nocturnos. | Desarrollo | Evita impacto de cálculos pesados en tiempo real sobre transacciones operativas. |
| **RF-07** | Hilo documental único (Producto → Cotización → OC → Contrato → Entrega → Factura) | RF — Operación | Llaves foráneas estrictas en PostgreSQL y consulta en cascada en `Svc Documentos`. | Lógica / Escenarios | Permite auditoría bidireccional completa del expediente de compra. |
| **RF-08.4 / 08.5** | API/réplica de solo lectura para BI (Power BI) | RNF — Rendimiento | Réplica de lectura (*Read Replica*) en PostgreSQL exclusiva para `Svc Reportería`. | Física / Lógica | Aísla consultas analíticas pesadas de la base transaccional de compras. |
| **RNF-08 / RNF-12** | Disponibilidad **99,5 %** mensual / **99,9 %** en cierres y soporte de picos de carga | RNF — Disponibilidad | Despliegue Multi-AZ en AWS con *ALB*, autoescalado de pods en `EKS` y *RDS Multi-AZ*. | Física / Procesos | Elimina puntos únicos de fallo y absorbe picos de carga al cierre de eventos y subastas. |
| **RNF-09 / RNF-02 / RNF-06** | **RTO ≤ 4 h**, **RPO ≤ 1 h**, cifrado TLS 1.2+/AES-256 y bitácora 5 años a SIEM | RNF — Continuidad y Seguridad | Respaldos cifrados automatizados en S3, *failover* Multi-AZ, TLS en ALB y exportación continua de bitácoras a SIEM (`INT-07`). | Física / Lógica | Cumple tiempos de recuperación, protección de datos y normativa JM-104-2021. |

---

<div style="page-break-after: always;"></div>

# Actividad 5 — Cinco Estilos Arquitectónicos para el SRM

> **Fuentes editables:** `actividad-5-estilos-arquitectonicos/Estilos arquitectonicos.drawio` (5 diagramas de componentes) y `actividad-5-estilos-arquitectonicos/Diagramas de secuencia/*.puml` (5 secuencias complementarias).

La plataforma de Gestión de Relaciones con Proveedores (SRM) se analiza mediante cinco alternativas arquitectónicas: **monolítica, microservicios, hexagonal, tres capas y cebolla**. El propósito es comparar la organización de los componentes, las dependencias entre ellos y la distribución de responsabilidades, considerando los requerimientos funcionales y no funcionales del RFP de La Organización, S.A. y las decisiones de referencia de la arquitectura 4+1 (Actividad 4).

## 5.0 Base común y escenario de evaluación

Las cinco alternativas conservan los ocho módulos del glosario (`RF-01` a `RF-08`), `React + Vite` para la interfaz web, `NestJS` para el backend, `Nginx` como proxy inverso, `PostgreSQL` para la base de datos, `Amazon ElastiCache (Redis)` para sesiones, caché y Pub/Sub de subastas, y `Amazon S3` para documentos. `RabbitMQ` se incorpora únicamente en microservicios como bus de eventos. En cuatro estilos, PostgreSQL utiliza una base principal para escrituras/lecturas consistentes y una réplica de solo lectura (*Read Replica*) para reportería y BI; microservicios propone un modelo de lectura consolidado alimentado por eventos (`RF-08.4`–`RF-08.6`).

**Escenario común de evaluación:** registro de una nueva versión de cotización antes del cierre del evento (`RF-04.3`–`RF-04.8`, `RNF-13`). Se verifica sesión, permisos, habilitación del proveedor y estado del evento con la hora oficial sincronizada por NTP mediante validación inicial (`t1`) y definitiva (`t2`) en la base principal. La caché y la réplica de lectura nunca se usan para validar el cierre, las ofertas no se almacenan en caché y la auditoría se exporta al SIEM sin divulgar el contenido de las ofertas (`RNF-06`).

---

## 5.1 Arquitectura Monolítica

### Organización de los módulos
Integra los ocho módulos funcionales dentro de una única aplicación `NestJS` (una sola unidad de despliegue del backend). Los módulos se comunican mediante invocaciones locales y comparten el acceso a datos centralizado (repositorios, consultas de reportería y almacenamiento documental).

![Diagrama de componentes — Arquitectura Monolítica](../actividad-5-estilos-arquitectonicos/01-Monol%C3%ADtico.png)

### Caché, sesiones, lectura/escritura y proxy inverso
* **Caché:** `Amazon ElastiCache (Redis)`, usada por `Gestión de categorías` y `Gestión de eventos` (sin almacenar ofertas).
* **Sesiones:** `Redis`, administradas por `Autenticación y acceso`.
* **Separación lectura/escritura:** los módulos de negocio operan sobre la base principal de PostgreSQL; `Reportería e información` y BI consultan la *Read Replica*.
* **Proxy inverso:** `Nginx` recibe las solicitudes de la interfaz web y las enruta a la aplicación `NestJS`. `Gestión de subastas` usa `Redis Pub/Sub` (`RF-05.14`) y los documentos se alojan en `Amazon S3`.

### Flujo de una petición completa
El proveedor envía la solicitud vía `Nginx`; `Gestión de eventos` valida sesión/permisos con `Autenticación y acceso`, consulta al proveedor en `Portal de proveedores` y verifica habilitación y cierre en la base principal. `Gestión de documentos` guarda archivos en `S3` (devolviendo referencia y hash) y los repositorios compartidos ejecutan una transacción local para validar definitivamente el cierre y registrar la nueva versión, devolviendo acuse o descartando temporales si venció el plazo, con registro en bitácora hacia el SIEM.

![Diagrama de secuencia — Arquitectura Monolítica](../actividad-5-estilos-arquitectonicos/Diagramas%20de%20secuencia/01-monolitica.png)

### Ventajas, desventajas y riesgos frente a los RNF
* **Ventajas:** invocaciones locales de baja latencia, transacciones locales simples, menor complejidad operativa y pruebas de integración directas.
* **Desventajas:** mayor acoplamiento por persistencia compartida, redespliegue completo ante cambios y escalado conjunto del backend.
* **Riesgos RNF:** *Disponibilidad (`RNF-08`/`09`)* — falla del backend afecta todos los módulos (mitigar con múltiples instancias y sesiones en Redis); *Picos de carga (`RNF-12`)* — competencia de recursos al cierre (escalar todo el backend y dimensionar PostgreSQL); *Seguridad (`RNF-02`/`05`/`06`)* — vulnerabilidad impacta recursos compartidos (RBAC, cifrado y SIEM); *Plan de salida (`RNF-15`/`16`)* — exportación centralizada más simple, validando integridad de relaciones y borrado certificado.

---

## 5.2 Arquitectura de Microservicios

### Organización de los módulos
Los ocho módulos se despliegan como microservicios independientes con persistencia bajo propiedad exclusiva (base/esquema PostgreSQL propio sin consultas cruzadas). Un `API Gateway` en `NestJS` expone las interfaces y coordina el flujo síncrono, mientras `RabbitMQ` transporta eventos asíncronos hacia el modelo de lectura consolidado de `Reportería e información`.

![Diagrama de componentes — Arquitectura de Microservicios](../actividad-5-estilos-arquitectonicos/02-Microservicios.png)

### Caché, sesiones, lectura/escritura y proxy inverso
* **Caché:** `Redis`, usada por `Gestión de categorías` y `Gestión de eventos` (sin ofertas).
* **Sesiones:** `Redis`, gestionadas por `Autenticación y acceso`.
* **Separación lectura/escritura:** cada servicio escribe/lee en su propio esquema PostgreSQL; `Reportería e información` mantiene un modelo de lectura consolidado alimentado por eventos en `RabbitMQ` (sustituyendo la *Read Replica* convencional para BI).
* **Proxy inverso:** `Nginx` enruta hacia el `API Gateway`. `Gestión de subastas` utiliza `Redis Pub/Sub` para tiempo real.

### Flujo de una petición completa
`Nginx` enruta al `API Gateway`, que invoca `Autenticación y acceso`, `Portal de proveedores` y `Gestión de eventos` para la validación inicial. `Gestión de documentos` almacena los archivos en `S3` y devuelve referencias y hash. `Gestión de eventos` valida definitivamente el cierre en una transacción local sobre su esquema; si se rechaza, el Gateway solicita descartar archivos temporales; si se confirma, devuelve el acuse y publica un evento en `RabbitMQ` para actualizar Reportería (solo metadatos antes del cierre), exportando auditoría al SIEM.

![Diagrama de secuencia — Arquitectura de Microservicios](../actividad-5-estilos-arquitectonicos/Diagramas%20de%20secuencia/02-microservicios.png)

### Ventajas, desventajas y riesgos frente a los RNF
* **Ventajas:** despliegue y escalado independiente por servicio, propiedad de datos y aislamiento de fallos.
* **Desventajas:** mayor complejidad en comunicación distribuida, coordinación de datos, pruebas de integración, observabilidad y administración de `RabbitMQ`.
* **Riesgos RNF:** *Disponibilidad (`RNF-08`/`09`)* — falla del Gateway o servicio crítico interrumpe la cotización (múltiples instancias y *timeouts*); *Picos de carga (`RNF-12`)* — escalado selectivo de Eventos/Documentos/Subastas, vigilando saturación en Gateway/PostgreSQL/RabbitMQ; *Seguridad (`RNF-02`/`05`/`06`)* — mayor superficie de red (cifrado entre servicios, mínimo privilegio y bitácoras consolidadas en SIEM); *Plan de salida (`RNF-15`/`16`)* — requiere exportación coordinada preservando identificadores entre esquemas y mayor esfuerzo en despliegues *on-premises*.

---

## 5.3 Arquitectura Hexagonal (Puertos y Adaptadores)

### Organización de los módulos
Ubica las reglas de negocio y los ocho módulos como casos de uso dentro de un núcleo independiente de la infraestructura. Toda interacción externa pasa por **puertos** definidos por el núcleo (`IComandos`, `IConsultas`, `ITareas`, `IRepositorio`, `ILectura`, `ISesiones`, `ICaché`, `IDifusión`, `IAlmacenObjetos`, `IReloj`, `IBitácora`) e implementados por **adaptadores** primarios (`NestJS REST/WebSocket`, planificador) y secundarios (`PostgreSQL`, `Redis`, `S3`, `NTP`, `AD/Google`, `ERP`, `SIEM`). Las dependencias apuntan hacia el núcleo.

![Diagrama de componentes — Arquitectura Hexagonal](../actividad-5-estilos-arquitectonicos/03-Hexagonal.png)

### Caché, sesiones, lectura/escritura y proxy inverso
* **Caché y sesiones:** `Redis` accedido vía `ICaché` e `ISesiones` (adaptador Redis).
* **Separación lectura/escritura:** el adaptador PostgreSQL implementa `IRepositorio` (base principal) e `ILectura` (*Read Replica* para Reportería y BI).
* **Proxy inverso:** `Nginx` dirige peticiones al adaptador web primario, que invoca el núcleo vía puertos de entrada.

### Flujo de una petición completa
`Nginx` entrega al adaptador web → caso de uso `Gestión de eventos` (`IComandos`) → valida sesión (`ISesiones`), proveedor/evento (`IRepositorio`) y hora oficial (`IReloj`). `Gestión de documentos` guarda en `S3` vía `IAlmacenObjetos`; el dominio construye la versión e `IRepositorio` ejecuta la validación definitiva y transacción en PostgreSQL, registrando auditoría vía `IBitácora`.

![Diagrama de secuencia — Arquitectura Hexagonal](../actividad-5-estilos-arquitectonicos/Diagramas%20de%20secuencia/03-hexagonal.png)

### Ventajas, desventajas y riesgos frente a los RNF
* **Ventajas:** alta facilidad de prueba del núcleo mediante adaptadores simulados (ej. reloj de prueba) y sustitución limpia de tecnologías sin alterar casos de uso.
* **Desventajas:** mayor esfuerzo en definición de puertos/adaptadores y escalado conjunto al compartir despliegue del backend en esta variante.
* **Riesgos RNF:** *Disponibilidad (`RNF-08`/`09`)* — replicar instancias del backend y probar recuperación de adaptadores críticos; *Picos de carga (`RNF-12`)* — dimensionar PostgreSQL y S3; *Seguridad (`RNF-02`/`05`/`06`)* — verificar autorización y cifrado en implementaciones de adaptadores; *Plan de salida (`RNF-15`/`16`)* — los adaptadores facilitan cambiar tecnología, exigiendo pruebas de compatibilidad y borrado certificado.

---

## 5.4 Arquitectura de Tres Capas

### Organización de los módulos
Organiza el SRM en tres capas lógicas dentro de una unidad de despliegue del backend: **Presentación** (`React + Vite`, controladores REST y canal WebSocket), **Lógica de negocio** (los ocho módulos y sus reglas) y **Acceso a datos** (repositorios, gestores de sesiones/documentos, clientes de caché/Pub-Sub y conectores externos/NTP). Las dependencias descienden estrictamente de Presentación → Negocio → Acceso a datos.

![Diagrama de componentes — Arquitectura de Tres Capas](../actividad-5-estilos-arquitectonicos/04-Tres%20capas.png)

### Caché, sesiones, lectura/escritura y proxy inverso
* **Caché y sesiones:** `Redis`, encapsulados en Acceso a datos tras `ICaché` e `ISesiones`.
* **Separación lectura/escritura:** repositorios de escritura/lectura consistente apuntan a la base principal; repositorios de lectura (`Reportería`) y BI apuntan a la *Read Replica*.
* **Proxy inverso:** `Nginx` dirige tráfico hacia la capa de presentación (sin acceso directo de presentación a los almacenes de datos).

### Flujo de una petición completa
`Nginx` → controladores REST (Presentación) → `Gestión de eventos` vía `INegocio` → valida sesión, proveedor, evento y hora oficial mediante Acceso a datos → `Gestión de documentos` guarda en `S3` → los repositorios ejecutan validación definitiva e inserción transaccional → retorna acuse por Negocio y Presentación (o descarta temporales si venció el cierre) y registra auditoría.

![Diagrama de secuencia — Arquitectura de Tres Capas](../actividad-5-estilos-arquitectonicos/Diagramas%20de%20secuencia/04-tres-capas.png)

### Ventajas, desventajas y riesgos frente a los RNF
* **Ventajas:** estructura convencional, mantenimiento claro, pruebas por capa y baja complejidad operativa.
* **Desventajas:** acoplamiento descendente (cambios en interfaces de acceso a datos impactan la lógica de negocio) y sin escalado independiente por módulo.
* **Riesgos RNF:** *Disponibilidad (`RNF-08`/`09`)* — replicación del backend y recuperación de BD; *Picos de carga (`RNF-12`)* — posible saturación en Acceso a datos/PostgreSQL; *Seguridad (`RNF-02`/`05`/`06`)* — impedir acceso directo a persistencia que omita reglas de negocio; *Plan de salida (`RNF-15`/`16`)* — acceso centralizado facilita exportación, pero cambiar tecnología de datos impacta interfaces de negocio.

---

## 5.5 Arquitectura Cebolla (Onion)

### Organización de los módulos
Estructura el software en **cuatro anillos concéntricos** con todas las dependencias de código apuntando hacia el centro: (1) **Modelo de dominio** (entidades como `Evento` y `Oferta`, objetos de valor), (2) **Servicios de dominio** + contratos `IRepositorio` e `IReloj`, (3) **Capa de aplicación** (los ocho módulos como casos de uso y contratos `ISesiones`, `ICaché`, `IAlmacenObjetos`, `IBitácora`, `IConsultaLectura`, `IDifusión`), y (4) **Infraestructura y presentación** (adaptadores web, PostgreSQL, Redis, S3, integraciones). A diferencia de la hexagonal, enfatiza la separación explícita entre modelo de dominio, servicios de dominio y casos de uso.

![Diagrama de componentes — Arquitectura Cebolla](../actividad-5-estilos-arquitectonicos/05-Cebolla.png)

### Caché, sesiones, lectura/escritura y proxy inverso
* **Caché y sesiones:** `Redis`, implementando `ICaché` e `ISesiones` en el anillo exterior.
* **Separación lectura/escritura:** el adaptador PostgreSQL implementa `IRepositorio` (definido en dominio → base principal) e `IConsultaLectura` (definido en aplicación → *Read Replica* para Reportería/BI).
* **Proxy inverso:** `Nginx` fuera de los anillos, dirigiendo tráfico al adaptador web del anillo exterior.

### Flujo de una petición completa
`Nginx` → adaptador web (anillo exterior) → `Gestión de eventos` (aplicación) → valida sesión/permisos y consulta proveedor/evento → **servicios de dominio** obtienen hora vía `IReloj` y aplican reglas del modelo de dominio → `Gestión de documentos` guarda archivos en `S3` → servicios de dominio crean la versión e `IRepositorio` ejecuta la transacción definitiva en PostgreSQL → retorna acuse y registra auditoría (`IBitácora`).

![Diagrama de secuencia — Arquitectura Cebolla](../actividad-5-estilos-arquitectonicos/Diagramas%20de%20secuencia/05-cebolla.png)

### Ventajas, desventajas y riesgos frente a los RNF
* **Ventajas:** máximo aislamiento del modelo y reglas de dominio para pruebas unitarias, alta mantenibilidad y facilidad para sustituir infraestructura externa.
* **Desventajas:** mayor esfuerzo inicial de diseño en cuatro anillos y escalado conjunto del backend en esta variante.
* **Riesgos RNF:** *Disponibilidad (`RNF-08`/`09`)* — instancias replicadas y recuperación de dependencias; *Picos de carga (`RNF-12`)* — dimensionamiento conjunto del backend y BD; *Seguridad (`RNF-02`/`05`/`06`)* — auditar contratos de seguridad en el anillo exterior; *Plan de salida (`RNF-15`/`16`)* — infraestructura desacoplada facilita reemplazo tecnológico con pruebas de integridad y borrado certificado.

---

## 5.6 Tabla Comparativa de los Cinco Estilos

| Criterio | Monolítica | Microservicios | Hexagonal | Tres capas | Cebolla |
|---|---|---|---|---|---|
| **Acoplamiento** | Alto entre módulos y persistencia compartida. | Menor entre servicios; depende de contratos y eventos. | Medio-bajo respecto a infraestructura (mismo proceso). | Medio-alto por dependencias descendentes. | Medio-bajo respecto a infraestructura (dependencias hacia el dominio). |
| **Escalabilidad** | Conjunta del backend. | **Independiente por servicio.** | Conjunta del backend propuesto. | Conjunta del backend propuesto. | Conjunta del backend propuesto. |
| **Complejidad operativa** | Baja. | **Alta** (Gateway, mensajería, despliegue y monitoreo por servicio). | Baja en operación, mayor abstracción en código. | Baja en despliegue único. | Baja en operación, mayor organización interna. |
| **Facilidad de prueba** | Media-alta (integración sencilla, menor aislamiento). | Media (pruebas de servicios y contratos distribuidos). | **Alta** (sustitución de adaptadores y pruebas del núcleo). | Media-alta (pruebas por capa). | **Alta** (pruebas aisladas de dominio y casos de uso). |
| **Tiempo de entrega** | Corto. | Largo (servicios, mensajería y pruebas distribuidas). | Medio (puertos y adaptadores). | Corto. | Medio-largo (anillos y contratos de dominio). |
| **Costo** | Bajo. | Alto (infraestructura, integración y operación). | Medio. | Bajo. | Medio. |

---

## 5.7 Recomendación Arquitectónica para el SRM

Se recomienda la **arquitectura de microservicios combinada con principios hexagonales (puertos y adaptadores)** en los servicios con reglas de negocio complejas (`Gestión de eventos`, `Gestión de subastas`, `Gestión de documentos`). Esta propuesta se alinea directamente con la arquitectura 4+1 (Actividad 4) y con los RNF críticos del RFP:
1. **Picos de carga y disponibilidad (`RNF-12`, `RNF-08`, `RNF-09`):** permite escalar de forma independiente `Gestión de eventos`, `Gestión de documentos` y `Gestión de subastas` durante cierres y subastas en vivo, respaldado por despliegues Multi-AZ, redundancia y pruebas de carga/DRP (RTO ≤ 4 h, RPO ≤ 1 h).
2. **Integridad de cierre y consistencia (`RF-04.5`, `RNF-13`):** la decisión de cierre y persistencia de versiones permanece en una transacción local dentro de `Gestión de eventos` usando la hora oficial NTP, reservando `RabbitMQ` para alimentar de forma asíncrona el modelo de lectura de reportería sin comprometer confidencialidad (`RF-04.8`).
3. **Evolución sin interrupción e interoperabilidad (`RNF-18`, `RNF-20`):** los despliegues independientes facilitan actualizaciones *zero-downtime* fuera de ventanas de eventos/subastas y contratos OpenAPI/OAuth 2.0 bien versionados.
4. **Mitigación de costo y plan de salida (`RNF-15`, `RNF-16`):** se propone implantación por fases (alineada a los *plateaus* de Actividad 1) y exportación coordinada en formatos abiertos con borrado certificado. Como alternativa de menor costo operativo si la evaluación TCO a 5 años lo requiere, se recomienda la **arquitectura hexagonal con despliegue único**, que preserva la independencia del dominio y facilita una evolución futura a servicios separados.

---

<div style="page-break-after: always;"></div>

# Anexo A — Registro Consolidado de Uso y Validación de IA

## A.1 Roberto Enrique Calvillo Hernández (Persona 1 — Actividad 1)
*Herramienta: Claude Code (Claude Opus 5.5)*

| Fecha | Actividad | Prompt utilizado (resumen) | Qué devolvió la IA | Qué corregimos y validamos |
|---|---|---|---|---|
| 2026-12-08 | Planificación | Generar el plan de ejecución del proyecto a partir de `Proyecto-SRM-Fase-1.pdf` (grupo de 6, PlantUML donde aplique). | `planning.md` con análisis de formatos, fases 0–6, división del trabajo, cronograma y riesgos. | Se consiguió el RFP completo y se asignó manualmente cada integrante a su rol (P1–P6). |
| 2026-12-10 | Act. 1 | Comparar `planning.md` con el estado del repo para Persona 1. | Inventario de pendientes de P1 y estado de ramas (`main` vs `develop`). | Se verificó contra `git log --all`, detectando divergencia de ramas y nombres de PNGs a estandarizar. |
| 2026-12-10 | Act. 1 | Crear el modelo maestro en Archi uniendo P2 (motivación/migración) con capas 02–06. | Script `generar_modelo_maestro.py` y `srm-modelo-maestro.exchange.xml`. | Se validó contra XSD oficial ArchiMate 3.1 y `relationships.xml` (0 relaciones ilegales). Se corrigieron duplicados de API Gateway, solapamientos visuales en vistas 03/06 y contención de *Location* AWS. |
| 2026-12-10 | Act. 1 | Redactar memoria de 3–5 páginas con trazabilidad entre capas. | `memoria-actividad-1.md` (~2400 palabras). | Se verificó cada cadena contra el XML y se corrigió la trazabilidad real hacia OE-5 (`Capability → Course of Action → Outcome → Goal`). |
| 2026-12-11 | Act. 1 | Sincronizar modelo maestro con Vista Física 4+1 (P5) y carriles BPMN (P3), regenerando `.archimate` y PNGs por CLI. | Agregó `Svc Catálogo`, réplica de lectura RDS y asignaciones rol→proceso; regeneró `.archimate` y 7 PNGs (166 elementos, 327 relaciones). | Se revalidó contra XSD y `relationships.xml` (0 errores) y se movió visualmente la réplica RDS para evitar cruces sobre Redis y `srm_db`. |

## A.2 Susana González (Persona 2 — Fase 0, Actividad 1 parcial, Actividad 2 y Fase 6)
*Herramienta: (Gemini)*

| Fecha | Actividad | Prompt utilizado (resumen) | Qué devolvió la IA | Qué corregimos y validamos |
|---|---|---|---|---|
| 2026-12-10 | Fase 0 | Analizar enunciado, RFP completo y plan grupal para crear estructura del repo, `glosario.md`, `common.puml` y plantilla del anexo IA. | Estructura de carpetas, glosario completo y estilos compartidos PlantUML. | Se reemplazó toda mención residual de "Banco" por "La Organización, S.A.", se incluyó `RNF-20` del RFP y se delimitó que contabilización/pago permanecen en el ERP (`INT-04`). |
| 2026-12-10 | Act. 2 | Generar diagrama de Cadena de Valor de Porter en PlantUML (`cadena-valor-srm.puml`) y explicación con tablas. | Diagrama `.puml` con `common.puml`, PNG y documento `actividad-2-cadena-valor.md`. | Se alinearon módulos/procesos al glosario, se vinculó P6 a conciliación previa al ERP y se corrigió el layout de PlantUML tras revisar el PNG (Soporte arriba, Primarias en fila abajo, Margen a la derecha). |
| 2026-12-10 | Act. 1 | Diseñar modelo ArchiMate 3.x (Motivación/Estrategia y Migración en 4 plateaus) en Open Exchange XML + memoria P2. | `srm-motivacion-migracion.exchange.xml` (45 elementos, 55 relaciones, 2 vistas) y `memoria-p2-estrategia-migracion.md`. | Se escaparon operadores `<`/`>=` en XML, se validaron relaciones legales ArchiMate 3.1, se definieron 5 objetivos con KPIs del RFP y se trazaron los Work Packages a `RI-01`–`RI-12` e `INT-01`–`INT-09`. |


## A.3 Pakal B’alam Rodriguez Espantzay (Persona 3 — Actividad 3: P1–P3 y DMN)
*Herramienta: ChatGPT*

| Fecha | Actividad | Prompt utilizado (resumen) | Qué devolvió la IA | Qué corregimos y validamos |
|---|---|---|---|---|
| 2026-12-09 | Act. 3 | Apoyo paso a paso para modelar P1, P2, P3 y tabla DMN acoplados al resto del equipo. | Borradores de P1–P3, DMN, imágenes y descripciones. | Se pasó el temporizador de cierre al borde de la ventana de ofertas, se agregó autorización por monto en publicación y adjudicación (`RF-04.14`) y se separó el control periódico de vencimientos. |
| 2026-12-09 | Act. 3 | Comparar Camunda 7 vs Camunda 8 para la demostración del grupo. | Comparación técnica de plataformas. | Se seleccionó Camunda 8.8 para compartir `Decision ID` y variables FEEL de la DMN con Persona 4. |
| 2026-12-10 | Act. 3 | Revisar entregables, coherencia con glosario y verificación de regla Q12,000 en DMN. | Revisión de formato, coherencia y avisos. | Se estandarizaron nombres del glosario, se agregó flujo de observación a piscina externa, reintento ante fallo de antimalware y pruebas de 11 casos FEEL en Desktop Modeler. |

## A.4 Francisco Javier Cetino Méndez (Persona 4 — Actividad 3: P4–P6 y Ejecución)
*Herramienta: Asistente de IA*

| Fecha | Actividad | Prompt utilizado (resumen) | Qué devolvió la IA | Qué corregimos y validamos |
|---|---|---|---|---|
| 2026-12-09 | Fase 0 | Comandos Docker para levantar Camunda Platform 7 Run y probar proceso base. | Comando `docker run` con imagen retirada en puerto `8080` y sin `historyTimeToLive`. | Se corrigió imagen y puerto (`8090`) y se configuró `historyTimeToLive="180"` tras error `ENGINE-12018`. |
| 2026-12-10 | Act. 3 | Generar XML BPMN 2.0 para P4 y tabla DMN de aprobación por monto. | Modelo inicial en Camunda 7 con una piscina y expresiones JUEL. | Se migró a **Camunda 8.8** (`zeebe:`) con la plantilla de 2 piscinas y 4 carriles, expresiones FEEL (`=`) y conexión al `Decision ID` (`aprobacion_por_monto_srm`) de Persona 3. |
| 2026-12-10 | Act. 3 | Generar XML BPMN 2.0 en Camunda 8.8 para P5 y P6. | Diagramas con subprocesos expandidos, compuertas, eventos de mensaje y error. | Se validaron en Camunda Modeler 5.54.0, ajustando etiquetas para evitar solapamientos y exportando PNGs. |
| 2026-12-11 | Act. 3 | Redactar fichas descriptivas formales de P4, P5 y P6. | Tablas descriptivas alineadas a `RF-04.15`, `RF-06.4`–`06.6` y `RF-07.3`–`07.6`. | Se verificó coherencia de roles, variables FEEL y códigos de requerimiento contra `glosario.md` y RFP; se ejecutó instancia completa en Camunda 8.8 (`Operate` / `Tasklist`). |

## A.5 Kimberly Julissa Estupe Chen (Persona 5 — Actividad 4: Arquitectura 4+1)
*Herramienta: Deepseek*

| Fecha | Actividad | Prompt utilizado (resumen) | Qué devolvió la IA | Qué corregimos y validamos |
|---|---|---|---|---|
| 2026-12-09 | Act. 4 | Generar diagrama de primera descomposición y CDU expandidos a partir de RF y tabla de Roles. | Diagramas de casos de uso y resumen de conexiones. | Se ajustó orden y colores en draw.io y se dividieron casos de uso compuestos (ej. inicio/cierre de sesión) en CDU independientes. |
| 2026-12-10 | Act. 4 | Generar diagramas de secuencia para Vista Lógica y Vista de Procesos por CDU. | Diagramas de secuencia y procesos. | Se eliminaron mensajes innecesarios y se reordenó la Vista de Procesos en tabla de arriba hacia abajo para mayor legibilidad. |
| 2026-12-10 | Act. 4 | Generar prototipos de Vista de Desarrollo (componentes por capas) y Vista Física (nodos 3D y pods). | Diagramas de componentes y despliegue físico. | Se validó el cumplimiento de requerimientos del RFP y la claridad visual de nodos, pods y servicios gestionados. |

## A.6 Velveth Nayely Pérez Yas (Persona 6 — Actividad 5: Cinco Estilos Arquitectónicos)
*Herramientas: ChatGPT y Claude*

| Fecha | Actividad | Prompt utilizado (resumen) | Qué devolvió la IA | Qué corregimos y validamos |
|---|---|---|---|---|
| 2026-12-10 | Act. 5 | Explicar características de los cinco estilos arquitectónicos y repasar notación oficial UML de diagramas de componentes. | Orientación sobre estilos y ejemplos de diagramas de componentes. | Se contrastaron los ejemplos contra el material del curso, el enunciado y el RFP. |
| 2026-12-10 a 2026-12-11 | Act. 5 | Revisar propuestas de los cinco estilos tomando como referencia enunciado, RFP y arquitectura 4+1. | Borradores de diagramas de componentes en PlantUML. | Se detectaron relaciones desordenadas, comentarios innecesarios y poca diferenciación entre estilos; se ajustaron según los diagramas de referencia del curso. |
| 2026-12-10 a 2026-12-11 | Act. 5 | Generar cinco diagramas de componentes con `glosario.md`, `common.puml` y 4+1, ajustando distribución visual. | Propuestas en PlantUML y versiones corregidas. | Al renderizar en VS Code se detectaron etiquetas superpuestas y problemas de color; se ajustó distribución y se migraron los diagramas principales a draw.io (`Estilos arquitectonicos.drawio`). |
| 2026-12-11 | Act. 5 | Revisar monolítica y tres capas verificando coherencia de módulos y tecnologías con RFP y 4+1. | Borradores con observaciones técnicas. | Se alinearon los 8 módulos con `glosario.md`, se distinguieron decisiones de diseño vs requisitos del RFP y se mantuvo una unidad de despliegue del backend en ambos estilos. |
| 2026-12-11 | Act. 5 | Revisar Redis Pub/Sub, alcance de auditoría SIEM, reloj NTP y conexiones PostgreSQL en hexagonal y cebolla. | Observaciones técnicas y versiones corregidas. | Se verificó Redis Pub/Sub en Subastas, auditoría SIEM transversal, NTP (`RNF-13`) en Eventos y Subastas, y doble conexión del adaptador PostgreSQL (base principal y réplica de lectura). |
| 2026-12-11 | Act. 5 | Generar cinco diagramas de secuencia (registro de nueva versión de cotización antes del cierre, `RF-04.3`–`04.8`, `RNF-13`). | Cinco diagramas `.puml` y análisis de flujos. | Se validó que el cierre utilice exclusivamente la hora del servidor y no caché ni réplica de lectura; se conservaron las 5 secuencias como respaldo complementario. |





