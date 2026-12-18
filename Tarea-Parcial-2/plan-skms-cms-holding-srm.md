# Plan de Ejecución — Tarea Parcial 2: Gestión de servicios de TI en un holding (SKMS / CMS · SRM)

> Generado a partir de: `tarea.md`, `Tarea_SKMS_CMS_Holding_SRM.pdf` y `Plantilla_SKMS_CMS_Holding_SRM.xlsx` · Modalidad: grupo de 6 · Base reutilizada: todo `Tarea-Parcial-1/` (Fase 1 del SRM)

---

## 1. Resumen

En la Fase 1 **modelamos** el SRM (ArchiMate, cadena de valor, BPMN, 4+1 y estilos). En esta tarea lo **operamos como servicio de TI**. El escenario es un holding con dos empresas: **Empresa Tecnológica, S.A.** (proveedor de TI, que opera y da soporte al SRM) y **Empresa de Negocio, S.A.** (consumidor, que dirige el abastecimiento). Los proveedores comerciales son usuarios externos del portal.

Hay que entregar un libro de Excel, basado en la plantilla, que funcione como un pequeño sistema de gestión de servicios con cinco partes:

1. **Catálogo de servicios** organizado en cuatro capas.
2. **Catálogo de aplicaciones**.
3. **CMDB/CMS**, con los CI, sus dependencias y una vista de impacto.
4. **Base de conocimiento (SKMS)**.
5. **Prácticas ITIL**, demostradas con dos casos: un incidente al cierre de una licitación y un cambio en la integración con el ERP.

Todo debe poder rastrearse hasta RF-01…RF-08, RNF e INT del RFP.

**Cambio de caso respecto de la Fase 1:** en la Fase 1 la empresa era `La Organización, S.A.`; ahora se divide en dos. Supuesto del equipo, que se escribe en el informe:

| Fase 1 | Tarea 2 |
|---|---|
| Área de TI / operación de la `Plataforma SRM` | **Empresa Tecnológica, S.A.** (proveedor de servicios, dueña técnica de los CI) |
| Compras, Bodega, Finanzas, Área solicitante | **Empresa de Negocio, S.A.** (consumidor, dueña funcional) |
| `Proveedor` (carril BPMN) | Proveedor comercial, usuario externo del portal |
| ERP, SAT, Google, Entra ID, SIEM… | Terceros o sistemas del holding a los que se **escala** |

## 2. Ponderación (100 pts) y qué pesa más

| Criterio | Pts | Hojas de la plantilla | Responsable principal |
|---|---|---|---|
| Catálogo de servicios | **25** | `Servicios`, `Dependencias servicios` | P1 |
| Catálogo de aplicaciones | 15 | `Aplicaciones`, `Servicio aplicación` | P3 |
| CMDB y CMS | **25** | `Elementos CI`, `Relaciones CI` (P5) · `Vínculos CMS`, `Vista impacto CMS` (P4) · `Validación` (P5) | P5 + P4 |
| SKMS | 15 | `Conocimiento SKMS`, `Vínculos SKMS` | P6 |
| ITIL y demostración | 20 | `Prácticas ITIL` (P2), `Casos ITIL` (P4) | P2 + P4 |
| Entrega | — | Vista integrada de 4 capas, informe breve, anexo IA | P1 (vista), P2 (informe) |

**Reparto por persona.** Se mantiene la numeración de la Fase 1 y la afinidad con lo que cada quien ya hizo:

| Persona | Integrante | Rol en la Tarea 2 | Por qué |
|---|---|---|---|
| **P1** | Roberto | Catálogo de servicios + vista integrada de 4 capas | Hizo ArchiMate (capas Negocio/Aplicación/Datos/Tecnología) |
| **P2** | Susana | Coordinación, prácticas ITIL, flujo entre empresas, informe y anexo IA | Coordinó e integró la Fase 1 |
| **P3** | Pakal | Catálogo de aplicaciones + matriz RF-01…RF-08 | Conoce los procesos P1–P3 y sus RF |
| **P4** | Francisco | CMS (vínculos y vista de impacto) + demostración de los 2 escenarios | Hizo la evidencia de ejecución en Camunda |
| **P5** | Kimberly | CMDB (CI, relaciones, gobierno) + hoja de validación | Hizo la vista física 4+1, de donde salen los CI |
| **P6** | Velveth | Base de conocimiento SKMS | Escribió los análisis de riesgos y decisiones por estilo; de ahí salen las lecciones aprendidas |

## 3. Reglas del equipo (heredadas de la Fase 1)

