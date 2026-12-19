# Informe Breve — Gestión de Servicios de TI en un Holding (SKMS / CMS · SRM)

**Curso:** Software Avanzado — Tarea Parcial 2  
**Contexto:** Holding Group (`Empresa Tecnológica, S.A.` y `Empresa de Negocio, S.A.`)  
**Libro maestro Excel:** `Tarea-Parcial-2/SKMS_CMS_Holding_SRM.xlsx`  
**Repositorio:** https://github.com/supagc/PROYECTO_PARCIAL_SA/tree/main/Tarea-Parcial-2

---

## 1. Integrantes y Reparto de Responsabilidades

| Persona | Integrante | Rol en Tarea Parcial 2 | Hojas / Entregables completados |
|---|---|---|---|
| **P1** | Roberto Enrique Calvillo Hernández | Catálogo de servicios y vista integrada | `Servicios` (18), `Dependencias servicios` (38), vista integrada de 4 capas |
| **P2** | Susana Paola González Contreras | Coordinación, prácticas ITIL e integración | `Prácticas ITIL` (8), flujo entre empresas, glosario Holding, informe breve PDF y anexo IA |
| **P3** | Pakal B’alam Rodriguez Espantzay | Catálogo de aplicaciones | `Aplicaciones` (10), `Servicio aplicación` (47 filas, matriz `RF-01`–`RF-08`) |
| **P4** | Francisco Javier Cetino Méndez | CMS y demostración de escenarios | `Vínculos CMS` (26), `Vista impacto CMS` (908 fórmulas), `Casos ITIL` (`CAS-001`–`CAS-004`) y 8 capturas |
| **P5** | Kimberly Julissa Estupe Chen | CMDB y gobierno/validación | `Elementos CI` (17 CI, 4 clases), `Relaciones CI` (19), gobierno CMDB y hoja `Validación` |
| **P6** | Velveth Nayely Pérez Yas | Base de conocimiento SKMS | `Conocimiento SKMS` (8 artículos `KB-001`–`KB-008`), `Vínculos SKMS` (21) y carpeta `kb/*.md` |

---

## 2. Cobertura del Sistema de Gestión de Servicios (Cumplimiento de Mínimos)

| Componente | Mínimo solicitado | Entregado | Referencia en libro maestro |
|---|---|---|---|
| **Catálogo de servicios** | ≥ 12 servicios (≥ 3 por capa) | **18 servicios** (4 Plataforma, 4 Datos, 5 Aplicaciones, 5 Negocio) + **38 dependencias** | `Servicios`, `Dependencias servicios` |
| **Catálogo de aplicaciones** | ≥ 6 registros + matriz `RF-01`–`RF-08` | **10 aplicaciones** (`APP-001`–`APP-010`) + **47 vínculos** cubriendo `RF-01`–`RF-08` | `Aplicaciones`, `Servicio aplicación` |
| **CMDB y CMS** | ≥ 16 CI (4 clases), ≥ 15 relaciones, vista impacto y validación | **17 CI** (`CI-001`–`CI-017`), **19 relaciones dirigidas**, **26 vínculos CMS**, Paneles A/B y hoja `Validación` | `Elementos CI`, `Relaciones CI`, `Vínculos CMS`, `Vista impacto CMS`, `Validación` |
| **Base de conocimiento SKMS** | ≥ 6 artículos indexados | **8 artículos** (`KB-001`–`KB-008`: procedimientos, soluciones temporales y lecciones aprendidas) + **21 vínculos** + 8 archivos `kb/*.md` | `Conocimiento SKMS`, `Vínculos SKMS` |
| **Prácticas ITIL y escenarios** | 8 prácticas + flujo holding + 2 escenarios | **8 prácticas ITIL**, diagrama de 5 carriles, **`CAS-001`–`CAS-004`** y **8 capturas reproducibles** | `Prácticas ITIL`, `Casos ITIL`, `evidencias/` |

---

## 3. Supuestos, Valores Propuestos y Pendientes

