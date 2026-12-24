"""Convierte en dibujos las obras de arte_seleccion.json (Met Museum, acceso abierto CC0). Se puede interrumpir y seguir.
Uso: python3 tools/arte_generar.py carpeta [procesos]. Las imágenes se bajan a carpeta/img si no están."""
import os, sys, json, time, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
AQUI = os.path.dirname(os.path.abspath(__file__))
def imagen(G, i):
    import cv2, numpy as np; p = f'{G}/img/{i}.jpg'
    if not os.path.exists(p):
        b = subprocess.run(['curl', '-sSf', '-m', '60', '--retry', '3', f'https://storage.googleapis.com/gcs-public-data--met/{i}/0.jpg'], capture_output=True).stdout; im = cv2.imdecode(np.frombuffer(b, np.uint8), cv2.IMREAD_REDUCED_COLOR_2 if len(b) > 1500000 else 1); k = 1400/max(im.shape[:2])
        im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k < 1 else im; cv2.imwrite(p, im, [1, 90])
    return cv2.imread(p)[..., ::-1].copy()
def uno(t):
    G, i, q = t; f = f'{G}/dib/{i}'; t0 = time.time()
    try:
        import arte; from mini import mini; from generar import revisar
        r = arte.dibujo(imagen(G, i), str(i), '', q, i); b = arte.codificar(*r); j = arte.decodificar(b); revisar(j); n = len(j['regions'])
        q = 0 if n < 1000 else 1 if n < 1750 else 2   # el nivel lo decide el resultado
        if n < 520 or len(j['colors']) < 12: raise RuntimeError(f'pobre: {n} zonas, {len(j["colors"])} colores')
        mini(j).save(f+'.png'); open(f+'.bin.tmp', 'wb').write(b); json.dump([i, q, n, len(j['colors'])], open(f+'.json', 'w')); os.replace(f+'.bin.tmp', f+'.bin'); return f'{i} ok q{q} {n} {len(j["colors"])} {len(b)//1000}kB {time.time()-t0:.1f}s'
    except Exception as e: open(f+'.mal', 'w').write(repr(e)); return f'{i} MAL {str(e)[:120]}'
if __name__ == '__main__':
    from multiprocessing import Pool
    G = sys.argv[1]; [os.makedirs(f'{G}/{x}', exist_ok=True) for x in ('img', 'dib')]; T = [(G, o[0], l['q']) for c in json.load(open(f'{AQUI}/arte_seleccion.json')) for l in c['lotes'] for o in l['obras']]
    T = [t for t in T if not any(os.path.exists(f'{G}/dib/{t[1]}.{x}') for x in ('bin', 'mal'))]; print(len(T), 'por hacer', flush=True)
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4, maxtasksperchild=60) as p:
        for r in p.imap_unordered(uno, T): print(r, flush=True)
