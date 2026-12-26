"""Quita el predominio de marrones de las obras de arte (papel tostado, barniz oscurecido) cambiando solo la paleta: las zonas no se tocan y el progreso guardado sigue valiendo.
Uso: python3 tools/arte_color.py carpeta [procesos]. Lee carpeta/dib y escribe carpeta/col."""
import os, sys, json, zlib; import numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Cada gama recorre de oscuro a claro: luminosidad, tono y viveza por los que pasan los antiguos marrones
GAMAS = dict(
    atardecer=((12, 285, 30), (30, 325, 36), (45, 10, 50), (58, 42, 58), (70, 62, 50), (82, 68, 32), (95, 85, 12)),
    coral=((12, 262, 26), (30, 245, 30), (45, 25, 54), (58, 38, 56), (70, 52, 44), (82, 62, 30), (95, 80, 12)),
    joya=((12, 200, 22), (30, 205, 28), (45, 350, 46), (58, 32, 54), (70, 66, 54), (82, 72, 34), (95, 90, 14)),
    crepusculo=((12, 268, 32), (30, 278, 40), (45, 295, 38), (58, 345, 38), (70, 42, 42), (82, 64, 30), (95, 85, 12)),
    laguna=((12, 235, 24), (30, 220, 32), (45, 195, 34), (58, 165, 32), (70, 92, 46), (82, 78, 34), (95, 90, 14)),
    mar=((12, 280, 34), (30, 265, 38), (45, 238, 36), (58, 208, 36), (70, 188, 34), (82, 178, 24), (95, 110, 12)),
    prado=((12, 195, 22), (30, 165, 32), (45, 148, 42), (58, 132, 48), (70, 116, 54), (82, 104, 44), (95, 100, 18)),
    lavanda=((12, 290, 36), (30, 300, 46), (45, 312, 48), (58, 328, 44), (70, 345, 34), (82, 0, 22), (95, 60, 8)),
    fiesta=((12, 285, 34), (30, 262, 38), (45, 215, 34), (58, 350, 52), (70, 72, 62), (82, 98, 50), (95, 95, 18)))
PIEL = ('atardecer', 'crepusculo', 'joya', 'crepusculo', 'coral'); CAMPO = ('laguna', 'crepusculo', 'prado', 'laguna', 'atardecer', 'joya', 'fiesta'); LIBRE = ('mar', 'prado', 'lavanda', 'fiesta', 'laguna', 'crepusculo', 'coral')   # con caras, los tonos medios se quedan en rosas y melocotón
GRUPO = dict(artetelas=LIBRE, arteazulejo=LIBRE, artesalones=LIBRE, arteciudades=LIBRE, arteflores=CAMPO, artepajaros=CAMPO, arteanimales=('atardecer', 'crepusculo', 'joya', 'coral'), artemar=CAMPO, artepaisajes=CAMPO, artejaponpaisaje=CAMPO, artechina=CAMPO, artevidriera=PIEL+('laguna',), arteoriente=PIEL+('laguna',))
PAPEL = ((255, 9), (350, 9), (170, 8), (300, 9), (95, 16), (215, 9))   # tinte del papel: celeste, rosa, menta, lila, limón, agua
def lch(P): return P[:, 0], np.hypot(P[:, 1], P[:, 2]), np.degrees(np.arctan2(P[:, 2], P[:, 1])) % 360
def rampa(g, L):
    g = np.array(g, float); a = np.radians(g[:, 1]); return np.stack([np.interp(L, g[:, 0], g[:, 2]*f(a)) for f in (np.cos, np.sin)], 1)
def pardo(P):
    """De 0 a 1: cuánto tiene de marrón, ocre o papel tostado."""
    L, C, h = lch(P); s = lambda x, a, b: np.clip((x-a)/(b-a), 0, 1); return s(h, np.where(C > 28, 36, 22), np.where(C > 28, 48, 38))*(1-s(h, 100, 114))*s(C, 3, 7)*(1-s(C, np.where(L > 60, 46, 56), np.where(L > 60, 62, 72)))
