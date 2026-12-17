# Anexo de Uso de IA

## Datos del Integrante
* **Nombre:** Francisco Javier Cetino Méndez
* **Rol:** Persona 4 — CMS (vínculos y vista de impacto) y demostración de escenarios ITIL
* **Actividad(es):** Tarea Parcial 2 — Hojas `Vínculos CMS`, `Vista impacto CMS` y `Casos ITIL` (evidencias de los dos escenarios)
* **Herramienta(s) de IA usadas:** Gemini

---

## Registro de Prompts y Validaciones

| Fecha | Actividad | Prompt utilizado (resumen fiel) | Qué devolvió la IA | Qué corregimos y por qué (validación) |
|---|---|---|---|---|
| 2026-12-17 | Arranque P4 (CMS y casos ITIL) | Analizar `tarea.md`, `plan-skms-cms-holding-srm.md`, `Plantilla_SKMS_CMS_Holding_SRM.xlsx` e `Informe-SRM-Fase1.md` para adelantar todo el trabajo de P4 sin depender de los IDs finales del equipo. | Estructura de `Vínculos CMS`, fórmulas dinámicas para `Vista impacto CMS`, borrador de `CAS-001` a `CAS-004`, checklist de evidencias y borrador de este anexo. | Se verificó la inconsistencia entre Redis (Vista Física 4+1) y RabbitMQ (Act. 5), y se marcó la validación de `RNF-20` contra el RFP completo pendiente de P2. |
| 2026-12-17 | Libro Excel base P4 | Generar `SKMS_CMS_Holding_SRM.xlsx` sobre la plantilla oficial con todo lo de P4 listo y las hojas del resto intactas, revisando `roberto-p1.md`. | Archivo `.xlsx` con las 14 hojas y tablas `TablaSRM01`–`TablaSRM13` intactas, 26 vínculos en `Vínculos CMS`, `CAS-001` a `CAS-004` en `Casos ITIL` y Paneles A y B dinámicos en `Vista impacto CMS` (fórmulas clásicas + columnas auxiliares `AD:AL`). | Se validó que `roberto-p1.md` solo contenía el anexo IA de P1 y no los IDs `SER-xxx`, por lo que se dejaron las 10 hojas restantes vacías y se usaron marcadores en ámbar (`[SER-...]`, `[APP-...]`, `[CI-...]`, `[KB-...]`) para reemplazar con `Ctrl+H` al congelar la Fase 0. Pendiente: prueba final en Excel/Drive con IDs reales. |