- **`Tarea-Parcial-1/glosario.md` es obligatorio.** Los módulos, procesos (P1–P6), integraciones (INT-01…09) y RNF deben aparecer con el mismo nombre en el Excel.
- **Un solo libro maestro**: `Tarea-Parcial-2/SKMS_CMS_Holding_SRM.xlsx`, copia de la plantilla. Cada persona edita **solo sus hojas**. Para evitar sobrescrituras, se trabaja sobre un único archivo compartido (Drive/OneDrive) y se sube al repo al cerrar cada fase.
- **Rangos de ID reservados**, para que no haya duplicados:

| Prefijo | Formato | Dueño |
|---|---|---|
| `SER-` | SER-001…SER-030 | P1 |
| `APP-` | APP-001…APP-015 | P3 |
| `CI-` | CI-001…CI-040 | P5 |
| `KB-` | KB-001…KB-015 | P6 |
| `CAS-` | CAS-001…CAS-020 | P4 |

- **Marcado de datos** (lo exige el enunciado): los valores propuestos van entre `[corchetes]`, p. ej. `[≤ 1 s]` si el RFP no fija el número. Lo que no está especificado se marca **`Pendiente`** o **`Supuesto`**. Las decisiones que vienen del RFP llevan su referencia `RF-xx`, `RNF-xx` o `INT-xx`.
- **Datos ficticios** en los casos (fechas, números de evento, versiones), pero consistentes entre hojas.
- **Anexo IA**: cada quien crea `Tarea-Parcial-2/anexo-ia/<nombre>-p<N>.md` (mismo formato que `Tarea-Parcial-1/anexo-ia/`) con sus prompts y lo que corrigió.

## 4. Material de la Fase 1 que se reutiliza

| Necesidad de la Tarea 2 | Fuente en `Tarea-Parcial-1/` |
|---|---|
| Módulos RF-01…RF-08, INT-01…09, RNF-01…20 | `glosario.md` |
| Ciclo «alta de proveedor → conciliación de factura» | `actividad-3-bpmn-camunda/` (P1…P6 y `descripciones-procesos.md`) |
| Capas Negocio, Aplicación, Datos y Tecnología | `actividad-1-archimate/` (modelo maestro y vista integrada) |
| CI técnicos (API Gateway, servicios NestJS, PostgreSQL RDS Multi-AZ, S3/MinIO, broker Redis/RabbitMQ, NTP, EKS) | `actividad-4-arquitectura-4mas1/README.md` (vistas física y de desarrollo) |
| Matriz requisito ↔ componente | `actividad-4-arquitectura-4mas1/Trazabilidad.csv` |
| Estilo elegido: microservicios + hexagonal en el núcleo | `actividad-5-estilos-arquitectonicos/` (§7, recomendación) |
| Proceso de valor de abastecimiento | `actividad-2-cadena-valor/` |
| Formato del informe y del anexo IA | `informe/Informe-SRM-Fase1.md`, `anexo-ia/` |

> ⚠️ **Pendiente:** ni el **RFP completo** ni el material de **Service Management** están en el repo, y en `contexto/` no hay clases de ITIL. P2 debe subirlos en la Fase 0 para que las referencias no se inventen.

---

## 5. Fases

### Fase 0 — Arranque y acuerdos

**Objetivo:** que las 6 personas usen los mismos ID, roles y supuestos antes de llenar hojas.

- [ ] **P2:** Crear el libro maestro a partir de la plantilla y compartir el enlace.
- [ ] **P2:** Subir a `Tarea-Parcial-2/fuentes/` el RFP, el PDF de la Fase 1 y el material de Service Management.
- [ ] **P2:** Agregar al glosario la sección «Holding Group» con el mapeo de la tabla del §1 y los roles de servicio (dueño del servicio, gestor de cambios, gestor de configuración, mesa de servicio, gestor de conocimiento).
- [ ] **P2:** Crear el esqueleto del informe (portada, reparto, supuestos y secciones vacías por escenario).
- [x] **P1:** Proponer la **lista corta de servicios** (ID + nombre + capa), que va al pizarrón común porque todos la referencian. Ver el borrador en el §6.
- [x] **P3:** Proponer la lista de aplicaciones (ID + nombre).
- [ ] **P5:** Proponer las clases de CI y el **diccionario de tipos de relación**. Ver el borrador en el §6.
- [ ] **Todos:** Revisar y congelar las tres listas. Desde este punto, nadie renombra un ID sin avisar en el grupo.

### Fase 1 — Catálogos (servicios y aplicaciones)

