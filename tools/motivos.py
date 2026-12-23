"""Paletas temáticas y motivos reutilizables. Los motivos se dibujan en coordenadas locales (0,0) con d.en(x, y, escala)."""
from kit import *
from contextlib import contextmanager

CIELOS = dict(dia=['#6fb0e6', '#94c8ee', '#b9def4', '#daeff8', '#f6f4e2'], tarde=['#7a78bd', '#b07fb3', '#e08a9d', '#f8ab8c', '#fdd9a5'], noche=['#131d49', '#20317a', '#34509f', '#5577bf', '#8ea9de'],
    alba=['#a7a3d8', '#cbb0da', '#efc0cf', '#fbd6c0', '#fdeecb'], turquesa=['#3f9fb0', '#6fbfc4', '#9dd8d2', '#c9ebe0', '#f1f7e3'], oro=['#e58b4c', '#f1a95b', '#f8c674', '#fcdf9e', '#fff3d0'], bruma=['#8fa3b8', '#aabccb', '#c6d3dc', '#dfe6ea', '#f5f2ea'])
VERDES = dict(verano=['#1f5a3c', '#2f8550', '#63ad5b', '#a5cf74'], oliva=['#46532a', '#6d7d38', '#9aa550', '#cdce82'], pino=['#143f3a', '#22685a', '#4a9a80', '#93c9a8'], otono=['#7d3a1d', '#b9622a', '#dd9638', '#f0c763'], menta=['#22685f', '#3f9c86', '#7cc7a5', '#bfe5c1'])
ACENTOS = [['#c9303e', '#ee8a2e', '#f6c53a', '#2f66b5', '#7b4a9e'], ['#d6457f', '#8f5cc0', '#4c9fd6', '#f4b13f', '#38a08f'], ['#b5423a', '#d98a3d', '#3c7f86', '#e6c25a', '#6a4a7c'], ['#e2606a', '#f3a27a', '#5fa8a0', '#f5cf6b', '#5a6fb0'], ['#a3324f', '#d4649a', '#e9a23c', '#3f8f66', '#38598f'],
    ['#2c6fae', '#28a0a8', '#f2c14e', '#e8684a', '#8a5aa8'], ['#cf5b30', '#e9a13b', '#8a9a3c', '#a83a4e', '#386a7a'], ['#e0559c', '#f58f5c', '#ffd25a', '#4cb0c9', '#7a62c9'], ['#8b3fa0', '#d94f6b', '#3b7fcf', '#5fb56a', '#f0a830'], ['#1f7a7a', '#c8486a', '#edb84c', '#5a4a9a', '#e07a4a'],
    ['#b8543f', '#e3b04b', '#4f7f5f', '#d98c8c', '#435e8a'], ['#d23b3b', '#2e8b6f', '#f0b93a', '#3a64a8', '#e98aa6']]
MADERAS = [['#5a3420', '#8a5230', '#b67a48', '#dcae78'], ['#4a3a33', '#75604f', '#a08a70', '#cdbb9a'], ['#6b2f22', '#9c4a30', '#c97a4c', '#e9b487']]
PAREDES = [('#f4e6cb', '#e9d3ab'), ('#dfe9dc', '#c5d8c4'), ('#f3dcd6', '#e6c0b9'), ('#d9e5ee', '#bdd0e0'), ('#efe2f0', '#d9c5e0'), ('#f7ecc4', '#edd993'), ('#cfe3df', '#a9cdc8')]
AGUAS = [['#174f7c', '#23759f', '#46a0c0', '#8fd0dc', '#cdeeec'], ['#145b62', '#1f8587', '#4bb2a8', '#92d8c7', '#d2f2e2'], ['#27407f', '#3b63aa', '#6b92cf', '#a9c5ea', '#dce9f7']]

