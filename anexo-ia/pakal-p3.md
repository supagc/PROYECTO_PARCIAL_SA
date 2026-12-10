# Anexo de uso de IA · Pakal · Persona 3

- **Integrante:** Pakal B’alam Rodriguez Espantzay
- **Rol:** Procesos BPMN I y DMN
- **Actividad:** 3
- **Herramienta:** ChatGPT

| Fecha | Actividad | Prompt utilizado (resumen fiel) | Qué devolvió la IA | Qué se corrigió y por qué |
|---|---|---|---|---|
| 2026-12-09 | Actividad 3 | «Ya escogí la persona 3, puedes ayudarme a hacer mi parte como integrante 3 […] Vamos paso a paso para asegurarnos de hacer todo bien y así se acopla bien a lo que tendrán que hacer los demás compañeros». | Borradores de inscripción, publicación, adjudicación y tabla DMN, con imágenes y descripciones. | Se pasó el temporizador de cierre al borde de la ventana de ofertas para interrumpirla a tiempo. Se agregó autorización por monto para publicación y adjudicación, como requiere RF-04.14. Se separó el control periódico de vencimientos del alta. |
| 2026-12-09 | Actividad 3 | «Cuál de los 2 camundas sería mejor utilizar? el 7 u el 8». | Comparación de las plataformas para la demostración. | Se eligió Camunda 8 y se fijó la edición en 8.8. Esta elección permite compartir el ID y las variables de la DMN con Francisco. |
| 2026-12-10 | Actividad 3 | Revisar ambos ZIP del repositorio, Notion, el archivo Draw.io de Kimberly y las capturas de Modeler. Indicar qué subir, qué marcar y cómo verificar Q12,000. | Revisión de formato, coherencia y avisos. Paquete organizado según `develop`. | Se adoptaron los nombres del README y del glosario, se agregó el PNG de la DMN, se incluyó el mensaje de observación a la piscina del proveedor, se modeló el reintento ante la indisponibilidad del antimalware y se fijó el tipo de decisión en las tareas P2 y P3. Se registró la diferencia entre creación y apertura programada que debe armonizarse en 4+1. |

**Validación aportada por el integrante.** Pakal abrió P1, P2, P3 y la DMN en Desktop Modeler y aportó capturas. Se comprobó la visualización de los cuatro archivos y la lectura de la tabla. Los modelos descriptivos muestran la regla de ejecutabilidad aplicada por el Modeler. La DMN aparece sin problemas.

**Validación de la versión de repositorio.** Se importaron los fuentes BPMN y DMN, se regeneraron las imágenes y se comprobaron once casos de reglas FEEL, incluidos Q12,000, los límites y las entradas inválidas. La captura de una instancia ejecutada y completada se registra cuando Francisco complete la demostración grupal.
