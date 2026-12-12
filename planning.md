# Plan de Ejecución — Proyecto Software Asistido por IA, Fase 1: Plataforma SRM

> Generado a partir de: `Proyecto-SRM-Fase-1.pdf` · Modalidad: Grupo de 6 · Diagramas: PlantUML (donde el formato lo permite)
**Entrega: sábado 12/12/2026, 6:00 a.m. (hora de Guatemala).** Desde el martes 8 en la noche quedan ~3 días hábiles reales.
> 

---

## 1. Resumen del proyecto

La Organización, S.A. quiere adquirir una plataforma SRM (Gestión de Relaciones con Proveedores) que cubre todo el ciclo de abastecimiento en 8 módulos (RF-01 a RF-08). En esta fase no se programa: se **modela** el SRM desde cinco ángulos — arquitectura empresarial (ArchiMate), cadena de valor (Porter), procesos (BPMN/DMN en Camunda), arquitectura de software (4+1) y comparación de cinco estilos arquitectónicos. Lo que se evalúa por encima de todo es la **coherencia**: que el mismo proceso, módulo y requisito aparezca con el mismo nombre y la misma responsabilidad en los cinco entregables.

## 2. Requerimientos clave

### Funcionales (lo que hay que modelar)

- 8 módulos del SRM: Autenticación (RF-01), Portal de proveedores (RF-02), Categorías (RF-03), Eventos (RF-04), Subastas (RF-05), Operaciones y bodegas (RF-06), Documentos (RF-07), Reportería (RF-08).
- 6 procesos BPMN: inscripción de proveedores, publicación de eventos, adjudicación, emisión de OC, recepción en bodega, recepción de facturas (con los RF específicos de cada uno).
- Contexto empresarial: e-commerce tipo Amazon (marketplace, catálogo, logística, bodegas) con el SRM dentro de la capa de aplicación.

### No funcionales

- RNF-01 a RNF-19 del RFP; mínimo citados: disponibilidad 99,5 %/99,9 %, RTO/RPO, seguridad, reloj único, picos de carga al cierre de eventos, plan de salida.
- **El PDF de la fase no trae el texto de los RNF ni de los RF detallados.** Necesitan el documento del RFP completo; sin él la tabla de trazabilidad de la Actividad 4 queda inventada.
- La tabla de la Actividad 4 (columnas "Qué debe contener" / "Ejemplo en el SRM" para Lógica, Procesos, Desarrollo y Física) viene **vacía en el PDF**. Confirmar con el docente o usar la definición estándar de Kruchten (ver Fase 4).

### Entregables (un solo .zip por grupo, y cada estudiante sube su copia)

- Informe PDF: portada con integrantes **y roles**, una sección por actividad.
- Fuentes: `.archimate` (o `.exchange.xml`), 6 `.bpmn`, ≥1 `.dmn`, fuentes editables de los demás diagramas (aquí: `.puml`).
- Anexo de uso de IA: prompts usados + qué se corrigió del resultado.
- Evidencia de una instancia de proceso **completada** en Camunda.

### Restricciones y ponderación

| Actividad | Peso | Implicación |
| --- | --- | --- |
| 1. ArchiMate | 20 % | Mucho volumen (7 vistas + memoria 3–5 pp.) |
| 2. Cadena de valor | 10 % | Ligera; buena para quien coordina |
| 3. BPMN en Camunda | **25 %** | La más pesada y la única con algo "ejecutable" |
| 4. Arquitectura 4+1 | 20 % | Base de la Actividad 5 → va primero |
| 5. Cinco estilos | 20 % | 5 diagramas + 5–10 pp. + tabla comparativa |
| 6. Informe + anexo IA | 5 % | Se pierde fácil si se deja para las 5 a.m. |

### PlantUML: dónde sí y dónde no

Esta es la decisión técnica más importante del plan, así que vale entender el porqué:

