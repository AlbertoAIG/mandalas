"""Junta los dibujos generados en lotes de 24 y regenera catálogo, portadas y sw.js.
Uso: python3 tools/empaquetar.py carpeta        dibujos de familias.py
     python3 tools/empaquetar.py --arte carpeta colecciones de arte_seleccion.json (no toca las demás)
     sin argumentos: solo sw.js (tras cambios en la app)"""
import os, sys, json, hashlib, struct, io; from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
ESPECIALES = 'terraza biblioteca pueblo gato mariposa navidad pavo-real globos ramo buho tortuga mandala'.split()
def lote(t):
    from PIL import Image
    G, nom, ids, q = t; M = [json.load(open(f'{G}/{i}.json')) for i in ids]; B = [open(f'{G}/{i}.bin', 'rb').read() for i in ids]; P = [Image.open(f'{G}/{i}.png').convert('RGB') for i in ids]
    b = struct.pack(f'<{len(B)+1}I', len(B), *map(len, B))+b''.join(B); w, h = P[0].size; im = Image.new('RGB', (w*6, h*-(-len(P)//6)), 'white')
    for i, p in enumerate(P): im.paste(p, (w*(i % 6), h*(i//6)))
    o = io.BytesIO(); im.save(o, 'webp', quality=46, method=6); o = o.getvalue(); f = f'{nom}.{hashlib.sha1(b+o).hexdigest()[:8]}'
    for x, y in ((b, 'bin'), (o, 'webp')): open(f'{D}/lotes/{f}.{y}', 'wb').write(x)
    return dict(f=f, q=q, kb=round(len(b)/1000), kw=round(len(o)/1000), n=[m[2] for m in M]), [m[1] for m in M]
def portada(p):
    from formato import decodificar; from mini import mini
    return mini(decodificar(open(p, 'rb').read()), fuerza=1)
def titular(b, id, nombre):
    """Pone a un dibujo de arte su identificador y nombre definitivos."""
    import zlib; b = zlib.decompress(b, -15); n = i = s = 0
    while True:
        c = b[i]; i += 1; n |= (c & 127) << s; s += 7
        if c < 128: break
    h = json.dumps({**json.loads(b[i:i+n]), 'id': id, 'name': nombre}, ensure_ascii=False, separators=(',', ':')).encode(); m = len(h); o = bytearray()
    while m > 127: o.append(m & 127 | 128); m >>= 7
    o.append(m); k = zlib.compressobj(9, zlib.DEFLATED, -15, 9); return k.compress(bytes(o)+h+b[i+n:])+k.flush()
def arte(G, sub='col'):
    """Cada obra que salió bien, en su lote. Las que fallaron se saltan antes de numerar."""
    import tempfile; from PIL import Image; from generar import POR_LOTE
    sel = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arte_seleccion.json'))); cat = json.load(open(f'{D}/catalogo.json')); viejo = [c for c in cat if not c.get('arte')]; T = []; N = []; P = []
    with tempfile.TemporaryDirectory(dir=G) as W, Pool(4) as p:
        for c in sel:
            col = dict(id=c['id'], nombre=c['nombre'], uno=c['uno'], arte=1, lotes=[]); k = 0
            for q in (0, 1, 2):
                L = [o for l in c['lotes'] for o in l['obras'] if os.path.exists(f'{G}/{sub}/{o[0]}.json') and json.load(open(f'{G}/{sub}/{o[0]}.json'))[1] == q]
                for a in range(0, len(L), POR_LOTE):
                    ids = []
                    for x, o in enumerate(L[a:a+POR_LOTE]):
                        i = f"{c['id']}-{k*POR_LOTE+x+1}"; nom = f"{c['uno']} {k*POR_LOTE+x+1}"; ids.append(i); d = f'{G}/{sub}/{o[0]}'
                        open(f'{W}/{i}.bin', 'wb').write(titular(open(d+'.bin', 'rb').read(), i, nom+(f'. {o[1]}' if o[1] else ''))); json.dump([i, nom, json.load(open(d+'.json'))[2]], open(f'{W}/{i}.json', 'w')); os.symlink(os.path.abspath(d+'.png'), f'{W}/{i}.png')
                    k += 1; T.append((W, f"{c['id']}-{k}", ids, q)); N.append(col)
            viejo.append(col); P.append(c.get('portada') or [o for l in c['lotes'] for o in l['obras'] if os.path.exists(f'{G}/{sub}/{o[0]}.bin')][-1][0])
        for col, r in zip(N, p.map(lote, T, 1)): col['lotes'].append(r[0])
        P = p.map(portada_arte, [f'{G}/{sub}/{i}.bin' for i in P], 1)
    im = Image.new('RGB', (280*6, 350*-(-len(P)//6)), 'white')
    for i, x in enumerate(P): im.paste(x, (280*(i % 6), 350*(i//6)))
    im.save(f'{D}/portadas-arte.webp', quality=72, method=6); guardar(viejo)
def portada_arte(p):
    from arte import decodificar; from mini import mini
    return mini(decodificar(open(p, 'rb').read()), fuerza=1)
def guardar(cat):
    json.dump(cat, open(f'{D}/catalogo.json', 'w'), ensure_ascii=False, separators=(',', ':')); usados = {l['f'] for c in cat for l in c['lotes']}
    for x in os.listdir(f'{D}/lotes'):
        if x.rsplit('.', 1)[0] not in usados: os.remove(f'{D}/lotes/{x}')
    print(sum(len(l['n']) for c in cat for l in c['lotes']), 'dibujos,', sum(l['kb']+l['kw'] for c in cat for l in c['lotes'])//1000, 'MB')
def todo(G):
    from familias import FAMILIAS; from generar import POR_LOTE, LOTES, nivel; from PIL import Image
    os.makedirs(f'{D}/lotes', exist_ok=True); T = [(G, 'especiales', ESPECIALES, 2)]; N = int(os.environ.get('LOTES', 0))
    for f in FAMILIAS:
        for l in range(sum(LOTES)):
            ids = [f'{f[0]}-{l*POR_LOTE+i+1}' for i in range(POR_LOTE)]
            if all(os.path.exists(f'{G}/{i}.bin') for i in ids): T.append((G, f'{f[0]}-{l+1}', ids, nivel(l*POR_LOTE+1)))
            else: raise SystemExit(f'Faltan dibujos de {f[0]} (lote {l+1})')
    with Pool(4) as p: R = p.map(lote, T, 1); P = p.map(portada, [f"{G}/{f[0]}-{POR_LOTE*sum(LOTES)-PORTADA.get(f[0], 0)}.bin" for f in FAMILIAS], 1)
    cat = [dict(id='especiales', nombre='Los más especiales', ids=ESPECIALES, nombres=R[0][1], lotes=[R[0][0]])]; S = sum(LOTES)
    for k, f in enumerate(FAMILIAS): cat.append(dict(id=f[0], nombre=f[1], uno=f[2], lotes=[r[0] for r in R[1+k*S:1+(k+1)*S]]))
    if os.path.exists(f'{D}/catalogo.json'): cat += [c for c in json.load(open(f'{D}/catalogo.json')) if c.get('arte')]
    im = Image.new('RGB', (280*6, 350*-(-len(P)//6)), 'white')
    for i, p in enumerate(P): im.paste(p, (280*(i % 6), 350*(i//6)))
    im.save(f'{D}/portadas.webp', quality=72, method=6); guardar(cat)
PORTADA = {}   # cuántos puestos antes del último está el dibujo elegido como portada
if __name__ == '__main__':
    if sys.argv[1:2] == ['--arte']: arte(sys.argv[2])
    elif len(sys.argv) > 1: todo(sys.argv[1])
    files = sorted(f for f in (os.path.relpath(os.path.join(r, f), D) for r, _, fs in os.walk(D) for f in fs) if f != 'sw.js' and not os.path.basename(f).startswith('.') and (not f.startswith('lotes/') or f.startswith('lotes/especiales.')))
    v = hashlib.sha1(b''.join(f.encode()+open(f'{D}/{f}', 'rb').read() for f in files)).hexdigest()[:10]
    open(f'{D}/sw.js', 'w').write(f"""// Generado por tools/empaquetar.py: no editar a mano.
// La base (app, catálogo y dibujos especiales) se guarda al instalar; los demás lotes los guarda la app en 'colorines-lotes'.
const BASE = 'colorines-base-{v}';
const ARCHIVOS = {json.dumps(['./']+files)};
self.addEventListener('install', e => e.waitUntil(caches.open(BASE).then(c => c.addAll(ARCHIVOS.map(u => new Request(u, {{ cache: 'no-cache' }})))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('colorines-base-') && n !== BASE).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {{
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(caches.match(e.request, {{ ignoreSearch: true }}).then(r => r || fetch(e.request)));
}});
""")
    print(v, len(files), 'archivos en la base')
