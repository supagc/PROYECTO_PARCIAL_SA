# Actividad 1 — Arquitectura Empresarial en ArchiMate

## Modelo maestro

`srm-modelo-maestro.exchange.xml` contiene las 7 vistas (01–07). Une las capas de P1 con la motivación y la migración de P2.
Se genera con `python3 generar_modelo_maestro.py`, que lee `srm-motivacion-migracion.exchange.xml`.

1. Archi → `File → Import → Open Exchange XML Model…` → `srm-modelo-maestro.exchange.xml`.
2. Ajustar el layout a mano si hace falta y correr `Tools → Validate Model`.
3. `File → Save As…` → `srm-modelo-maestro.archimate`. El generador es la fuente: si se cambia algo en Archi a mano, pasarlo también al `.py` o se pierde al regenerar.
4. `File → Export → View As Image…` para cada vista y `File → Export → Model to Open Exchange File…` para el `.zip`.

Sin abrir la interfaz (regenera `.archimate` y las imágenes de las 7 vistas en `html/<modelo>/images/`):

```bash
~/Descargas/Archi/Archi -application com.archimatetool.commandline.app -consoleLog -nosplash \
  --xmlexchange.import srm-modelo-maestro.exchange.xml --saveModel srm-modelo-maestro.archimate \
  --html.createReport /tmp/srm-html
```

Subir aquí:
- Modelo maestro `.archimate` y exportación `.exchange.xml` (Roberto — P1)
- Modelo parcial de Motivación/Estrategia y Migración para importar al maestro (Susana — P2)
- Exportación en PNG de las 7 vistas obligatorias:
  1. `01-estrategia-motivacion.png` (P2)
  2. `02-capa-negocio.png` (P1)
  3. `03-capa-aplicacion.png` (P1)
  4. `04-capa-datos.png` (P1)
  5. `05-capa-tecnologia.png` (P1)
  6. `06-capas-integradas.png` (P1)
  7. `07-plan-migracion.png` (P2)
- Memoria explicativa de 3 a 5 páginas (`memoria-actividad-1.md`).
