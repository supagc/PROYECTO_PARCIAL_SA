# Actividad 2 — Cadena de Valor (Modelo de Porter)

## 1. Propósito y ubicación del SRM en La Organización, S.A.

La cadena de valor de la Organización, S.A. modela cómo su operación de *e-commerce* tipo Amazon transforma el abastecimiento de proveedores en entregas confiables y rentables para el cliente final. La Plataforma SRM se ubica como habilitador central en la actividad de soporte de Abastecimiento y relación con proveedores (`RF-02`, `RF-03`, `RF-04`, `RF-05`, `RF-07`) y se extiende de forma directa sobre las actividades primarias de Logística de entrada y Operaciones y bodegas (`RF-06`, `RF-07`). De manera transversal, aporta seguridad y gobierno de identidades en **Tecnología y desarrollo** (`RF-01`, `RF-08`) y control financiero/auditoría en **Infraestructura de la empresa** (`RF-07`, `RF-08`), mientras la contabilización y el pago continúan en el Sistema Financiero (`ERP`, `INT-04`).

> **Diagrama:** Ver [cadena-valor-srm.puml](cadena-valor-srm.puml) / `cadena-valor-srm.png`.

---

## 2. Actividades de la Cadena de Valor, Procesos Clave y Sistemas Habilitadores

| Tipo | Actividad | Propósito | Procesos clave que contiene | Capacidad / Sistema habilitador | Cobertura SRM |
|---|---|---|---|---|---|
| **Soporte** | **Infraestructura de la empresa** | Gobierno corporativo, finanzas, cumplimiento regulatorio (JM-104-2021) y auditoría. | Contabilización y pago, conciliación documental a tres vías, auditoría y analítica ejecutiva. | `Sistema Financiero (ERP)` (`INT-04`), `SIEM` (`INT-07`), `Almacén de datos y BI` (`INT-06`), `Plataforma SRM`. | **Parcial:** `RF-07` (conciliación FEL), `RF-08` (reportería). |
| **Soporte** | **Gestión del talento humano** | Atraer, capacitar y administrar el personal interno y sus accesos organizacionales. | Reclutamiento, capacitación por rol, altas/bajas de colaboradores. | Sistema RRHH, `Active Directory / Entra ID` (`INT-01`). | **Indirecta:** provisión de roles internos (`RF-01.9`). |
| **Soporte** | **Tecnología y desarrollo** | Operar y evolucionar la plataforma digital con alta disponibilidad, seguridad y trazabilidad. | Gestión de identidades (SSO/MFA/RBAC), integraciones API/webhooks, operación cloud HA (99,9 %) y BI. | Infraestructura Cloud, `Plataforma SRM`, `Tienda en línea`, `API Gateway`, `BI/DWH`. | **Transversal:** `RF-01` (acceso seguro), `RF-08` (capa semántica/API). |
| **Soporte** | **Abastecimiento y relación con proveedores** | Asegurar proveedores confiables, precios competitivos y contratación transparente. | Alta y aprobación de proveedores, gestión de categorías, eventos RFI/RFQ/RFP, subastas, adjudicación y emisión de OC/contratos. | **`Plataforma SRM`**, `BPM` (`INT-05`), `Firma electrónica` (`INT-09`), `SAT` (`INT-08`). | **CORE:** `RF-02`, `RF-03`, `RF-04`, `RF-05`, `RF-07`. |
| **Primaria** | **Logística de entrada** | Recibir, verificar y registrar físicamente los bienes adquiridos contra orden de compra. | Recepción contra OC, entregas parciales, registro de diferencias, validación de ubicación por tamaño, documento de entrega. | **`Plataforma SRM`** (`RF-06`, `RF-07`), dispositivos móviles/códigos QR (`RF-06.11`). | **CORE:** `RF-06` (recepción), `RF-07` (entrega a bodega). |
| **Primaria** | **Operaciones y bodegas** | Resguardar inventario con exactitud física y disponibilidad continua para la venta. | Ubicación en jerarquía de 8 niveles, control de existencias/kardex, conteos cíclicos, valuación, semáforo de stock y reorden. | **`Plataforma SRM`** (`RF-06`, `RF-03`), `WMS` (gestión de almacenes). | **CORE:** `RF-06` (bodegas/kardex), `RF-03` (catálogo y tamaños). |
| **Primaria** | **Logística de salida y entrega** | Preparar pedidos del *marketplace* y entregarlos a tiempo al cliente final. | *Picking*, *packing*, despacho y distribución última milla. | `WMS`, sistemas de paquetería/transporte. | Fuera de SRM (consume existencias confiables). |
| **Primaria** | **Marketing y ventas** | Atraer compradores, exhibir el catálogo y concretar ventas en línea. | Publicación de catálogo, precios, promociones, carrito y cobro. | `Tienda en línea (Marketplace)`, `Pasarela de pagos`. | Fuera de SRM (usa catálogo y disponibilidad). |
| **Primaria** | **Servicio al cliente** | Garantizar satisfacción postventa y resolución ágil de incidencias. | Atención de consultas, devoluciones, garantías y seguimiento de entregas. | `CRM`, mesa de ayuda. | Fuera de SRM. |