**Por qué va primero:** la CMDB, el SKMS y los casos ITIL apuntan a `SER-` y `APP-`. Si estos cambian después, se rompen todos los vínculos.

- **P1 — Catálogo de servicios (25 pts)**
  - [x] Llenar `Servicios` con **≥12 servicios, ≥3 por capa** (meta: 16–18), con las 15 columnas completas.
  - [x] Escribir para cada servicio una **métrica y un objetivo medibles**, más su ventana de medición. Ejemplos: disponibilidad mensual ≥ 99,5 % y ≥ 99,9 % en ventana de evento (RNF-08), RTO ≤ 4 h / RPO ≤ 1 h (RNF-09), P95 < 3 s (RNF-11) y deriva del reloj `[≤ 1 s]` (RNF-13, valor propuesto).
  - [x] Cubrir el ciclo completo P1→P6: alta de proveedor → evento → adjudicación → OC → recepción → conciliación de factura.
  - [x] Llenar `Dependencias servicios` (negocio → aplicación → datos → plataforma) con su justificación.
  - [x] Justificar los casos en que un servicio agrupa varios módulos (p. ej. RF-04 + RF-05 en «Recepción de ofertas y subastas»).
- **P3 — Catálogo de aplicaciones (15 pts)** · Completado en el [libro maestro](SKMS_CMS_Holding_SRM.xlsx). Incluye APP-001 a APP-010 y 47 vínculos con los códigos SER de P1. Se actualizaron los marcadores APP de P4. [Anexo IA de P3](anexo-ia/pakal-p3.md).
  - [x] Llenar `Aplicaciones` con **≥6 registros** (meta: 9–10): SRM y aplicaciones internas y externas. Los **módulos RF no son aplicaciones**; van en la matriz.
  - [x] Registrar para cada una: propietario funcional (Empresa de Negocio), responsable técnico (Empresa Tecnológica o un tercero), estado, ambientes (prod / pruebas / capacitación, RNF-17), datos gestionados e interfaces (INT-xx).
  - [x] Llenar `Servicio aplicación`: una **matriz RF-01…RF-08 × servicio × aplicación** en la que cada módulo aparezca al menos una vez.
  - [x] Cruzar la matriz con `Trazabilidad.csv` de la Fase 1 para que no haya contradicciones.
- **P2:** [ ] Revisar que los nombres de servicios y aplicaciones coincidan con el glosario y con los carriles BPMN.

### Fase 2 — CMDB y CMS

- **P5 — CMDB**
  - [ ] Llenar `Elementos CI` con **≥16 CI de ≥4 clases** (meta: 20–24), sacados de la vista física 4+1. Cada CI lleva versión o configuración, ambiente, estado, responsable, criticidad, fecha de verificación y referencia RFP.
  - [ ] Llenar `Relaciones CI` con **≥15 relaciones dirigidas y tipificadas** (meta: 20+) y su justificación.
  - [ ] Documentar el **sentido de cada tipo de relación** en una tabla corta, dentro de la misma hoja o en `Instrucciones`.
  - [ ] Redactar el **gobierno de la CMDB**: quién **aprueba** el cambio (gestor de cambios o CAB de Empresa Tecnológica), quién **actualiza** el CI (responsable técnico) y quién **verifica** después del cambio (gestor de configuración, que cambia la fecha de verificación).
  - [ ] Llenar `Validación` con los controles de **ID duplicados** (`=CONTAR.SI(...)>1`) y **referencias inexistentes** (`=SI.ERROR(COINCIDIR(...);"NO EXISTE")`) para SER, APP, CI y KB en todas las hojas de vínculos. Registrar resultado, evidencia y corrección aplicada.
- **P4 — CMS**
  - [ ] Llenar `Vínculos CMS`: servicio ↔ aplicación ↔ CI, con la función del CI y la fuente de verificación.
  - [ ] Construir `Vista impacto CMS` de modo que, al elegir un `ID servicio`, devuelva sus aplicaciones, CI y dependencias. Se arma con fórmulas (`FILTRAR`/`BUSCARX`) o una tabla dinámica, **reproducible** y con captura.
  - [ ] Probar la vista con 2 servicios críticos y guardar capturas en `Tarea-Parcial-2/evidencias/`.

### Fase 3 — SKMS y prácticas ITIL

