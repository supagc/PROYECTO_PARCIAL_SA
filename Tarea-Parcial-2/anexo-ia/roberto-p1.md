# Anexo de Uso de IA

## Datos del Integrante
* **Nombre:** Roberto Enrique Calvillo Hernández
* **Rol:** Persona 1 — Catálogo de servicios y vista integrada de las 4 capas
* **Actividad(es):** Tarea Parcial 2 — Catálogo de servicios por capa (hojas `Servicios` y `Dependencias servicios`) y vista integrada de las cuatro capas
* **Herramienta(s) de IA usadas:** Claude Code (Claude Opus 5.5)

---

## Registro de Prompts y Validaciones

| Fecha | Actividad | Prompt utilizado (resumen fiel) | Qué devolvió la IA | Qué corregimos y por qué (validación) |
|---|---|---|---|---|
| 2026-12-16 | Planificación (todas) | Con la skill `project-plan`: "Crea ahora dentro de Tarea-Parcial-2 un plan para 6 personas para la `tarea.md` dentro de Tarea-Parcial-2, tomando en cuenta también toda la información dentro de Tarea-Parcial-1." | `plan-skms-cms-holding-srm.md`. Incluye: un resumen; el mapeo de *La Organización, S.A.* a Empresa Tecnológica y Empresa de Negocio; la ponderación del PDF (25/15/25/15/20); el reparto P1–P6 según el rol de cada quien en la Fase 1; rangos de ID reservados por persona; la tabla de material reutilizado de la Fase 1; fases 0–5 con checklist alineado a las 14 hojas de la plantilla; el detalle de los dos escenarios; borradores de servicios, aplicaciones, clases de CI y tipos de relación; riesgos y skills recomendadas. | La IA tomó la tabla de evaluación del PDF, porque `tarea.md` no la trae, y las columnas reales de cada hoja de la plantilla Excel. Los RF, RNF e INT se tomaron de `glosario.md` y los CI candidatos de la vista física 4+1 de P5. Advirtió que el RFP completo y el material de Service Management no están en el repo, y lo dejó como tarea de P2 en la Fase 0. **Pendientes por validar con el equipo:** (1) el mapeo de áreas a las dos empresas del holding es un supuesto; (2) el reparto de personas es una propuesta; (3) el plan no tiene cronograma porque ni `tarea.md` ni el PDF dan la fecha de entrega. |