| Actividad | Formato exigido | ¿PlantUML sirve? |
| --- | --- | --- |
| 1. ArchiMate | `.archimate` o `.exchange.xml` | **No como fuente oficial.** PlantUML tiene la librería `<archimate/Archimate>` que dibuja con la notación correcta, pero no genera el archivo de modelo. El evaluador pide el modelo, no solo dibujos. → Modelar en **Archi**; PlantUML como borrador rápido opcional. |
| 2. Cadena de valor | PNG/PDF + fuente editable | **Sí.** `.puml` cuenta como fuente editable. |
| 3. BPMN | `.bpmn` ejecutable + `.dmn` | **No.** PlantUML no produce BPMN 2.0 XML ni se despliega en Camunda. → **Camunda Modeler** obligatorio. |
| 4. 4+1 | Diagramas UML | **Sí, ideal.** Clases, paquetes, secuencia, actividad, componentes, despliegue y casos de uso son nativos. |
| 5. Cinco estilos | Diagramas de componentes | **Sí, ideal.** |

La razón de fondo: ArchiMate y BPMN no son solo notaciones gráficas, son **modelos con semántica** (Archi valida qué relación es legal entre qué elementos; Camunda ejecuta el XML). PlantUML es un lenguaje de dibujo de texto: excelente para UML versionado en Git, pero no sustituye a la herramienta cuando lo que se entrega es el modelo.

## 3. Stack y herramientas

| Herramienta | Uso |
| --- | --- |
| **Archi** (ArchiMate 3.x) | Actividad 1: modelo `.archimate`, export de vistas a PNG, export Open Exchange XML |
| **Camunda Modeler** | Actividad 3: 6 `.bpmn` + `.dmn` |
| **Camunda 7 Run (Docker)** o **Camunda 8 SaaS** | Despliegue y ejecución de 1 proceso. Elegir uno (ver Riesgos) |
| **PlantUML** (+ extensión VS Code o `plantuml.jar` con Graphviz) | Actividades 2, 4, 5 |
| **C4-PlantUML** (opcional) | Si quieren componentes con estilo más limpio en Actividad 5 (`!include <C4/C4_Component>`) |
| **Git (repo compartido)** | Todos los `.puml`, `.bpmn`, `.dmn`, `.archimate` versionados; evita "¿quién tiene la última versión?" |
| **Documento compartido** (Docs/Google Docs) | Informe final → PDF |
| **Hoja `prompts-ia.md`** por persona | Registro de prompts y correcciones desde el minuto 1 |

## 4. Fases del proyecto

### Fase 0 — Arranque y glosario común (martes 8, noche)

- **Objetivo:** fijar nombres, módulos y fronteras del SRM antes de que nadie dibuje.
- **Por qué importa:** el criterio "consistencia entre entregables" se rompe cuando la Actividad 1 dice "Gestión de Licitaciones", la 3 dice "Publicación de eventos" y la 5 dice "EventService". Un glosario de 1 página evita que 6 personas inventen 6 vocabularios.
- **Tareas:**
    - [x]  Conseguir el RFP completo (RF-01…RF-08 y RNF-01…RNF-19) y subirlo al repo.
    - [x]  Glosario: nombre canónico de los 8 módulos, los 6 procesos, los roles (Proveedor, Aprobador, Comprador, Bodega, Sistema) y las entidades (Proveedor, Familia/Subfamilia/Producto, Evento, Oferta, OC, Factura, Existencias).
    - [x]  Crear `common.puml` con `skinparam` y colores compartidos (todos hacen `!include common.puml`) para que los diagramas se vean de un mismo autor.
    - [x]  Plantilla de `prompts-ia.md`: columnas *fecha · actividad · prompt · qué devolvió la IA · qué corregimos y por qué*.
    - [ ]  Decidir Camunda 7 Run (Docker local) vs. Camunda 8 SaaS.
- **Entregable:** `glosario.md`, `common.puml`, repo listo.

### Fase 1 — Arquitectura 4+1 (Actividad 4) · mié 9 – jue 10