1. **División organizacional (Holding Group):** respecto a la Fase 1 (`La Organización, S.A.`), la operación y soporte técnico del SRM corresponden a **Empresa Tecnológica, S.A.** (proveedor de TI y dueña técnica de los CI), mientras que Compras, Bodega, Finanzas y Área solicitante corresponden a **Empresa de Negocio, S.A.** (consumidor y dueña funcional). Los proveedores comerciales actúan como usuarios externos.
2. **Estilo arquitectónico de referencia:** **microservicios con principios hexagonales en el núcleo** (Fase 1, Act. 5 §7), desplegados en AWS (EKS Multi-AZ, RDS PostgreSQL Multi-AZ + réplica de lectura, ElastiCache Redis, S3 y NTP).
3. **Horario de soporte `[Supuesto]`:** L–V 08:00–17:00 UTC-6 con guardia 7x24 para incidentes críticos y ventanas de eventos (`RI-11`).
4. **Alcance financiero:** la contabilización y el pago de facturas permanecen fuera del SRM, en el Sistema Financiero (`APP-002` / `INT-04`). `SER-012` (*Validación fiscal NIT/FEL*), `INT-05` (BPM), `INT-08` (SAT) e `INT-09` (Firma electrónica) se marcan como *Propuesto / Deseable* según el RFP.
5. **Validación de `RNF-20` (RFP pág. 16):** *"Actualizaciones sin interrupción, notas de versión por adelantado y ventanas de mantenimiento fuera del horario laboral y de cualquier evento o subasta programados."*
6. **Valores propuestos entre `[corchetes]`:** disponibilidad mensual `[99,5 %]` y en ventanas `[99,9 %]` (`RNF-08`), `RTO ≤ [4 h]` y `RPO ≤ [1 h]` (`RNF-09`), `P95 < [3 s]` (`RNF-11`), respuesta crítica `≤ [30 min]` (`RI-11`), parcheo `[7/30 días]` (`RNF-04`) y deriva de reloj `[≤ 1 s]` (`RNF-13`).
7. **Datos ficticios y pendientes:** fechas, `EVT-2026-0412`, `RFC-2026-019` y versiones `[v2.3.0] → [v2.4.0]` son ficticios con fines de demostración; los volúmenes marcados `[●]` en el RFP se tratan como `Pendiente` / `Supuesto`.

---

<div style="page-break-after: always;"></div>

## 4. Vista Integrada de las Cuatro Capas

Conecta los **18 servicios** desde la **Arquitectura de negocio** (`SER-014`–`SER-018`, ciclo `P1 → P6`) hacia **Arquitectura de aplicaciones** (`SER-009`–`SER-013`), **Arquitectura de datos** (`SER-005`–`SER-008`) y **Plataforma tecnológica** (`SER-001`–`SER-004`), con los CI clave vinculados desde `Vínculos CMS`:

![Vista Integrada de las Cuatro Capas — Holding Group](../p1-servicios/vista-4-capas.png)

---

## 5. Prácticas ITIL y Flujo entre Empresas (Escalamientos)

Las **8 prácticas ITIL** (catálogo, niveles de servicio, solicitudes, incidentes, problemas, habilitación del cambio, configuración del servicio y conocimiento) están registradas en la hoja **`Prácticas ITIL`** (`TablaSRM10`) con disparador, responsable, registro producido, criterio de verificación y escalamiento. El diagrama muestra el recorrido operativo entre **Proveedores comerciales**, **Empresa de Negocio, S.A.**, **Empresa Tecnológica, S.A.** (Mesa de Servicio N1 y Operaciones N2/N3) y los **escalamientos a terceros** (AWS, ERP `INT-04`, SAT `INT-08`, Google/Entra ID `INT-01`/`02`, SIEM `INT-07`):

![Flujo de Gestión de Servicios ITIL — Holding Group](../diagramas/flujo-holding-itil.png)

---

<div style="page-break-after: always;"></div>

## 6. Gobierno de la CMDB, Integridad y Base de Conocimiento (SKMS)

### 6.1 Gobierno de la CMDB (quién aprueba, actualiza y verifica)

| Etapa de Gobierno | Rol Responsable | Empresa | Responsabilidad y Evidencia |
|---|---|---|---|
| **1. Solicitud** | Dueño funcional / Solicitante | Empresa de Negocio, S.A. | Plantea necesidad o cambio contractual (`CAS-003`). |
| **2. Aprobación** | **Gestor de Cambios / CAB** (ECAB en emergencias) | Empresa Tecnológica, S.A. *(+ Negocio)* | Evalúa impacto en `Vista impacto CMS`, valida plan de reversión y ventana `RNF-20`. |
| **3. Actualización** | **Responsable Técnico del CI** (DevOps/Integraciones) | Empresa Tecnológica, S.A. | Ejecuta el cambio y actualiza versión/estado del CI en `Elementos CI`, `Relaciones CI` y `Vínculos CMS` (ej. `CI-015`: `v2.3.0 → v2.4.0`). |
| **4. Verificación** | **Gestor de Configuración** | Empresa Tecnológica, S.A. | Audita versión y estado real, actualiza fecha de verificación (`CAS-004`) y ejecuta la hoja `Validación` (0 duplicados, 0 referencias rotas). |
| **5. Escalamiento** | Gestor de Cambios / Auditoría y Riesgos | Holding Group | Interviene ante cambios no autorizados o desviaciones críticas (`JM-104-2021`, `RNF-01`). |

