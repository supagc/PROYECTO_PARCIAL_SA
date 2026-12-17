# Actividad 1 (Secciones 1.1 Estrategia/Motivación, 1.2 Objetivos y 1.3 Migración)

> **Autoría:** Susana — Para integrar a la memoria general de Actividad 1 junto con Roberto.  
> **Vistas asociadas:** `01-estrategia-motivacion.png` y `07-plan-migracion.png` (modelo fuente en `srm-motivacion-migracion.exchange.xml`, importado al `.archimate` maestro).

---

## 1. Estrategia y Motivación (Sección 1.1)

La arquitectura empresarial de **La Organización, S.A.** responde a tres *drivers* clave de su operación de *e-commerce* tipo Amazon: (1) **eficiencia y reducción de costos de abastecimiento**, (2) **continuidad de surtido en el marketplace** y (3) **cumplimiento normativo y transparencia** (Resolución JM-104-2021 y Régimen FEL de la SAT). El diagnóstico actual (*Assessment*) evidencia que gestionar proveedores en hojas de cálculo y un gestor documental interno provoca duplicidad de registros, demoras en aprobaciones, falta de trazabilidad de versiones de ofertas y riesgo de facturas duplicadas.

Para cerrar estas brechas, se definen dos **cursos de acción** estratégicos:
1. **Adoptar la Plataforma SRM integrada al ecosistema e-commerce y ERP (`INT-04`)**, reemplazando el esquema manual y cubriendo el ciclo completo desde el alta hasta la conciliación documental.
2. **Habilitar analítica autoservicio e integración continua con BI/DWH (`INT-06`)**, eliminando la dependencia de desarrollos del proveedor de software.

Estos cursos de acción se materializan mediante cuatro **capacidades de negocio** habilitadas por la plataforma (`Gestión de Proveedores y Categorías`, `Abastecimiento Competitivo`, `Control de Bodegas, Documentos y Conciliación` y `Seguridad, Auditoría y Reportería`), respaldadas por tres **recursos** clave (presupuesto TCO a 5 años, equipo multidisciplinario e infraestructura Cloud HA multi-zona) y restringidas por los requisitos no funcionales críticos (`RNF-01`, `RNF-02`, `RNF-06`, `RNF-08`, `RNF-09` y `RNF-13`).

---

## 2. Objetivos Estratégicos e Indicadores Medibles (Sección 1.2)

Se establecieron **cinco objetivos estratégicos** (superando el mínimo de cuatro requerido), cada uno vinculado a un resultado (*Outcome*), indicador medible (KPI) y módulos del SRM:

| ID | Objetivo estratégico | Indicador medible (KPI) | Meta | Módulos / RNF habilitadores |
|---|---|---|---|---|
| **OE-1** | Reducir el tiempo de ciclo de abastecimiento (solicitud → recepción) | Días hábiles promedio desde creación del evento hasta recepción en bodega | **-35 %** en 12 meses (≤ 10 días hábiles) | `RF-04`, `RF-06`, `RNF-08`, `RNF-13` |
| **OE-2** | Garantizar la integridad y vigencia del padrón de proveedores | % de proveedores activos con expediente completo, vigente y aprobado | **100 %** (0 participantes con documentos vencidos) | `RF-02` (`RF-02.6`, `RF-02.9`), `RF-01` |
| **OE-3** | Aumentar la disponibilidad de producto en bodegas para el marketplace | % de SKUs críticos con existencias sobre punto de reorden | **≥ 98 %** (quiebres de stock < 2 %) | `RF-03`, `RF-06` (`RF-06.8`, `RF-06.9`) |
| **OE-4** | Eliminar riesgos fiscales y errores en facturación de compras | % de facturas procesadas con conciliación a tres vías y sin duplicados FEL | **100 %** conciliadas y trazables en SIEM | `RF-07` (`RF-07.3`, `RF-07.4`), `RNF-06` |
| **OE-5** | Incrementar el ahorro directo en adquisiciones estratégicas | % de ahorro real adjudicado frente al precio de referencia histórico | **≥ 8 %** anual en categorías licitadas | `RF-04`, `RF-05` (subastas), `RF-08` |

---

## 3. Plan de Secuenciación y Migración (Sección 1.3)

