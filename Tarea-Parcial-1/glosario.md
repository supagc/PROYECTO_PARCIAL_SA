# Glosario Canónico — Plataforma SRM (La Organización, S.A.)

> **Uso obligatorio para todo el equipo.** Este documento fija los nombres exactos de módulos, procesos, roles, entidades, integraciones y requisitos no funcionales que deben mantenerse consistentes en las 5 actividades (ArchiMate, Cadena de Valor, BPMN/DMN, 4+1 y Cinco Estilos).

---

## 1. Contexto Empresarial

* **Organización:** `La Organización, S.A.` el caso de estudio es un e-commerce tipo Amazon con marketplace, catálogo, logística y bodegas.
* **Plataforma objetivo:** `Plataforma SRM` (Gestión de Relaciones con Proveedores, *Supplier Relationship Management*), ubicada en la capa de aplicación junto a Tienda en línea, Pasarela de pagos, ERP financiero y WMS.
* **Fuera de alcance del SRM:** La contabilización y el pago de facturas permanecen en el **Sistema Financiero (ERP)** (`INT-04`).
* **Situación actual (Baseline):** Proveedores administrados en hojas de cálculo y gestor documental interno (expedientes por grupo, NIT, razón social y país).

---

## 2. Los 8 Módulos Canónicos del SRM

Usar estos nombres exactos en ArchiMate (subcomponentes/funciones), Cadena de Valor, Vista de Desarrollo 4+1 y Cinco Estilos:

| ID | Nombre canónico del módulo | Responsabilidad principal (RFP) |
|---|---|---|
| **RF-01** | `Autenticación y acceso` | SSO (Google OIDC/OAuth 2.0, Active Directory/Entra ID SAML 2.0/OIDC), credenciales propias (Argon2id/bcrypt), MFA (TOTP/correo/SMS), RBAC, sesiones, bitácora exportable a SIEM. |
| **RF-02** | `Portal de proveedores` | Alta (invitación o autorregistro), asignación de `ID interno de proveedor` inmutable, NIT/Registro Internacional, datos maestros, carga y versionado de documentos con antimalware, alertas de vencimiento, flujo de aprobación multinivel (`Observado` → reproceso → `Aprobado`). |
| **RF-03** | `Gestión de categorías` | Jerarquía estricta de 3 niveles (`Familia > Subfamilia > Producto`), bienes/servicios, clase de tamaño para bodega, relación muchos a muchos proveedor–categoría, propuesta de invitados por categoría. |
| **RF-04** | `Gestión de eventos` | RFI, RFQ y RFP con plantillas; apertura y cierre automático por reloj único NTP (UTC-6 Guatemala); múltiples versiones de cotización antes del cierre (rechazo estricto post-cierre); acuse con hash; confidencialidad; cuadro comparativo; evaluación ponderada; adjudicación y acta; aprobaciones por monto. |
| **RF-05** | `Gestión de subastas` | 9 tipos configurables (Inversa inglesa, Inglesa, Holandesa, Sobre cerrado 1er/2do precio, Japonesa, Por rondas, Multiatributo, Combinatoria); tiempo real (WebSocket); *anti-sniping*; bitácora inalterable con IP y hora del servidor. |
| **RF-06** | `Gestión de operaciones y bodegas` | Jerarquía física de 8 niveles (`Edificio > Nivel > Oficina > Bodega > Anaquel > Nivel de anaquel > Sección > Ubicación`), clases de tamaño, sugerencia automática de ubicación, recepción contra OC con entregas parciales, existencias, kardex, semáforo de stock y punto de reorden, valuación (promedio ponderado/PEPS). |
| **RF-07** | `Gestión de documentos` | Hilo documental completo e inmutable: `Producto → Cotización → Orden de compra → Contrato → Entrega a bodega → Factura`; conciliación a tres vías (OC–Entrega–Factura); carga FEL (XML/PDF) y detección de duplicados; verificación SAT (Deseable); firma electrónica (Deseable); bitácora inalterable. |
| **RF-08** | `Reportería e información` | Constructor de reportes sin código, tableros interactivos (*drill-down*), capa semántica, seguridad a nivel de fila/columna, API/réplica de solo lectura para BI/Almacén de datos, 6 reportes estándar iniciales (`RF-08.11`–`RF-08.16`). |

---

## 3. Los 6 Procesos BPMN Canónicos (Actividad 3, 1 y 2)