### 6.2 Verificación de Integridad Referencial (`Validación`) y Consulta CMS

La hoja **`Validación`** ejecuta controles automatizados con fórmulas (`CONTAR.SI` y `COINCIDIR`) sobre duplicados de `SER-`, `APP-`, `CI-` y `KB-` y sobre referencias cruzadas en todas las hojas de vínculos, alcanzando **0 hallazgos**:

![Evidencia — Hoja Validación con cero hallazgos](../evidencias/validacion-cero-hallazgos.png)

![Evidencia — Consulta CMS Panel A (SER-010)](../evidencias/consulta-cms-panel-A-SER-010.png)

### 6.3 Base de Conocimiento del SKMS (`KB-001` a `KB-008`)

El repositorio indexado cuenta con **8 artículos vigentes** (4 procedimientos operativos, 2 soluciones temporales y 2 lecciones aprendidas) enlazados a `Tarea-Parcial-2/kb/*.md` y vinculados mediante **21 registros** en `Vínculos SKMS`:
* **`KB-001`:** Degradación y *timeouts* en cierre de evento — restauración inmediata por escalado (`CAS-001`).
* **`KB-002`:** Saturación recurrente en cierres — causa raíz HPA y pre-escalado (`CAS-002`).
* **`KB-003`:** Actualización del adaptador financiero `INT-04` con el ERP de `v2.3.0` a `v2.4.0` (`CAS-003`).
* **`KB-004`:** Verificación de la CMDB tras un cambio de CI (`CAS-004`).
* **`KB-005`:** Verificación de sincronización horaria NTP UTC-6 en nodos EKS (`SER-003`, `RNF-13`).
* **`KB-006`:** Criterio de activación de respaldo y recuperación (`SER-002`, `RNF-09` RTO ≤ 4 h / RPO ≤ 1 h).
* **`KB-007`:** Soporte de acceso SSO/MFA y códigos de segundo factor (`SER-009`, `SER-013`).
* **`KB-008`:** Carga incremental a BI y reportes sin afectar la carga transaccional (`SER-008`).

---

<div style="page-break-after: always;"></div>

## 7. Evidencia de los Dos Escenarios de Demostración

### 7.1 Escenario A — Incidente durante el cierre de una licitación (`CAS-001` y `CAS-002`)

* **Situación:** Alerta de degradación y *timeouts* `P95 > [3 s]` (`RNF-11`) a `[12 min]` del cierre de `EVT-2026-0412` por pico de carga (`RNF-12`). Afecta **`SER-010`** (*Recepción de ofertas y subastas*), CI **`CI-006`** (*Svc Eventos*), guiado por **`KB-001`**.
* **Restauración inmediata (`CAS-001` — Incidentes):** se valida sincronización NTP UTC-6 (`RNF-13`, deriva `[≤ 1 s]`, sin requerir *restore* `RNF-09`), se escalan réplicas de `2` a `6` pods según `KB-001` y se mantiene el cierre estricto con acuse/hash (`RF-04.6`) cumpliendo `[99,9 %]` en ventana (`RNF-08`).
* **Investigación de causa raíz (`CAS-002` — Problemas, separada de la restauración):** causa raíz `[Supuesto]` en política HPA tardía (`[80 %]` / *cooldown* `[5 min]`); acción preventiva de pre-escalado `[30 min]` antes del cierre documentada como lección aprendida en **`KB-002`**.

![Escenario A — Impacto en CAS-001 (SER-010)](../evidencias/escenario-A-impacto-CAS-001.png)

![Escenario A — Verificación de impacto NTP en CAS-001](../evidencias/escenario-A-impacto-NTP-CAS-001.png)

![Escenario A — Investigación de causa raíz en CAS-002](../evidencias/escenario-A-problema-CAS-002.png)

---

<div style="page-break-after: always;"></div>

### 7.2 Escenario B — Cambio en la integración con el ERP (`CAS-003` y `CAS-004`)