La transición desde la situación actual hasta la arquitectura objetivo se estructura en **4 *plateaus*** a lo largo de **24 semanas (~6 meses)**, incorporando explícitamente el proyecto de **Implantación de la Plataforma SRM** y los requerimientos de implementación del RFP (`RI-01` a `RI-12`):

* **Plateau 0 — Arquitectura Actual (*Baseline*):** Proveedores administrados en hojas de cálculo y gestor documental interno; compras manuales sin reloj único ni integración con ERP/SIEM.
* **Plateau 1 — Transición 1 (Mes 2):** Plataforma SRM desplegada en su núcleo de acceso seguro (`RF-01`), Portal de proveedores (`RF-02`) y Gestión de categorías (`RF-03`), con base histórica depurada y migrada sin duplicados (`RI-04`, `RI-05`).
* **Plateau 2 — Transición 2 (Mes 4):** Operación del ciclo transaccional completo: Eventos con cierre NTP (`RF-04`), Subastas en tiempo real (`RF-05`), Operaciones y bodegas en 8 niveles (`RF-06`), Hilo documental y conciliación FEL (`RF-07`), más las 9 integraciones API (`INT-01`–`INT-09`).
* **Plateau 3 — Arquitectura Objetivo (Mes 6):** Plataforma SRM en producción estable con Reportería autoservicio y BI (`RF-08`), pruebas de carga/seguridad certificadas (`RI-06`), usuarios y proveedores capacitados (`RI-07`, `RI-08`) y soporte 7x24 activo (`RI-11`).

### Paquetes de Trabajo (*Work Packages*), Dependencias y Entregables

| WP | Nombre del paquete de trabajo | Plateau destino | Duración estimada | Dependencias | Entregables principales | Ref. RFP |
|---|---|---|---|---|---|---|
| **WP-1** | Descubrimiento, arquitectura, seguridad y ambientes | Plateau 1 | 4 semanas | Inicio | Plan maestro, diseño técnico, ambientes Dev/QA/Prod (`RNF-17`) | `RI-01`–`RI-03` |
| **WP-2** | **Implantación SRM Core** (`RF-01`, `RF-02`, `RF-03`) y migración de datos | Plateau 1 | 6 semanas | `WP-1` | Portal activo, SSO/MFA, padrón de proveedores, catálogo y existencias migradas | `RI-04`, `RI-05` |
| **WP-3** | **Implantación SRM Transaccional** (`RF-04`, `RF-05`, `RF-06`, `RF-07`) | Plateau 2 | 6 semanas | `WP-2` | Eventos NTP, subastas WebSocket, bodegas 8 niveles y conciliación 3 vías FEL | `RF-04`–`RF-07` |
| **WP-4** | Integraciones API con ecosistema (`INT-01` a `INT-09`) | Plateau 2 | 4 semanas *(paralelo a WP-3)* | `WP-2` | Conectores OpenAPI/OAuth 2.0 con AD, Google, ERP, SIEM, BI, SAT y Firma | `INT-01`–`INT-09` |
| **WP-5** | Reportería BI (`RF-08`), pruebas UAT, carga al cierre y *pentest* | Plateau 3 | 4 semanas | `WP-3`, `WP-4` | 6 reportes base + autoservicio BI, acta UAT, informe de carga y penetración | `RI-06`, `RNF-03`, `RNF-12` |
| **WP-6** | Capacitación por rol, *onboarding* de proveedores, salida y estabilización | Plateau 3 | 4 semanas | `WP-5` | Materiales por rol, guías/videos a proveedores, puesta en marcha y soporte 7x24 | `RI-07`–`RI-11` |

### Trazabilidad entre Capas (Resumen P2 → P1)
Cada capacidad estratégica de la Vista de Motivación traza directamente hacia los procesos de negocio (`P1`–`P6`) modelados por Roberto en la Capa de Negocio, los 8 módulos de la `Plataforma SRM` en la Capa de Aplicación, las entidades conceptuales (`Proveedor`, `Evento`, `Oferta`, `OC`, `Factura`, `Ubicación`) en la Capa de Datos y los nodos Cloud HA multi-zona en la Capa de Tecnología (alineados con la Vista Física 4+1 de Kimberly).