class E(Drawing):
    FINA = 1  # <1 = texturas más finas; lo ajusta generar.py hasta alcanzar las zonas del nivel
    """Escena con papeles de color: s0-4 cielo, v1-4 verdes, m1-4 madera, p1-2 pared, ag0-4 agua, a-e(1-3) acentos."""
    def __init__(d, id, name, seed, q, H=1250, cielo=None, verde=None, noche=None):
        R = random.Random(f'{id}/{seed}'); d.q = q; pal = dict(w='#ffffff', k='#fdf3da', n='#1f2027', g1='#55586a', g2='#8d909f', g3='#c5c8d2', o='#eebc3f', o2='#fbe08c', o3='#c4862c', piel='#f2bd9a', ros='#f29aa8', tej1='#a8452e', tej2='#cf6a42', tej3='#e8976a')
        ck = cielo or R.choice(list(CIELOS)); d.noche = ck == 'noche'; d.cielo = ck
        for i, c in enumerate(CIELOS[ck]): pal[f's{i}'] = c
        for i, c in enumerate(VERDES[verde or R.choice(['verano', 'verano', 'oliva', 'pino', 'menta', 'verano'])]): pal[f'v{i+1}'] = c
        ac = list(R.choice(ACENTOS)); R.shuffle(ac)
        for k, c in zip('abcde', ac): pal[k+'1'], pal[k+'2'], pal[k+'3'] = tone(c, -1.6), c, tone(c, 2.4)
        for i, c in enumerate(R.choice(MADERAS)): pal[f'm{i+1}'] = c
        pal['p1'], pal['p2'] = R.choice(PAREDES)
        for i, c in enumerate(R.choice(AGUAS)): pal[f'ag{i}'] = c
        f = [1.75, 1.32, .92][q]*E.FINA; r5 = lambda v: max(1, round(v*f))
        tex = dict(cielo=R.choice([('ondas', r5(27), r5(120)), ('ondas', r5(34), r5(150)), ('piedra', r5(46)), ('ondas', r5(26), r5(90), 20), ('ondas', r5(26), r5(90), -20)]), hoja=('hojas', r5(16)), seto=('hojas', r5(23)), agua=('ondas', r5(12), r5(80)), mad=('ondas', r5(12), r5(110)), madv=('ondas', r5(12), r5(110), 90),
            piedra=('piedra', r5(26)), roca=('piedra', r5(40)), ladr=('ladrillo', r5(38), r5(16)), pelo=('ondas', r5(14), r5(46), 80), pared=R.choice([('ondas', r5(30), r5(130), 90), ('zigzag', r5(30), r5(16)), ('rombos', r5(27)), ('ladrillo', r5(52), r5(24)), ('piedra', r5(44)), ('ondas', r5(34), r5(120))]), arena=('piedra', r5(24)), tela=('rombos', r5(19)), liso=None)
        super().__init__(id, name, 1000, H, pal, R.randrange(10**6), tex, ('capas', round([900, 480, 250][q]*E.FINA**2)), [34, 52, 78][q])
        d.tex.pop('liso'); d.min_r = [4.6, 3.5, 2.7][q]; d.R = R; d.ac = list('abcde'); d.add(box(0, 0, 1000, H), 's3:cielo')  # base: nunca quedan huecos
    def split(d, p, c): return [(p, c.split(':')[0], 0)] if c.endswith(':liso') else super().split(p, c)
    @contextmanager
    def en(d, x, y, s=1, a=0, flip=False):
        old = d.xf; m = [(-1 if flip else 1)*s, s]; A = math.radians(a); c, n = math.cos(A), math.sin(A)
        M = [m[0]*c, -m[1]*n, m[0]*n, m[1]*c, x, y]; d.xf = [lambda g: affinity.affine_transform(g, M)]+(old or [])
        try: yield
        finally: d.xf = old
    def n(d, *v): return v[d.q]          # cantidad según nivel
    def u(d, a, b): return d.R.uniform(a, b)
    def el(d, *v): return d.R.choice(v)
    def rampa(d): return d.R.choice(d.ac)
    def otra(d, *no): return d.R.choice([k for k in d.ac if k not in no])
    def si(d, p=.5): return d.R.random() < p

    # ---- plantas
    def flor(d, x, y, r, k=None, tipo=None, c=None):
        k = k or d.rampa(); c = c or d.el('o', 'o2', 'k', d.otra(k)+'2'); R = d.R; tipo = tipo if tipo is not None else R.randrange(9); a, b, l = k+'1', k+'2', k+'3'; g = d.q > 0 or r > 45
        off = R.uniform(0, 60)
        if tipo == 0: d.daisy(x, y, r, R.choice([8, 10, 12]), [b, l], [c, 'o3'] if g else [c], off)
        elif tipo == 1: d.dahlia(x, y, r, (2 if r < 38 else 3)+(d.q > 1 and r > 60), 9 if r < 50 else 12, [a, b, l], c)
        elif tipo == 2: d.rose(x, y, r, [a, b, l], off)
        elif tipo == 3 and r > 40: d.sunflower(x, y, r, b, a, 'm1', 'm2', c, 14 if d.q else 11)
        elif tipo == 4: d.daisy(x, y, r, 5, [b, l, b, l, b], [a, c], off, w=r*1.05)
        elif tipo == 5: # doble corola
            d.daisy(x, y, r, 8, [a, b], [b], off); d.daisy(x, y, r*.66, 8, [l], [c], off+22)
        elif tipo == 6: # amapola
            for i in range(4): d.add(ell(*polar(x, y, r*.45, off+i*90), r*.6, r*.52, off+i*90+90), b if i % 2 else a)
            d.add(circ(x, y, r*.34), l); d.add(circ(x, y, r*.2), 'n')
        elif tipo == 7: # pétalos partidos
            d.daisy(x, y, r, 7, [b, l], [c, a], off, split=True, w=r*.8)
        else:
            for i in range(6): p = polar(x, y, r*.6, off+i*60); d.add(circ(*p, r*.4), b if i % 2 else l); d.add(circ(*polar(x, y, r*.68, off+i*60), r*.17), a)
            d.add(circ(x, y, r*.33), c)
    def hojas(d, x, y, n, L, W, a0=0, a1=360, c=(('v1', 'v2'), ('v2', 'v3'), ('v1', 'v3'), ('v2', 'v4'))):
        for i in range(n): d.leaf(x, y, a0+(a1-a0)*(i+.5)/n+d.u(-6, 6), L*d.u(.85, 1.1), W, *d.R.choice(c), .85, .8)
    def rama(d, x, y, a, L, k='v', bayas=None):
        n = max(3, int(L/26)); 
        for i in range(n):
            t = polar(x, y, L*i/n, a+6*math.sin(i)); s = 1 if i % 2 else -1; d.leaf(*t, a+s*48, L*.3, L*.12, k+'1', k+'3' if i % 3 else k+'2', .85, .8)
            if bayas and i % 2: d.add(circ(*polar(*t, L*.1, a-s*50), L*.045+2), bayas)
        d.leaf(*polar(x, y, L*.95, a), a, L*.3, L*.13, k+'1', k+'2')
    def hierba(d, y, h=(50, 110), n=None):
        for i in range(n or d.n(16, 26, 36)): d.leaf(d.u(-10, 1010), y+d.u(0, 14), -90+d.u(-26, 26), d.u(*h), h[1]*.24, *d.el(('v1', 'v2'), ('v2', 'v3'), ('v2', 'v4')), .8, .8)
    def mata(d, x, y, r, c='v2', t='hoja'):
        R = d.R; d.add(unary_union([circ(x+math.cos(a)*r*.62, y+math.sin(a)*r*.45, r*R.uniform(.45, .62)) for a in [i*6.283/7 for i in range(7)]]+[circ(x, y, r*.6)]), c+':'+t)
        l = {'v1': 'v2', 'v2': 'v3', 'v3': 'v4', 'v4': 'v4'}.get(c, c[0]+'3'); d.add(ell(x-r*.15, y-r*.22, r*.6, r*.42), l+':'+t)
    def arbol(d, x, y, h, tipo=None, k=None):
        tipo = tipo if tipo is not None else d.R.randrange(5); k = k or 'v'; w = h*.055+2
        if tipo == 0: # ciprés
            d.add(box(x-w*.7, y-h*.2, x+w*.7, y), 'm1'); d.leaf(x, y-h*.08, -90, h*.95, h*.27, k+'1', k+'2', .72, .6)
        elif tipo == 1: # copa redonda
            d.add(poly((x-w, y), (x-w*.6, y-h*.6), (x+w*.6, y-h*.6), (x+w, y)), 'm2'); d.mata(x, y-h*.68, h*.36, k+'1' if k == 'v' else k+'2')
        elif tipo == 2: # abeto
            d.add(box(x-w, y-h*.15, x+w, y), 'm1')
            for i in range(4): q = h*(.31-.055*i); t = y-h*.12-i*h*.2; d.add(poly((x-q, t), (x, t-h*.34), (x, t)), 'v1' if i % 2 else 'v2'); d.add(poly((x+q, t), (x, t-h*.34), (x, t)), 'v2' if i % 2 else 'v3')
        elif tipo == 3: # hojas grandes
            d.add(box(x-w*.7, y-h*.5, x+w*.7, y), 'm2'); d.hojas(x, y-h*.55, d.n(9, 11, 13), h*.45, h*.2, -205, 25, ((k+'1', k+'2'), (k+'2', k+'3')))
            d.hojas(x, y-h*.55, 7, h*.28, h*.13, -190, 10, ((k+'1', k+'3'), (k+'2', k+'3')))
        else: # álamo por bolas
            d.add(box(x-w*.7, y-h*.3, x+w*.7, y), 'm1'); [d.mata(x+(-1)**i*h*.08, y-h*(.32+i*.15), h*(.22-i*.022), k+'1' if i % 2 or k != 'v' else 'v2') for i in range(5)]
    def seta(d, x, y, s, k=None):
        k = k or d.rampa()
        with d.en(x, y, s/100):
            d.add(blob([(-17, 0), (-13, -50), (13, -50), (19, 0)]), 'k'); [d.add(petal(-9+i*9, -4, -90, 42, 9), 'p2') for i in range(3)]
            C = blob([(-60, -48), (-52, -80), (-22, -106), (22, -106), (52, -80), (60, -48), (0, -38)]); d.add(C, k+'2')
            for a, b, r in ((-32, -72, 11), (2, -88, 13), (34, -70, 10), (-6, -58, 8), (-52, -56, 6), (18, -54, 6)): d.add(circ(a, b, r), 'w', C)
    def cactus(d, x, y, s, tipo=None):
        tipo = tipo if tipo is not None else d.R.randrange(5); k = d.rampa()
        with d.en(x, y, s/100):
            if tipo == 0: # columnar con brazos
                for g in (tube([(0, 0), (0, -95)], 17), tube([(-6, -40), (-38, -44), (-38, -78)], 10), tube([(6, -28), (36, -34), (36, -62)], 10)):
                    d.add(g, 'v2'); 
                    for q in (-11, 0, 11): d.add(affinity.translate(g, q, 0).intersection(g).difference(affinity.translate(g, q+5, 0)), 'v1' if q else 'v3')
                d.flor(0, -116, 15, k, 0)
            elif tipo == 1: # bola
                g = ell(0, -38, 46, 42); d.add(g, 'v1'); [d.add(petal(0, 4, -90+(i-3)*13, 88, 21, .9, .7), 'v2' if i % 2 else 'v3', g) for i in range(7)]; d.flor(0, -82, 20, k, 5)
            elif tipo == 2: # chumbera
                for a, b, w, h, r in ((0, -28, 26, 34, 0), (-30, -72, 20, 28, -30), (28, -76, 21, 29, 28), (-2, -98, 17, 25, 4)):
                    g = ell(a, b, w, h, r); d.add(g, 'v2'); [d.add(circ(a+p*9, b+t*12, 3.6), 'v4', g) for p in (-1, 0, 1) for t in (-1, 0, 1)]
                for a, b in ((-42, -98), (42, -100), (-4, -124)): d.flor(a, b, 11, k, 4)
            elif tipo == 3: # aloe
                for i in range(9): a = -90+(i-4)*19; d.leaf(0, 0, a, 104-abs(i-4)*6, 23, 'v1', 'v3', .6, .8)
            else: # suculenta en roseta
                for i, (r, n) in enumerate(((50, 9), (38, 8), (25, 6), (13, 4))): [d.leaf(0, -44, j*360/n+i*20, r, r*.8, ('v1', k+'2')[i % 2], ('v3', k+'3')[i % 2], 1.3, .6) for j in range(n)]
    def maceta(d, x, y, w, k=None, motivo=None):
        k = k or d.rampa(); m = motivo or d.el('r', 'z', 't', 'c', 'p', 'l'); h = w*.8; o = d.otra(k)
        d.add(poly((x-w*.43, y-h*.8), (x+w*.43, y-h*.8), (x+w*.31, y), (x-w*.31, y)), k+'2')
        d.franja(Quad((x-w*.41, y-h*.62), (x+w*.41, y-h*.62), (x+w*.35, y-h*.26), (x-w*.35, y-h*.26)), [k+'3', o+'2', 'k'], m, 6)
        d.add(box(x-w*.5, y-h, x+w*.5, y-h*.74), k+'1')
    def franja(d, Q, cols, m, n): d.bandas(Q, cols, m, n)

    # ---- fauna
    def mariposa(d, x, y, s, a=0, k=None, o=None, det=None):
        k = k or d.rampa(); o = o or d.otra(k); det = det if det is not None else (s > 130)+(s > 260); R = d.R
        fa, fl, fw = R.uniform(-52, -30), R.uniform(88, 104), R.uniform(58, 82); ha, hl, hw = R.uniform(28, 55), R.uniform(58, 82), R.uniform(46, 66); fk = R.uniform(1.3, 2.1); cola = R.random() < .4; borde = R.choice(['n', k+'1', o+'1']); ns = R.choice([5, 6, 7]) if det > 1 else 4
        with d.en(x, y, s/100, a):
            for f in (0, 1):
                m = (lambda g: mirror(g, 0)) if f else (lambda g: g)
                if cola: d.add(m(petal(0, 12, ha+18, hl*1.3, 13, 1.9, .6)), borde)
                for A, L, W, K1, K2, kk in ((ha, hl, hw, o, k, 1.5), (fa, fl, fw, k, o, fk)):
                    G = petal(0, 4 if A > 0 else -4, A, L, W, kk, .5); d.add(m(G), borde)
                    if det == 0: d.add(m(petal(0, 0, A, L*.8, W*.72, kk, .5)), K1+'2'); d.add(m(petal(0, 0, A, L*.46, W*.42, kk, .5)), K2+'3'); continue
                    for q, c in ((.86, (K1+'2', K1+'1')), (.64, (K1+'3', K1+'2')), (.42, (K2+'2', K2+'3')), (.24, ('o2', 'k')))[:4 if det > 1 else 3]:
                        w = petal(0, 4 if A > 0 else -4, A, L*q, W*q, kk, .5)
                        for i in range(ns): d.add(m(w.intersection(sector(0, 0, 300, A-52+104*i/ns, A-52+104*(i+1)/ns))), c[i % 2])
                    for i in range(6 if det > 1 else 4): t = -.62+1.24*i/(5 if det > 1 else 3); p = polar(0, 0, L*.915*(1-.16*t*t), A+t*math.degrees(W/L)*.72); d.add(m(circ(*p, 2.4+det*.3)), 'k', m(G))
                    if det > 1: p = polar(0, 0, L*.72, A+7); [d.add(m(circ(*p, r)), c) for r, c in ((9, borde), (7, 'k'), (4.4, K2+'2'))]
                d.ink([(m(Point(2, -24)).x, -24), (m(Point(9, -42)).x, -42), (m(Point(22, -56)).x, -56)], 2)
            d.add(ell(0, 12, 4.8, 30), borde if borde != 'n' else 'g1'); d.add(ell(0, -8, 6, 13), o+'1'); d.add(circ(0, -23, 6), 'n')
    def pajaro(d, x, y, s, flip=False, k=None, o=None, tipo=None, a=0):
        """Posado mirando a la derecha; (x,y) = patas."""
        k = k or d.rampa(); o = o or d.otra(k); tipo = tipo if tipo is not None else d.R.randrange(5); R = d.R; larga = tipo in (1, 4)
        with d.en(x, y, s/100, a, flip):
            for i in range(5 if larga else 3): d.leaf(-36, -42, 158-i*7 if not larga else 130-i*7, 62+(34+i*8 if larga else i*3), 15, *((k+'1', k+'2') if i % 2 else (o+'1', o+'2')), 1.2, .5)
            B = blob([(-46, -38), (-28, -72), (6, -96), (34, -92), (40, -66), (34, -34), (10, -10), (-20, -12)]); d.add(B, k+'2')
            P = blob([(38, -80), (42, -60), (32, -30), (8, -11), (-14, -14), (6, -38), (18, -62)]); d.add(P, o+'3', B); d.scales(P.intersection(B), 7.5 if d.q > 1 else 11, [o+'3', 'k', o+'3', o+'2'], .85)
            d.add(circ(24, -98, 24), k+'2'); H = d.layers[-1][0]
            if tipo in (0, 1): d.add(ell(30, -98, 15, 14), 'k'); d.add(petal(6, -112, 20, 42, 12), k+'1')
            if tipo in (2, 4): [d.leaf(14+i*5, -116, -125+i*18, 34, 11, o+'1', o+'2') for i in range(4)]
            if tipo == 3: d.add(ell(20, -108, 20, 12, -15), o+'1')
            if tipo == 1: d.leaf(42, -106, 62, 32, 22, 'n', 'g1', .5, .6)
            else: L = 52 if tipo == 3 else 25; d.leaf(43, -100, 6, L, 13, 'o', 'o3', .35, .8)
            d.add(circ(32, -102, 6.5), 'n'); d.add(circ(34, -104, 2.6), 'w')
            for r, (n, L, W) in enumerate(((5, 66, 15), (4, 46, 14), (3, 30, 13))):
                for i in range(n): d.leaf(8-r*3-i*3, -74+i*7+r*2, 158-i*9+r*5, L-i*3, W, *[(k+'1', o+'2'), (o+'1', o+'3'), (k+'1', k+'3')][r], 1.1, .6)
            d.add(ell(6, -70, 13, 11, -30), k+'1')
            for q in (2, 16): [d.add(petal(q, -10, 60+z*30, 17, 6), 'o3') for z in range(3)]
    def pez(d, x, y, L, flip=False, a=0, k=None, o=None):
        k = k or d.rampa(); o = o or d.otra(k); n = d.R.choice([5, 6, 7]) if L > 110 else 4; m = d.R.randrange(4)
        cs = [[k+'2', o+'3'], [k+'2', k+'3', o+'2'], ['w', k+'2', 'n', k+'2'], [o+'2', 'o2', k+'1']][m]
        with d.en(x, y, 1, 0, flip):
            if d.R.random() < .35 and L > 90: # pez de escamas
                G = petal(L/2, 0, 180, L*.95, L*.55, .75, .62); 
                for da in (-30, 30): d.leaf(-L*.32, 0, 180+da, L*.4, L*.2, o+'1', o+'2', 1.2, .7)
                d.leaf(-L*.1, -L*.16, -70, L*.36, L*.3, o+'1', o+'3'); d.leaf(0, L*.12, 100, L*.3, L*.18, o+'1', o+'2')
                d.add(G, k+'2'); d.scales(G, max(8, L*.055), [k+'1', k+'3', k+'2', o+'3'], .8); d.add(G.intersection(circ(L*.44, 0, L*.27)), k+'3'); d.add(circ(L*.3, -L*.05, L*.06), 'w'); d.add(circ(L*.31, -L*.05, L*.032), 'n'); d.leaf(L*.05, L*.05, 165, L*.22, L*.13, o+'1', o+'2')
            else: d.fish(0, 0, L, a, [cs[i % len(cs)] for i in range(n)], [o+'1', o+'2'], 'n', 'w')
    def coral(d, x, y, s, k=None, tipo=None):
        k = k or d.rampa(); tipo = tipo if tipo is not None else d.R.randrange(4)
        if tipo == 0:
            def br(x, y, a, L, w, j):
                q = polar(x, y, L, a); d.add(LineString([(x, y), q]).buffer(w), k+('2' if j % 2 else '3')); d.add(circ(*q, w*1.25), k+('3' if j % 2 else '1'))
                if j: [br(*q, a+o+d.u(-6, 6), L*.8, w*.82, j-1) for o in (-34, 30)]
            br(x, y, -92, s*.42, s*.1, 3 if d.q else 2)
        elif tipo == 1: # tubos
            for i in range(6): h = s*d.u(.45, 1); q = x+(i-2.5)*s*.2; w = s*.09; d.add(poly((q-w, y), (q-w*1.2, y-h), (q+w*1.2, y-h), (q+w, y)), k+('1' if i % 2 else '2')); d.add(ell(q, y-h, w*1.35, w*.7), k+'3'); d.add(ell(q, y-h, w*.7, w*.35), 'n')
        elif tipo == 2: # abanico
            for i in range(11): d.leaf(x, y, -90+(i-5)*15, s*(1-.03*abs(i-5)), s*.22, k+'1', k+('2' if i % 2 else '3'), 1.7, .6)
        else: # anémona / cerebro
            d.add(ell(x, y, s*.55, s*.42), k+'1'); d.scales(ell(x, y, s*.52, s*.39), s*.1, [k+'2', k+'3', k+'1', k+'2'], .8, k+'1' if d.q > 1 else None)
    def caracola(d, x, y, r, k=None):
        k = k or d.rampa(); [d.leaf(x, y, -90+(i-3)*24, r, r*.42, k+'2', k+'3', 1.6, .5) for i in range(7)]; d.add(circ(x, y, r*.2), k+'1')
    def alga(d, x, y, h, k='v'):
        for i in range(int(h/38)): dx = 13*math.sin(i*.8+x); [d.leaf(x+dx, y-i*38, -90+s*46, 82, 31, k+('1' if s < 0 else '2'), k+'3', .9, .7) for s in (-1, 1)]
    def burbujas(d, n, x0=20, x1=980, y0=30, y1=1000):
        for _ in range(n): x, y, r = d.u(x0, x1), d.u(y0, y1), d.u(10, 23); d.add(circ(x, y, r), 'w'); d.add(circ(x+r*.12, y+r*.12, r*.66), 'ag4')

    # ---- objetos
    def taza(d, x, y, s, k=None):
        k = k or d.rampa(); o = d.otra(k); m = d.el('r', 't', 'z', 'c', 'p')
        with d.en(x, y, s/100):
            d.add(ell(0, 2, 72, 17), k+'3'); d.add(ell(0, 0, 52, 11), k+'1'); d.add(ell(44, -38, 23, 24).difference(ell(44, -38, 13, 14)), k+'2')
            C = blob([(-46, -72), (46, -72), (42, -30), (22, -4), (-22, -4), (-42, -30)]); d.add(C, 'w'); d.bandas(Quad((-46, -58), (46, -58), (40, -24), (-40, -24), 5), ['k', k+'2', o+'2'], m, 6); d.add(ell(0, -72, 47, 12), k+'2'); d.add(ell(0, -71, 38, 8.5), 'm2'); d.add(ell(-6, -72, 17, 3.8), 'm4')
    def tetera(d, x, y, s, k=None):
        k = k or d.rampa(); o = d.otra(k)
        with d.en(x, y, s/100):
            d.add(tube([(46, -46), (72, -58), (84, -92)], 9), k+'1'); d.add(ell(-60, -52, 30, 32).difference(ell(-60, -52, 18, 20)), k+'1')
            G = blob([(-38, -96), (38, -96), (62, -56), (46, -10), (0, -2), (-46, -10), (-62, -56)]); d.add(G, k+'2'); d.bandas(Quad((-64, -74), (64, -74), (60, -32), (-60, -32), 6), [k+'3', o+'2', 'k'], d.el('r', 'z', 't', 'p')+d.el('l', 'c'), 8)
            d.add(ell(0, -97, 38, 11), k+'1'); d.add(ell(0, -106, 24, 13), k+'3'); d.add(circ(0, -122, 8), 'o')
    def fruta(d, x, y, r, tipo=None):
        t = tipo if tipo is not None else d.R.randrange(6)
        if t == 0: d.add(circ(x, y, r), 'tej2' if d.q else 'o'); d.add(circ(x-r*.25, y-r*.28, r*.5), 'o'); d.leaf(x, y-r*.9, -35, r*.9, r*.4, 'v1', 'v3')
        elif t == 1:
            d.add(blob([(x-r*.3, y-r*.86), (x, y-r*.7), (x+r*.3, y-r*.86), (x+r, y-r*.2), (x+r*.6, y+r*.9), (x, y+r*.8), (x-r*.6, y+r*.9), (x-r, y-r*.2)]), 'a2'); d.add(ell(x-r*.4, y-r*.2, r*.27, r*.42, 20), 'a3'); d.add(box(x-2.5, y-r*1.2, x+2.5, y-r*.7), 'm1'); d.leaf(x, y-r*.95, -20, r*.8, r*.36, 'v1', 'v3')
        elif t == 2: # pera
            d.add(blob([(x, y-r*1.4), (x+r*.42, y-r*.8), (x+r*.9, y+r*.2), (x+r*.5, y+r*.95), (x-r*.5, y+r*.95), (x-r*.9, y+r*.2), (x-r*.42, y-r*.8)]), 'v3'); d.add(ell(x-r*.3, y+r*.15, r*.3, r*.5, 12), 'v4'); d.leaf(x, y-r*1.35, -30, r*.8, r*.36, 'v1', 'v2')
        elif t == 3: # uvas
            for i, n in enumerate((5, 4, 3, 2, 1)): [d.add(circ(x+(j-(n-1)/2)*r*.5, y-r*.8+i*r*.42, r*.29), ('e2', 'e3', 'e1')[(i+j) % 3]) for j in range(n)]
            d.leaf(x, y-r, -150, r*.8, r*.6, 'v1', 'v2'); d.leaf(x, y-r, -30, r*.8, r*.6, 'v2', 'v3')
        elif t == 4: # sandía
            g = circ(x, y-r*.5, r*1.25).intersection(box(x-r*2, y-r*.5, x+r*2, y+r*2)); d.add(g, 'v1'); d.add(affinity.scale(g, .9, .88, origin=(x, y-r*.5)), 'v4'); d.add(affinity.scale(g, .82, .79, origin=(x, y-r*.5)), 'a2'); [d.leaf(x+(i-2)*r*.32, y-r*.36+(i % 2)*r*.3, 90, r*.2, r*.13, 'n', 'g1') for i in range(5)]
        else: # limón
            d.add(circ(x, y, r*.95), 'o'); d.add(circ(x, y, r*.8), 'k'); [d.add(sector(x, y, r*.7, i*45+4, i*45+41), 'o2') for i in range(8)]
    def tarta(d, x, y, s, k=None):
        k = k or d.rampa(); o = d.otra(k); pisos = d.R.choice([1, 2, 3])
        with d.en(x, y, s/100):
            d.add(ell(0, 0, 74, 15), 'g3'); d.add(ell(0, -3, 66, 11), 'w'); t = -4
            for i in range(pisos):
                w = 56-i*15; h = 32; d.add(poly((-w, t), (w, t), (w, t-h), (-w, t-h)).union(ell(0, t, w, 7)), (k, o)[i % 2]+'3'); d.bandas(Quad((-w, t-h*.62), (w, t-h*.62), (w, t-h*.12), (-w, t-h*.12), 4), [(k, o)[i % 2]+'2', 'k', (o, k)[i % 2]+'2'], d.el('r', 't', 'z', 'p', 'c'), 8-i*2)
                G = [ell(-w+(j+.5)*2*w/7, t-h+2+(j % 2)*4, w/6.2, 9) for j in range(7)]; [d.add(g, 'w') for g in G]; d.add(ell(0, t-h, w, 7.5), 'k'); t -= h
            for j in range(-2, 3): d.add(circ(j*(56-pisos*15+15)*.36, t-6, 6.5), 'a2' if j % 2 else k+'1')
    def cupcake(d, x, y, s, k=None):
        k = k or d.rampa(); o = d.otra(k)
        with d.en(x, y, s/100):
            for i in range(8): u0, u1 = -1+i/4, -1+(i+1)/4; d.add(poly((u0*27, 0), (u1*27, 0), (u1*38, -42), (u0*38, -42)), o+('1' if i % 2 else '3'))
            t = d.R.randrange(3)
            if t == 0: [d.add(ell((-1)**i*2, -46-i*17, 44-i*10, 14-i*1.4), k+('2' if i % 2 else '3')) for i in range(4)]
            elif t == 1: [d.add(petal(0, -34, -90+(i-4)*22, 62, 27, 1.5, .5), k+('2', '3', '1')[i % 3]) for i in (0, 8, 1, 7, 2, 6, 3, 5, 4)]
            else: d.add(blob([(-44, -40), (-40, -64), (-16, -88), (16, -88), (40, -64), (44, -40), (24, -34), (8, -42), (-8, -34), (-26, -42)]), k+'2')
            for i in range(d.n(4, 6, 9)): a, b = d.u(-26, 26), d.u(-78, -46); d.add(ell(a, b, 5.2, 2.6 if d.q > 1 else 3.6, d.u(0, 180)), d.el('w', 'o', o+'2'))
            e = d.R.randrange(3)
            if e == 0: d.add(circ(0, -104, 11), 'a2'); d.ink([(0, -114), (5, -126), (14, -132)], 2)
            elif e == 1: d.flor(0, -100, 15, o, 5)
            else: d.star(0, -104, 16, 'o', 'o2')
    def libro(d, x, y, w, h, k=None): # tumbado
        k = k or d.rampa(); d.add(box(x-w/2, y-h, x+w/2, y), k+'2'); d.add(box(x-w*.36, y-h, x-w*.26, y), 'o'); d.add(box(x+w*.24, y-h, x+w*.34, y), 'o'); d.add(box(x+w*.44, y-h+3, x+w*.53, y-3), 'k')
    def farol(d, x, y, s, k=None):
        k = k or d.rampa()
        with d.en(x, y, s/100): d.ink([(0, -100), (0, -120)], 3, False); d.add(poly((-22, -78), (22, -78), (10, -100), (-10, -100)), k+'1'); [d.add(box(-24+i*12, -78, -12+i*12, -12), ('o2', 'o')[i % 2]) for i in range(4)]; d.add(petal(0, -20, -90, 40, 19), 'tej2'); d.add(box(-28, -80, 28, -72), k+'2'); d.add(box(-28, -14, 28, 0), k+'1')
    def globo(d, x, y, r, k=None, o=None):
        k = k or d.rampa(); o = o or d.otra(k); y0 = y+r*1.42; H = r*2.45; n = 8 if r > 70 else 6; e = [math.sin(math.pi*(i/n-.5)) for i in range(n+1)]; m = d.R.randrange(5)
        T = [0, .16, .3, .44, .58, .72, .86, 1] if r > 60 else [0, .25, .5, .75, 1]; cs = [k+'2', o+'2', k+'3', 'w', o+'3']
        for i in range(n):
            for j in range(len(T)-1):
                c = [cs[(i+j) % 3], cs[i % 2] if j not in (2, 4) else cs[(i+1) % 2+2], cs[j % 4], (cs[0] if (i+j) % 2 else 'w') if 1 < j < 5 else cs[1], cs[(i//2+j) % 4]][m]
                d.add(petal(x, y0, -90, H, r*2, 1.35, .62, e[i], e[i+1], T[j], T[j+1], 12), c)
        b = r*.27; d.add(box(x-b*.6, y0-r*.22, x+b*.6, y0+r*.02), k+'1'); by = y0+r*.3
        for q in (-1, 1): d.ink([(x+q*b*.55, y0), (x+q*b*.9, by)], 2, False)
        if r > 60: [d.add(box(x-b+i*b/2, by+j*b*.6, x-b+(i+1)*b/2, by+(j+1)*b*.6), 'm2' if (i+j) % 2 else 'm3') for i in range(4) for j in range(2)]
        else: d.add(box(x-b, by, x+b, by+b*1.2), 'm3')
        d.add(box(x-b*1.12, by-b*.2, x+b*1.12, by+b*.12), 'm1')
    def barco(d, x, y, s, k=None, vela=None):
        k = k or d.rampa(); o = d.otra(k); vela = d.si(.6) if vela is None else vela
        with d.en(x, y, s/100):
            if vela:
                d.add(box(-2.5, -150, 2.5, 0), 'm1'); V = Polygon(curve([(6, -145), (60, -70), (78, -14)], False)+[(6, -14)]).buffer(0); n = d.R.choice([4, 5, 7]); [d.add(box(6, -14-(i+1)*131/n, 90, -14-i*131/n), ('w', o+'2')[i % 2], V) for i in range(n)]
                F = poly((-6, -130), (-6, -14), (-62, -14)); d.add(F, o+'3'); d.add(box(-70, -64, 0, -40), k+'2', F); d.add(poly((0, -150), (0, -166), (22, -158)), 'a2')
            else: d.add(box(-26, -48, 30, 0), 'w'); d.add(box(-34, -58, 38, -46), o+'2'); [d.add(box(q, -38, q+16, -18), 'ag1') for q in (-18, 6)]; d.add(box(8, -84, 20, -58), o+'1')
            h = Polygon(curve([(-96, -10), (-60, -4), (50, -4), (104, -18)], False)+curve([(78, 34), (0, 42), (-72, 34)], False)).buffer(0); d.add(h, k+'2'); d.add(box(-200, 4, 200, 15), 'w', h); d.add(box(-200, 26, 200, 60), 'm1', h)
    def ventana(d, x, y, w, h, k, macetas=False, arco=False, luz=None):
        v = luz or ('o2' if d.noche and d.si(.6) else 'ag1')
        if w > 13: d.add(box(x-w*1.08, y, x-w*.5, y+h), k+'2'); d.add(box(x+w*.5, y, x+w*1.08, y+h), k+'2')
        g = box(x-w/2, y, x+w/2, y+h); d.add(g.union(ell(x, y, w/2, w/2)) if arco else g, v)
        if w > 22: d.add(box(x-w*.36, y+h*.12, x-w*.04, y+h*.46), 'ag3' if v == 'ag1' else 'o'); d.add(box(x+w*.04, y+h*.54, x+w*.36, y+h*.88), 'ag3' if v == 'ag1' else 'o')
        if macetas: [d.add(circ(x+(i-1)*w*.5, y+h*.95, w*.3), 'a2' if i % 2 else 'v3') for i in range(3)]; d.add(box(x-w*.8, y+h, x+w*.8, y+h*1.2), 'tej3')
    def casa(d, x, y, w, h, muro=None, k=None, techo=None, puerta=True, nieve=False):
        """(x,y) = esquina inferior izquierda"""
        muro = muro or d.el('a3', 'b3', 'c3', 'd3', 'e3', 'k', 'w', 'p1', 'p2'); k = k or d.rampa(); techo = techo or d.el('teja', 'pico', 'plano', 'teja', 'holandes'); t = y-h; r = 'w' if nieve else None
        cu = min(d.n(2, 2, 3), max(1, round(w/48))); pi = max(1, round((h-50*puerta)/d.n(72, 60, 52)))
        d.add(box(x, t, x+w, y), muro+':ladr')
        if techo == 'pico': d.add(poly((x-8, t+4), (x+w/2, t-w*.42), (x+w+8, t+4)), r or 'tej2'); d.add(poly((x+w*.14, t+4), (x+w/2, t-w*.27), (x+w*.86, t+4)), muro); d.add(circ(x+w/2, t-w*.09, w*.075), 'ag1')
        elif techo == 'plano': d.add(box(x-5, t-10, x+w+5, t+5), 'g2'); [d.add(box(x+w*(i+.18)/6, t-26, x+w*(i+.74)/6, t-9), 'g3') for i in range(6)]
        elif techo == 'holandes': 
            for i in range(4): d.add(box(x+w*i*.115, t-(i+1)*h*.075, x+w-w*i*.115, t-i*h*.075+1), muro); d.add(box(x+w*i*.115-3, t-(i+1)*h*.075-5, x+w-w*i*.115+3, t-(i+1)*h*.075+2), r or k+'1')
            d.add(circ(x+w/2, t-h*.11, w*.1), 'ag1')
        else:
            n = max(4, round(w/d.n(30, 24, 18))); s = (w+16)/n
            for i in range(n): f = lambda q: x-8+q*s+(w/2-q*s)*.14; d.add(poly((f(i), t-w*.26), (f(i+1), t-w*.26), (x-8+(i+1)*s, t+3), (x-8+i*s, t+3)), r or ('tej2', 'tej3', 'tej1')[i % 3])
        ph = min(56, h*.32) if puerta else 0; cw = w/cu; rh = (h-ph-10)/pi; ww = min(cw*.36, 30); hh = min(rh*.56, 46); arc = d.si(.25); mc = d.si(.6)
        for i in range(pi):
            for j in range(cu): d.ventana(x+cw*(j+.5), t+10+i*rh+rh*.14, ww, hh, k, mc and (i+j) % 2 == 0, arc)
        if puerta: q = x+w*d.el(.5, .3, .7); z = ph*.33; d.add(box(q-z, y-ph*.85, q+z, y).union(circ(q, y-ph*.85, z)), 'm1'); d.add(box(q-z*.66, y-ph*.78, q-z*.1, y-ph*.12), k+'2'); d.add(box(q+z*.1, y-ph*.78, q+z*.66, y-ph*.12), k+'2')

    # ---- fondos
    def nube(d, x, y, k):
        R = d.R; o = [(-88, 8, 32), (-46, -14, 46), (6, -26-R.uniform(0, 14), 58), (58, -8, 44), (100, 10, 30)]; b = box(x-140*k, y-130*k, x+150*k, y+26*k)
        for dx, dy, f, c in ((0, 0, 1, 'w'), (8, 20, .74, 'g3'), (12, 32, .5, 's2')): d.add(unary_union([circ(x+(a+dx)*k, y+(e+dy)*k, r*k*f) for a, e, r in o]), c, b)
    def cielo_(d, y1, astro=True, nubes=None):
        n = d.R.choice([5, 7, 9]); cs = []
        for i in range(n): j = min(4, i*5//n); cs.append(f's{max(0, min(4, j+(1 if i % 2 and j < 4 else 0)))}:cielo')
        d.bands(0, y1, cs, d.u(8, 24), d.u(.8, 1.8)); R = d.R
        if astro:
            x, y, r = R.uniform(140, 860), R.uniform(110, max(150, y1*.42)), R.uniform(50, 88)
            if d.noche:
                d.add(circ(x, y, r*1.35), 's3'); d.add(circ(x, y, r), 'o2')
                if d.si(): d.add(circ(x+r*.42, y-r*.12, r*.82), 's3')
                else: [d.add(circ(x+a*r, y+b*r, c*r), 'o') for a, b, c in ((-.4, -.3, .2), (.35, .1, .25), (-.1, .5, .16), (.2, -.55, .13))]
                for _ in range(d.n(8, 13, 20)): d.star(R.uniform(20, 980), R.uniform(20, y1*.8), R.uniform(13, 24), 'o2', 'k', R.choice([4, 5, 5]), .42)
            else:
                m = d.R.randrange(4); N = R.choice([16, 20, 24])
                if m == 0: [d.add(sector(x, y, r*1.9, j*360/N, j*360/N+180/N), 'o2') for j in range(N)]
                elif m == 1: [d.add(petal(x, y, j*360/N, r*(1.9 if j % 2 else 1.6), r*.36, 1.7, .8), 'o' if j % 2 else 'tej3') for j in range(N)]
                elif m == 2: [d.add(circ(x, y, r*f), c) for f, c in ((2.1, 's4'), (1.7, 'k'), (1.35, 'o2'))]
                d.add(circ(x, y, r*1.12), 'o3'); d.add(circ(x, y, r), 'o')
        for _ in range(R.randint(2, 5) if nubes is None else nubes): d.nube(R.uniform(60, 940), R.uniform(70, y1*.62), R.uniform(.55, 1.05))
    def montes(d, y, n, hmin, hmax, nieve=True, k='g'):
        xs = sorted(d.u(-40, 1040) for _ in range(n)); d.R.shuffle(xs); a, b, c = ('s1', 'g1', 'g2') if k == 'g' else ('v2', 'v1', 'v3')
        d.add(box(0, y-hmin*.35, 1000, y+5), b+':roca')
        for x in xs:
            w, h = d.u(300, 480), d.u(hmin, hmax); d.add(poly((x-w/2, y), (x, y-h), (x+w/2, y)), c+':roca'); d.add(poly((x, y-h), (x+w*.05, y-h*.72), (x-w*.06, y-h*.45), (x+w*.07, y-h*.2), (x, y), (x+w/2, y)), b+':roca'); d.add(poly((x-w*.2, y-h*.6), (x-w*.32, y), (x-w*.14, y), (x-w*.1, y-h*.35)), a+':roca')
            if nieve: d.add(poly((x, y-h), (x-w*.15, y-h*.7), (x-w*.08, y-h*.76), (x-w*.03, y-h*.66), (x+w*.05, y-h*.72)), 'w'); d.add(poly((x, y-h), (x+w*.05, y-h*.72), (x+w*.09, y-h*.77), (x+w*.14, y-h*.72)), 'g3')
    def colinas(d, y0, y1, n, cs=('v1', 'v2', 'v3', 'v2', 'v4'), t='hoja'):
        for i in range(n):
            y = y0+(y1-y0)*i/n; a = d.u(20, 46); ph = d.u(0, 6); f = d.u(1, 2.2); d.add(Polygon([(x, y+a*math.sin(ph+f*x/160)) for x in range(-10, 1011, 20)]+[(1010, 1260), (-10, 1260)]).buffer(0), cs[i % len(cs)]+':'+t)
    def mar_(d, y0, y1=1250, n=9, cs=(3, 2, 3, 1, 2, 1, 0, 1, 0)): d.bands(y0, y1, [f'ag{cs[i % len(cs)]}:agua' for i in range(n)], 7, 3)
    def papel(d, y1=1250):
        m = d.R.randrange(6); R = d.R; k = d.rampa()
        if m == 5 or m == 0: d.add(box(0, 0, 1000, y1), 'p1:pared')
        if m in (1, 2, 3, 4): N = R.choice([8, 10, 12, 14]); [d.add(box(i*1000/N, 0, (i+1)*1000/N, y1), 'p1' if i % 2 else 'p2') for i in range(N)]
        if m in (0, 1): [d.flor(60+i*125+(60 if j % 2 else 0), 60+j*140, 24, k, 0) for i in range(8) for j in range(int(y1/140)+1)]
        elif m == 2: [d.leaf((i+.5)*1000/N, j*120+(60 if i % 2 else 0), -90, 80, 34, 'p1' if not i % 2 else 'p2', k+'3', 1, .8) for i in range(N) for j in range(int(y1/120)+2)]
        elif m == 3: [d.star((i+.5)*1000/N, 50+j*130+(65 if i % 2 else 0), 20, k+'3', k+'2', 4, .4) for i in range(N) for j in range(int(y1/130)+1)]
        elif m == 4: [d.add(ell((i+.5)*1000/N, 50+j*100+(50 if i % 2 else 0), 12, 20), k+'3') for i in range(N) for j in range(int(y1/100)+1)]
    def suelo(d, y0, y1=1250):
        m = d.R.randrange(3)
        if m == 0: N = 7; [d.add(box(0, y0+(y1-y0)*i/N, 1000, y0+(y1-y0)*(i+1)/N), ('m2', 'm3')[i % 2]+':mad') for i in range(N)]
        else:
            ks = d.R.choice([('k', 'tej3', 'tej2'), ('w', 'g2', 'g3'), ('k', 'b2', 'b3'), ('p1', 'm3', 'm2')]); f = lambda i, y: 500+(i-9)*(60+(y-y0)*.24)*1.3; r = 6; ys = [y0+(y1-y0)*(j/r)**1.3 for j in range(r+1)]
            for j in range(r):
                for i in range(19): Q = Quad((f(i, ys[j]), ys[j]), (f(i+1, ys[j]), ys[j]), (f(i+1, ys[j+1]), ys[j+1]), (f(i, ys[j+1]), ys[j+1])); d.add(Q.cell(0, 0, 1, 1), ks[(i+j) % 2]); m == 2 and j > 1 and d.add(Q.dia(.5, .5, .34, .34), ks[2])
    def cojin(d, x, y, s, a=0):
        ks = list(d.ac); d.R.shuffle(ks); Q = Quad((-50, -46), (50, -46), (50, 46), (-50, 46), 6)
        with d.en(x, y, s/100, a): d.add(Q.cell(-.07, -.07, 1.07, 1.07), ks[3]+'2'); d.bandas(Q, [ks[0]+'2', 'k', ks[1]+'2', ks[2]+'3'], ''.join(d.R.choice('zrtcpl') for _ in range(d.n(3, 4, 5))), 6)
    def florero(d, x, y, h, k=None):
        """(x,y)= base; devuelve la altura de la boca"""
        k = k or d.rampa(); o = d.otra(k); m = d.R.randrange(5); w = h*.34
        P = [[(.55, 0), (.45, .12), (1.05, .5), (.95, .8), (.6, 1)], [(.7, 0), (.62, .2), (.8, .6), (1, .85), (.9, 1)], [(.95, 0), (.9, .1), (1.0, .5), (.8, .85), (.7, 1)], [(.42, 0), (.36, .3), (1.05, .68), (1, .88), (.55, 1)], [(1.15, 0), (.8, .3), (.45, .75), (.5, .86), (.8, 1)]][m]
        r = curve(P, False); V = Polygon([(x+a*w, y-h+b*h) for a, b in r]+[(x-a*w, y-h+b*h) for a, b in reversed(r)]).buffer(0); d.add(V, k+'3'); n = d.n(4, 5, 7); mm = [d.R.choice('zrtcpl') for _ in range(n)]; cs = [k+'2', 'k', o+'2', k+'3', o+'3']
        s = d.layers; i0 = len(s); d.bandas(Quad((x-w*1.15, y-h*.86), (x+w*1.15, y-h*.86), (x+w*1.15, y-h*.08), (x-w*1.15, y-h*.08), 8), cs, mm, d.n(6, 8, 10)); VT = d.T(V); s[i0:] = [(g.intersection(VT), c) for g, c in s[i0:]]; d.add(ell(x, y-h, P[0][0]*w*1.05, h*.035), k+'1'); return y-h