---

## 3. Generación de Margen y Ventaja Competitiva por el SRM

1. **Reducción directa del costo de adquisición:** La competencia transparente en eventos (`RF-04`) y los 9 tipos de subastas configurables con *anti-sniping* (`RF-05`) reducen el precio unitario frente al precio de referencia, ampliando el margen bruto del *e-commerce*.
2. **Disponibilidad continua de inventario (menos ventas perdidas):** El catálogo jerárquico (`RF-03`) conectado al semáforo de stock y alertas automáticas de reorden (`RF-06.8`, `RF-06.9`) evita quiebres de inventario en productos de alta rotación.
3. **Mitigación de riesgos operativos y fiscales:** El expediente único vigente (`RF-02.6`), el reloj único NTP en cierres (`RNF-13`), la detección de facturas FEL duplicadas (`RF-07.4`) y la conciliación a tres vías (`RF-07.3`) eliminan fraudes, sobrecobros y reprocesos manuales.
4. **Agilidad estratégica basada en datos:** La reportería autoservicio y la extracción hacia BI (`RF-08`) permiten medir ahorro real, tiempos de ciclo y desempeño de proveedores sin depender de desarrollos de terceros.

---

## 4. Relación entre la Cadena de Valor y los Procesos BPMN (Actividad 3)

| Actividad de la Cadena de Valor | Tipo | Proceso BPMN (Actividad 3) | Requerimientos RFP | Aporte principal al flujo de valor |
|---|---|---|---|---|
| **Abastecimiento y relación con proveedores** | Soporte | **P1.** `Inscripción de proveedores` | `RF-02.1` – `RF-02.10` | Garantiza que solo proveedores verificados y aprobados participen en compras. |
| **Abastecimiento y relación con proveedores** | Soporte | **P2.** `Publicación de eventos` | `RF-04.1` – `RF-04.4`, `RF-04.14` | Estandariza solicitudes (RFI/RFQ/RFP), aprobación por monto (DMN) y apertura automática. |
| **Abastecimiento y relación con proveedores** | Soporte | **P3.** `Adjudicación de eventos` | `RF-04.5` – `RF-04.13` | Asegura cierre estricto (NTP), cuadro comparativo objetivo y adjudicación auditable. |
| **Abastecimiento y relación con proveedores** | Soporte | **P4.** `Emisión de órdenes de compra` | `RF-04.15`, `RF-07.6` | Formaliza el compromiso de compra con aprobación por monto (DMN) y firma. |
| **Logística de entrada** *(impacta Operaciones y bodegas)* | Primaria | **P5.** `Recepción de productos en bodega` | `RF-06.4` – `RF-06.6` | Verifica entregas contra OC, sugiere ubicación por tamaño y actualiza existencias/kardex. |
| **Infraestructura de la empresa** *(cierre documental de Abastecimiento)* | Soporte | **P6.** `Recepción de facturas` | `RF-07.3` – `RF-07.5` | Valida factura FEL sin duplicados y ejecuta conciliación a tres vías antes de pasar al ERP (`INT-04`). |