- **P6 — Base de conocimiento (15 pts)**
  - [ ] Llenar `Conocimiento SKMS` con **≥6 artículos** (meta: 8). Debe haber al menos uno de cada tipo: procedimiento operativo, solución temporal y lección aprendida.
  - [ ] Asegurar que **existan** los artículos que piden los escenarios: «Respuesta a degradación en el cierre de evento» (incidente) y «Despliegue y reversión del adaptador ERP» (cambio).
  - [ ] Llenar `Vínculos SKMS` (artículo ↔ servicio ↔ CI) y las **palabras clave**, para que se pueda buscar por servicio, CI o término con el autofiltro y una celda de búsqueda.
  - [ ] Si un artículo es largo, enlazar un `.md` en `Tarea-Parcial-2/kb/` (columna «Archivo asociado»).
- **P2 — Prácticas ITIL**
  - [ ] Llenar `Prácticas ITIL` con las **8 prácticas**: gestión del catálogo, niveles de servicio, solicitudes, incidentes, problemas, habilitación del cambio, configuración del servicio y conocimiento. Para cada una: disparador, responsable, registro producido, criterio de verificación y escalamiento.
  - [ ] Dibujar el **flujo entre las dos empresas** (Empresa de Negocio → mesa de servicio de Empresa Tecnológica → resolución o escalamiento) con los **escalamientos a terceros** (proveedor de nube, ERP, SAT, Google/Entra ID). El diagrama va en PlantUML (`!include ../Tarea-Parcial-1/common.puml`) o en BPMN.

### Fase 4 — Demostración de los dos escenarios

**Escenario A — Incidente durante el cierre de una licitación.** Coordina P4; participan P5 y P6.

- [ ] **P4:** Crear en `Casos ITIL` el caso `CAS-001` (incidente), con el evento de ejemplo `EVT-2026-0412` y su cierre a la hora T.
- [ ] **P4:** Identificar el servicio, el **CI afectado** (p. ej. el broker o `svc-eventos` saturado por el pico de carga, RNF-12, o una deriva del NTP, RNF-13), los **servicios dependientes** (sacados de la vista de impacto), el responsable y el **artículo KB** que guía la respuesta.
- [ ] **P4:** Separar en dos registros la **restauración inmediata** (`CAS-001`, solución temporal KB: escalar réplicas o extender el cierre según la regla) y la **investigación de la causa** (`CAS-002`, práctica de problemas, con una lección aprendida en el KB).
- [ ] **P4:** Citar RNF-08 (99,9 % en ventana), RNF-09 (si hay restauración), RNF-12 y RNF-13 donde corresponda.

**Escenario B — Cambio en la integración con el ERP (INT-04).** Coordina P4; participan P5 y P6.

- [ ] **P4:** Crear el caso `CAS-003` (habilitación del cambio). Debe incluir las dependencias (desde la vista de impacto), la evaluación de impacto sobre los servicios de OC y conciliación de facturas, la **aprobación registrada** (quién y cuándo), la **ventana fuera de eventos** (RNF-20) y el **plan de reversión**.
- [ ] **P5:** Mostrar el **cambio de versión del CI** del adaptador ERP, p. ej. `[v2.3.0] → [v2.4.0]`, con nueva fecha de verificación. Guardar el antes y el después (dos filas o una nota de historial).
- [ ] **P6:** Mostrar la **revisión del artículo KB** relacionado: nueva fecha de revisión, estado y pasos actualizados.
- [ ] **P4:** Tomar las **capturas o consultas reproducibles** de ambos escenarios y guardarlas en `evidencias/`.

### Fase 5 — Integración, vista de 4 capas e informe

- [x] **P1:** Crear la **vista integrada de las 4 capas** (servicios de negocio → aplicación → datos → plataforma, con los CI clave). Conviene reutilizar el modelo de Archi de la Fase 1 y agregar los servicios `SER-`; exportar PNG y fuente. → Hecho con Graphviz en `p1-servicios/vista-4-capas.png` (se regenera desde el libro).
- [ ] **P5:** Ejecutar la hoja `Validación` con todo el libro lleno y corregir los errores hasta dejar **0 duplicados y 0 referencias rotas**.
- [ ] **P2:** Completar el **informe breve** con: reparto de responsabilidades (tabla del §2), supuestos (mapeo del holding, valores entre corchetes, pendientes), evidencia de los dos escenarios y la vista integrada.
- [ ] **P2:** Reunir el anexo IA (`anexo-ia/*.md`) y armar el entregable final: Excel + vista + informe PDF.
- [ ] **Todos:** Hacer una revisión cruzada de 30 min. Cada persona revisa las hojas de otra con esta lista:
  - [ ] Cada `SER-` tiene al menos una `APP-`, un CI y un KB vinculados.
  - [ ] RF-01…RF-08 aparecen todos en `Servicio aplicación`.
  - [ ] Los conteos mínimos se cumplen: 12 SER, 3 por capa, 6 APP, 16 CI, 4 clases, 15 relaciones y 6 KB.
  - [ ] Los valores propuestos van entre `[ ]` y los pendientes o supuestos están marcados.