def recolorear(P, col, semilla):
    """P: paleta en Lab. Devuelve otra del mismo tamaño y orden."""
    r = np.random.default_rng(semilla); L, C, h = lch(P); w = pardo(P); nombres = GRUPO.get(col, PIEL); g = GAMAS[nombres[r.integers(len(nombres))]]; t, tc = PAPEL[r.integers(len(PAPEL))]
    L2 = np.where(L < 40, L, L+np.clip((L-40)/25, 0, 1)*7); L2 = np.minimum(L2, 97); ab = rampa(g, L2); d = np.clip((h-66)/30, -1, 1)[:, None]   # lo rojizo y lo amarillento se separan un poco
    ab = np.stack([ab[:, 0]*np.cos(d[:, 0]*.3)-ab[:, 1]*np.sin(d[:, 0]*.3), ab[:, 0]*np.sin(d[:, 0]*.3)+ab[:, 1]*np.cos(d[:, 0]*.3)], 1)
    # papel: claro y poco vivo. Casi blanco arriba; el tinte crece según oscurece
    pa = np.clip((L-52)/12, 0, 1)*np.clip((27-C)/9, 0, 1); k = tc+np.clip(88-L, 0, 36)*.55; a = np.radians(t+np.clip(88-L, 0, 36)*.9); base = np.array([1.5, 6.]); f = np.clip((94-L)/12, 0, 1); pp = np.stack([k*np.cos(a), k*np.sin(a)], 1)*f[:, None]+base*(1-f)[:, None]
    Lp = np.minimum(L+5, 97); ab = ab*(1-pa)[:, None]+pp*pa[:, None]; L2 = L2*(1-pa)+Lp*pa
    viva = P[:, 1:]*np.clip(1+.18*np.clip(C/20, 0, 1), 1, 1.18)[:, None]; Q = np.column_stack([L*(1-w)+L2*w, viva*(1-w)[:, None]+ab*w[:, None]]); return separar(Q, r)
def separar(Q, r, minimo=7.5):
    """Que ningún par de colores se confunda."""
    Q = Q+r.normal(0, .05, Q.shape)
    for _ in range(80):
        Q = gama(Q); d = Q[:, None]-Q[None]; o = np.clip(Q[:, 0], 0, 34)/34*.4+.6; n = np.sqrt((d**2).sum(2))*np.maximum(o[:, None], o[None]); np.fill_diagonal(n, 99); f = np.clip(minimo-n, 0, None)
        if f.max() < .4: break
        Q = Q+(d/np.maximum(n, .3)[..., None]*f[..., None]*np.array([.6, .45, .45])).sum(1)*.5
    return gama(Q)
def gama(Q):
    """Baja la viveza de lo que la pantalla no puede mostrar."""
    from skimage.color import lab2xyz; Q = Q.copy(); Q[:, 0] = np.clip(Q[:, 0], 8, 97); M = np.array([[3.2406, -1.5372, -.4986], [-.9689, 1.8758, .0415], [.0557, -.2040, 1.0570]])
    for _ in range(14):
        X = Q.copy(); fy = (X[:, 0]+16)/116; fs = np.stack([fy+X[:, 1]/500, fy, np.maximum(fy-X[:, 2]/200, 0)], 1); x = np.where(fs > .2069, fs**3, (fs-16/116)/7.787)*np.array([.95047, 1, 1.08883]); c = x@M.T; mal = (c.min(1) < -.004) | (c.max(1) > 1.004)
        if not mal.any(): break
        Q[mal, 1:] *= .94
    return Q
def a_lab(c):
    from skimage.color import rgb2lab; return rgb2lab(np.array([[int(h[k:k+2], 16) for k in (1, 3, 5)] for h in c])[None]/255.)[0]
def a_hex(Q):
    import cv2; r = np.clip(cv2.cvtColor(Q.astype(np.float32)[None], cv2.COLOR_LAB2RGB)[0], 0, 1); return ['#%02x%02x%02x' % tuple(int(round(v*255)) for v in x) for x in r]
def cabecera(b, **nuevo):
    """Cambia datos de la cabecera de un dibujo sin tocar las zonas."""
    b = zlib.decompress(b, -15); n = i = s = 0
    while True:
        c = b[i]; i += 1; n |= (c & 127) << s; s += 7
        if c < 128: break
    h = json.dumps({**json.loads(b[i:i+n]), **nuevo}, ensure_ascii=False, separators=(',', ':')).encode(); m = len(h); o = bytearray()
    while m > 127: o.append(m & 127 | 128); m >>= 7
    o.append(m); k = zlib.compressobj(9, zlib.DEFLATED, -15, 9); return k.compress(bytes(o)+h+b[i+n:])+k.flush()
def uno(t):
    G, i, col = t; import arte; from mini import mini; b = open(f'{G}/dib/{i}.bin', 'rb').read(); j = arte.decodificar(b); j['colors'] = a_hex(recolorear(a_lab(j['colors']), col, i)); open(f'{G}/col/{i}.bin', 'wb').write(cabecera(b, colors=j['colors'])); mini(j).save(f'{G}/col/{i}.png'); open(f'{G}/col/{i}.json', 'w').write(open(f'{G}/dib/{i}.json').read())
if __name__ == '__main__':
    from multiprocessing import Pool; G = sys.argv[1]; os.makedirs(f'{G}/col', exist_ok=True)
    T = [(G, o[0], c['id']) for c in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arte_seleccion.json'))) for l in c['lotes'] for o in l['obras']]
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as p: print(sum(1 for _ in p.imap_unordered(uno, T, 8)), 'recoloreados')
