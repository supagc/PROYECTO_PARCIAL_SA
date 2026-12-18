# Glosario

> Complementa [Tarea-Parcial-1/glosario.md](../Tarea-Parcial-1/glosario.md). Todos los módulos (`RF-01`–`RF-08`), procesos (`P1`–`P6`), integraciones (`INT-01`–`INT-09`) y `RNF-01`–`RNF-20` conservan exactamente los mismos nombres de la Fase 1.

---

## 1. Mapeo organizacional (Fase 1 → Holding Group)

| Concepto en Fase 1 (`La Organización, S.A.`) | Entidad en Tarea Parcial 2 (`Holding Group`) | Rol en la gestión de servicios |
|---|---|---|
| Área de TI / operación de la `Plataforma SRM` | **Empresa Tecnológica, S.A.** | Proveedor interno de servicios de TI; opera, soporta y es dueña técnica de los elementos de configuración (CI). |
| Compras, Bodega, Finanzas, Área solicitante | **Empresa de Negocio, S.A.** | Consumidor del servicio; dirige el abastecimiento y es dueña funcional de servicios, datos y procesos. |
| `Proveedor` (carril BPMN) | **Proveedor comercial** | Usuario externo que interactúa a través del Portal SRM. |
| ERP, SAT, Google, Entra ID, SIEM, AWS, Firma | **Terceros / Sistemas externos** | Entidades externas o del holding hacia las que se realiza escalamiento ante fallos o cambios en sus integraciones (`INT-xx`). |

---

## 2. Roles de Gestión de Servicios ITIL (Holding Group)

| Rol ITIL | Empresa | Responsabilidad principal |
|---|---|---|
| **Dueño del Servicio** | Empresa Tecnológica, S.A. | Responsable de punta a punta de la entrega, catálogo (`SER-`), SLA y mejora continua del servicio. |
| **Dueño Funcional** | Empresa de Negocio, S.A. | Define necesidades de negocio, prioridades de abastecimiento y aprueba cambios con impacto operativo. |
| **Mesa de Servicio (N1)** | Empresa Tecnológica, S.A. | Punto único de contacto (SPOC); registra `CAS-`, clasifica, resuelve en primer nivel y coordina escalamientos. |
| **Soporte Técnico / Operaciones (N2/N3)** | Empresa Tecnológica, S.A. | Diagnóstico especializado, restauración de incidentes complejos, ejecución de cambios y contacto con terceros. |
| **Gestor de Niveles de Servicio** | Empresa Tecnológica, S.A. | Monitorea SLA/OLA (`RNF-08`, `RNF-09`, `RNF-11`), emite reportes mensuales y coordina planes de acción. |
| **Gestor de Problemas** | Empresa Tecnológica, S.A. | Lidera análisis de causa raíz (RCA), gestiona errores conocidos y coordina soluciones permanentes. |
| **Gestor de Cambios / CAB** | Empresa Tecnológica, S.A. *(con representante de Negocio)* | Evalúa impacto, riesgo y plan de reversión; autoriza cambios en ventanas permitidas (`RNF-20`). |
| **Gestor de Configuración** | Empresa Tecnológica, S.A. | Mantiene integridad de la CMDB/CMS; **verifica** actualizaciones de CI y ejecuta la hoja `Validación`. |
| **Gestor de Conocimiento** | Empresa Tecnológica, S.A. | Administra el repositorio SKMS (`KB-`), vigencia, revisión periódica e indexación por servicio/CI/palabra clave. |

---

## 3. Convención de Identificadores y Marcado de Datos

| Prefijo | Rango reservado | Hoja(s) principal(es) | Responsable |
|---|---|---|---|
| `SER-` | `SER-001` … `SER-030` | `Servicios`, `Dependencias servicios` | P1 (Roberto) |
| `APP-` | `APP-001` … `APP-015` | `Aplicaciones`, `Servicio aplicación` | P3 (Pakal) |
| `CI-` | `CI-001` … `CI-040` | `Elementos CI`, `Relaciones CI` | P5 (Kimberly) |
| `KB-` | `KB-001` … `KB-015` | `Conocimiento SKMS`, `Vínculos SKMS` | P6 (Velveth) |
| `CAS-` | `CAS-001` … `CAS-020` | `Casos ITIL` | P4 (Francisco) |

* **`[corchetes]`:** valores numéricos o plazos propuestos (del RFP entre corchetes o estimados por el equipo, ej. `[99,9 %]`, `[≤ 30 min]`).
* **`Pendiente` / `Supuesto`:** datos no especificados en el RFP (ej. volúmenes de usuarios/eventos o nombres de versiones).
