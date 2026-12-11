# Anexo de Uso de IA

## Datos del Integrante
* **Nombre:** Kimberly Julissa Estupe Chen
* **Rol:** Arquitecto de software 4+1 
* **Actividades:** Fase 0 (base y glosario), Actividad 4(vistas de escenarios, lógica, fisica, procesos, de desarrollo y 4+1)
* **Herramienta(s) de IA usadas:** Deepseek

---

## Registro de Prompts y Validaciones

| Fecha | Actividad | Prompt utilizado | Qué devolvió la IA | Qué corregimos y por qué (validación) |
|---|---|---|---|---|
| 26-12-09 | Vista de escenarios | Necesito realizar el diagrama de Primera descomposición de este proyecto.Toma como CDU cada RF y como actores a los establecidos en la tabla Roles. No inventes nada mas. Ademas brindame el resumen de la conexiones entre Roles y RF primero ordenado por mayor cantidad de conexiones de Roles y el siguiente con mayor cantidad de conexiones de roles (se envio RF y tabla Roles) | Diagrama de primera descomposición y el resumen de conexiones para su posterior validación | Se valido la correcta conexión, en draw.io unicamente se modifico el orden y se agrego color a las lineas para tener una mejor visualización de las conexiones |
| 26-12-09 | Vista de escenarios | Necesito el diagrama de cada cdu expandido. Respeta la numeración jerárquica y las relaciones de dependencia (<<include>> o <<extend>>). Dibuja el límite del sistema como un rectángulo. Coloca los actores a la izquierda.Dibuja líneas sólidas desde los actores hacia los casos de uso que les corresponden según el punto 3. | Diagramas de casos de uso | Algunos casos de uso resumian los CDU, indicaban por ejemplo 'inicio/cierre de seción' en casos como esos los convertia en dos CDU separados. |
| 26-12-10 | Vista Logica | Ahora necesito los diagramas logicos de cada CDU. Genera un diagrama de secuencia independiente por cada escenario que te he listado.Respeta el orden de las "Lifelines" de izquierda a derecha.Las flechas sólidas (->) son llamadas síncronas; las punteadas (-->) son retornos. | Diagramas de secuencia | Se verifico la seciencia de estos y en algunos casos se eliminaron mensajes incesesarios |
| 26-12-10 | Vista de Procesos | Toman en cuenta los CDU brindame la vista de procesos |Diagramas de Procesos| se invirtio el orden del diagrama, ademas se procedio a colocarlo en una tabla, ya que venia dividido en rectangulos y en orden de izq a derecha de abajo hacia arriba en lugar de arriba hacia abajo
| 26-12-10 | Vista de Desarollo | Necesito un prototipo de como deberia quedar el diagrama de Componentes, divide el diagrama en paquetes rectangulares (Capas) y colocando los componentes adentro.  | Diagrama de Componentes  | Se verifico el diagrama que cumpliara con los requerimientos solicitados
| 26-12-10 | Vista de Fisica | Necesito un prototipo de como deberia quedar el diagrama fisico. Genera el diagrama anidando las cajas como te indiqué. Usa el ícono 3D para los nodos y cajas planas para los pods/artefactos. | Diagrama Fisico | Se verifico el diagrama y se valido que fuera entendible para el cliente |