| Código | Nombre canónico del proceso | Requerimientos RFP | Reglas / Elementos clave |
|---|---|---|---|
| **P1** | `Inscripción de proveedores` | `RF-02.1` – `RF-02.10` | Invitación vs. autorregistro, carga de documentos, aprobación multinivel, bucle `Observado` → reproceso → `Aprobado`. |
| **P2** | `Publicación de eventos` | `RF-04.1` – `RF-04.4`, `RF-04.14` | Plantilla, categorías, invitados aprobados, aprobación por monto (**DMN**), temporizador de apertura automática. |
| **P3** | `Adjudicación de eventos` | `RF-04.5` – `RF-04.13` | Temporizador de cierre estricto (NTP), oferta oficial (última versión), cuadro comparativo, evaluación ponderada, acta y notificación. |
| **P4** | `Emisión de órdenes de compra` | `RF-04.15`, `RF-07.6` | Generación desde adjudicación, aprobación por monto (**reutiliza DMN**), firma, envío al proveedor. |
| **P5** | `Recepción de productos en bodega` | `RF-06.4` – `RF-06.6` | Recepción contra OC, entregas parciales (bucle), registro de diferencias, sugerencia de ubicación por tamaño (regla de negocio), documento de entrega a bodega. |
| **P6** | `Recepción de facturas` | `RF-07.3` – `RF-07.5` | Carga FEL (XML/PDF), detección de duplicados, conciliación a tres vías (OC–Entrega–Factura), subproceso de tratamiento de diferencias. |

---

## 4. Roles y Carriles (Actores)

### Carriles estándar en BPMN (Actividad 3)
1. `Proveedor` — Mantiene datos/documentos, declara categorías, cotiza, participa en subastas y carga facturas FEL.
2. `Aprobador` *(Aprobador de proveedores / Aprobador por monto)* — Valida expedientes de proveedores, suspende/bloquea, aprueba publicación de eventos y órdenes de compra según monto.
3. `Comprador` — Administra categorías, crea eventos y subastas, evalúa ofertas, adjudica y emite órdenes de compra.
4. `Bodega` *(Encargado de bodega)* — Recibe contra OC, ubica según tamaño, despacha y controla existencias/kardex.
5. `Sistema` *(Plataforma SRM)* — Ejecuta tareas automatizadas (validación NIT/duplicados, apertura/cierre NTP, cálculo de cuadro comparativo, sugerencia de ubicación, conciliación a tres vías, notificaciones).

### Roles adicionales del RFP (ArchiMate, 4+1 y Seguridad RBAC `RF-01.8`)
6. `Área solicitante` — Pide bienes o servicios y consulta disponibilidad.
7. `Administrador de la plataforma` — Configura roles, catálogos, flujos y parámetros.
8. `Auditoría y consulta` — Lee bitácoras y expedientes sin poder modificarlos.
9. `Analista de datos` — Construye reportes y extrae datos hacia el almacén de datos (BI).

---

## 5. Entidades del Modelo Conceptual de Datos (RFP págs. 4–5)

Usar estos nombres en **ArchiMate (Capa de Datos)** y **4+1 (Vista Lógica)**:

| Entidad | Llave primaria / clave | Relaciones principales |
|---|---|---|
| `Proveedor` | `ID interno de proveedor` (PK inmutable); `NIT` o `Registro Internacional` (clave única por país) | Documentos, usuarios, subfamilias/productos (N:M), ofertas, contratos |
| `Familia` / `Subfamilia` / `Producto` | Código único por nivel (`Familia > Subfamilia > Producto`) | Proveedores (N:M), eventos, existencias |
| `Evento` | `Número de evento` | Categorías, proveedores invitados, versiones de oferta, adjudicación |
| `Oferta` | `Evento + Proveedor + Número de versión` | Evento, proveedor, ítems cotizados (inmutable, no sobrescribe versiones) |
| `Subasta` | `Número de subasta` | Participantes precalificados, ofertas en tiempo real, adjudicación |
| `Orden de compra` | `Número de orden` | Adjudicación, contrato, entregas a bodega, facturas |
| `Contrato` | `Número de contrato` | Proveedor, órdenes de compra |
| `Factura` | `Número de autorización FEL` | Orden de compra, entregas a bodega |
| `Entrega a bodega` | `Número de entrega` | Orden de compra, ubicación, existencias |
| `Ubicación` | `Código de ruta de ocho niveles` | Existencias por producto (validado por clase de tamaño) |

---

## 6. Integraciones Externas (RFP Sección 14)