- **Objetivo:** describir el SRM en las 5 vistas de Kruchten con trazabilidad a ≥8 requisitos.
- **Por qué importa:** el PDF lo dice explícito: es la base de la Actividad 5. Los módulos y la vista física que definan aquí son los que se reacomodan en cada estilo; si se hace en paralelo sin contrato, la Actividad 5 compara cinco sistemas distintos.
- **Qué va en cada vista (definición de Kruchten, ya que la tabla del PDF viene vacía):**
    
    
    | Vista | Pregunta que responde | Diagrama PlantUML | En el SRM |
    | --- | --- | --- | --- |
    | Lógica | ¿Qué abstracciones del dominio hay? | `@startuml` de clases / paquetes | Proveedor, Evento, Oferta (con versiones), Adjudicación, OC, Factura, Bodega |
    | Procesos | ¿Qué corre concurrente y cómo se comunica? | Secuencia / actividad | Cierre estricto de evento con reloj único, picos de ofertas al cierre, colas |
    | Desarrollo | ¿Cómo se organiza el código? | Paquetes / componentes | Módulos RF-01…RF-08, capas, librerías compartidas |
    | Física | ¿Dónde se despliega? | `deployment` (`node`, `database`, `cloud`) | Balanceador, réplicas, BD primaria/réplica, caché, multi-zona para 99,9 % |
    | Escenarios (+1) | ¿Las 4 vistas aguantan casos reales? | `usecase` + 1 secuencia por caso | Aprobar proveedor, cotizar y versionar antes del cierre, adjudicar, recibir en bodega, conciliar factura |
- **Tareas:**
    - [x]  Vista de escenarios: diagrama de casos de uso con los 5 casos clave.
    - [x]  Vista lógica: diagrama de clases del dominio (alineado con el modelo conceptual de datos de la Actividad 1).
    - [x]  Vista de desarrollo: paquetes por módulo y dependencias permitidas. **Publicar al equipo apenas esté** (contrato para Actividad 5).
    - [ ]  Vista de procesos: secuencia "proveedor versiona cotización antes del cierre" mostrando reloj único y rechazo post-cierre.
    - [x]  Vista física: despliegue que justifique disponibilidad y RTO/RPO (réplicas, backups, zonas).
    - [ ]  Tabla de trazabilidad ≥8 requisitos (incluye 99,5 %/99,9 %, RTO/RPO, seguridad, reloj único) → decisión → vista donde se ve.
    - [ ]  1 página de explicación por vista.
- **Entregable:** 5+ `.puml` + PNG, tabla de trazabilidad, ~5 pp. de texto.

### Fase 2 — Procesos BPMN + DMN (Actividad 3) · mié 9 – vie 11

