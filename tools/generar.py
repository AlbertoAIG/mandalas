"""Genera los dibujos de las colecciones, uno por archivo, en una carpeta de trabajo. Reanudable: salta los ya hechos.
Uso: python3 tools/generar.py carpeta [procesos] [familia ...]   (después: tools/empaquetar.py carpeta)"""
import sys, os, json, time, traceback; from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shapely; from shapely.geometry import Polygon; import familias; from motivos import E; from mini import mini; from formato import codificar, decodificar
POR_LOTE = 24; LOTES = (2, 3, 3)                     # lotes de cada nivel en cada colección
META = ((420, 1250), (950, 2100), (1700, 6000))       # zonas que se buscan en cada nivel
INICIO = {'terraza': (2.1, 1.35, 1)}                  # finura de partida de las texturas
F = {f[0]: f for f in familias.FAMILIAS}
def nivel(i): l = (i-1)//POR_LOTE; return 0 if l < LOTES[0] else 1 if l < LOTES[0]+LOTES[1] else 2
def revisar(j):
    """Cada zona debe tener su número dentro y un tamaño que se pueda tocar; juntas cubren el papel."""
    P = [Polygon(list(zip(a[0][0::2], a[0][1::2])), [list(zip(h[0::2], h[1::2])) for h in a[1:]]) for *_, a in j['regions']]; X = shapely.points([(r[1]*10, r[2]*10) for r in j['regions']])
    mal = sum(1 for p, x in zip(P, X) if not (p.is_valid or p.buffer(0).area > .98*p.area) or not p.buffer(0).contains(x))
    if mal: raise RuntimeError(f'{mal} zonas con el número fuera')
    a = sum(p.area for p in P)/100
    if abs(a-j['w']*j['h']) > .012*j['w']*j['h']: raise RuntimeError(f'cubre {a:.0f}')
    if set(r[0] for r in j['regions']) != set(range(len(j['colors']))): raise RuntimeError('colores sin zonas')
def calcular(fam, i):
    q = nivel(i); lo, hi = META[q]; lo = 1400 if fam == 'mandala' and q == 2 else lo; mejor = None; fallo = None
    for sem in (i, i+1000, i+2000):
        E.FINA = INICIO.get(fam, (1, 1, 1))[q]
        for _ in range(4):
            try: j = F[fam][3](f'{fam}-{i}', f'{F[fam][2]} {i}', sem, q).build(); revisar(decodificar(codificar(j)))
            except Exception as e: fallo = e; break   # composición que no sale bien: se prueba otra
            n = len(j['regions']); err = lo-n if n < lo else n-hi if n > hi else 0
            if mejor is None or err < mejor[0]: mejor = (err, j)
            if not err: return j
            E.FINA *= max(.6, (n/(lo*1.12))**.5) if n < lo else min(1.5, (n/(hi*.9))**.5)
        if mejor and mejor[0] < .12*lo: return mejor[1]
    if mejor: return mejor[1]
    raise fallo
def uno(t):
    fam, i, out = t; b = f'{out}/{fam}-{i}'; t0 = time.time()
    try:
        j = calcular(fam, i); c = codificar(j); k = decodificar(c); assert [r[4] for r in k['regions']] == [r[4] for r in j['regions']] and k['bold'] == j['bold'] and [i[1] for i in k['ink']] == [i[1] for i in j['ink']]
        mini(j).save(b+'.png'); open(b+'.json', 'w').write(json.dumps([j['id'], j['name'], len(j['regions']), len(j['colors'])], ensure_ascii=False))
        open(b+'.tmp', 'wb').write(c); os.replace(b+'.tmp', b+'.bin'); return f'{fam}-{i}', len(j['regions']), len(c), time.time()-t0
    except Exception: return f'{fam}-{i}', None, traceback.format_exc()[-400:], time.time()-t0
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); N = POR_LOTE*sum(LOTES)
    T = [(f, i, out) for i in sorted(range(1, N+1), key=lambda i: (i*37) % N) for f in (sys.argv[3:] or F) if not os.path.exists(f'{out}/{f}-{i}.bin')]
    if os.environ.get('MAX'): T = T[:int(os.environ['MAX'])]
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as p:
        for r in p.imap_unordered(uno, T, 1): print(*r[:2], *(r[2:] if r[1] is None else (r[2], round(r[3], 1))), flush=True)
