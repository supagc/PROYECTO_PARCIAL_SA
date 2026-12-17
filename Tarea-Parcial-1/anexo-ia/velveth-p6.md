# Anexo de Uso de IA

## Datos del Integrante
* **Nombre:** Velveth Nayely Pérez Yas
* **Rol:** Arquitecta de software, responsable del diseño de los cinco estilos arquitectónicos
* **Actividad(es):** Actividad 5 (cinco diagramas de componentes y diagramas de secuencia como material complementario)
* **Herramienta(s) de IA usadas:** ChatGPT y Claude

---

## Registro de Prompts y Validaciones

| Fecha | Actividad | Prompt utilizado (resumen fiel) | Qué devolvió la IA | Qué corregimos y por qué (validación) |
|---|---|---|---|---|
| 2026-12-10 | Act. 5 | Explícame las características de los cinco estilos arquitectónicos y proporciona la página oficial de UML para repasar la notación de los diagramas de componentes. | Orientación sobre los estilos arquitectónicos y ejemplos de diagramas de componentes. | Se tomaron los ejemplos como referencia de notación y se contrastaron las propuestas posteriores con el material del curso, el enunciado y el RFP. |
| 2026-12-10 a 2026-12-11 | Act. 5 | Revisa las propuestas de los cinco estilos arquitectónicos tomando como referencia el enunciado, el RFP y la arquitectura 4+1. | Borradores de diagramas de componentes en PlantUML. | Se detectaron relaciones desordenadas, comentarios innecesarios y poca diferenciación entre algunos estilos. Se solicitaron ajustes tomando como referencia el material del curso y los diagramas de componentes compartidos. |
| 2026-12-10 a 2026-12-11 | Act. 5 | Genera los cinco diagramas de componentes en PlantUML utilizando `glosario.md`, `common.puml` y la arquitectura 4+1. Revisa la distribución de los elementos según las capturas de los diagramas renderizados. | Propuestas en PlantUML y versiones corregidas. | Al visualizar los diagramas en Visual Studio Code se identificaron etiquetas superpuestas, elementos desordenados y problemas con los colores. Se solicitaron ajustes de distribución y se utilizaron valores de color directos en los diagramas sin modificar `common.puml`. |
| 2026-12-11 | Act. 5 | Revisa los diagramas de las arquitecturas monolítica y de tres capas. Verifica que los módulos y las tecnologías sean coherentes con el alcance del SRM, el RFP y la arquitectura 4+1. | Borradores de componentes y secuencias con observaciones técnicas. | Se revisaron los nombres de los ocho módulos según `glosario.md` y las tecnologías de la arquitectura 4+1. Se distinguieron las decisiones de diseño de los requisitos obligatorios del RFP y se mantuvo una sola unidad de despliegue del backend en ambos estilos. |
| 2026-12-11 | Act. 5 | Revisa el uso de Redis Pub/Sub y el alcance de la auditoría en la arquitectura monolítica. Incluye la hora oficial del servidor para Gestión de eventos y Gestión de subastas y verifica las conexiones de PostgreSQL en las arquitecturas hexagonal y cebolla. | Observaciones técnicas y versiones corregidas de los diagramas. | Se verificó que Redis Pub/Sub correspondiera a Gestión de subastas, que la auditoría al SIEM no se limitara a Autenticación y que Gestión de eventos y Gestión de subastas utilizaran el reloj sincronizado por NTP (RNF-13). Se solicitó representar las dos conexiones del adaptador de PostgreSQL, una hacia la base principal y otra hacia la réplica de lectura. |
| 2026-12-11 | Act. 5 | Genera un diagrama de secuencia por cada estilo arquitectónico que represente el registro de una nueva versión de cotización antes del cierre. Considera los requerimientos RF-04.3 a RF-04.8 y RNF-13. | Cinco diagramas de secuencia en PlantUML y observaciones sobre los flujos. | Se revisó que la validación del cierre utilizara la hora del servidor y no la caché ni la réplica de lectura. Se conservaron las secuencias sin modificaciones manuales como material complementario para comprobar el flujo de la petición en cada estilo. Los diagramas de componentes se mantuvieron como modelos principales de la actividad. |