- **Objetivo:** 6 procesos en BPMN 2.0, ≥1 DMN, 1 proceso desplegado con instancia completada.
- **Por qué importa:** es el 25 % de la nota y la única parte con evidencia ejecutable; además, el proceso de la Actividad 2 (cadena de valor) y la vista de escenarios de la Actividad 4 se referencian a estos procesos.
- **Tareas:**
    - [ ]  Plantilla base `.bpmn` con piscina + carriles (Proveedor, Aprobador, Comprador, Bodega, Sistema) para que los 6 sean consistentes.
    - [ ]  P1 Inscripción de proveedores (RF-02.1–02.10): invitación vs. autorregistro (compuerta exclusiva de inicio), carga de documentos, aprobación multinivel, **bucle Observado → reproceso → Aprobado**.
    - [ ]  P2 Publicación de eventos (RF-04.1–04.4, 04.14): plantilla, categorías, invitados aprobados, aprobación por monto (business rule task → DMN), **evento temporizador de apertura automática**.
    - [ ]  P3 Adjudicación (RF-04.5–04.13): temporizador de cierre estricto, oferta oficial, cuadro comparativo, evaluación ponderada, acta, notificación.
    - [ ]  P4 Emisión de OC (RF-04.15, RF-07.6): desde adjudicación, aprobación por monto (reutiliza DMN), firma, envío.
    - [ ]  P5 Recepción en bodega (RF-06.4–06.6): recepción contra OC, entregas parciales (bucle), diferencias, ubicación por tamaño (business rule), documento de entrega.
    - [ ]  P6 Recepción de facturas (RF-07.3–07.5): carga FEL, detección de duplicados, **conciliación a tres vías** (OC–recepción–factura), subproceso de tratamiento de diferencias.
    - [ ]  Verificar checklist de elementos en el conjunto: inicio/intermedio/fin, temporizadores, compuertas exclusiva **y paralela**, subproceso, tareas de usuario/servicio/regla de negocio, eventos de error o escalamiento para excepciones.
    - [ ]  DMN "Aprobación por monto": entradas `monto`, `tipoDocumento`; salida `nivelAprobacion`; hit policy `UNIQUE` o `FIRST` (justificar cuál).
    - [ ]  Desplegar 1 proceso (recomendado P4 o P2: corto y usa el DMN) y completar una instancia; capturas de Cockpit/Operate con estado *Completed*.
    - [ ]  Descripción breve por proceso: actores, entradas, salidas, reglas.
- **Entregable:** 6 `.bpmn`, 1+ `.dmn`, 6 PNG, capturas de ejecución, ~3 pp.

### Fase 3 — ArchiMate (Actividad 1) · mié 9 – vie 11

- **Objetivo:** modelo empresarial del e-commerce con el SRM en la capa de aplicación, objetivos medibles y plan de migración.
- **Por qué importa:** es el "mapa" que conecta negocio con tecnología; la memoria se califica por **trazabilidad entre capas** (proceso de negocio → servicio de aplicación → componente → nodo), no por cantidad de cajas.
- **Tareas:**
    - [ ]  Capa de negocio: actores, roles, procesos (los 6 de la Actividad 3 como procesos de negocio), servicios, objetos de negocio.
    - [ ]  Capa de aplicación: SRM (con sus 8 módulos como subcomponentes o funciones), tienda en línea, pagos, ERP financiero, WMS; servicios e interfaces.
    - [ ]  Datos: objetos de datos del dominio, relación *realization* desde objetos de negocio y *access* desde componentes; repositorios.
    - [ ]  Tecnología: nodos, software de sistema, red, servicios de infraestructura (nube, balanceo, BD, caché) — **igual a la vista física de la Actividad 4**.
    - [ ]  Motivación/estrategia: drivers, metas, ≥4 objetivos con indicador medible (outcome + KPI), recursos, capacidades, cursos de acción.
    - [ ]  Migración: 3–4 plateaus, gaps, work packages con entregables, dependencias y duración; incluir "Implantación del SRM".
    - [ ]  Exportar 7 vistas (negocio, aplicación, datos, tecnología, capas integradas, motivación, migración) + `.archimate` + `.exchange.xml`.
    - [ ]  Memoria 3–5 pp.: decisiones y trazabilidad.
- **Entregable:** `.archimate`, `.exchange.xml`, 7 PNG, memoria.

### Fase 4 — Cinco estilos arquitectónicos (Actividad 5) · jue 10 – vie 11