---

## 6. Borradores para la Fase 0 (a discutir, no definitivos)

**Servicios (P1).** Hay 18 para dejar margen.

| Capa | Servicios propuestos | Ref. |
|---|---|---|
| Plataforma tecnológica | Disponibilidad de la Plataforma SRM · Respaldo y restauración · Sincronización horaria (NTP) · Monitoreo y bitácora de seguridad | RNF-08 · RNF-09/10 · RNF-13 · RNF-06, INT-07 |
| Arquitectura de datos | Datos maestros de proveedores · Catálogo de categorías · Custodia documental e hilo documental · Exportación de datos a BI | RF-02 · RF-03 · RF-07, RNF-06 · RF-08, INT-06 |
| Arquitectura de aplicaciones | Autenticación y acceso (SSO/MFA) · Recepción de ofertas y subastas · Intercambio con el ERP · Validación fiscal NIT/FEL · Notificaciones | RF-01, INT-01/02 · RF-04/05 · INT-04 · INT-08, RF-07.5 · INT-03 |
| Arquitectura de negocio | Habilitación de proveedores (P1) · Abastecimiento por eventos y adjudicación (P2+P3) · Emisión de OC (P4) · Recepción en bodega (P5) · Conciliación de facturas (P6) | RF-02 · RF-04 · RF-04.15, RF-07.6 · RF-06 · RF-07.3–07.5 |

**Aplicaciones (P3):** Plataforma SRM · Sistema Financiero (ERP) · Microsoft Entra ID / AD · Google (IdP de proveedores) · Servicio de correo y SMS · Almacén de datos y BI · SIEM · SAT (NIT y DTE/FEL) · BPM de la organización *(Deseable)* · WMS *(supuesto: está en el ecosistema de la Fase 1)*.

**Clases de CI (P5),** según la vista física 4+1:

| Clase | Ejemplos |
|---|---|
| Componente de aplicación | Portal SRM (React), API Gateway, Svc Auth, Svc Proveedores, Svc Eventos, Svc Subastas (WebSocket), Svc Inventario, Svc Documentos, Svc Reportería |
| Instancia de base de datos / almacenamiento | PostgreSQL RDS Multi-AZ (prod), PostgreSQL (pruebas), Object Storage S3/MinIO |
| Servicio de infraestructura | Clúster EKS, Broker Redis/RabbitMQ, Servidor NTP, Trabajo de respaldo |
| Interfaz | Adaptador ERP (INT-04), conector Entra ID (INT-01), conector Google (INT-02), conector SAT (INT-08), exportador SIEM (INT-07), réplica BI (INT-06) |

**Tipos de relación (P5):** «A se ejecuta en B» · «A depende de B» · «A almacena datos en B» · «A se integra con B» · «A sincroniza hora con B» · «A respalda a B».

---

## 7. Riesgos

| Riesgo | Mitigación |
|---|---|
| Dos personas editan el Excel a la vez y se pierden cambios | Un solo archivo en línea; cada quien edita solo sus hojas; se sube al repo al cerrar cada fase |
| ID que cambian después de la Fase 0 | Listas congeladas; todo cambio se avisa en el grupo y P5 vuelve a correr `Validación` |
| Referencias RNF/INT inventadas | Copiar del `glosario.md`; lo que no esté en el RFP se marca `Supuesto` |
| Los escenarios no cuadran con la CMDB | P4 los construye **desde** `Vista impacto CMS`, no a mano |
| El informe se deja para el final | P2 arma el esqueleto en la Fase 0 y lo llena con lo que se cierre en cada fase |

---

## 8. Skills recomendadas

- **[`xlsx`](https://github.com/anthropics/skills/tree/main/skills/xlsx)**: el entregable central es el libro de la plantilla. Sirve para llenar hojas, escribir las fórmulas de `Validación` y de `Vista impacto CMS` y comprobar que el archivo abra sin errores.
- **[`docx`](https://github.com/anthropics/skills/tree/main/skills/docx)** o **[`pdf`](https://github.com/anthropics/skills/tree/main/skills/pdf)**: sirven para producir el informe breve final (responsabilidades, supuestos y evidencia de los escenarios), igual que el informe de la Fase 1.
