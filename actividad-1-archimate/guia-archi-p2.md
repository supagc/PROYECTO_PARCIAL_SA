# Guía Rápida de Archi — Importación y Sincronización (Susana → Roberto)

Para evitar conflictos editando el mismo archivo `.archimate` al mismo tiempo, ya tienes generado el archivo oficial **ArchiMate Open Exchange XML**:
`actividad-1-archimate/srm-motivacion-migracion.exchange.xml`

---

## Paso 1 — Importar en Archi y exportar tus 2 PNGs

1. Abre **Archi** (ArchiMate 3.x).
2. Ve a **`File → Import → Open Exchange XML File...`**
3. Selecciona `actividad-1-archimate/srm-motivacion-migracion.exchange.xml`.
4. En el panel izquierdo (*Models*), expande **`Views`**; verás tus 2 vistas ya armadas con todos los elementos y relaciones válidas:
   * **`01 - Vista de Motivación y Estrategia`**
   * **`07 - Vista de Plan de Migración y Secuenciación`**
5. Abre cada vista, revisa si quieres acomodar algún texto o línea para que se vea aún más limpia, y ejecuta **`Tools → Validate Model`** (debe quedar sin errores de relación).
6. Exporta cada vista como imagen PNG (**`File → Export → View As Image...`**):
   * `actividad-1-archimate/01-estrategia-motivacion.png`
   * `actividad-1-archimate/07-plan-migracion.png`
7. Guarda también tu modelo como `actividad-1-archimate/srm-p2-estrategia-migracion.archimate` (opcional, como respaldo).

---

## Paso 2 — Cómo lo integra Roberto (Persona 1) en el modelo maestro

Cuando Roberto termine sus 5 vistas (Negocio, Aplicación, Datos, Tecnología, Capas integradas):
1. Roberto abre su modelo maestro `.archimate` en Archi.
2. Va a **`File → Import → Open Exchange XML File...`** (o `Import → Another Model...`) y selecciona tu archivo `srm-motivacion-migracion.exchange.xml` (o `.archimate`).
3. En la Vista de Capas Integradas (`06-capas-integradas.png`), Roberto solo arrastra tus **Capabilities** o **Goals** para conectarlos con sus procesos de negocio (`P1`–`P6`) y con la `Plataforma SRM`.
4. Al final, Roberto exporta el modelo completo unificado como `.archimate` y `.exchange.xml` para el `.zip` final.