- **Objetivo:** el mismo SRM expresado como monolito, microservicios, hexagonal, tres capas y cebolla, con tabla comparativa y recomendación.
- **Por qué importa:** aquí se demuestra que entienden **dónde vive cada responsabilidad** según el estilo, no solo que saben dibujar cajas. El error típico es que hexagonal y cebolla salgan idénticos; la diferencia está en qué se nombra como centro (puertos/adaptadores vs. anillos de dominio/servicios de dominio/aplicación/infraestructura) y en la dirección de las dependencias.
- **Tareas (por estilo, los 4 puntos obligatorios):**
    - [ ]  Tres capas: presentación / lógica / datos; 8 módulos como paquetes horizontales.
    - [ ]  Monolítica: un desplegable, módulos internos (monolito modular), una BD.
    - [ ]  Microservicios: servicio por módulo (o agrupado justificado), API Gateway, BD por servicio, mensajería para eventos (p. ej. cierre de evento → adjudicación).
    - [ ]  Hexagonal: núcleo de dominio, puertos de entrada/salida, adaptadores (REST, BD, FEL, correo).
    - [ ]  Cebolla: dominio en el centro, dependencias siempre hacia adentro.
    - [ ]  En cada uno: ubicar caché, sesión, separación lectura/escritura y proxy inverso, y quién los usa.
    - [ ]  En cada uno: flujo "proveedor sube versión de cotización antes del cierre" (secuencia PlantUML corta, mismo caso para los 5 → comparables).
    - [ ]  En cada uno: ventajas/desventajas/riesgos frente a disponibilidad, picos al cierre, seguridad, plan de salida.
    - [ ]  Tabla comparativa (acoplamiento, escalabilidad, complejidad operativa, facilidad de prueba, tiempo de entrega, costo) + recomendación justificada con RNF concretos.
- **Entregable:** 5 diagramas de componentes + 5 secuencias, 5–10 pp., tabla.

### Fase 5 — Cadena de valor (Actividad 2) · jue 10

- **Objetivo:** cadena de Porter del e-commerce con el SRM ubicado y ligada a los 6 procesos.
- **Por qué importa:** es el puente entre "negocio" y "procesos"; 10 % de nota con poco esfuerzo si se hace con los nombres del glosario.
- **Tareas:**
    - [ ]  Diagrama PlantUML: soporte arriba (infraestructura, talento, tecnología y desarrollo, abastecimiento y relación con proveedores), primarias abajo (logística de entrada, operaciones/bodegas, logística de salida, marketing y ventas, servicio al cliente) y margen a la derecha.
    - [ ]  Tabla por actividad: propósito, procesos clave, capacidad o sistema que la habilita.
    - [ ]  Marcar visualmente qué actividades cubre el SRM (RF-01…RF-08) y dónde se genera margen/ventaja.
    - [ ]  Tabla actividad → proceso BPMN que contiene.
    - [ ]  Una página de explicación.
- **Entregable:** `.puml`, PNG/PDF, 1 pp.

### Fase 6 — Integración, revisión cruzada y entrega · vie 11 – sáb 12 madrugada

- **Objetivo:** un solo informe coherente y el paquete completo antes de las 6:00 a.m.
- **Por qué importa:** los criterios generales (coherencia, consistencia, notación) se juzgan mirando todo junto; además, el 5 % del anexo IA es el más fácil de perder por cansancio.
- **Tareas:**
    - [ ]  Revisión cruzada (cada quien revisa la actividad de otro con el glosario en mano): nombres, módulos, roles, nodos.
    - [ ]  Verificar notación: relaciones ArchiMate válidas (Archi → *Validate Model*), BPMN sin advertencias en Modeler, UML correcto.
    - [ ]  Consolidar anexo IA: prompts + correcciones, por actividad.
    - [ ]  Ensamblar informe: portada con integrantes **y roles**, una sección por actividad, anexos.
    - [ ]  Exportar PDF, armar `.zip` con estructura de carpetas del repo.
    - [ ]  **Entrega interna el viernes a las 23:00**; cada integrante sube su copia del paquete antes de las 6:00 a.m.
- **Entregable:** `SRM-Fase1-GrupoX.zip`.

## 5. División del trabajo

Criterio: se asigna por actividad completa (no se parte un diagrama entre dos personas) y la Actividad 3, que pesa 25 %, se divide entre dos. Las parejas acopladas (4↔5, 1↔3) tienen un punto de sincronización explícito.

### Persona 1 — Arquitecto empresarial (Actividad 1) (Roberto)

