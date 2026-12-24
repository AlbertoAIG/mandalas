"""Convierte una imagen (cuadros, estampas, telas... en dominio público) en un dibujo de zonas numeradas.
Cada frontera entre dos zonas se guarda una sola vez, como un arco compartido: no quedan rendijas y ocupa la mitad."""
import json, math, zlib, heapq, hashlib, numpy as np, cv2
from scipy import ndimage as ndi, sparse
from skimage.measure import label
cv2.setNumThreads(1)
NIVEL = ((650, 1050, 34, 4.4), (1150, 1900, 48, 3.5), (2000, 3600, 72, 2.7))    # zonas mín. y máx., colores, radio mínimo

ENTERAS = {'459112', '462872', '453211'}   # el detector de reglas se equivoca con estas
def sin_regla(im):
    """Corta por el lado donde el museo fotografió su regla de grises: una tira neutra que va de negro a blanco."""
    for lado in range(4):
        v = np.rot90(im, lado); h, w = v.shape[:2]; o = int(h*.72); z = cv2.resize(v[o:].copy(), (240, h-o), interpolation=cv2.INTER_AREA).astype(np.float32); g = z.mean(2); n = cv2.blur(((z.max(2)-z.min(2)) < 20).astype(np.float32), (7, 1)) > .55; filas = []
        for y in range(0, h-o, 3):
            b = np.flatnonzero(np.diff(np.concatenate([[0], n[y].astype(int), [0]]))); t = max(((q-p, p, q) for p, q in zip(b[::2], b[1::2])), default=(0, 0, 0))
            if t[0] < 60: continue
            x = g[y, t[1]+3:t[2]-3]
            if x.max() > 195 and x.min() < 75 and abs(np.corrcoef(x, np.arange(len(x)))[0, 1]) > .9 and y+4 < h-o and np.abs(g[y+3, t[1]+3:t[2]-3]-x).mean() < 7: filas.append(y)
        if len(filas) >= 3: im = np.rot90(v[:o+filas[0]-4], -lado).copy()
    return im
def recortar(im, regla=True):
    """Quita márgenes lisos (paspartú, fondo de la foto) y deja una proporción cómoda."""
    if regla: im = sin_regla(im)
    for _ in range(3):
        L = cv2.cvtColor(im, cv2.COLOR_RGB2LAB).astype(np.float32); h, w = L.shape[:2]; antes = im.shape; c = np.median(np.concatenate([L[:4].reshape(-1, 3), L[-4:].reshape(-1, 3), L[:, :4].reshape(-1, 3), L[:, -4:].reshape(-1, 3)]), 0)
        liso = np.abs(L-c).sum(2) < 26; f, k = liso.mean(1) > .93, liso.mean(0) > .93; lim = .3
        def corre(v):
            n = 0
            while n < len(v)*lim and v[n]: n += 1
            return n
        a, b, e, d = corre(f), corre(f[::-1]), corre(k), corre(k[::-1]); m = 3 if a+b+e+d else 0
        im = im[a+m:h-b-m, e+m:w-d-m]
        if im.shape == antes: break
    h, w = im.shape[:2]; mx, my = int(w*.012), int(h*.012); im = im[my:h-my, mx:w-mx]; h, w = im.shape[:2]
    if w/h > 1.4: q = int((w-h*1.4)/2); im = im[:, q:w-q]
    if h/w > 1.5: q = h-w*1.5; im = im[int(q*.2):h-int(q*.8)]   # de lo muy alto se quita más por abajo: las cabezas van arriba
    return im
def viveza(im):
    a = im.astype(np.float32); rg, yb = a[..., 0]-a[..., 1], (a[..., 0]+a[..., 1])/2-a[..., 2]
    return math.hypot(rg.std(), yb.std())+.3*math.hypot(rg.mean(), yb.mean())
