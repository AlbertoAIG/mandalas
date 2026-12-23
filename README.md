# Colorines

Web instalable (PWA) para colorear por números, pensada para iPad y Apple Pencil. Más de 5000 dibujos, también sin conexión.

- `docs/`: la web completa, lista para GitHub Pages (HTML, CSS y JS sin dependencias).
  - `catalogo.json`: colecciones y lotes. `lotes/*.bin` y `*.webp`: 24 dibujos y sus miniaturas. `sw.js`: generado.
- `tools/`: generador de los dibujos (Python 3, `shapely`, `numpy`, `Pillow`).

Probar en local: `python3 -m http.server -d docs 8000`

Tras cambiar la app (`docs/*.js`, `css`, `html`): `python3 tools/empaquetar.py`, para que los dispositivos reciban la versión nueva.

Regenerar los dibujos (alrededor de hora y media con 4 núcleos; se puede interrumpir y seguir):

    python3 tools/build.py trabajo          # los 12 especiales
    python3 tools/generar.py trabajo 4      # las 27 colecciones de tools/familias.py
    python3 tools/empaquetar.py trabajo

Si cambian las zonas de un dibujo ya publicado, se pierde el progreso guardado de ese dibujo.