- [x]  Fase 3: capas de negocio, aplicación, datos y tecnología en Archi.
- [x]  Fase 3: vista de capas integradas y export de vistas + `.archimate` / `.exchange.xml`.
- [x]  Fase 3: memoria de 3–5 pp. con trazabilidad.
- [ ]  Sync con P3/P4: los 6 procesos BPMN aparecen como procesos de negocio. *(P1–P3 verificados: nombres y carriles → roles. Falta P4–P6, aún no están en el repo.)*
- [x]  Sync con P5: capa de tecnología = vista física 4+1.

### Persona 2 — Coordinación, estrategia y cadena de valor (Actividad 2 + parte de 1 + informe)(susana)

- [x]  Fase 0: repo, glosario, `common.puml`, plantilla de prompts.
- [x]  Fase 3: vista de motivación/estrategia (≥4 objetivos con KPI) y vista de migración (plateaus, work packages) en el mismo modelo de Archi de P1.
- [x]  Fase 5: cadena de valor completa (diagrama, tablas, 1 pp.).
- [ ]  Fase 6: ensamblaje del informe, anexo IA consolidado, `.zip`.

### Persona 3/PAKAL — Procesos BPMN I + DMN (Actividad 3) (Pakal)

- [x]  Fase 2: plantilla base de piscinas/carriles (compartida con P4).
- [x]  Fase 2: P1 Inscripción de proveedores.
- [x]  Fase 2: P2 Publicación de eventos.
- [x]  Fase 2: P3 Adjudicación.
- [x]  Fase 2: tabla DMN de aprobación por monto.
- [x]  Fase 2: descripciones de P1–P3.

### Persona 4 — Procesos BPMN II + ejecución (Actividad 3)(Francisco)

- [ ]  Fase 0: levantar Camunda (Docker o SaaS) y probar un "hola mundo".
- [ ]  Fase 2: P4 Emisión de OC.
- [ ]  Fase 2: P5 Recepción en bodega.
- [ ]  Fase 2: P6 Recepción de facturas.
- [ ]  Fase 2: desplegar proceso + DMN, completar instancia, capturas.
- [ ]  Fase 2: descripciones de P4–P6.

### Persona 5 — Arquitecto de software 4+1 (Actividad 4)(Kimberly)

- [ ]  Fase 1: vistas de escenarios y lógica.
- [ ]  Fase 1: vista de desarrollo → **publicarla el miércoles** como contrato para P6.
- [ ]  Fase 1: vistas de procesos y física.
- [ ]  Fase 1: tabla de trazabilidad ≥8 requisitos.
- [ ]  Fase 1: 5 páginas de explicación.

### Persona 6 — Estilos arquitectónicos (Actividad 5) Velveth

- [ ]  Fase 4: tres capas y monolítica (diagrama + flujo + 4 puntos).
- [ ]  Fase 4: microservicios.
- [ ]  Fase 4: hexagonal y cebolla (cuidar que se diferencien).
- [ ]  Fase 4: tabla comparativa + recomendación.
- [ ]  Sync con P5: los 8 módulos y la infraestructura (caché, proxy, réplicas) son los de la 4+1.

**Todos:** registrar prompts y correcciones en `anexo-ia/<persona>.md` mientras trabajan, y participar en la revisión cruzada de la Fase 6.

> P6 tiene la carga más pesada en páginas (5–10 pp.). Si el jueves en la noche va atrasado, P2 toma un estilo (sugerido: tres capas) porque la cadena de valor es la actividad más ligera.
> 

## 6. Cronograma sugerido

