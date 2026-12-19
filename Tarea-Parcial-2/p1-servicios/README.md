# P1 — Catálogo de servicios y vista integrada de 4 capas (Roberto)

**Entregables:**

- Hojas `Servicios` (18 servicios) y `Dependencias servicios` (38 relaciones) en `../SKMS_CMS_Holding_SRM.xlsx`.
- Vista integrada de las cuatro capas: [`vista-4-capas.png`](vista-4-capas.png), con su `.svg` y su fuente `.dot`.

**Regenerar** (desde `Tarea-Parcial-2/`; necesita `openpyxl` y Graphviz):

```bash
python p1-servicios/generar_p1.py
```

El script se puede correr varias veces sin duplicar nada: vuelve a escribir las dos hojas de P1 y reemplaza los marcadores `[SER-…]`. Después revisa que no queden ID SER duplicados ni referencias `SER-` inexistentes en el libro. La vista lee `Vínculos CMS` del libro, así que se actualiza cuando P4 o P5 cambian sus CI.

## ID congelados (Fase 0)

| ID | Capa | Servicio | Marcador anterior (P4) |
|---|---|---|---|
| SER-001 | Plataforma tecnológica | Disponibilidad de la Plataforma SRM | `[SER-DISP-SRM]` |
| SER-002 | Plataforma tecnológica | Respaldo y restauración | `[SER-RESP-REST]` |
| SER-003 | Plataforma tecnológica | Sincronización horaria (NTP) | `[SER-NTP]` |
| SER-004 | Plataforma tecnológica | Monitoreo y bitácora de seguridad | `[SER-SEG-SIEM]` |
| SER-005 | Arquitectura de datos | Datos maestros de proveedores | `[SER-DAT-PROV]` |
| SER-006 | Arquitectura de datos | Catálogo de categorías | `[SER-DAT-CAT]` |
| SER-007 | Arquitectura de datos | Custodia documental e hilo documental | `[SER-DAT-DOC]` |
| SER-008 | Arquitectura de datos | Reportería y exportación de datos a BI | `[SER-DAT-BI]` |
| SER-009 | Arquitectura de aplicaciones | Autenticación y acceso (SSO/MFA) | `[SER-APP-AUTH]` |
| SER-010 | Arquitectura de aplicaciones | Recepción de ofertas y subastas | `[SER-REC-OFERTAS]` |
| SER-011 | Arquitectura de aplicaciones | Intercambio con el ERP | `[SER-INT-ERP]` |
| SER-012 | Arquitectura de aplicaciones | Validación fiscal NIT/FEL | `[SER-VAL-FEL]` |
| SER-013 | Arquitectura de aplicaciones | Notificaciones (correo y SMS) | `[SER-NOTIF]` |
| SER-014 | Arquitectura de negocio | Habilitación de proveedores (P1) | *(nuevo)* |
| SER-015 | Arquitectura de negocio | Abastecimiento por eventos y adjudicación (P2+P3) | `[SER-ADJ-EVENTOS]` |
| SER-016 | Arquitectura de negocio | Emisión de órdenes de compra (P4) | `[SER-NEG-OC]` |
| SER-017 | Arquitectura de negocio | Recepción en bodega (P5) | `[SER-NEG-BOD]` |
| SER-018 | Arquitectura de negocio | Conciliación de facturas (P6) | `[SER-CONC-FACT]` |

**Para el resto del equipo:**

- **P3:** en `Servicio aplicación`, usar estos ID.
- **P6:** en `Vínculos SKMS`, usar estos ID.
- **P4:** los escenarios usan SER-010 (incidente en el cierre) y SER-011 (cambio en el ERP).

## Supuestos (para el informe)

- **Proveedor y dueño:** el proveedor de todos los servicios es Empresa Tecnológica, S.A. En los servicios de negocio, el dueño funcional es el jefe del área de Empresa de Negocio, S.A., y el dueño del servicio está en Empresa Tecnológica.
- **Horario de soporte:** L-V 08:00–17:00 UTC-6, con guardia 24x7 en ventanas de eventos. Es un `[Supuesto]`; el RFP solo fija la disponibilidad (RNF-08).
- **Metas:** las que el RFP no fija van entre `[corchetes]`. Las que sí fija son RNF-08 (99,5 % / 99,9 %), RNF-09 (RTO ≤ 4 h / RPO ≤ 1 h), RNF-10 (prueba de restauración semestral), RNF-11 (P95 < 3 s) y RNF-06 (retención de 5 años).
- **SER-010:** agrupa RF-04 y RF-05 porque comparten el servicio de eventos, el broker y el reloj NTP.
- **SER-012:** queda como `Propuesto`, porque INT-08 (SAT) es *Deseable* en el RFP.
- **Tipos de dependencia:** el sentido de cada tipo está documentado debajo de la tabla de `Dependencias servicios`.
  - *Depende de:* si B falla, el impacto llega a A.
  - *Recibe entrada de:* B le entrega a A un resultado dentro del ciclo P1→P6.
  - *Es protegido por:* B respalda o vigila a A.
