"""Utilidades para construir dibujos por capas y convertirlos en zonas numeradas."""
import math, random, json, colorsys, hashlib, functools
import numpy as np, shapely
from shapely.geometry import Polygon, Point, LineString, MultiPoint, box
from shapely.ops import unary_union, voronoi_diagram, polylabel
from shapely import affinity, set_precision, make_valid
from shapely.strtree import STRtree

def polys(g):
    if g.is_empty: return []
    if g.geom_type == 'Polygon': return [g]
    if hasattr(g, 'geoms'): return [p for q in g.geoms for p in polys(q)]
    return []

def une(ps):
    ps = polys(ps) if hasattr(ps, 'geom_type') else ps
    if len(ps) == 1: return ps[0]
    if not ps: return Polygon()
    try: return shapely.union_all(ps)
    except Exception: return unary_union(polys(shapely.union_all([make_valid(q) for q in ps], grid_size=.1)))

def curve(pts, closed=True, n=7):
    """Curva suave (Catmull-Rom) por los puntos."""
    m = len(pts); out = []
    for i in range(m if closed else m - 1):
        g = (lambda k: pts[k % m]) if closed else (lambda k: pts[min(max(k, 0), m - 1)])
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        for j in range(n):
            t = j / n
            out.append(tuple(.5 * (2*b[k] + (c[k]-a[k])*t + (2*a[k]-5*b[k]+4*c[k]-d[k])*t*t
                                   + (3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in (0, 1)))
    if not closed: out.append(tuple(pts[-1]))
    return out

def blob(pts, n=7): return Polygon(curve(pts, True, n)).buffer(0)
def poly(*pts): return Polygon(pts).buffer(0)
def circ(x, y, r): return Point(x, y).buffer(r, 40 if r > 150 else 16 if r > 25 else 8)
def ell(x, y, rx, ry, a=0): return affinity.rotate(affinity.scale(circ(x, y, 100), rx/100, ry/100), a)
def tube(pts, w, cap=1): return LineString(curve(pts, False)).buffer(w, 6, cap_style=cap)
def mirror(g, x): return affinity.scale(g, -1, 1, origin=(x, 0))
def polar(x, y, r, a): a = math.radians(a); return (x + r*math.cos(a), y + r*math.sin(a))
def sector(x, y, r, a0, a1):
    n = max(2, int(abs(a1-a0)/8))
    return Polygon([(x, y)] + [polar(x, y, r, a0+(a1-a0)*i/n) for i in range(n+1)]).buffer(0)
def voro(seeds, clip):
    return [c for c in (q.intersection(clip) for q in polys(voronoi_diagram(MultiPoint(seeds), envelope=clip.envelope.buffer(300)))) if not c.is_empty]

def petal(x, y, ang, L, W, k=1., p=.75, a=-1, b=1, t0=0, t1=1, n=18, start=0):
    """Pétalo desde (x,y). k<1 acerca lo ancho a la base, k>1 a la punta; p pequeño = más redondo.
    a,b: franja transversal (-1..1); t0,t1: franja longitudinal."""
    A = math.radians(ang); ca, sa = math.cos(A), math.sin(A)
    ts = [t0 + (t1-t0)*(.5-.5*math.cos(math.pi*i/n)) for i in range(n+1)]
    w = lambda t: W/2 * max(0, math.sin(math.pi*min(1, t**k)))**p
    pt = lambda t, s: (x + (start+L*t)*ca - s*w(t)*sa, y + (start+L*t)*sa + s*w(t)*ca)
    return Polygon([pt(t, a) for t in ts] + [pt(t, b) for t in reversed(ts)]).buffer(0)

# ---- texturas: particiones de toda la página que recortan cada pieza en zonas más pequeñas
def t_ondas(R, W, H, h, L, ang=0, amp=.3):
    D = math.hypot(W, H); x0, y0 = W/2-D/2, H/2-D/2; n = int(D/h)+1; m = max(24, int(D/30)); out = []
    def row(i):
        a, b = R.random()*6.3, R.random()*6.3; f, g = R.uniform(3, 6), R.uniform(9, 15)
        return [(x0+D*j/m, y0+i*h+h*amp*(.7*math.sin(a+f*j/m*6.28)+.5*math.sin(b+g*j/m*6.28))) for j in range(m+1)]
    prev = row(0)
    for i in range(1, n+1):
        cur = row(i); st = Polygon(prev+cur[::-1]).buffer(0); x = x0-R.random()*L; cut = lambda: R.uniform(-.6, .6)*h; c0 = 0
        while x < x0+D:
            x1 = x+L*R.uniform(.55, 1.45); c1 = cut(); y = y0+(i-1.5)*h
            q = Polygon(curve([(x-c0, y), (x+c0, y+h), (x-c0, y+2*h)], False, 4)+curve([(x1-c1, y+2*h), (x1+c1, y+h), (x1-c1, y)], False, 4)).buffer(0)
            out += polys(st.intersection(q)); x, c0 = x1, c1
        prev = cur
    return [affinity.rotate(g, ang, origin=(W/2, H/2)) for g in out] if ang else out
def t_hojas(R, W, H, r):
    cs = []; y = -r; k = 0
    while y < H+2*r:
        x = -r+(r*.8 if k % 2 else 0)
        while x < W+r:
            cx, cy, q = x+R.uniform(-.25, .25)*r, y+R.uniform(-.2, .2)*r, r*R.uniform(1.05, 1.3); n = 5; o = R.random()*6
            cs.append(Polygon([(cx+q*(1+.1*math.cos(n*a+o))*math.cos(a), cy+q*(1+.1*math.cos(n*a+o))*math.sin(a)) for a in [6.283*i/26 for i in range(26)]])); x += 1.6*r
        y += .85*r; k += 1
    t = STRtree(cs); out = []
    for i, c in enumerate(cs):
        up = [cs[j] for j in t.query(c) if j > i]; out += polys(c.difference(unary_union(up)) if up else c)
    return out
def t_piedra(R, W, H, a):
    sd = [((i+R.uniform(.12, .88))*a, (j+R.uniform(.12, .88))*a) for i in range(-1, int(W/a)+2) for j in range(-1, int(H/a)+2)]
    return voro(sd, box(-a, -a, W+a, H+a))
def t_ladrillo(R, W, H, w, h):
    out = []; j = 0; y = 0
    while y < H:
        x = -R.random()*w
        while x < W: x1 = x+w*R.uniform(.6, 1.4); out.append(box(x, y, x1, y+h)); x = x1
        y += h
    return out
def t_rombos(R, W, H, a):
    return [poly((x, y-a), (x+a*.7, y), (x, y+a), (x-a*.7, y)) for j in range(int(H/a)+2) for i in range(int(W/a/1.4)+2) for x, y in [(i*a*1.4+(a*.7 if j % 2 else 0), j*a)]]
def t_zigzag(R, W, H, h, a):
    out = []; z = lambda y: [(i*a, y+(h*.45 if i % 2 else -h*.45)) for i in range(int(W/a)+2)]
    for j in range(int(H/h)+2):
        st = Polygon(z(j*h-h)+z(j*h)[::-1]); out += [g for i in range(0, int(W/a)+2, 4) for g in polys(st.intersection(box(i*a, -h*2, i*a+4*a, H+2*h)))]
    return out
TEX = dict(ondas=t_ondas, hojas=t_hojas, piedra=t_piedra, ladrillo=t_ladrillo, rombos=t_rombos, zigzag=t_zigzag)

def tone(hx, k):
    r, g, b = (int(hx[i:i+2], 16)/255 for i in (1, 3, 5)); h, l, sa = colorsys.rgb_to_hls(r, g, b)
    if k == 0: return hx
    # luces hacia el amarillo y sombras hacia el azul, como en una ilustración
    tgt = .15 if k > 0 else .68; dh = ((tgt-h+.5) % 1)-.5; h = (h+max(-.022, min(.022, dh))*abs(k)) % 1
    step = .085 if l < .8 or k < 0 else .05
    l = max(.06, min(.985, l+step*k)); return '#%02x%02x%02x' % tuple(round(v*255) for v in colorsys.hls_to_rgb(h, l, sa*(.97 if k > 0 else 1)))
def lab(hx):
    c = [int(hx[i:i+2], 16)/255 for i in (1, 3, 5)]; c = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in c]
    X, Y, Z = (.4124*c[0]+.3576*c[1]+.1805*c[2])/.9505, .2126*c[0]+.7152*c[1]+.0722*c[2], (.0193*c[0]+.1192*c[1]+.9505*c[2])/1.089
    f = lambda t: t**(1/3) if t > .008856 else 7.787*t+16/116
    return 116*f(Y)-16, 500*(f(X)-f(Y)), 200*(f(Y)-f(Z))

class Quad:
    """Superficie en perspectiva: coordenadas u,v (0..1) sobre cuatro esquinas."""
    def __init__(s, a, b, c, d, bulge=0): s.q, s.k = (a, b, c, d), bulge
    def __call__(s, u, v):
        a, b, c, d = s.q; k = s.k*math.sin(math.pi*u)*(2*v-1)
        return tuple((a[i]*(1-u)+b[i]*u)*(1-v)+(d[i]*(1-u)+c[i]*u)*v+(k if i else 0) for i in (0, 1))
    def p(s, *uv):
        out = []
        for (u0, v0), (u1, v1) in zip(uv, uv[1:]+uv[:1]): out += [s(u0+(u1-u0)*t/6, v0+(v1-v0)*t/6) for t in range(6)]
        return Polygon(out).buffer(0)
    def cell(s, u0, v0, u1, v1): return s.p((u0, v0), (u1, v0), (u1, v1), (u0, v1))
    def dia(s, u, v, du, dv): return s.p((u, v-dv), (u+du, v), (u, v+dv), (u-du, v))

class Drawing:
    def bandas(s, Q, cols, bandas, n=9):
        """Tejido con franjas de motivos. bandas: letras z(igzag) r(ombos) c(uadros) l(isa) p(untos) t(riángulos)"""
        h = 1/len(bandas); m = len(cols)
        for i, b in enumerate(bandas):
            v0, v1 = i*h, (i+1)*h; A, B, C = cols[i % m], cols[(i+1) % m], cols[(i+2) % m]; s.add(Q.cell(0, v0, 1, v1), A)
            for j in range(n):
                u0, u1 = j/n, (j+1)/n; um, vm = (u0+u1)/2, (v0+v1)/2
                if b == 'r': s.add(Q.dia(um, vm, .5/n, h*.44), B); s.add(Q.dia(um, vm, .24/n, h*.2), C)
                elif b == 'c': s.add(Q.cell(u0, v0, um, vm), B); s.add(Q.cell(um, vm, u1, v1), B); s.add(Q.cell(um, v0, u1, vm), C)
                elif b == 't': s.add(Q.p((u0, v1), (um, v0+h*.1), (u1, v1)), B)
                elif b == 'z': s.add(Q.p((u0, v0+h*.65), (um, v0+h*.12), (u1, v0+h*.65), (u1, v0+h*.95), (um, v0+h*.42), (u0, v0+h*.95)), B)
                elif b == 'p': s.add(Q.dia(um, vm, .28/n, h*.3), C)
                elif b == 'l' and j % 3 == 0: s.add(Q.cell(u0, v0+h*.3, u0+2/n, v0+h*.7), B)
    def __init__(s, id, name, W, H, pal, seed=1, tex=None, base=('capas', 260), max_colors=84):
        """tex: color -> (textura, parámetros...). También vale 'color:nombre' con nombre en tex."""
        s.tex, s.base, s.max_colors, s.min_r, s.variante = tex or {}, base, max_colors, 2.7, seed % 3
        s.id, s.name, s.W, s.H, s.pal = id, name, W, H, pal
        s.layers, s.inks, s.R, s.xf = [], [], random.Random(seed), None
    def T(s, g):
        if s.xf:
            for f in s.xf: g = f(g)
        return g
    def add(s, g, c, clip=None):
        if c.split(':')[0] not in s.pal: raise KeyError(f'{s.id}: color {c}')
        if not g.is_valid: g = une(make_valid(g))
        if clip is not None: g = g.intersection(clip if clip.is_valid else clip.buffer(0))
        g = s.T(g)
        if not g.is_empty: s.layers.append((g, c))
    def ink(s, pts, w=2, smooth=True):
        s.inks.append((s.T(LineString(curve(pts, False) if smooth else pts)), w, len(s.layers)))

    # ---- piezas reutilizables
    def bands(s, y0, y1, cols, amp=10, freq=1.5, x0=0, x1=None, clip=None):
        x1 = s.W if x1 is None else x1; n = len(cols)
        for i, c in enumerate(cols):
            y = y0 + (y1-y0)*i/n; ph = s.R.random()*6.3
            top = [(x0+(x1-x0)*j/48, y + (amp*math.sin(ph+freq*6.283*j/48) if i else 0)) for j in range(49)]
            s.add(Polygon(top+[(x1, y1), (x0, y1)]).buffer(0), c, clip)
    def leaf(s, x, y, a, L, W, c1, c2, k=.8, p=.8):
        s.add(petal(x, y, a, L, W, k, p, -1, 0), c1); s.add(petal(x, y, a, L, W, k, p, 0, 1), c2)
    def daisy(s, x, y, r, n, cols, mid, off=0, split=False, w=None):
        w = w or 6.283*r/n*.95
        for i in range(n):
            a = off+360*i/n; c = cols[i % len(cols)]
            if split: s.leaf(x, y, a, r, w, cols[0], cols[1], 1.3, .55)
            else: s.add(petal(x, y, a, r, w, 1.4, .55), c)
        for j, c in enumerate(mid): s.add(circ(x, y, r*.32*(1-j/len(mid))), c)
    def dahlia(s, x, y, r, rings, n, cols, mid, p=.65):
        for i in range(rings):
            rr = r*(1-i/(rings+.6))
            for j in range(n): s.add(petal(x, y, (j+.5*(i % 2))*360/n, rr, 6.283*rr/n*1.12, 1.6, p), cols[(i+(j % 2)*(len(cols) > 3)) % len(cols)])
        s.add(circ(x, y, r*.17), mid)
    def rose(s, x, y, r, cols, off=0):
        for i, (f, n) in enumerate([(1, 6), (.74, 5), (.5, 4), (.3, 3)]):
            for j in range(n):
                q = polar(x, y, r*f*.55, off+i*31+360*j/n)
                s.add(circ(*q, r*f*.52), cols[(i+j % 2) % len(cols)])
        s.add(circ(x, y, r*.14), cols[-1])
    def sunflower(s, x, y, r, c1, c2, m1, m2, m3, n=16):
        for j in range(n): s.add(petal(x, y, (j+.5)*360/n, r, 6.283*r/n*1.1, 1.3, .8), c2)
        for j in range(n): s.add(petal(x, y, j*360/n, r*.88, 6.283*r/n*.9, 1.3, .8), c1)
        s.add(circ(x, y, r*.46), m1)
        for j in range(12): s.add(circ(*polar(x, y, r*.35, j*30), r*.075), m3)
        s.add(circ(x, y, r*.25), m2); s.add(circ(x, y, r*.12), m3)
    def tulip(s, x, y, r, a, c1, c2, c3):
        for da, c in ((-24, c2), (24, c2), (-11, c1), (11, c3)): s.add(petal(x, y, a+da, r*1.5, r*.85, .8, .7), c)
        s.add(petal(x, y, a, r*1.3, r*.75, .75, .7), c1)
    def scales(s, clip, r, cols, dy=.75, inner=None):
        x0, y0, x1, y1 = clip.bounds; rows = int((y1-y0)/(r*dy))+2
        for i in range(rows, -1, -1):
            y = y0+i*r*dy-r*.5; x = x0-r+(r if i % 2 else 0); j = 0
            while x < x1+r:
                s.add(circ(x, y, r*1.06), cols[(i+j*(len(cols) > 3)) % len(cols)], clip)
                if inner: s.add(circ(x, y+r*.45, r*.36), inner, clip)
                x += 2*r; j += 1
    def star(s, x, y, r, c1, c2, n=5, inner=.45, off=-90):
        for i in range(n):
            a = off+360*i/n; tip = polar(x, y, r, a)
            s.add(poly((x, y), tip, polar(x, y, r*inner, a+180/n)), c1)
            s.add(poly((x, y), tip, polar(x, y, r*inner, a-180/n)), c2)
    def fish(s, x, y, L, a, body, fin, eye='negro', white='blanco'):
        old = s.xf; s.xf = [lambda g: affinity.rotate(affinity.translate(g, x, y), a, origin=(x, y))]+(old or [])
        h = L*.55
        for da in (-28, 28): s.add(petal(-L*.32, 0, 180+da, L*.38, L*.2, 1.2, .7), fin[0])
        s.add(petal(-L*.2, -h*.25, -62, L*.42, L*.3, .8, .7), fin[-1]); s.add(petal(-L*.1, h*.2, 100, L*.32, L*.2, .8, .7), fin[-1])
        n = len(body)
        for i, c in enumerate(body): s.add(petal(L/2, 0, 180, L*.95, h, .75, .62, t0=i/n, t1=(i+1)/n), c)
        s.add(petal(L*.02, h*.05, 170, L*.24, L*.15, 1.2, .7), fin[0])
        s.add(circ(L*.3, -h*.1, L*.065), white); s.add(circ(L*.31, -h*.1, L*.033), eye)
        s.xf = old

    # ---- de capas a zonas
    def split(s, p, c):
        """Trocea una pieza según su textura -> [(polígono, color, tono)]"""
        base, _, t = c.partition(':'); spec = s.tex.get(c) or s.tex.get(t) or s.tex.get(base, s.base)
        if spec is None: return [(p, base, 0)]
        area = p.area
        if spec[0] == 'capas':
            if area < spec[1]: return [(p, base, 0)]
            r = shapely.maximum_inscribed_circle(p, 1.).length
            if r < 2.4*s.min_r: return [(p, base, 0)]
            w = min(max(1.25*s.min_r, r*.3), 13); out = []; rest = p; q = p
            for tn in ((-1,) if r < 5.2*s.min_r else (-1, 0)):
                d = w if tn else 2.1*w
                q = une(make_valid(affinity.translate(p.buffer(-d, 5), -.45*d, -.45*d)).intersection(p, grid_size=.1))
                out += [(g, base, tn) for g in polys(rest.difference(q, grid_size=.1))]; rest = q
            return out+[(g, base, 1 if r >= 5.2*s.min_r else 0) for g in polys(rest)]
        if area < 420*(s.min_r/2.7)**2: return [(p, base, 0)]
        cells, tree = particion(spec, s.H, s.variante)
        k = tree.query(p); rnd = s.R2
        tonos = (-1, 0, 0, 1, 1, -1, 0) if spec[0] in ('zigzag', 'ladrillo', 'rombos') else (-1, 0, 0, 1, 1, -1, 0, 0, 2, -2, 0, 1)
        out = []; shapely.prepare(p); C = cells[k]; dentro = shapely.contains_properly(p, C)
        for g, ok in zip(C, dentro):
            tn = rnd.choice(tonos)
            if ok: out.append((g, base, tn))
            else: out += [(h, base, tn) for h in polys(g.intersection(p, grid_size=.1)) if h.area > .3]
        return out
    def build(s, min_r=None, min_area=None):
        min_r = s.min_r = min_r or s.min_r; min_area = min_area or 4.7*min_r**2
        page = box(0, 0, s.W, s.H); s.R2 = random.Random(9); z = []; bold = []
        valid = lambda p: p if p.is_valid else max(polys(make_valid(p)), key=lambda q: q.area)
        L = []
        for g, c in s.layers:
            if not g.is_valid: g = make_valid(g)
            L.append(une(set_precision(g.intersection(page), .1)))
        # Se cruzan todos los contornos a la vez y cada cara resultante es de la capa más alta que la contiene
        L = np.array(L, dtype=object); tree = STRtree(L); a, b = tree.query(L, predicate='covered_by'); ver = np.ones(len(L), bool); ver[a[b > a]] = False
        caras = np.array(polys(shapely.polygonize([shapely.union_all(shapely.boundary(L[ver]), grid_size=.1)])), dtype=object)
        f, t = tree.query(shapely.point_on_surface(caras), predicate='within'); arriba = np.full(len(caras), -1); np.maximum.at(arriba, f, t)
        grupos = {}
        for k, c in zip(arriba, caras):
            if k >= 0: grupos.setdefault(int(k), []).append(c)
        vis = [Polygon()]*len(L)
        for k, g in grupos.items():
            u = shapely.coverage_union_all(g) if len(g) > 1 else g[0]
            vis[k] = u if u.is_valid else make_valid(u)
        falta = s.W*s.H-sum(q.area for v in vis for q in polys(v))
        if abs(falta) > .0012*s.W*s.H: raise RuntimeError(f'{s.id}: fondo sin cubrir {falta:.0f}')
        for v, (g, c) in zip(vis, s.layers):
            for p in polys(v):
                if p.area <= .5: continue
                p = valid(p)
                if p.area > 5*min_area: bold.append(p)
                o = len(bold)
                for q, k, t in s.split(p, c):
                    if q.area > .3: z.append([valid(q), (k, t), o])
        inks = []
        for g, w, n in s.inks:
            g = g.intersection(page); tapa = [L[j] for j in tree.query(g) if j >= n]
            if tapa: g = g.difference(une([q for t in tapa for q in polys(t)]).buffer(w/2))
            inks += [(q, w) for q in getattr(g, 'geoms', [g]) if q.geom_type == 'LineString' and q.length > 1.5]
        def circulos(ps):
            c = shapely.maximum_inscribed_circle(np.array(ps, dtype=object), .35); co = shapely.get_coordinates(c)
            return [((a[0], a[1]), math.dist(a, b)) for a, b in zip(co[0::2], co[1::2])]
        lab_ = circulos([q[0] for q in z])
        # Las zonas demasiado pequeñas para tocarlas se funden con la vecina de mayor contacto
        while True:
            live = [i for i in range(len(z)) if z[i]]
            bad = sorted((i for i in live if lab_[i][1] < min_r or z[i][0].area < min_area), key=lambda i: z[i][0].area)
            if not bad: break
            G = [z[i][0] for i in live]; tree = STRtree(G); touched = set(); nuevas = []
            # inglete: GEOS 3.14 devuelve vacío con uniones redondas y distancias mínimas
            B = shapely.buffer([z[i][0] for i in bad], .15, join_style='mitre'); qi, qj = tree.query(B)
            try: ar = shapely.area(shapely.intersection(B[qi], np.array(G, dtype=object)[qj]))
            except Exception: ar = shapely.area(shapely.intersection(shapely.make_valid(B)[qi], shapely.make_valid(np.array(G, dtype=object))[qj]))
            vec = {}
            for x, y, l in zip(qi, qj, ar): vec.setdefault(bad[x], []).append((l, live[y]))
            for i in bad:
                if i in touched: continue
                best = None
                for l, j in vec.get(i, ()):
                    if j == i or j in touched or l <= 0: continue
                    l *= (1.5 if z[j][1] == z[i][1] else 1)*(3 if z[j][2] == z[i][2] else 1)
                    if best is None or l > best[0]: best = (l, j)
                if not best: continue
                j = best[1]; u = unary_union([z[i][0].buffer(.06, join_style=2), z[j][0].buffer(.06, join_style=2)]).buffer(-.06, join_style=2)
                u = polys(make_valid(set_precision(make_valid(u), .1)))
                if not u: continue
                z[j][0] = max(u, key=lambda q: q.area); z[i] = None; touched |= {i, j}; nuevas.append(j)
            if not nuevas: break
            for j, l in zip(nuevas, circulos([z[j][0] for j in nuevas])): lab_[j] = l
        z = [(q[0], q[1], l) for q, l in zip(z, lab_) if q]
        # Paleta: tonos reales, fusionando los que no se distinguirían
        area = {}
        for p, k, _ in z: area[k] = area.get(k, 0)+1
        hexs = {k: tone(s.pal[k[0]], k[1]) for k in area}; cnt = {}
        for k, n in area.items(): cnt[hexs[k]] = cnt.get(hexs[k], 0)+n
        H = list(cnt); N = [cnt[h] for h in H]; V = np.array([lab(h) for h in H]); a = {h: h for h in H}; vivos = len(H)
        M = np.sqrt(((V[:, None]-V[None])**2).sum(-1)); M[np.tril_indices(len(H))] = np.inf
        while vivos > 1:
            i, j = divmod(int(M.argmin()), len(H))
            if M[i, j] > 7.5 and vivos <= s.max_colors: break
            if N[i] < N[j]: i, j = j, i
            N[i] += N[j]; a = {k: (H[i] if v == H[j] else v) for k, v in a.items()}; M[j, :] = M[:, j] = np.inf; vivos -= 1
        of = {k: a[hexs[k]] for k in area}
        def key(hx):
            h, l, sa = colorsys.rgb_to_hls(*(int(hx[i:i+2], 16)/255 for i in (1, 3, 5)))
            return (1, 0, -l) if sa < .12 else (0, int(((h+.03) % 1)*12), -l)
        order = sorted(set(of.values()), key=key); idx = {c: i for i, c in enumerate(order)}
        ring = lambda r, t=.25: [round(v*5)*2 for xy in list(r.simplify(t).coords)[:-1] for v in xy]
        z.sort(key=lambda q: (idx[of[q[1]]], q[2][0][1]))
        out = dict(id=s.id, name=s.name, w=s.W, h=s.H, colors=order,
            regions=[[idx[of[c]], round(l[0][0], 1), round(l[0][1], 1), round(l[1], 1), [ring(p.exterior)]+[ring(h) for h in p.interiors if Polygon(h).area > 1]] for p, c, l in z],
            bold=[ring(r, .35) for p in bold for r in [p.exterior, *p.interiors]],
            ink=[[w, [round(v*5)*2 for xy in g.coords for v in xy]] for g, w in inks])
        out['v'] = hashlib.sha1(json.dumps(out['regions']).encode()).hexdigest()[:8]
        return out

@functools.lru_cache(160)
def particion(spec, H, variante):
    c = TEX[spec[0]](random.Random(repr((spec, variante))), 1000, H, *spec[1:])
    c = np.array([q for g in c for q in polys(set_precision(make_valid(g), .1))], dtype=object); return c, STRtree(c)