def avivar(im):
    """Los originales están amarillentos u oscuros: se abren los tonos y se sube el color sin pasarse."""
    L = cv2.cvtColor(im, cv2.COLOR_RGB2LAB).astype(np.float32); l = L[..., 0]; p, q = np.percentile(l, (1, 99)); l = np.clip((l-p)/max(q-p, 60)*238+12, 0, 255)
    m = np.median(l); g = np.clip(math.log(.56)/math.log(max(.12, min(.9, m/255))), .62, 1.25); L[..., 0] = 255*(l/255)**g
    ab = L[..., 1:]-128; t = np.percentile(ab.reshape(-1, 2)[l.ravel() > 205], 50, 0) if (l > 205).mean() > .02 else 0; ab = ab-.6*np.asarray(t)*(np.abs(t).sum() < 40)
    c = np.percentile(np.hypot(ab[..., 0], ab[..., 1]), 92); L[..., 1:] = np.clip(ab*np.clip(52/max(c, 8), 1.05, 1.75)+128, 0, 255)
    return cv2.cvtColor(L.astype(np.uint8), cv2.COLOR_LAB2RGB)

def vecinos(R, n):
    a = np.concatenate([R[:, :-1].ravel(), R[:-1].ravel()]); b = np.concatenate([R[:, 1:].ravel(), R[1:].ravel()]); m = a != b; a, b = a[m], b[m]
    M = sparse.coo_matrix((np.ones(len(a)), (np.minimum(a, b), np.maximum(a, b))), (n, n)).tocsr(); M.sum_duplicates(); return M.tocoo()
def fundir(R, L, meta, amin, rmin):
    """Une zonas vecinas, primero las pequeñas y parecidas, hasta el número pedido y sin zonas intocables."""
    n = R.max()+1; A = np.bincount(R.ravel(), minlength=n).astype(float); C = np.stack([np.bincount(R.ravel(), L[..., i].ravel(), n)/A for i in range(3)], 1).tolist(); A = A.tolist(); P = list(range(n)); V = [{} for _ in range(n)]
    M = vecinos(R, n)
    for i, j, k in zip(M.row.tolist(), M.col.tolist(), M.data.tolist()): V[i][j] = k; V[j][i] = k
    vivas = n; ver = [0]*n
    if rmin:
        D = cv2.distanceTransform((np.pad(borde(R), 1, constant_values=True) == 0).astype(np.uint8), cv2.DIST_L2, 5)[1:-1, 1:-1]; rad = ndi.maximum(D, R, np.arange(n)); mala = [bool(x < rmin) for x in rad]
    else: mala = [False]*n
    def mejor(i):
        ci = C[i]; b = None
        for j, k in V[i].items():
            c = C[j]; d = math.sqrt((c[0]-ci[0])**2+(c[1]-ci[1])**2+(c[2]-ci[2])**2); s = (d+3)/k**.35
            if b is None or s < b[0]: b = (s, j, d)
        return b
    def coste(i): b = mejor(i); return None if b is None else (-1e9+A[i] if mala[i] or A[i] < amin else A[i]**.8*(b[2]+2))
    Q = [(coste(i) or 0, i, 0) for i in range(n) if V[i]]; heapq.heapify(Q)
    while Q:
        c, i, v = heapq.heappop(Q)
        if P[i] != i or ver[i] != v or not V[i]: continue
        if c >= 0 and vivas <= meta: break
        j = mejor(i)[1]; a, b = A[i], A[j]; C[j] = [(x*a+y*b)/(a+b) for x, y in zip(C[i], C[j])]; A[j] = a+b; P[i] = j; vivas -= 1
        if mala[j] and A[j] > amin*4: mala[j] = False
        for k, l in V[i].items():
            del V[k][i]
            if k != j: V[j][k] = V[j].get(k, 0)+l; V[k][j] = V[j][k]
        V[i] = {}; ver[j] += 1; q = coste(j)
        if q is not None: heapq.heappush(Q, (q, j, ver[j]))
    for i in range(n):
        r = i
        while P[r] != r: r = P[r]
        while P[i] != r: P[i], i = r, P[i]
    _, S = np.unique(np.array(P), return_inverse=True); return S[R]

def kmeans(X, w, k, semilla):
    r = np.random.default_rng(semilla); C = X[r.choice(len(X), min(k, len(X)), replace=False, p=w/w.sum())]
    for _ in range(14):
        d = ((X[:, None]-C[None])**2).sum(2); a = d.argmin(1); s = np.bincount(a, w, len(C)); C = np.stack([np.bincount(a, w*X[:, i], len(C)) for i in range(3)], 1)[s > 0]/s[s > 0][:, None]
    return C