* **Situación:** `RFC-2026-019` para actualizar el adaptador **`INT-04`** (`CI-015`) de **`[v2.3.0]` a `[v2.4.0]`** por nuevo campo fiscal/póliza. Servicio **`SER-011`** (*Intercambio con el ERP*), con impacto en emisión de OC (`P4`, `RF-04.15`) y facturas FEL conciliadas (`P6`, `RF-07.3`–`07.5`).
* **Aprobación, ventana y reversión (`CAS-003` — Habilitación del cambio):** aprobado por CAB el `[2026-12-15]`, ejecutado fuera de horario laboral y de eventos/subastas (`RNF-20`). Plan de reversión con imagen `[v2.3.0]` retenida y *rollback* si tasa de error `> [2 %]` en `[15 min]` sin pérdida (`RPO ≤ 1 h`, `RNF-09`).
* **Cierre de configuración y SKMS (`CAS-004`):** `CI-015` actualizado a `[v2.4.0]` con nueva fecha de verificación `[2026-12-16]`, artículo **`KB-003`** revisado y hoja `Validación` confirmada en **0 hallazgos**.

![Escenario B — Análisis de impacto CAS-003 (SER-011)](../evidencias/escenario-B-impacto-CAS-003.png)

![Escenario B — Registro de cambio CAS-003](../evidencias/escenario-B-cambio-CAS-003.png)

![Escenario B — Verificación CMDB post-cambio CAS-004](../evidencias/escenario-B-cmdb-post-CAS-004.png)

---

<div style="page-break-after: always;"></div>

## 8. Anexo — Registro Consolidado de Uso y Validación de IA

| Integrante | Herramienta | Prompts / Alcance principal | Validaciones y correcciones realizadas |
|---|---|---|---|
| **Roberto Calvillo (P1)** | Claude Code (Opus 5.5) | Plan de ejecución, 18 servicios (`SER-001`–`018`), 38 dependencias, script `generar_p1.py` y vista integrada de 4 capas. | Agregó `SER-014` (P1) faltante, reemplazó 33 marcadores `[SER-…]`, marcó `SER-012` como `Propuesto`, validó en LibreOffice las 13 tablas y apiló verticalmente las 4 capas en `vista-4-capas.png`. |
| **Susana González (P2)** | Gemini | Hoja `Prácticas ITIL` (8 prácticas), flujo entre empresas (`flujo-holding-itil.puml`/`.png`), glosario Holding, informe breve PDF y revisión cruzada. | Verificó las 8 prácticas obligatorias y `[corchetes]` en valores propuestos, confirmó `RNF-20` contra el RFP (pág. 16), evitó sobrescribir hojas de P1/P3 al sincronizar `origin/develop` y consolidó los 6 anexos y 8 evidencias. |
| **Pakal Rodriguez (P3)** | ChatGPT / Codex | Catálogo de aplicaciones (`APP-001`–`010`) y matriz `Servicio aplicación` (`RF-01`–`RF-08`). | Modeló el SRM como una aplicación con 8 módulos en la matriz (separando conciliación en SRM vs pago en ERP), resolvió marcadores `APP-` de P4 y marcó `INT-05/08/09` como deseables. |
| **Francisco Cetino (P4)** | Gemini | `Vínculos CMS` (26), `Vista impacto CMS` (Paneles A/B con 908 fórmulas), `Casos ITIL` (`CAS-001`–`004`) y 8 capturas de evidencia. | Preservó las 13 tablas de la plantilla, separó restauración (`CAS-001`) de causa raíz (`CAS-002`) y verificó la consulta dinámica de impacto con IDs reales. |
| **Kimberly Estupe (P5)** | Gemini | Propuesta de 8 clases de CI y 10 tipos de relación, `Elementos CI` (17), `Relaciones CI` (19), gobierno de CMDB y fórmulas de `Validación`. | Seleccionó las 4 clases y relaciones más precisas del SRM, validó la tabla de gobierno (aprueba/actualiza/verifica) y auditó 0 duplicados y 0 referencias rotas en `Validación`. |
| **Velveth Pérez (P6)** | Claude | Base de conocimiento SKMS: 8 artículos (`KB-001`–`008`), 21 vínculos en `Vínculos SKMS` y 8 archivos `.md` en `kb/`. | Corrigió `KB-006` contra `RF-04.5`/`RF-04.9` (sin excepciones post-cierre; solo ampliación previa autorizada), alineó propietarios con `Servicios`/`Casos ITIL`, eliminó comandos inventados y marcó entre `[corchetes]` los valores propuestos. |
