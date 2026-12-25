# Colorines

Web instalable (PWA) para colorear por números, pensada para iPad y Apple Pencil. Más de 8000 dibujos, también sin conexión.

- `docs/`: la web completa, lista para GitHub Pages (HTML, CSS y JS sin dependencias).
  - `catalogo.json`: colecciones y lotes. `lotes/*.bin` y `*.webp`: 24 dibujos y sus miniaturas. `sw.js`: generado.
- `docs/trasvase/`: Trasvase, juego de ordenar líquidos por colores, independiente de Colorines. Al cambiarlo, sube el número de `CACHE` en su `sw.js`.
- `tools/`: generador de los dibujos (Python 3, `shapely`, `numpy`, `Pillow`; las obras de arte piden además `opencv-python-headless`, `scikit-image` y `scipy`).
  - `pruebas/`: simulación de cortes de conexión (`node tools/pruebas/cortes.js`).

Probar en local: `python3 -m http.server -d docs 8000`

Tras cambiar la app (`docs/*.js`, `css`, `html`): `python3 tools/empaquetar.py`, para que los dispositivos reciban la versión nueva.

Regenerar los dibujos (alrededor de hora y media con 4 núcleos; se puede interrumpir y seguir):

    python3 tools/build.py trabajo          # los 12 especiales
    python3 tools/generar.py trabajo 4      # las 27 colecciones de tools/familias.py
    python3 tools/empaquetar.py trabajo

Colecciones de obras de arte (la lista está en `tools/arte_seleccion.json`; alrededor de una hora, no toca las demás):

    python3 tools/arte_generar.py trabajo-arte 4
    python3 tools/empaquetar.py --arte trabajo-arte

Las imágenes son del programa Open Access del Metropolitan Museum of Art (Nueva York), publicadas con licencia CC0: obras de dominio público, de uso libre. Cada dibujo lleva el autor y el año cuando se conocen.

Si cambian las zonas de un dibujo ya publicado, se pierde el progreso guardado de ese dibujo.