| ID | Sistema / Servicio | Sentido | Propósito |
|---|---|---|---|
| **INT-01** | `Active Directory / Microsoft Entra ID` | Entrada | SSO de usuarios internos y roles desde grupos (`RF-01.2`, `RF-01.9`). |
| **INT-02** | `Google` | Entrada | SSO de proveedores (`RF-01.1`). |
| **INT-03** | `Correo y SMS` | Salida | Notificaciones, alertas de vencimiento y códigos MFA (`RF-01.5`, `RF-02.12`). |
| **INT-04** | `Sistema Financiero (ERP)` | Ambos | Envío de proveedores aprobados, OC, recepciones y facturas conciliadas; regreso de estado de pago. |
| **INT-05** | `BPM de la organización` *(Deseable)* | Ambos | Flujos de aprobación por monto (`RF-04.14`, `RF-07.6`). |
| **INT-06** | `Almacén de datos y BI` | Salida | Carga incremental y conexión Power BI/ODBC/JDBC (`RF-08.4`, `RF-08.5`). |
| **INT-07** | `SIEM de la organización` | Salida | Exportación de bitácoras de seguridad y auditoría (`RF-01.11`, `RNF-06`). |
| **INT-08** | `SAT (NIT y DTE/FEL)` *(Deseable)* | Salida | Validación de NIT y autenticidad de facturas FEL (`RF-02.2`, `RF-07.5`). |
| **INT-09** | `Proveedor de firma electrónica` *(Deseable)* | Ambos | Firma avanzada de OC y contratos (`RF-07.7`). |

> **Sistemas del ecosistema e-commerce (ArchiMate y Cadena de Valor):** `Plataforma SRM`, `Tienda en línea (Marketplace)`, `Pasarela de pagos`, `Sistema Financiero (ERP)`, `WMS (Gestión de almacenes)`, `Almacén de datos y BI`, `SIEM`.

---

## 7. Requerimientos No Funcionales Clave (RNF-01 a RNF-20)

> *Nota: El enunciado menciona RNF-01 a RNF-19, pero el RFP incluye también **RNF-20 (Mantenimiento)**.*

| ID | Categoría | Resumen técnico para arquitectura |
|---|---|---|
| **RNF-01** | Normativa | Cumplimiento Resolución JM-104-2021 (riesgo tecnológico de terceros) y auditabilidad. |
| **RNF-02** | Seguridad | Cifrado TLS 1.2+ en tránsito y AES-256 en reposo. |
| **RNF-03** | Seguridad | Desarrollo seguro OWASP ASVS + pruebas de penetración antes de producción y anuales. |
| **RNF-04** | Seguridad | Parcheo de vulnerabilidades: críticas en 7 días, altas en 30 días. |
| **RNF-05** | Seguridad | Mínimo privilegio, acceso privilegiado con MFA, registro y aprobación. |
| **RNF-06** | Seguridad | Bitácora de auditoría inalterable, retención mínima 5 años, exportable a SIEM. |
| **RNF-07** | Seguridad | ISO/IEC 27001 del oferente y SOC 2 Tipo II del centro de datos. |
| **RNF-08** | Disponibilidad | **99,5 %** mensual mínimo y **99,9 %** en ventanas de eventos y subastas. |
| **RNF-09** | Disponibilidad | **RTO ≤ 4 horas**, **RPO ≤ 1 hora**, DRP probado anualmente. |
| **RNF-10** | Disponibilidad | Respaldos cifrados con pruebas de restauración cada 6 meses. |
| **RNF-11** | Rendimiento | Percentil 95 < 3 segundos en operaciones habituales. |
| **RNF-12** | Rendimiento | Soporte de **picos de carga al cierre de eventos** y subastas simultáneas. |
| **RNF-13** | Tiempo | **Reloj único sincronizado por NTP** del servidor, zona horaria Guatemala (UTC-6). |
| **RNF-14** | Datos | Propiedad de los datos de La Organización, S.A.; país de alojamiento declarado. |
| **RNF-15** | Datos | **Plan de salida:** entrega en formatos abiertos (CSV, JSON, XML, originales) en ≤ 30 días + borrado certificado. |
| **RNF-16** | Despliegue | Soporte de modelos SaaS compartido, SaaS dedicado/nube privada y *on-premises*. |
| **RNF-17** | Ambientes | Ambientes separados de producción, pruebas y capacitación. |
| **RNF-18** | Interoperabilidad | API REST con OpenAPI, OAuth 2.0 y webhooks. |
| **RNF-19** | Usabilidad | Web responsiva, navegadores vigentes, WCAG 2.1 AA *(Deseable)*. |
| **RNF-20** | Mantenimiento | Actualizaciones sin interrupción (*zero-downtime*) fuera de ventanas de eventos/subastas. |

---

## 8. Términos y Acrónimos del Dominio (Anexo B del RFP)

* **Anti-sniping:** Extensión automática del cierre de una subasta si llega una oferta en los últimos minutos.
* **DTE / FEL:** Documento Tributario Electrónico y Régimen de Factura Electrónica en Línea de la SAT (Guatemala).
* **Kardex:** Registro de entradas, salidas y saldo de cada producto por ubicación.
* **NIT:** Número de Identificación Tributaria de Guatemala.
* **RFI / RFQ / RFP:** Solicitud de información, de cotización y de propuesta.
* **TCO:** Costo total de propiedad a cinco años.
* **UAT:** Pruebas de aceptación del usuario.
