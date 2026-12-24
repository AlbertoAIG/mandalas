// Generado por tools/empaquetar.py: no editar a mano.
// La base (app, catálogo y dibujos especiales) se guarda al instalar; los demás lotes los guarda la app en 'colorines-lotes'.
const BASE = 'colorines-base-69e2f97f76';
const ARCHIVOS = ["./", "app.css", "app.js", "catalogo.json", "icons/icon-180.png", "icons/icon-192.png", "icons/icon-512.png", "index.html", "lotes/especiales.e694bc62.bin", "lotes/especiales.e694bc62.webp", "manifest.webmanifest", "portadas-arte.webp", "portadas.webp"];
self.addEventListener('install', e => e.waitUntil(caches.open(BASE).then(c => c.addAll(ARCHIVOS.map(u => new Request(u, { cache: 'no-cache' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('colorines-base-') && n !== BASE).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(r => r || fetch(e.request)));
});