| Bloque | P1 | P2 | P3 | P4 | P5 | P6 |
| --- | --- | --- | --- | --- | --- | --- |
| **Mar 8 noche** | Glosario (todos, 1 h) | Repo + glosario | Glosario | Levantar Camunda | Glosario | Glosario |
| **Mié 9** | Negocio + aplicación | Motivación | Plantilla + P1 | P4 | Escenarios, lógica, **desarrollo** | Estudiar estilos, borrador 3 capas |
| **Jue 10** | Datos + tecnología | Migración + cadena de valor | P2 + DMN | P5 + despliegue | Procesos + física | Monolito, microservicios, hexagonal |
| **Vie 11 (día)** | Integrada + memoria | Cadena de valor final | P3 + textos | P6 + evidencia | Trazabilidad + textos | Cebolla + tabla comparativa |
| **Vie 11 20:00** | Revisión cruzada (todos) |  |  |  |  |  |
| **Vie 11 23:00** | Entrega interna; P2 ensambla PDF y `.zip` |  |  |  |  |  |
| **Sáb 12 < 6:00** | Cada integrante sube su copia |  |  |  |  |  |

Puntos de sincronización (15 min, llamada):

1. **Mié 9, noche:** P5 publica vista de desarrollo; P1 confirma nombres de procesos con P3/P4.
2. **Jue 10, noche:** P5 publica vista física; P1 y P6 alinean infraestructura.
3. **Vie 11, 20:00:** revisión cruzada.

## 7. Riesgos y bloqueos comunes

- **Camunda 7 vs. 8 no son intercambiables.** Un `.bpmn` hecho en Modeler para Camunda 8 usa extensiones `zeebe:` y no despliega en Camunda 7 (y viceversa). Elegir plataforma en la Fase 0 y que P3 y P4 creen sus diagramas con ese mismo *execution platform*. Para la ejecución, las *user tasks* necesitan formulario o completarse desde Tasklist; las *service tasks* necesitan un worker/delegate — para la evidencia, conviene que el proceso desplegado use *user tasks* + la *business rule task* (DMN), que no requieren código.
- **Temporizadores que no se pueden demostrar.** Un timer de cierre en `P2D` hace que la instancia no termine nunca durante la demo. Usar expresión configurable (`${plazoCierre}`) y desplegar con `PT1M`.
- **ArchiMate dibujado en PlantUML no cuenta como modelo.** Si alguien adelanta vistas en `<archimate/Archimate>`, hay que pasarlas a Archi; presupuestar ese tiempo o modelar directo en Archi.
- **Archi sin compartir modelo.** `.archimate` es un único archivo; si P1 y P2 lo editan en paralelo, uno pisa al otro. P2 trabaja motivación/migración en una copia y P1 las importa (*Import → Model*), o usar el plugin coArchi.
- **Hexagonal ≈ cebolla ≈ tres capas en los diagramas.** Si los tres dibujos solo cambian de forma, se pierde el 20 %. Cada descripción debe nombrar explícitamente la **dirección de dependencias** y qué pasa con la BD (en 3 capas la lógica depende de la capa de datos; en hexagonal/cebolla la infraestructura depende del dominio).
- **Anexo IA reconstruido al final.** Si los prompts no se registran mientras se usan, el anexo sale genérico y sin correcciones reales. Es justo lo que el criterio "evidencia de validación" penaliza.
- **PlantUML sin Graphviz.** Diagramas de clases/componentes/despliegue fallan con "Dot executable not found" si no está instalado Graphviz (o usar `!pragma layout smetana`).

## 8. Skills recomendadas de Anthropic

> **`doc-coauthoring`** — github.com/anthropics/skills/tree/main/skills/doc-coauthoring*Por qué encaja:* el informe tiene seis autores y cinco secciones que deben sonar a un solo documento; el flujo redactar → refinar → prueba de lector ayuda a detectar inconsistencias de vocabulario entre actividades.
> 

> **`pdf`** — github.com/anthropics/skills/tree/main/skills/pdf*Por qué encaja:* el entregable final es un PDF que une portada, cinco secciones, decenas de diagramas exportados y anexos; sirve para combinar y verificar el PDF final.
> 

No hay una skill oficial para ArchiMate, BPMN o PlantUML; para esas partes la IA sirve mejor como generador de borradores `.puml` o de listas de elementos que luego validan en Archi y Camunda Modeler (y eso mismo es lo que documentan en el anexo).