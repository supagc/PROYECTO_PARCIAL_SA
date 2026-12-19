# Anexo de Uso de IA

## Datos del Integrante
* **Nombre:** Kimberly Julissa Estupe Chen
* **Rol:** Arquitecto de software 4+1 
* **Actividades:** Fase 0 (base y glosario), Actividad 4(vistas de escenarios, lógica, fisica, procesos, de desarrollo y 4+1)
* **Herramienta(s) de IA usadas:** Gemini

---

## Registro de Prompts y Validaciones

| Fecha | Actividad | Prompt utilizado | Qué devolvió la IA | Qué corregimos y por qué (validación) |
|-------|-----------|------------------|--------------------|---------------------------------------|
| 17-12-26| Propuesta de clases de Cl y tipos de relación | Con base a los documento de la fase1 propon 8 clases de Cl y 10 posibles tipos de relación dirigidas con pros y contras breves de cada una. | Las tablas solicitadas |Se selecionaron las Cl y los tipos de relaciones que mejor se adaptaran |
| 17-12-26 | Documentar la tabla que ira en SKMS | Toma en cuenta los Cl y relaciones selecionadas: ... <br> Modifica los ids y genera una tabla que vaya acorde a lo solicitado en el documento| Genero las tablas que iran en el documento SKMS| Se verifico que los datos estuvieran correctos |
| 17-12-26| Gobierno SKMS  | Utilizando la informacion del documento SKMS compartido recientemente. Redacta una sección concisa de gobierno de CMDB para un holding definiendo claramente: quién aprueba el cambio (CAB/gestor), quién actualiza el CI y quién verifica después. | Una tabla con la información solicitada | Se verifico y valido el primer borrador|
| 2026-12-18 | Conocimiento SKMS| Analiza únicamente el archivo adjunto SKMS_CMS_Holding_SRM.xlsx (no inventes IDs externos). Para llenar la pestaña Conocimiento SKMS, extrae todos los marcadores KB-... mencionados en Casos ITIL y Vista impacto CMS y propón 15 artículos candidatos (incluyendo procedimientos, soluciones temporales y lecciones aprendidas derivadas de Servicios, Aplicaciones, Elementos CI y Prácticas ITIL). Muestra la lista con una breve justificación y espera a que yo verifique y seleccione los 6–8 definitivos. | Genero una tabla con los 15 candidatos | De esos canditatos se selecionaron 9 | 
| 2026-12-18 | Vínculos SKMS|Usando únicamente los artículos que aprobé en Conocimiento SKMS y los IDs reales existentes en las hojas Servicios (SER-xxx) y Elementos CI (CI-xxx) de SKMS_CMS_Holding_SRM.xlsx, propón 35 posibles vínculos para la pestaña Vínculos SKMS. Indica cuáles son críticos(trazabilidad directa de los escenarios CAS-001 a CAS-004) y cuáles son complementarios. Esperaré mi revisión y selección para dejar la tabla final lista para copiar a Excel. | Genera una tabla de 35 vinculos| Se selecionaron 22 vinculos |
| 2026-12-18 | Validación | Para validar IDs duplicados y referencias rotas en Excel (en español) entre mis hojas y las de P1, P3, P4 y P6,brindame las fórmulas necesarias para poder realizar la validación correcta | Lista de formulas de excel para poder implementar | Se ingresaron las formulas que se iba a utilizar| 