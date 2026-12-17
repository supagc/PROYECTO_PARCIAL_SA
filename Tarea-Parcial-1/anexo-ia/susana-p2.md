# Anexo de Uso de IA

## Datos del Integrante
* **Nombre:** Susana González
* **Rol:** Coordinación, estrategia y cadena de valor
* **Actividades:** Fase 0 (base y glosario), Actividad 1 (Motivación/Estrategia y Migración), Actividad 2 (Cadena de Valor), Fase 6 (Informe final y empaquetado)
* **Herramienta(s) de IA usadas:** Gemini

---

## Registro de Prompts y Validaciones

| Fecha | Actividad | Prompt utilizado | Qué devolvió la IA | Qué corregimos y por qué (validación) |
|---|---|---|---|---|
| 2026-12-10 | Fase 0 | Análisis del enunciado (`Proyecto-SRM-Fase-1.pdf`), el RFP completo y el plan de trabajo del grupo para generar la estructura del repositorio, `glosario.md`, `common.puml` y plantilla del anexo de IA. | Propuso la estructura de carpetas, un glosario unificado de módulos, procesos, roles, entidades, integraciones y RNF, más los estilos compartidos en PlantUML. | Se validó contra el RFP completo que: se reemplazara toda mención residual de "Banco" por "La Organización, S.A." (e-commerce tipo Amazon); se incluyera `RNF-20` (Mantenimiento) presente en el RFP aunque el enunciado solo citara hasta `RNF-19`; se dejara explícito que la contabilización y pago quedan fuera de alcance del SRM (en el ERP `INT-04`). |
| 2026-12-10 | Act. 2 | Generación del diagrama de Cadena de Valor de Porter en PlantUML (`cadena-valor-srm.puml`) | Generó el diagrama `.puml` reutilizando `common.puml` | Se verificó que: los nombres de los 8 módulos, 6 procesos y sistemas habilitadores coincidan exactamente con `glosario.md`; `P6 Recepción de facturas` se vincule a la conciliación previa al ERP sin atribuirle al SRM la contabilización ni el pago; se corrigió el layout de PlantUML tras inspeccionar el PNG para ubicar Soporte arriba, Primarias en fila horizontal abajo y Margen a la derecha. |
| 2026-12-10 | Act. 1 | Diseño del modelo ArchiMate 3.x (Motivación/Estrategia con ≥4 objetivos medibles y Plan de Migración en 4 plateaus con work packages) en formato Open Exchange XML + sección de memoria. | Generó `srm-motivacion-migracion.exchange.xml` con las 2 vistas diagramadas. | Se validó la sintaxis XML (escapando operadores `<` y `>=` en etiquetas), la legalidad de las relaciones en ArchiMate 3.1 (`Influence`, `Realization`, `Assignment`, `Association`, `Triggering`), los 5 objetivos con KPIs cuantitativos del RFP y la trazabilidad de Work Packages a `RI-01`–`RI-12` e `INT-01`–`INT-09`. |