def zonas(im, meta, colores, rmin, semilla=0):
    """Imagen -> mapa de zonas, color de cada zona y paleta (todo en Lab float)."""
    s = cv2.pyrMeanShiftFiltering(im[..., ::-1].copy(), 6, 13, None, 1)[..., ::-1]; L = cv2.cvtColor(s.astype(np.float32)/255, cv2.COLOR_RGB2LAB); X = L.reshape(-1, 3)[::37]
    C = kmeans(X, np.ones(len(X)), min(24+colores//3, colores+8), semilla).astype(np.float32); mejor = np.full(L.shape[:2], 1e9, np.float32); K = np.zeros(L.shape[:2], np.int32); sg = .7+.18*rmin
    for i, c in enumerate(C):
        d = cv2.GaussianBlur(((L-c)**2).sum(2), (0, 0), sg); m = d < mejor; mejor[m] = d[m]; K[m] = i
    # motas de pocos píxeles: toman el valor de lo que tienen al lado (mucho más rápido que fundirlas una a una)
    for m in (6, 14):
        R = label(K, connectivity=1, background=-1)-1; K = K[tuple(ndi.distance_transform_edt(np.bincount(R.ravel())[R] < m, return_distances=False, return_indices=True))]
    R = label(K, connectivity=1, background=-1)-1; R = fundir(R, L, max(6000, meta*3), 14, 0); amin = 4.7*rmin**2
    for v in range(5):
        n = R.max()+1; R2 = fundir(R, L, int(meta*1.12), amin, rmin); R = R2
        if R.max()+1 == n and v: break
    R0 = R; pide = meta
    for _ in range(5):   # las teselas vecinas que acaban con el mismo color se juntan: se pide de más hasta acercarse a lo previsto
        R, tono = trocear(R0, L, pide, rmin, semilla); n = R.max()+1; A = np.bincount(R.ravel(), minlength=n); M = np.stack([np.bincount(R.ravel(), L[..., i].ravel(), n)/A for i in range(3)], 1); M[:, 0] = np.clip(M[:, 0]+tono, 3, 99); P = paleta(M, A, colores, semilla)
        k = ((M[:, None]-P[None])**2).sum(2).argmin(1); R2 = label(k[R], connectivity=1, background=-1)-1; n = R2.max()+1
        if n > .85*meta: break
        pide = int(pide*min(1.8, 1.1*meta/n))
    return R2, ndi.maximum(k[R], R2, np.arange(n)).astype(int), P
def paleta(M, A, colores, semilla):
    P = kmeans(M, A**.5, colores, semilla)
    # tonos indistinguibles, fuera
    while len(P) > 8:
        d = np.sqrt(((P[:, None]-P[None])**2).sum(2)); O = np.clip(P[:, 0], 0, 34)/34*.55+.45; d *= np.maximum(O[:, None], O[None]); d[np.tril_indices(len(P))] = 1e9; i, j = divmod(int(d.argmin()), len(P))   # los oscuros se distinguen peor
        if d[i, j] > 5.2: break
        P[i] = (P[i]+P[j])/2; P = np.delete(P, j, 0)
    return P
def trocear(R, L, meta, rmin, semilla):
    """Parte las zonas grandes y lisas en teselas alargadas con ligeros cambios de tono, para llegar a las zonas pedidas."""
    n = R.max()+1; falta = meta-n; g = np.random.default_rng(semilla+7); A = np.bincount(R.ravel(), minlength=n); h, w = R.shape
    if falta < 60: return R, np.zeros(n)
    a = 20*rmin*rmin
    for _ in range(40):
        G = A > 2.6*a
        if (A[G]/a).sum() <= falta*1.35: break
        a *= 1.1
    m = G[R]; al = g.choice([1, 1, 1.8, 2.6]); th = g.uniform(-.5, .5) if al < 2 else g.uniform(-.25, .25); y, x = np.mgrid[:h, :w].astype(np.float32); o = lambda s: cv2.resize(g.normal(0, 1, (h//s+3, w//s+3)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    d = math.sqrt(a); X, Y = x+o(60)*d*.45, y+o(60)*d*.45; u, v = (X*math.cos(th)+Y*math.sin(th))/math.sqrt(al), (-X*math.sin(th)+Y*math.cos(th))*math.sqrt(al); lado = h+w+400
    i, j = np.floor((u+200)/d).astype(int), np.floor((v+lado)/d).astype(int); T = int(max(i.max(), j.max()))+4; px, py = g.uniform(.08, .92, (2, T, T)); mejor = np.full(R.shape, 1e9, np.float32); V = np.zeros(R.shape, np.int64); U, Q = (u+200)/d, (v+lado)/d
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            a1, b1 = np.clip(i+di, 0, T-1), np.clip(j+dj, 0, T-1); e = (U-a1-px[a1, b1])**2+(Q-b1-py[a1, b1])**2; q = e < mejor; mejor[q] = e[q]; V[q] = (a1*T+b1)[q]
    N = label(np.where(m, (V+1)*(n+1)+R, R), connectivity=1, background=-1)-1; dueno = ndi.maximum(R, N, np.arange(N.max()+1)).astype(int)
    # los recortes pequeños vuelven a una tesela de la misma zona: el color del dueño manda sobre todo lo demás
    F = np.dstack([dueno[N]*1000., np.zeros(R.shape), np.zeros(R.shape)]); q = N.max()+1
    N2 = fundir(N, F, 0 if q <= 1 else q, 4.7*rmin**2, rmin); n2 = N2.max()+1; du = ndi.maximum(dueno[N], N2, np.arange(n2)).astype(int); return N2, np.where(G[du], g.choice([-6.5, -3.2, 0, 0, 3.2, 6.5], n2), 0)
def borde(R):
    B = np.zeros(R.shape, bool); a = R[:, 1:] != R[:, :-1]; B[:, 1:] |= a; B[:, :-1] |= a; a = R[1:] != R[:-1]; B[1:] |= a; B[:-1] |= a; return B

def arcos(R):
    """Fronteras entre zonas como cadenas de esquinas de píxel -> [(puntos, zona a la izquierda, zona a la derecha)]. -1 = fuera."""
    G = np.pad(R, 1, constant_values=-1); h, w = R.shape; W = w+1; S = {}   # S[nodo] = [(nodo siguiente, izda, dcha)]
    v = G[1:-1, :-1] != G[1:-1, 1:]; y, x = np.nonzero(v); a = y*W+x; vl, vr = G[1:-1, :-1][v], G[1:-1, 1:][v]      # vertical, hacia abajo: izda = derecha de la pantalla
    z = G[:-1, 1:-1] != G[1:, 1:-1]; y2, x2 = np.nonzero(z); b = y2*W+x2; hu, hd = G[:-1, 1:-1][z], G[1:, 1:-1][z]   # horizontal, hacia la derecha: izda = arriba
    for p, q, i, d in zip(np.concatenate([a, b]).tolist(), np.concatenate([a+W, b+1]).tolist(), np.concatenate([vr, hu]).tolist(), np.concatenate([vl, hd]).tolist()): S.setdefault(p, []).append((q, i, d)); S.setdefault(q, []).append((p, d, i))
    esq = {0, w, h*W, h*W+w}; nodo = {p for p, e in S.items() if len(e) != 2 or p in esq}; visto = set(); out = []
    def sigue(p, e):
        c = [p]; i, d = e[1], e[2]; q = e[0]; visto.add((p, q)); visto.add((q, p))
        while q not in nodo and q != c[0]:
            c.append(q); n = next(o for o in S[q] if o[0] != c[-2]); visto.add((q, n[0])); visto.add((n[0], q)); q = n[0]
        c.append(q); out.append((np.array([(k % W, k//W) for k in c], float), i, d))
    for p in nodo:
        for e in S[p]:
            if (p, e[0]) not in visto: sigue(p, e)
    for p in S:
        if p not in nodo and (p, S[p][0][0]) not in visto: sigue(p, S[p][0])
    return out
def suavizar(p, s, tol):
    cerr = (p[0] == p[-1]).all(); n = len(p)
    if n > 3:
        k = np.exp(-np.arange(-6, 7)**2/(2*s*s)); k /= k.sum()
        if cerr: q = p[:-1]; e = np.concatenate([q[-6:], q, q[:6]]) if n > 13 else None
        else: e = np.concatenate([2*p[0]-p[6:0:-1], p, 2*p[-1]-p[-2:-8:-1]]) if n > 7 else None
        if e is not None:
            q = np.stack([np.convolve(e[:, i], k, 'valid') for i in (0, 1)], 1); q = np.concatenate([q, q[:1]]) if cerr else q
            if not cerr: q[0], q[-1] = p[0], p[-1]
            p = q
        elif not cerr: q = p.copy(); q[1:-1] = (p[:-2]+2*p[1:-1]+p[2:])/4; p = q
    if len(p) < 3: return p
    # Douglas-Peucker; un lazo se parte en dos para que no se colapse
    def dp(q): return cv2.approxPolyDP(q.astype(np.float32).reshape(-1, 1, 2), tol, False).reshape(-1, 2)
    if cerr: m = len(p)//2; return np.concatenate([dp(p[:m+1]), dp(p[m:])[1:]])
    return dp(p)

def dibujo(im, id, nombre, q, semilla=0):
    im = avivar(recortar(im, id not in ENTERAS)); h, w = im.shape[:2]; r = np.random.default_rng(semilla); lo, hi, nc, rmin = NIVEL[q]; e = math.sqrt((.65e6, .82e6, 1.05e6)[q]/(w*h)); im = cv2.resize(im, (round(w*e), round(h*e)), interpolation=cv2.INTER_AREA if e < 1 else cv2.INTER_CUBIC); h, w = im.shape[:2]
    W = 1000 if h >= w else round(1000*w/h); f = W/w; H = round(h*f); meta = int(r.integers(lo, hi)); R, k, P = zonas(im, meta, nc, rmin/f, semilla)
    n = len(k); D = cv2.distanceTransform((np.pad(borde(R), 1, constant_values=True) == 0).astype(np.uint8), cv2.DIST_L2, 5)[1:-1, 1:-1]; pos = ndi.maximum_position(D, R, np.arange(n)); rad = D[tuple(np.array(pos).T)]+.5
    # paleta ordenada por tono; zonas ordenadas por posición (comprime mejor)
    rgb = np.clip(cv2.cvtColor(P.astype(np.float32)[None], cv2.COLOR_LAB2RGB)[0], 0, 1); us = np.unique(k); tono = np.degrees(np.arctan2(P[:, 2], P[:, 1]))+20; cr = np.hypot(P[:, 1], P[:, 2])
    orden = sorted(us, key=lambda i: (cr[i] < 9, int((tono[i] % 360)//30) if cr[i] >= 9 else 0, -P[i, 0])); idx = {c: i for i, c in enumerate(orden)}; col = ['#%02x%02x%02x' % tuple(int(round(v*255)) for v in rgb[i]) for i in orden]
    oz = sorted(range(n), key=lambda i: (pos[i][0]//60, pos[i][1])); nz = np.empty(n, int); nz[oz] = np.arange(n); A = []
    for p, i, d in arcos(R):
        t = np.round(suavizar(p, 1.7, .33)*f*5).astype(int); t[:, 0] = np.clip(t[:, 0], 0, W*5); t[:, 1] = np.clip(t[:, 1], 0, H*5); fuerte = i < 0 or d < 0 or np.sqrt(((P[k[i]]-P[k[d]])**2).sum()) > 30; A.append((nz[i] if i >= 0 else -1, nz[d] if d >= 0 else -1, fuerte, t))
    A.sort(key=lambda a: (max(a[0], a[1]), min(a[0], a[1])))
    # un arco abierto que se cierra sobre dos nodos iguales sigue siendo válido: la cadena lo recorre entero
    j = dict(id=id, name=nombre, w=W, h=H, t=2, colors=col); Z = [(idx[k[i]], round((pos[i][1]+.5)*f*5), round((pos[i][0]+.5)*f*5), round(rad[i]*f*5)) for i in oz]
    Z = centrar(j, Z, A); j['v'] = hashlib.sha1(repr((Z, [a[3].tolist() for a in A])).encode()).hexdigest()[:8]; return j, Z, A
def centrar(j, Z, A):
    """Al suavizar los bordes algún número puede quedar fuera de su zona: se lleva al centro del mayor círculo que cabe."""
    from shapely import Polygon, Point, maximum_inscribed_circle; Z = list(Z)
    for i, an in enumerate(cadenas(len(Z), A)):
        g = [q for q in ([p for a in ch for p in (A[a][3] if a >= 0 else A[-a-1][3][::-1])[:-1].tolist()] for ch in an) if len(q) > 2]
        if not g: raise RuntimeError('zona perdida')
        g.sort(key=lambda q: -(max(p[0] for p in q)-min(p[0] for p in q))*(max(p[1] for p in q)-min(p[1] for p in q))); p = Polygon(g[0], g[1:]).buffer(0); c, x, y, r = Z[i]
        if not p.contains(Point(x, y)) or p.boundary.distance(Point(x, y)) < .6*r: l = maximum_inscribed_circle(p if p.geom_type == 'Polygon' else max(p.geoms, key=lambda q: q.area)); a, b = l.coords[0]; Z[i] = (c, round(a), round(b), max(1, round(l.length)))
    if sum(z[3] < 8 for z in Z) > .02*len(Z): raise RuntimeError('zonas intocables')
    return Z
def codificar(j, Z, A):
    o = bytearray()
    def u(n):
        n = int(n)
        while n > 127: o.append(n & 127 | 128); n >>= 7
        o.append(n)
    z = lambda n: u(n*2 if n >= 0 else -n*2-1); h = json.dumps(j, ensure_ascii=False, separators=(',', ':')).encode(); u(len(h)); o += h; u(len(Z)); x0 = y0 = 0
    for c, *_ in Z: u(c)
    for _, x, y, r in Z: z(x-x0); z(y-y0); u(r); x0, y0 = x, y
    u(len(A)); m0 = 0
    for i, d, f, t in A: m = max(i, d); z(m-m0); m0 = m; u((m-min(i, d))*4+(i > d)*2+bool(f))   # la mayor, la distancia a la otra, el sentido y el grosor
    for *_, t in A: u(len(t))
    x0 = y0 = 0
    for *_, t in A:
        x, y = x0, y0
        for a, b in t.tolist(): z(a-x); z(b-y); x, y = a, b
        x0, y0 = t[0].tolist()
    k = zlib.compressobj(9, zlib.DEFLATED, -15, 9); return k.compress(bytes(o))+k.flush()
def cadenas(n, A):
    """Anillos de cada zona encadenando sus arcos (igual que en app.js). Referencia: índice, negativo-1 si va al revés."""
    S = [{} for _ in range(n)]
    for a, (i, d, _, t) in enumerate(A):
        p, q = tuple(t[0]), tuple(t[-1])
        if i >= 0: S[i].setdefault(p, []).append((a, q))
        if d >= 0: S[d].setdefault(q, []).append((-a-1, p))
    out = []
    for s in S:
        an = []
        for p in list(s):
            while s[p]:
                c = []; q = p
                while s.get(q): a, q = s[q].pop(); c.append(a)
                an.append(c)
        out.append(an)
    return out
def decodificar(b):
    b = zlib.decompress(b, -15); i = 0
    def u():
        nonlocal i; n = s = 0
        while True:
            c = b[i]; i += 1; n |= (c & 127) << s; s += 7
            if c < 128: return n
    def z(): n = u(); return n >> 1 if n % 2 == 0 else -(n+1 >> 1)
    n = u(); j = json.loads(b[i:i+n]); i += n; n = u(); C = [u() for _ in range(n)]; Z = []; x = y = 0
    for c in C: x += z(); y += z(); Z.append((c, x, y, u()))
    k = u(); m = 0; A = []
    for _ in range(k): m += z(); t = u(); o = m-(t >> 2); A.append([m, o, t & 1] if t & 2 else [o, m, t & 1])
    N = [u() for _ in range(k)]; x = y = 0
    for a, l in zip(A, N):
        p = []; X, Y = x, y
        for _ in range(l): X += z(); Y += z(); p.append((X, Y))
        x, y = p[0]; a.append(p)
    assert i == len(b); R = []
    for (c, x, y, r), an in zip(Z, cadenas(n, A)):
        g = []
        for ch in an:
            q = []
            for a in ch: t = A[a][3] if a >= 0 else A[-a-1][3][::-1]; q += t[:-1]
            if len(q) > 2: g.append([v*2 for p in q for v in p])
        R.append([c, x/5, y/5, r/5, g])
    # el anillo exterior, primero (los demás son huecos)
    for r in R: r[4].sort(key=lambda a: -(max(a[0::2])-min(a[0::2]))*(max(a[1::2])-min(a[1::2])))
    j['regions'] = R; j['bold'] = []; j['ink'] = [[2, [v*2 for p in a[3] for v in p]] for a in A if a[2]]; return j
