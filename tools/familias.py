"""Colecciones: cada función recibe (id, nombre, semilla, nivel) y compone un dibujo distinto."""
from motivos import *

def ordenar(ks, R): ks = list(ks); R.shuffle(ks); return ks

def f_mandala(*a):
    d = E(*a, H=1000); R = d.R; c = 500; K = ordenar(d.ac, R); n = R.choice([8, 10, 12, 14, 16, 18]); f = K[0]
    d.add(box(0, 0, 1000, 1000), f+'1:piedra' if d.si() else f+'1:pared')
    m = R.randrange(4)
    for x, y in ((0, 0), (1000, 0), (0, 1000), (1000, 1000)):
        if m == 0: d.flor(x, y, 250, K[1], 1); d.flor(x, y, 130, K[2], 0)
        elif m == 1: d.flor(x, y, 240, K[2], 7); d.flor(x, y, 120, K[3], 5)
        elif m == 2: d.hojas(x, y, 16, 260, 70); d.flor(x, y, 150, K[1], 2)
        else: [d.add(circ(x, y, 240-i*34), K[1+i % 4]+'123'[i % 3]) for i in range(7)]
    d.add(circ(c, c, 490), R.choice(['o', K[1]+'2', 'k'])); r = 474; i = 0
    while r > 70:
        g = R.choice([54, 72, 92, 112, 130]) if d.q else R.choice([84, 104, 130]); g = min(g*max(.5, E.FINA**1.4 if E.FINA < 1 else 1), r-40); k, o = K[i % 5], K[(i+R.choice([1, 2, 3])) % 5]; i += 1; t = R.randrange(8); N = n*(2 if r > 300 and g < 100 else 1); st = 360/N; d.add(circ(c, c, r), k+R.choice('13')); ri = r-g; W = 6.283*(r-g*.4)/N; al = R.choice([0, st/2])
        if t in (0, 1, 2):
            if t: [d.leaf(c, c, al+st*(j+.5), r-ri*0-3, W*1.02, o+'1', o+'2', 2.6 if r > 200 else 1.7, .75) for j in range(N)]
            for j in range(N):
                b = al+st*j; k3 = R.choice([1]) and (3 if r > 300 else 2.2 if r > 180 else 1.5); d.leaf(c, c, b, r-3, W*.96, k+'2', k+'3', k3, R.choice([.6, .75]) if j == 0 else .7); d.add(petal(c, c, b, r-g*.22, W*.52, k3*1.15, .75), o+('2' if t != 1 else '3')); W > 34 and d.add(circ(*polar(c, c, r-g*.52, b), W*.12+2), 'k')
        elif t == 3: [(d.add(circ(*polar(c, c, r-g*.5, al+st*j), min(g*.42, W*.44)), o+'2'), d.add(circ(*polar(c, c, r-g*.5, al+st*j), min(g*.27, W*.28)), 'k'), d.add(circ(*polar(c, c, r-g*.5, al+st*j), min(g*.13, W*.13)), k+'2')) for j in range(N)]
        elif t == 4: [(d.add(poly(polar(c, c, r-2, al+st*j), polar(c, c, ri, al+st*(j+.5)), polar(c, c, ri, al+st*(j-.5))), o+'2'), d.add(poly(polar(c, c, r-g*.35, al+st*j), polar(c, c, ri, al+st*(j+.27)), polar(c, c, ri, al+st*(j-.27))), 'o2')) for j in range(N)]
        elif t == 5: [d.add(sector(c, c, r-4, al+st*j/2, al+st*(j+1)/2), (o+'2', k+'3')[j % 2]) for j in range(N*2)]
        elif t == 6: [d.flor(*polar(c, c, r-g*.5, al+st*j), min(g*.47, W*.5), o if j % 2 else k, [0, 5, 4][i % 3]) for j in range(N)]
        else: [(d.add(poly(polar(c, c, r-3, al+st*j), polar(c, c, r-g*.5, al+st*(j+.45)), polar(c, c, ri+2, al+st*j), polar(c, c, r-g*.5, al+st*(j-.45))), o+'3'), d.add(poly(polar(c, c, r-g*.25, al+st*j), polar(c, c, r-g*.5, al+st*(j+.22)), polar(c, c, ri+g*.25, al+st*j), polar(c, c, r-g*.5, al+st*(j-.22))), k+'2')) for j in range(N)]
        d.add(circ(c, c, ri), 'o' if i % 2 else 'k'); r = ri-R.choice([7, 9, 12])
    d.flor(c, c, r+6, K[i % 5], R.choice([1, 5, 0])); return d

def f_ramo(*a):
    d = E(*a); R = d.R; d.papel(960) if d.si(.75) else d.cielo_(960); d.add(box(0, 925, 1000, 1250), 'm2:mad')
    if d.si(): b = d.rampa(); d.bandas(Quad((60, 940), (940, 940), (1060, 1250), (-60, 1250)), [b+'2', 'k', d.otra(b)+'3'], ''.join(R.choice('zrtcpl') for _ in range(4)), 14)
    h = d.u(330, 440); y = 1165; x = 500; d.add(ell(x, y, h*.55, 34), 'm1'); m = R.randrange(3)
    cy = y-h-d.u(210, 270); RX, RY = d.u(330, 420), d.u(300, 370)
    for i in range(d.n(18, 26, 34)): t = -200+220*i/d.n(17, 25, 33); p = (x+RX*.72*math.cos(math.radians(t)), cy+40+RY*.72*math.sin(math.radians(t))); d.leaf(*p, t, d.u(130, 190), d.u(50, 72), *d.el(('v1', 'v2'), ('v2', 'v3'), ('v1', 'v3'), ('v2', 'v4')), .8, .8)
    for i in range(R.randint(2, 6)): t = d.u(-165, -15); d.rama(x+RX*.4*math.cos(math.radians(t)), cy+RY*.4*math.sin(math.radians(t)), t, d.u(230, 330), R.choice(['v', d.rampa()]), R.choice([None, 'a2', 'o']))
    d.hojas(x, cy+RY*.7, 9, 200, 70, 0, 180); d.florero(x, y, h); tipos = R.sample(range(9), R.randint(2, 4)); ks = R.sample(d.ac, R.randint(3, 5)); P = []
    for r0, n in ((d.u(105, 135), d.n(3, 4, 5)), (d.u(76, 96), d.n(5, 7, 8)), (d.u(48, 62), d.n(5, 8, 13)), (d.u(28, 36), d.n(0, 7, 16))):
        g = 0
        for _ in range(500):
            if g >= n: break
            t, q = d.u(0, 6.28), math.sqrt(R.random()); p = (x+RX*.88*q*math.cos(t), cy+RY*.88*q*math.sin(t))
            if all(math.dist(p, z[:2]) > (r0+z[2])*.8 for z in P): P.append((*p, r0)); g += 1
    for p in sorted(P, key=lambda z: -math.hypot(z[0]-x, (z[1]-cy)*1.1)+z[2]*.5):
        if R.random() < .12 and p[1] < cy-60: d.tulip(p[0], p[1]+30, p[2]*.9, -90+(p[0]-x)*.09, *[R.choice(ks)+q for q in '213'])
        else: d.flor(*p, R.choice(ks), R.choice(tipos))
    if d.si(.4): d.mariposa(d.u(110, 200), d.u(130, 260), 110, d.u(-25, 25))
    e = R.randrange(4); X = d.el(190, 810)
    if e == 0: d.taza(X, 1190, 95)
    elif e == 1: d.fruta(X, 1160, 42); d.fruta(X+80, 1180, 38)
    elif e == 2: d.libro(X, 1200, 210, 32); d.libro(X-8, 1168, 180, 28); d.flor(X, 1130, 34)
    else: d.flor(X, 1185, 46); d.leaf(X, 1190, 200, 90, 36, 'v1', 'v2'); d.flor(X+80, 1205, 34)
    return d

def f_mariposa(*a):
    d = E(*a); R = d.R; m = R.randrange(4)
    if m == 0: d.colinas(-20, 1250, d.n(7, 9, 12), ('v4', 's3', 'v3', 's2'), 'cielo')
    elif m == 1: d.cielo_(1255, True)
    elif m == 2: d.papel()
    else: d.add(box(0, 0, 1000, 1250), 'v2:seto')
    if R.random() < .6:
        s = d.u(400, 455); X, Y = 500+d.u(-25, 25), d.u(490, 570)
        for i in range(d.n(10, 14, 18)): t = i*360/d.n(10, 14, 18); d.rama(*polar(X, Y, 250, t), t+d.u(-12, 12), d.u(180, 290), 'v')
        d.mariposa(X, Y, s, d.u(-14, 14), det=2)
        for _ in range(R.randint(2, 4)): d.mariposa(d.el(d.u(80, 220), d.u(780, 920)), d.u(80, 240) if d.si() else d.u(780, 860), d.u(75, 115), d.u(-40, 40))
    else:
        P = []
        for _ in range(400):
            s = R.choice([240, 200, 150, 120]); p = (d.u(120, 880), d.u(130, 960), s)
            if all(math.dist(p[:2], z[:2]) > (s+z[2])*.86 for z in P): P.append(p)
            if len(P) > d.n(5, 7, 9): break
        for p in P: d.hojas(p[0], p[1], 7, p[2]*.95, p[2]*.3); d.mariposa(*p, d.u(-35, 35))
    d.hierba(1262, (90, 190)); tip = R.sample(range(9), 3); n = d.n(6, 8, 10)
    for i in range(n): x = 40+920*(i+.5)/n+d.u(-20, 20); y = d.u(990, 1080); d.add(tube([(x, 1260), (x+d.u(-14, 14), (y+1260)/2), (x, y)], 5, 2), 'v1'); d.leaf(x, y+90, d.el(-150, -30), 80, 30, 'v1', 'v3'); d.flor(x, y, d.u(48, 78), None, R.choice(tip))
    for i in range(d.n(5, 9, 14)): d.flor(d.u(20, 980), d.u(1130, 1225), d.u(24, 38), None, R.choice(tip))
    return d

def f_pajaros(*a):
    d = E(*a); R = d.R; m = R.randrange(4)
    if m < 2: d.cielo_(1255)
    elif m == 2: d.papel()
    else: d.add(box(0, 0, 1000, 1250), 'v1:seto')
    k = R.choice(['v', 'v', d.rampa()]); fl = R.randrange(9); fk = d.rampa(); n = R.choice([1, 2, 3, 3]); ys = {1: [d.u(860, 960)], 2: [520, 1010], 3: [400, 740, 1090]}[n]; lado = R.choice([0, 1])
    for i, y in enumerate(ys):
        x0, x1 = (-20, 1020) if n == 1 else ((-20, 830) if (i+lado) % 2 else (1020, 170)); pts = [(x0, y+d.u(20, 70)), (x0*.65+x1*.35, y+d.u(-6, 24)), (x0*.35+x1*.65, y+d.u(-10, 20)), (x1, y-d.u(10, 60))]
        L = LineString(curve(pts, False)); w = 26-n*4; at = lambda q: L.interpolate(q, True)
        for j in range(d.n(9, 13, 17)): p = at(.04+.92*j/d.n(9, 13, 17)); d.rama(p.x, p.y, d.el(-1, 1)*d.u(35, 110), d.u(100, 175), k)
        d.add(L.buffer(w), 'm1:mad'); d.add(affinity.translate(L, 0, -w*.35).buffer(w*.4), 'm3:mad')
        for j in range(d.n(4, 7, 10)): p = at(R.random()); d.flor(p.x, p.y+d.u(-45, 75), d.u(30, 54), fk, fl)
        N = {1: R.choice([1, 2]), 2: R.choice([1, 2]), 3: R.choice([1, 1, 2])}[n]; T = R.randrange(5); s0 = {1: 340 if N > 1 else 440, 2: 275, 3: 205}[n]
        for j in range(N): q = (j+1)/(N+1)+d.u(-.05, .05); p = at(q); d.pajaro(p.x, p.y-w*.6, s0*d.u(.9, 1.08), (j == N-1) if N > 1 else d.si(), None, None, T if d.si(.6) else None)
        for j in range(d.n(3, 5, 7)): p = at(R.random()); d.leaf(p.x, p.y, d.u(50, 130), d.u(60, 90), 30, k+'1', k+'3')
    if d.si(.4): d.mariposa(d.u(120, 880), d.u(90, 220), 85, d.u(-30, 30))
    if n == 1: d.hierba(1262, (80, 160)); [d.flor(d.u(20, 980), d.u(1130, 1230), d.u(28, 50), fk, fl) for _ in range(d.n(5, 8, 12))]
    return d

PELAJE = [('#c96a22', '#ec9a3f', '#f8c57c'), ('#55586a', '#8b8f9e', '#c9ccd6'), ('#3a3138', '#5b4d55', '#8d7c84'), ('#8a5a35', '#c08b58', '#ecd0a4'), ('#b9a38c', '#eadcc8', '#fbf4e8'), ('#6b4a3a', '#d9c3a5', '#f3e6d0'), ('#4d6178', '#7f96ae', '#c3d1de')]
def cabeza_gato(d, x, y, s, ojo, a=0, dormido=False):
    with d.en(x, y, s/100, a):
        for z in (-1, 1): d.add(poly((z*96, 0), (z*100, -112), (z*22, -72)).buffer(6), 'c_1:pelo'); d.add(poly((z*84, -24), (z*88, -92), (z*40, -66)), 'ros')
        H = blob([(0, -80), (52, -74), (98, -34), (104, 18), (74, 64), (36, 86), (0, 91), (-36, 86), (-74, 64), (-104, 18), (-98, -34), (-52, -74)]); d.add(H, 'c_2:pelo')
        if d.raya: [d.add(petal(q, -86, 90, 54-abs(q)*.4, 18, .8, .7), 'c_1', H) for q in (-24, 0, 24)]; [d.add(petal(z*110, 2+i*22, 90+z*(86+i*6), 48, 14, .7, .8), 'c_1', H) for z in (-1, 1) for i in range(3)]
        for z in (-1, 1):
            d.add(ell(z*46, -4, 34, 38), 'c_3')
            if dormido: d.ink([(z*24, 2), (z*46, 14), (z*68, 0)], 4)
            else:
                X = z*46; g = lambda L, W: petal(X-L/2, 2, 0, L, W, 1, .55); d.add(g(60, 48), 'n'); d.add(g(53, 41), ojo+'2'); d.add(petal(X-26.5, 2, 0, 53, 41, 1, .55, 0, 1), ojo+'3'); d.add(ell(X, 1, 7, 17), 'n'); d.add(circ(X-4, -8, 4), 'w')
        d.add(petal(0, -28, 90, 74, 26, 1.3, .6), 'c_3'); [d.add(ell(z*19, 54, 26, 20), 'w') for z in (-1, 1)]; d.add(poly((-12, 28), (12, 28), (0, 42)).buffer(3), 'ros'); d.ink([(0, 44), (0, 58)], 2.5, False); d.ink([(-15, 62), (-6, 66), (0, 58), (6, 66), (15, 62)], 2.5)
        for z in (-1, 1): [d.ink([(z*34, 50+i*7), (z*76, 46+i*10), (z*122, 44+i*17)], 1.8) for i in range(3)]
def pelaje(d):
    p = d.R.choice(PELAJE); d.raya = d.si(.65); d.tex['pelo'] = d.tex['pelo'] if d.si(.6) else ('capas', d.base[1])
    for i, c in enumerate(p): d.pal[f'c_{i+1}'] = c
def gato_sentado(d, x, y, s, ojo, k):
    with d.en(x, y, s/100):
        T = tube([(52, -14), (92, -8), (116, -34), (104, -70), (80, -78)], 12); d.add(T, 'c_2:pelo'); [d.add(ell(*q, 5, 24, a), 'c_1', T) for *q, a in ((72, -10, 0), (98, -16, 45), (114, -42, 90), (106, -64, 120))] if d.raya else None
        B = blob([(0, -196), (40, -176), (62, -110), (74, -50), (70, -12), (46, 0), (0, 3), (-46, 0), (-70, -12), (-74, -50), (-62, -110), (-40, -176)]); d.add(B, 'c_2:pelo')
        if d.raya: [d.add(petal(z*78, -140+i*25, 90+z*(80-i*3), 50, 14, .7, .8), 'c_1', B) for z in (-1, 1) for i in range(5)]
        [d.add(ell(z*48, -26, 30, 27), 'c_3', B) for z in (-1, 1)]
        P = blob([(0, -170), (32, -146), (30, -104), (0, -56), (-30, -104), (-32, -146)]); d.add(P, 'c_3'); d.scales(P, 10, ['w', 'c_3', 'k'], .85)
        for z in (-1, 1): d.add(blob([(z*4, -86), (z*30, -88), (z*36, -40), (z*37, 2), (z*20, 10), (z*4, 4)]), 'c_2:pelo'); d.add(ell(z*20, 1, 18, 11), 'w')
        d.add(tube([(-36, -176), (0, -160), (36, -176)], 6), k+'2'); d.add(circ(0, -154, 9), 'o')
    cabeza_gato(d, x, y-s*2.28, s*.86, ojo, d.u(-6, 6))
def gato_dormido(d, x, y, s, flip=False):
    with d.en(x, y, s/100, 0, flip):
        G = blob([(-92, 6), (-70, -40), (-10, -66), (60, -60), (104, -22), (108, 20), (76, 46), (-6, 54), (-70, 42)]); d.add(G, 'c_2:pelo'); [d.add(petal(0+i*22, -70+i*4, 92+i*5, 52, 16, .8, .8), 'c_1', G) for i in range(5)] if d.raya else None
        T = tube([(100, 0), (112, 38), (50, 62), (-20, 58), (-58, 50)], 13); d.add(T, 'c_2:pelo'); d.add(ell(-56, 50, 14, 14), 'w', T); [d.add(ell(84-i*30, 53, 6, 20, 8), 'c_1', T) for i in range(4)] if d.raya else None
    cabeza_gato(d, x+(s*.56 if flip else -s*.56), y+s*.02, s*.44, 'v', d.u(-8, 8), True)
def f_gato(*a):
    d = E(*a); R = d.R; pelaje(d); m = R.randrange(4); k = d.rampa(); ojo = R.choice(['v']+d.ac)
    if m == 0: # ventana
        d.papel(); d.add(box(110, 60, 890, 900), 'm1:madv'); v = box(150, 100, 850, 870); i0 = len(d.layers); d.cielo_(560); d.colinas(540, 880, 4) if d.si() else (d.montes(620, 3, 120, 260), d.colinas(610, 880, 3)); [d.arbol(d.u(180, 820), d.u(640, 720), d.u(110, 190)) for _ in range(4)]
        d.layers[i0:] = [(g.intersection(v), c) for g, c in d.layers[i0:]]; d.add(box(488, 95, 512, 875), 'm3:madv'); d.add(box(145, 420, 855, 442), 'm3:mad')
        for z in (0, 1):
            fl = (lambda g: mirror(g, 500)) if z else (lambda g: g)
            for i in range(6): x = 60+i*36; f = lambda q: [(q, 56), (q-(q-60)*.15, 260), (60+(q-60)*.42, 520), (62+(q-60)*.3, 620), (56+(q-60)*.55, 900)]; d.add(fl(Polygon(curve(f(x), False)+curve(f(x+36), False)[::-1]).buffer(0)), k+'123'[i % 3]+(':madv' if d.q else ''))
            d.add(fl(box(48, 604, 140, 634).buffer(4)), 'o')
        d.add(box(20, 34, 980, 62), 'm2:mad'); base = 905; d.add(box(0, base, 1000, 960), 'm3:mad'); d.add(box(0, 955, 1000, 1250), 'm2:mad'); d.maceta(180, base+4, 120, None); d.hojas(180, base-90, 9, 130, 40, -190, 10); d.flor(150, base-170, 36); d.flor(215, base-190, 34)
        d.cojin(500, 1130, 330); gato_sentado(d, 500, 1050, 215, ojo, d.otra(k))
    elif m == 1: # jardín
        d.cielo_(700); d.colinas(560, 1250, 5); [d.arbol(d.u(30, 970), d.u(620, 740), d.u(180, 300)) for _ in range(4)]; d.hierba(1010, (90, 170)); [d.flor(d.u(20, 980), d.u(820, 960), d.u(36, 60)) for _ in range(d.n(8, 12, 16))]
        gato_sentado(d, 500, 1110, 260, ojo, k); d.hierba(1262, (90, 170)); [d.flor(d.el(d.u(20, 280), d.u(720, 980)), d.u(1040, 1210), d.u(38, 70)) for _ in range(d.n(7, 10, 14))]; d.mariposa(d.el(190, 810), d.u(260, 420), 120, d.u(-25, 25))
    elif m == 2: # sillón con cojines
        d.papel(860); d.suelo(850); d.add(ell(500, 1130, 470, 105), k+'1'); d.add(ell(500, 1130, 420, 90), 'o'); d.add(ell(500, 1130, 390, 80), d.otra(k)+'3:tela')
        S = d.otra(k); d.add(blob([(70, 560), (180, 430), (500, 400), (820, 430), (930, 560), (940, 1060), (60, 1060)]), S+'1'); d.add(blob([(130, 580), (220, 480), (500, 455), (780, 480), (870, 580), (870, 900), (130, 900)]), S+'2:tela'); [d.add(blob([(z(40), 760), (z(110), 720), (z(180), 770), (z(180), 1080), (z(50), 1080)]), S+'3') for z in (lambda q: q, lambda q: 1000-q)]; d.add(box(150, 900, 850, 1010).buffer(18), S+'3:tela'); d.add(box(150, 1030, 850, 1090), S+'1')
        d.cojin(260, 800, 190, -12); d.cojin(740, 800, 190, 12)
        if d.si(.5): gato_dormido(d, 500, 850, 215, d.si())
        else: gato_sentado(d, 500, 925, 175, ojo, k)
        d.add(box(380, 70, 620, 330), 'm1'); d.add(box(398, 88, 602, 312), 'k'); d.flor(500, 200, 86)
    else: # retrato con flores
        d.papel() if d.si() else d.cielo_(1255); fl = R.randrange(9); [d.hojas(*polar(500, 640, 330, i*24), 3, 170, 62, i*24-60, i*24+60) for i in range(15)]
        n = 13; [d.flor(*polar(500, 650, 385+(i % 2)*35, i*360/n), d.u(66, 92), None, fl if i % 2 else None) for i in range(n)]; cabeza_gato(d, 500, 680, 285, ojo)
        [d.flor(500+(i-2)*105, 440+abs(i-2)*42, 66 if i % 2 else 80, None, fl) for i in (0, 4, 1, 3, 2)]
    return d

def f_buho(*a):
    d = E(*a, noche=1, cielo=a[2] % 3 and 'noche' or None); R = d.R; k, o = R.sample(d.ac, 2); mk = R.choice([('m1', 'm2', 'm3', 'm4'), (k+'1', k+'2', k+'3', 'k')]); d.cielo_(1255)
    if d.si(): [d.arbol(d.u(-20, 1020), 1270, d.u(420, 800), R.choice([0, 2])) for _ in range(6)]
    n = R.choice([1, 1, 2, 3])
    y = d.u(1000, 1060); L = LineString(curve([(-20, y+d.u(-10, 50)), (300, y), (700, y+10), (1020, y-d.u(0, 60))], False))
    for j in range(d.n(10, 14, 18)): p = L.interpolate(R.random(), True); d.rama(p.x, p.y, d.el(-1, 1)*d.u(50, 115), d.u(110, 200), 'v', R.choice([None, 'a2']))
    d.add(L.buffer(34), 'm1:mad'); d.add(affinity.translate(L, 0, -12).buffer(14), 'm3:mad')
    def buho(x, y, s, mk, o):
        with d.en(x, y, s/100):
            for q in (-10, 10, 0): d.leaf(q, -20, 90-q*.6, 54, 18, mk[0], mk[1], .9, .5)
            B = blob([(0, -170), (40, -158), (60, -100), (58, -40), (34, 0), (0, 8), (-34, 0), (-58, -40), (-60, -100), (-40, -158)]); d.add(B, mk[2]); V = blob([(0, -125), (34, -100), (38, -50), (20, 0), (0, 6), (-20, 0), (-38, -50), (-34, -100)]); m = R.randrange(3)
            if m < 2: d.scales(V, d.n(12, 10, 8), [mk[3], 'k', mk[2], o+'3'], .8, o+'2' if m and d.q else None)
            else: d.bandas(Quad((-42, -110), (42, -110), (42, 8), (-42, 8), 5), [mk[3], o+'2', 'k'], 'tztrtz', 8)
            for z in (-1, 1):
                for r in range(d.n(3, 4, 5)):
                    f = r/d.n(3, 4, 5); [d.leaf(z*(57-i*8), -38-f*72+i*3, 90+z*(i*3-3), 50-r*3, 15, *[(mk[0], mk[1]), (o+'1', o+'2'), (mk[0], mk[2])][(r+i) % 3], .95, .5) for i in range(3)]
                d.leaf(z*20, -160, -90+z*36, 62, 22, mk[0], mk[1], .9, .8); d.leaf(z*26, -156, -90+z*50, 50, 18, o+'1', o+'2', .9, .8)
            d.add(blob([(0, -190), (42, -182), (64, -146), (50, -108), (0, -94), (-50, -108), (-64, -146), (-42, -182)]), mk[1]); [d.leaf(0, -120, -90+(i-3)*18, 66, 17, mk[0], mk[2], 2, .7) for i in range(7)]; N = R.choice([12, 16, 20]); rj = R.choice([o, d.rampa()])
            for z in (-1, 1):
                X, Y = z*29, -143; d.add(circ(X, Y, 36), mk[0]); [d.add(sector(X, Y, 33, j*360/N, (j+1)*360/N), (mk[3], o+'3', 'k', mk[2])[j % (4 if N % 4 == 0 else 2)]) for j in range(N)]; [d.add(petal(X, Y, j*30, 24, 11, 1.8, .7), 'k' if j % 2 else mk[3]) for j in range(12)]; [d.add(circ(X, Y, r), c) for r, c in ((17, 'n'), (15, rj+'2' if rj != 'o' else 'o'), (11.5, 'o2'), (7.5, 'n'))]; d.add(circ(X-2.6, Y-3, 2.7), 'w')
            d.leaf(0, -190, 90, 40, 18, mk[0], o+'2', .7, .8); d.leaf(0, -140, 90, 34, 16, 'o3', 'o', .7, .8); [[d.leaf(z*20+i*8, -4, 90, 20, 8, 'o3', 'o', .8, .5) for i in (-1, 0, 1)] for z in (-1, 1)]
    if n == 1: buho(500, y-12, d.u(410, 450), mk, o)
    else:
        for i in range(n): q = (i+.5)/n; p = L.interpolate(q, True); kk = d.rampa(); buho(p.x, p.y-14, {2: 270, 3: 185}[n]*(1 if n == 2 or i != 1 else 1.18), mk if i % 2 else (kk+'1', kk+'2', kk+'3', 'k'), d.otra(kk))
    for j in range(d.n(5, 8, 12)): p = L.interpolate(R.random(), True); d.leaf(p.x, p.y+16, d.u(60, 120), d.u(80, 120), 42, 'v1', 'v3')
    fl = R.randrange(9); [d.flor(L.interpolate(q := R.random(), True).x, L.interpolate(q, True).y+d.u(0, 90), d.u(28, 50), o, fl) for _ in range(d.n(3, 5, 8))]
    return d

def fondo_mar(d, peces=6):
    R = d.R; n = R.choice([7, 9, 11]); d.bands(0, 1250, [f'ag{max(0, min(4, 4-int(i*5/n)+(-1 if i % 2 else 0)))}:cielo' for i in range(n)], 20, 1.6); d.bands(1120, 1250, ['p1:arena', 'p2:arena'], 14, 1.3)
    [d.alga(d.el(d.u(10, 170), d.u(830, 990)), 1220, d.u(240, 520), R.choice(['v', 'v', d.rampa()])) for _ in range(R.randint(3, 6))]
    [d.coral(d.u(60, 940), d.u(1190, 1245), d.u(110, 210)) for _ in range(d.n(5, 7, 9))]
    for _ in range(d.n(3, 5, 8)): (d.star(d.u(30, 970), d.u(1190, 1230), d.u(26, 42), d.rampa()+'2', 'k', 5, .5, d.u(-90, -60)) if d.si() else d.caracola(d.u(30, 970), d.u(1200, 1235), d.u(30, 48)))
def f_mar(*a):
    d = E(*a); R = d.R; fondo_mar(d); P = []; m = R.randrange(4); d.burbujas(d.n(8, 13, 20))
    if m == 0: P.append((500, 560, 420)); d.pez(500, 560, 620, d.si(), d.u(-8, 8))
    elif m == 1: # medusas
        for x, y, s in ((d.u(280, 380), d.u(330, 420), 185), (d.u(650, 760), d.u(420, 640), 150)):
            k = d.rampa(); o = d.otra(k); P.append((x, y, s*1.6))
            for i in range(7): z = (i-3)*s*.26; d.add(tube([(x+z, y), (x+z+16, y+s*.7), (x+z-14, y+s*1.4), (x+z+8, y+s*2.0)], s*.05, 1), k+('2' if i % 2 else '3'))
            G = ell(x, y, s, s*.95).intersection(box(x-s*2, y-s*2, x+s*2, y+8)); d.add(G, k+'2'); [d.add(petal(x, y-s*.95, 90+(i-3)*19, s*1.1, s*.3, 1.3, .6), k+('3' if i % 2 else '1'), G) for i in range(7)]; [d.add(circ(x+(i-3)*s*.29, y+4, s*.17), o+('2' if i % 2 else '3')) for i in range(7)]
    elif m == 2: # caballitos
        for x, s, f in ((330, 330, False), (690, 290, True)):
            k = d.rampa(); o = d.otra(k); P.append((x, 560, 260))
            with d.en(x, 560, s/100, 0, f):
                B = tube([(-6, -72), (16, -48), (24, -10), (6, 26), (-12, 52), (0, 80), (24, 80), (26, 62), (12, 60)], 11).union(ell(12, -14, 24, 34)); [d.leaf(-14+i*2, -52+i*14, 200, 30, 12, o+'1', o+'2') for i in range(6)]; d.add(B, k+'2'); d.scales(B, 6 if d.q else 9, [k+'2', k+'3', o+'3'], .8); d.add(ell(0, -86, 19, 16), k+'2'); d.add(tube([(10, -84), (40, -78)], 6), k+'3'); d.add(circ(42, -78, 8), k+'1'); [d.leaf(-8+i*7, -98, -110+i*18, 22, 9, o+'1', o+'3') for i in range(4)]; d.add(circ(4, -89, 6), 'w'); d.add(circ(5, -89, 3.2), 'n')
    for _ in range(300):
        L = R.choice([270, 220, 170, 130, 105]); p = (d.u(120, 880), d.u(90, 960), L*.62)
        if all(math.dist(p[:2], z[:2]) > p[2]+z[2]*.95 for z in P): P.append(p); d.pez(p[0], p[1], L, d.si(), d.u(-10, 10))
        if len(P) > d.n(7, 11, 15): break
    return d
def f_tortuga(*a):
    d = E(*a); R = d.R; fondo_mar(d); k, o = R.choice([('v', d.rampa()), ('v', d.rampa()), (R.sample(d.ac, 2))]); N = R.choice([1, 1, 2]); d.burbujas(d.n(6, 10, 14)); d.tex['piel'] = ('piedra', round(24*[1.7, 1.3, 1][d.q]))
    def tort(x, y, s, a):
        with d.en(x, y, s/100, a):
            F = [(50, -50), (80, -82), (118, -92), (150, -72), (166, -30), (158, -4), (140, -30), (112, -50), (80, -40), (62, -20)]; B = [(40, 66), (64, 82), (82, 114), (76, 138), (54, 130), (36, 106), (26, 84)]
            for z in (-1, 1):
                for P in (F, B): g = blob([(z*u, v) for u, v in P]); d.add(g, k+'1:liso'); d.add(g.buffer(-3.4), k+'2:piel')
            d.leaf(0, 86, 90, 34, 13, k+'1', k+'3'); g = blob([(0, -160), (18, -151), (25, -128), (20, -84), (-20, -84), (-25, -128), (-18, -151)]); d.add(g, k+'1:liso'); d.add(g.buffer(-3.2), k+'2:piel')
            for z in (-1, 1): d.add(ell(z*18, -132, 6.5, 8, z*-15), 'k'); d.add(circ(z*19, -133, 4.2), 'n')
            d.add(ell(0, 0, 84, 103), k+'1:liso'); O, I = ell(0, 0, 81, 100), ell(0, 0, 65, 83); n = R.choice([20, 24, 26]); [d.add(sector(0, 0, 200, j*360/n, (j+1)*360/n), (o+'2', o+'3', 'o2')[j % 3], O) for j in range(n)]; d.add(I.buffer(1.5), 'm1:liso'); m = R.randrange(3)
            if m == 0: sd = [(0, y) for y in (-66, -33, 0, 33, 66)]+[(z*u, v) for z in (-1, 1) for u, v in ((42, -50), (45, -17), (45, 17), (42, 50))]
            elif m == 1: sd = [(0, 0)]+[polar(0, 0, 40, i*60+30) for i in range(6)]+[polar(0, 0, 72, i*30) for i in range(12)]
            else: sd = []
            if sd:
                for v in voro(sd, I):
                    v = v.buffer(-1.2); c = v.centroid; [d.add(sector(c.x, c.y, 90, j*60, j*60+60), (k+'2', k+'1')[j % 2], v) for j in range(6)]; [d.add(affinity.scale(v, f, f, origin=c), q) for f, q in ((.74, k+'3'), (.5, o+'2'), (.27, 'o2'))]
            else: [d.add(I, k+'1'), [d.leaf(0, 0, i*36, 80, 30, k+'2', k+'3', 1.6, .7) for i in range(10)], [d.leaf(0, 0, i*36+18, 60, 24, o+'1', o+'2', 1.5, .7) for i in range(10)], d.flor(0, 0, 30, o, 5)]
    if N == 1: tort(d.u(460, 540), d.u(500, 600), d.u(255, 285), d.u(-45, 45))
    else: tort(330, 370, 170, d.u(10, 50)); tort(660, 780, 175, d.u(-60, 0))
    [d.pez(*p, d.u(90, 135), d.si(), d.u(-8, 8)) for p in R.sample([(140, 120), (860, 110), (110, 880), (880, 960), (500, 1040), (120, 560), (900, 500)], d.n(3, 5, 7))]; return d

def f_pueblo(*a):
    d = E(*a); R = d.R; m = R.randrange(4); nieve = m == 3; d.cielo_(560); (d.montes(560, 4, 140, 300) if d.si() else d.colinas(330, 600, 3))
    d.add(box(0, 540, 1000, 1000), 'v2:hoja' if not nieve else 'w:cielo'); filas = [(600, 1.0)] if m == 1 else [(560, .8), (750, .95), (940, 1.1)][-d.n(2, 3, 3):]
    for y, e in filas:
        for _ in range(3): d.arbol(d.u(0, 1000), y-30, d.u(120, 210)*e)
        x = -d.u(10, 60)
        while x < 990:
            w = d.u(105, 165)*e*(1.15 if d.q == 0 else 1)
            if d.si(.1): # torre
                h = d.u(290, 350)*e; w *= .7; d.casa(x, y, w, h, None, None, 'plano' if d.si() else 'pico', nieve=nieve); d.add(circ(x+w/2, y-h*.62, w*.24), 'o'); d.add(circ(x+w/2, y-h*.62, w*.18), 'w')
            else: d.casa(x, y, w, d.u(165, 250)*e, nieve=nieve)
            x += w+(d.u(0, 26) if d.si(.35) else 2)
        if y < 900:
            for _ in range(d.n(3, 6, 9)): d.mata(d.u(0, 1000), y+d.u(-4, 12), d.u(18, 32), R.choice(['v1', 'v2', 'v3']) if not nieve else 'v1')
    if m == 1: # calle con canal en medio
        d.add(box(0, 598, 1000, 660), 'g3:ladr'); d.mar_(655, 1010, 7); [d.barco(d.u(120, 880), y, d.u(70, 100)) for y in (770, 900)]; d.add(box(0, 990, 1000, 1250), 'g3:ladr')
        x = -20
        while x < 1000: w = d.u(170, 240); d.mata(x+w/2, 1120, w*.42, R.choice(['v1', 'v2'])); x += w*.8
        [d.maceta(60+i*176, 1235, 120) or d.hojas(60+i*176, 1145, 9, 95, 32, -190, 10) or d.flor(60+i*176, 1090, 42) for i in range(6)]
    elif m in (0, 2) and (m == 0 or d.si()):
        d.add(box(0, 935, 1000, 1000), 'g3:ladr'); d.mar_(990, 1250, 8); [d.barco(150+i*240+d.u(-30, 30), 1070+(i % 2)*85, d.u(82, 112)) for i in range(4)]
    else:
        d.add(box(0, 935, 1000, 1250), 'g3:ladr' if not nieve else 'w:cielo'); d.add(poly((380, 935), (620, 935), (900, 1250), (100, 1250)), 'p2:piedra'); 
        for i in range(d.n(4, 6, 8)): x = d.el(d.u(20, 260), d.u(740, 980)); d.arbol(x, d.u(1080, 1210), d.u(170, 260), 2 if nieve else None)
        for x in (330, 690): d.add(box(x-5, 960, x+5, 1180), 'n'); d.farol(x, 960, 95)
        if nieve: d.add(circ(500, 1150, 62), 'w'); d.add(circ(500, 1060, 46), 'w'); d.add(circ(500, 988, 34), 'w'); d.leaf(502, 990, 5, 46, 13, 'tej2', 'o'); [d.add(circ(500+z*12, 980, 4.8), 'n') for z in (-1, 1)]; [d.add(circ(500, 1040+i*24, 5.5), 'n') for i in range(4)]; k = d.rampa(); d.add(box(464, 1012, 536, 1030), k+'2'); d.add(box(472, 916, 528, 958), k+'1'); d.add(box(456, 952, 544, 964), k+'2')
        else: _ = [d.add(ell(500, 1140, w, w*.24), c) for w, c in ((150, 'g2'), (128, 'ag2'), (60, 'g3'))]; d.add(box(486, 1020, 514, 1135), 'g2'); d.add(ell(500, 1020, 70, 17), 'g3'); d.add(ell(500, 1016, 56, 11), 'ag3'); [d.add(petal(500, 1016, -90+i*28, 80, 16), 'ag3' if i % 2 else 'ag2') for i in range(-2, 3)]
    if nieve: [d.add(circ(d.u(10, 990), d.u(20, 900), d.u(5.5, 9)), 'w') for _ in range(d.n(18, 32, 50))]
    return d

def f_globos(*a):
    d = E(*a); R = d.R; m = R.randrange(4); hz = d.u(850, 930); d.cielo_(hz+20)
    if m == 0: d.montes(hz, 5, 150, 330); d.colinas(hz-10, 1250, 6)
    elif m == 1: d.mar_(hz-20, 1255, 9); [d.barco(d.u(100, 900), d.u(hz+90, 1190), d.u(70, 120)) for _ in range(4)]
    elif m == 2: d.colinas(hz-60, 1250, 7, ('v2', d.rampa()+'3', 'v3', d.rampa()+'2', 'v4', 'v1'))
    else: d.colinas(hz-60, hz+100, 3); x = -20; [d.casa(-20+i*128, 1130+(i % 2)*14, 122, d.u(140, 210)) for i in range(8)]; d.add(box(0, 1125, 1000, 1250), 'v2:hoja'); [d.mata(d.u(0, 1000), d.u(1150, 1230), d.u(35, 60), R.choice(['v1', 'v3'])) for _ in range(10)]
    if m in (0, 2):
        for _ in range(d.n(5, 9, 14)): d.arbol(d.u(10, 990), d.u(hz+70, 1240), d.u(80, 150))
        for _ in range(R.randint(1, 4)): d.casa(d.u(80, 860), d.u(hz+70, 1160), d.u(60, 84), d.u(70, 90))
    P = []
    for r0 in [d.u(150, 195)]*R.randint(1, 2)+[d.u(95, 125)]*R.randint(1, 3)+[d.u(55, 75)]*R.randint(2, 5):
        for _ in range(60):
            p = (d.u(r0+15, 985-r0), d.u(r0+25, max(r0+40, hz-r0*1.6)), r0)
            if all(abs(p[0]-z[0]) > (r0+z[2])*1.04 or abs(p[1]-z[1]) > (r0+z[2])*1.5 for z in P): P.append(p); break
    for p in sorted(P, key=lambda z: z[2]): d.globo(*p)
    for _ in range(R.randint(3, 8)): x, y = d.u(30, 970), d.u(60, hz*.8); d.inks.insert(0, (LineString(curve([(x-15, y-7), (x-6, y-9), (x, y), (x+6, y-9), (x+15, y-7)], False)), 2.5, next(i for i, q in enumerate(d.layers) if i > 30)))
    return d

def f_montana(*a):
    ot = a[2] % 4 == 1; d = E(*a, verde='otono' if ot else None); R = d.R; inv = not ot and d.si(.25); hz = d.u(560, 680); d.cielo_(hz+10); d.montes(hz, R.randint(4, 7), 170, 420); g = 'w' if inv else 'v3'
    d.colinas(hz-30, hz+120, 3, ('v1', 'v2', 'v1') if not inv else ('g3', 'w', 'g3'), 'hoja' if not inv else 'cielo')
    for i in range(d.n(9, 15, 22)): d.arbol(d.u(0, 1000), hz+d.u(40, 90), d.u(110, 190), R.choice([0, 2, 2]))
    m = R.randrange(3)
    if m == 0: d.mar_(hz+85, 960, 7); d.colinas(940, 1250, 4, ('v2', 'v3', 'v1', 'v4') if not inv else ('w', 'g3', 'w'), 'hoja' if not inv else 'cielo'); [d.barco(d.u(200, 800), d.u(hz+150, 860), d.u(60, 90)) for _ in range(R.randint(0, 2))]
    elif m == 1: # río
        d.colinas(hz+90, 1250, 6, ('v3', 'v2', 'v4', 'v2', 'v3') if not inv else ('w', 'g3', 'w'), 'hoja' if not inv else 'cielo'); s = R.choice([-1, 1]); r = lambda w: [(500+s*q*1, y) for q, y in ((60, hz+110), (-120, hz+210), (110, 960), (-160, 1255))]; ws = [16, 38, 70, 130]; A = r(0); d.add(Polygon(curve([(x-w, y) for (x, y), w in zip(A, ws)], False)+curve([(x+w, y) for (x, y), w in zip(A, ws)], False)[::-1]).buffer(0), 'ag2:agua'); [d.add(ell(d.u(150, 850), d.u(1000, 1230), d.u(22, 44), d.u(14, 24)), R.choice(['g2', 'g3'])) for _ in range(8)]
    else: # campos de flores
        ks = R.sample(d.ac, 3); d.colinas(hz+90, 1250, 8, ('v3', ks[0]+'2', 'v2', ks[1]+'2', 'v4', ks[2]+'2'), 'hoja')
    y = d.u(900, 1000); x = d.u(140, 640); W = d.u(170, 250); d.casa(x, y, W, W*.75, 'm3', None, R.choice(['pico', 'teja']), nieve=inv); d.add(box(x+W*.72, y-W*1.12, x+W*.84, y-W*.8), 'g2')
    if d.si(): [d.add(box(20+i*52, 1010, 34+i*52, 1085), 'm3' if not inv else 'w') for i in range(19)]; d.add(box(0, 1028, 1000, 1040), 'm2'); d.add(box(0, 1058, 1000, 1070), 'm2')
    for i in range(d.n(4, 6, 8)): d.arbol(d.el(d.u(-10, 230), d.u(770, 1010)), d.u(1080, 1240), d.u(260, 430), 2 if inv else R.choice([0, 1, 2, 2, 3, 4]))
    if not inv: d.hierba(1262, (60, 130)); [d.flor(d.u(20, 980), d.u(1120, 1230), d.u(24, 44)) for _ in range(d.n(7, 13, 20))]
    else: [d.add(circ(d.u(10, 990), d.u(20, 1100), d.u(5.5, 9)), 'w') for _ in range(d.n(20, 36, 54))]
    return d

def f_faro(*a):
    d = E(*a); R = d.R; hz = d.u(700, 790); d.cielo_(hz+10); s = R.choice([0, 1]); M = (lambda x: 1000-x) if s else (lambda x: x); d.mar_(hz-10, 1255, 11)
    if d.si(): d.montes(hz-8, 3, 60, 130, False, 'v') 
    for _ in range(R.randint(2, 4)): d.barco(M(d.u(60, 480)), d.u(hz+40, hz+230), d.u(55, 115))
    d.add(Polygon([(M(x), y) for x, y in curve([(1010, 760), (860, 770), (640, 830), (520, 930), (470, 1060), (300, 1130), (240, 1260)], False)+[(1010, 1260)]]).buffer(0), 'v2:hoja'); d.add(Polygon([(M(x), y) for x, y in curve([(640, 832), (520, 930), (470, 1060), (300, 1130), (240, 1260)], False)+[(420, 1260), (560, 1090), (610, 960)]]).buffer(0), 'g2:piedra')
    X, k = M(d.u(690, 790)), d.rampa(); o = d.otra(k); b, t = 880, d.u(230, 330); w0, w1 = d.u(74, 92), d.u(46, 60); T = Quad((X-w1, t), (X+w1, t), (X+w0, b), (X-w0, b)); m = R.randrange(4); n = R.choice([5, 6, 7])
    d.casa(M(880)-(90 if not s else 60), b+20, 150, 130, None, None, R.choice(['teja', 'pico']))
    for i in range(n): d.add(T.cell(0, i/n, 1, (i+1)/n), k+'2' if i % 2 else 'w:ladr')
    if m == 1: [d.add(T.p((0, (i+.5)/n), (1, i/n), (1, (i+.5)/n), (0, (i+1)/n)), o+'2') for i in range(n)]
    elif m == 2: [d.add(T.dia((j+.5)/4, (i+.5)/n, .11, .055), o+'3') for i in range(n) for j in range(4)]
    for i in range(3): p = T(.5, .16+i*.27); d.add(box(p[0]-13, p[1]-20, p[0]+13, p[1]+20).union(circ(p[0], p[1]-20, 13)), 'ag1'); d.add(box(p[0]-6, p[1]-14, p[0]+6, p[1]+12), 'o2')
    d.add(box(X-24, b-74, X+24, b).union(circ(X, b-74, 24)), 'm1'); d.add(box(X-15, b-70, X-2, b-8), k+'1'); d.add(box(X+2, b-70, X+15, b-8), k+'1')
    if d.noche or d.si(.3): L = -1 if X > 500 else 1; d.add(poly((X, t-62), (X+L*900, t-230), (X+L*900, t+20)), 'o2'); d.add(poly((X, t-62), (X+L*900, t-140), (X+L*900, t-60)), 'k')
    d.add(box(X-w1-20, t-16, X+w1+20, t+4), k+'1'); [d.add(box(X-w1-14+i*(2*w1+28)/8-3, t-46, X-w1-14+i*(2*w1+28)/8+3, t-14), 'n') for i in range(9)]; [d.add(box(X-w1*.75+i*w1*.3, t-92, X-w1*.75+(i+1)*w1*.3, t-16), 'o2' if i % 2 else 'o') for i in range(5)]; d.add(box(X-w1-18, t-52, X+w1+18, t-44), 'n'); d.add(poly((X-w1, t-90), (X, t-160), (X, t-90)), k+'2'); d.add(poly((X+w1, t-90), (X, t-160), (X, t-90)), k+'1'); d.add(circ(X, t-164, 10), 'o')
    for _ in range(d.n(10, 18, 28)): x = d.u(500, 1000); y = d.u(930+(1000-x)*.25, 1230); (d.flor(M(x), y, d.u(20, 40)) if d.si(.6) else d.mata(M(x), y, d.u(26, 48), R.choice(['v1', 'v3'])))
    [d.add(ell(M(d.u(230, 560)), d.u(1130, 1235), d.u(24, 52), d.u(16, 30)), R.choice(['g1', 'g2', 'g3'])) for _ in range(d.n(6, 9, 12))]; d.arbol(M(950), 860, 260, R.choice([0, 1, 4]))
    return d

def mantel(d, y0):
    k = d.rampa(); m = d.R.randrange(3)
    if m == 0: d.bandas(Quad((0, y0), (1000, y0), (1120, 1250), (-120, 1250)), [k+'2', 'k', d.otra(k)+'2', k+'3'], ''.join(d.R.choice('zrtcpl') for _ in range(d.n(3, 4, 5))), d.n(9, 12, 15))
    elif m == 1: d.add(box(0, y0, 1000, 1250), 'm2:mad')
    else: d.add(box(0, y0, 1000, 1250), 'k'); f = lambda i, y: 500+(i-6)*(74+(y-y0)*.2)*1.25; n = 5; ys = [y0+(1250-y0)*(j/n)**1.3 for j in range(n+1)]; [d.add(poly((f(i, ys[j]), ys[j]), (f(i+1, ys[j]), ys[j]), (f(i+1, ys[j+1]), ys[j+1]), (f(i, ys[j+1]), ys[j+1])), [k+'2', k+'3'][j % 2]) for j in range(n) for i in range(12) if (i+j) % 2]
def f_bodegon(*a):
    d = E(*a); R = d.R; Y = d.u(700, 790)
    if d.si(.55): d.papel(Y+10)
    else: d.papel(Y+10); i0 = len(d.layers); d.cielo_(400); d.colinas(380, 620, 3); v = box(180, 60, 820, 590); d.layers[i0:] = [(g.intersection(v), c) for g, c in d.layers[i0:]]; d.add(v.buffer(26, join_style=2).difference(v), 'm3:mad'); d.add(box(490, 60, 510, 590), 'm3:madv'); d.add(box(180, 300, 820, 318), 'm3:mad')
    mantel(d, Y); xs = [190, 420, 640, 850]; R.shuffle(xs); fondo = R.sample(['florero', 'tarta', 'tetera', 'pila', 'frutas', 'planta'], 3)
    for x, q in sorted(zip(xs[:3], fondo)):
        if q == 'florero': y = Y+170; h = 230; d.hojas(x, y-h-60, 13, 190, 58, -200, 20); d.florero(x, y, h); t = R.randrange(9); kk = d.rampa(); [d.flor(*p, r, kk if d.si() else None, t) for *p, r in ((x-85, y-h-85, 58), (x+85, y-h-90, 58), (x, y-h-170, 62), (x-50, y-h-180, 34), (x+60, y-h-20, 40), (x-60, y-h-15, 38), (x, y-h-65, 66))]
        elif q == 'tarta': d.tarta(x, Y+190, 210)
        elif q == 'tetera': d.tetera(x, Y+180, 190)
        elif q == 'pila': [d.libro(x+d.u(-10, 10), Y+190-i*38, 220-i*16, 38) for i in range(4)]; d.taza(x, Y+38, 100)
        elif q == 'planta': d.maceta(x, Y+185, 170); d.cactus(x, Y+60, 230) if d.si() else (d.hojas(x, Y+55, 15, 200, 50, -200, 20), d.flor(x, Y-90, 60), d.flor(x-90, Y-40, 48), d.flor(x+90, Y-40, 48))
        else: kk = d.rampa(); [d.fruta(x+p, Y+130+z, 46) for p, z in ((-80, -40), (0, -50), (80, -40), (-42, -100), (42, -98))]; B = blob([(x-150, Y+110), (x+150, Y+110), (x+100, Y+190), (x+50, Y+215), (x-50, Y+215), (x-100, Y+190)]); d.add(B, kk+'2'); [d.add(petal(x-135+i*30, Y+112, 90, 90, 27, .8, .7), (d.otra(kk)+'3', 'k')[i % 2], B) for i in range(10)]; d.add(box(x-152, Y+106, x+152, Y+124), kk+'1')
    for i, x in enumerate((170, 500, 830)):
        q = R.randrange(6); y = d.u(1130, 1190)
        if q == 0: d.taza(x, y, 165)
        elif q == 1: d.add(ell(x, y, 150, 34), 'w'); d.add(ell(x, y-3, 122, 25), d.rampa()+'2'); [d.cupcake(x+z*78, y-4, 105) for z in (-1, 1)]; d.cupcake(x, y+6, 118)
        elif q == 2: [d.fruta(x+z*62, y-30+abs(z)*12, 52) for z in (-1, 1, 0)]
        elif q == 3: d.add(ell(x, y, 150, 38), 'k'); d.add(ell(x, y, 120, 28), d.rampa()+'2'); [d.add(circ(x-70+j*35, y-14-(j % 2)*8, 24), 'm3') or [d.add(circ(x-70+j*35+u, y-14-(j % 2)*8+w, 4.8), 'm1') for u, w in ((-9, -6), (8, -9), (2, 7))] for j in range(5)]
        elif q == 4: d.leaf(x-20, y, 200, 120, 46, 'v1', 'v2'); d.leaf(x+20, y, -20, 120, 46, 'v1', 'v2'); d.flor(x, y-10, 74); d.flor(x+86, y+22, 42); d.flor(x-84, y+18, 44)
        else: d.add(ell(x, y+4, 90, 18), 'm1'); [d.add(box(x+z-17, y-h, x+z+17, y), d.rampa()+'2') or d.add(petal(x+z, y-h+3, -90, 46, 24, .7, .8), 'o3') or d.add(petal(x+z, y-h+2, -90, 28, 13, .7, .8), 'o2') for z, h in ((-44, 80), (44, 60), (0, 120))]
    return d

def libros_fila(d, x0, x1, y0, y1, obj=None):
    R = d.R; d.add(box(x0, y0, x1, y1), 'm1'); x = x0+3; h = y1-y0; last = None; mx = d.u(x0+60, x1-60) if x1-x0 > 160 else (x0+x1)/2; hecho = False; f = [1.55, 1.2, 1][d.q]; cs = [k+t for k in d.ac for t in '123']+['k', 'v1', 'v2']
    while x < x1-13:
        if obj and not hecho and x > mx-46: obj(x+48, y1, h*.86); x += 98; hecho = True; continue
        w = min(R.uniform(13, 24)*f, x1-3-x); hh = h*R.uniform(.64, .92); c = R.choice([q for q in cs if q != last]); last = c; b = R.choice(['o', 'k', 'o2', d.rampa()+'3']); d.add(box(x, y1-hh, x+w, y1), c)
        for p, e in R.choice([[(.1, .18), (.8, .9)], [(.2, .5)], [(.62, .86)], [(.08, .16), (.4, .6), (.84, .92)], []]): d.add(box(x, y1-hh*(1-p), x+w, y1-hh*(1-e)), b if b != c else 'o')
        x += w
def adorno(d, x, y, h):
    q = d.R.randrange(8)
    if q == 0: d.maceta(x, y, 58); d.hojas(x, y-46, 9, h*.55, 17, -190, 10)
    elif q == 1: d.maceta(x, y, 62); d.cactus(x, y-48, h*.5)
    elif q == 2: d.florero(x, y, h*.6); [d.flor(x+z*20, y-h*.72-(z == 0)*14, 16) for z in (-1, 1, 0)]
    elif q == 3: C = circ(x, y-h*.52, h*.33); d.add(box(x-20, y-9, x+20, y), 'm3'); d.add(box(x-3, y-h*.25, x+3, y-6), 'o'); d.add(C, 'ag2'); d.add(blob([(x-24, y-h*.6), (x-4, y-h*.74), (x+4, y-h*.5), (x-12, y-h*.36)]), 'v2', C); d.add(blob([(x+8, y-h*.52), (x+26, y-h*.6), (x+24, y-h*.36), (x+9, y-h*.3)]), 'v3', C)
    elif q == 4: d.add(blob([(x-32, y), (x-32, y-h*.42), (x, y-h*.82), (x+32, y-h*.42), (x+32, y)], 5), 'm3'); d.add(circ(x, y-h*.4, 23), 'o'); d.add(circ(x, y-h*.4, 17), 'k'); d.ink([(x, y-h*.4), (x, y-h*.4-12)], 2.5, False); d.ink([(x, y-h*.4), (x+9, y-h*.4+4)], 2.5, False)
    elif q == 5: d.add(box(x-34, y-h*.85, x+34, y), 'o'); d.add(box(x-26, y-h*.78, x+26, y-8), 'k'); d.flor(x, y-h*.42, 22)
    elif q == 6: d.tetera(x-4, y, h*.52)
    else: d.libro(x, y, 78, 19); d.libro(x-3, y-19, 68, 17); d.taza(x, y-37, 44)
def f_biblioteca(*a):
    d = E(*a); R = d.R; pelaje(d); m = R.randrange(4); d.add(box(0, 0, 1000, 1250), 'm2:madv')
    n = {0: d.n(8, 9, 10), 1: d.n(6, 7, 8)}.get(m, d.n(6, 7, 7)); y1 = 1210 if m == 0 else 850; al = (y1-40)/n; X = {0: [(30, 485), (515, 970)], 1: [(30, 970)], 2: [(30, 310), (690, 970)], 3: [(30, 330), (350, 650), (670, 970)]}[m] if m != 0 or d.si() else [(30, 325), (350, 650), (675, 970)]
    for x0, x1 in X:
        for i in range(n): y = 40+i*al; libros_fila(d, x0, x1, y, y+al-15, (lambda x, y, h: adorno(d, x, y, h)) if d.si(.55) else None); d.add(box(x0-8, y+al-15, x1+8, y+al), 'm3:mad')
    if m == 2: v = box(345, 330, 655, 660).union(ell(500, 330, 155, 150)); d.add(v.buffer(22), 'm4'); i0 = len(d.layers); d.cielo_(500); d.colinas(440, 700, 4); [d.arbol(d.u(360, 640), 640, d.u(120, 220)) for _ in range(4)]; d.layers[i0:] = [(g.intersection(v), c) for g, c in d.layers[i0:]]; d.add(box(492, 176, 508, 662), 'm4', v); d.add(box(340, 400, 660, 414), 'm4', v); k = d.rampa(); d.add(box(330, 700, 670, 850), k+'1:tela'); d.cojin(420, 700, 150, -8); d.cojin(580, 700, 150, 8)
    if m:
        d.suelo(850); k = d.rampa(); o = d.otra(k); [d.add(ell(500, 1080, 460*f, 135*f), c) for f, c in ((1, k+'1'), (.93, 'o'), (.88, o+'2'), (.66, 'k'), (.6, k+'2:tela'))]; [d.add(poly(*[(500+460*q*math.cos(t), 1080+135*q*math.sin(t)) for q, t in ((.86, i*.2094), (.7, i*.2094+.105), (.86, i*.2094+.2094))]), 'k' if i % 2 else k+'3') for i in range(30)]
        e = R.randrange(3)
        if e == 0: gato_dormido(d, 500, 1070, 185, d.si())
        elif e == 1: gato_sentado(d, 500, 1150, 145, 'v', k)
        else: [d.libro(500+d.u(-14, 14), 1140-i*42, 270-i*18, 42) for i in range(5)]; d.taza(500, 930, 110)
        S = d.otra(k); x = d.el(170, 830); d.add(blob([(x-130, 760), (x-110, 640), (x, 600), (x+110, 640), (x+130, 760), (x+135, 1090), (x-135, 1090)]), S+'1'); d.add(blob([(x-88, 770), (x-76, 680), (x, 650), (x+76, 680), (x+88, 770), (x+88, 960), (x-88, 960)]), S+'2:tela'); d.add(box(x-88, 950, x+88, 1010).buffer(10), S+'3'); [d.add(blob([(x+z*78, 850), (x+z*116, 830), (x+z*150, 860), (x+z*146, 1100), (x+z*84, 1100)]), S+'3') for z in (-1, 1)]; d.cojin(x, 890, 125, d.u(-12, 12))
        x = 1000-x; d.add(box(x-8, 700, x+8, 1100), 'o3'); d.add(ell(x, 1105, 70, 17), 'm1'); d.add(poly((x-60, 560), (x+60, 560), (x+110, 720), (x-110, 720)), 'o2'); [d.add(poly((x-60+i*15, 560), (x-60+(i+1)*15, 560), (x-110+(i+1)*27.5, 720), (x-110+i*27.5, 720)), o+('2' if i % 4 else '3')) for i in range(0, 8, 2)]; d.add(box(x-112, 706, x+112, 726), k+'1')
    return d

def f_macetas(*a):
    d = E(*a); R = d.R; d.papel(); m = R.randrange(2); f = d.n(3, 4, 4) if m else 3; al = 1200/f; n = d.n(3, 4, 5) if f > 3 else d.n(3, 3, 4)
    for i in range(f):
        y = 30+(i+1)*al-26; d.add(box(0, y, 1000, y+24), 'm3:mad'); d.add(box(0, y+22, 1000, y+32), 'm1')
        for j in range(n):
            w = 1000/n; x = w*(j+.5)+d.u(-12, 12); q = R.randrange(10); h = al-50; t = min(w*.62, h*.42); top = y-t*.8
            if q == 9: d.tetera(x, y, t*.85); continue
            if q == 8: (pelaje(d), gato_sentado(d, x, y-8, h*.31, 'v', d.rampa())) if h > 240 and not hasattr(d, 'raya') else d.libro(x, y, w*.7, 40); continue
            if q < 4: d.cactus(x, top+4, h-t*.8-26)
            elif q == 4: d.hojas(x, top, d.n(9, 12, 15), h*.52, h*.12, -200, 20); 
            elif q == 5: [d.rama(x, top, -90+z*26, h*.5, 'v') for z in (-2, 2, -1, 1, 0)]
            else:
                d.hojas(x, top, 9, h*.36, h*.12, -200, 20); kk = d.rampa(); ty = R.randrange(9)
                for z in (-1, 1, 0): X, Yy = x+z*w*.2, top-h*(.27 if z else .4); d.add(tube([(x, top), ((x+X)/2, (top+Yy)/2), (X, Yy)], 4, 2), 'v1'); d.flor(X, Yy, min(w*.17, h*.17), kk, ty)
            d.maceta(x, y, t)
    [d.mariposa(d.u(80, 920), d.u(60, 130), 70, d.u(-30, 30)) for _ in range(R.randint(0, 2))]; return d

def bloque(d, x, y, s, k, o, m):
    q = s/2; X, Y = x+q, y+q; a, b, c = k+'2', o+'2', k+'3'; d.add(box(x, y, x+s, y+s), d.el('k', 'w', o+'3') if m != 2 else k+'1')
    if m == 0: d.star(X, Y, s*.49, a, k+'1', 8, .5); d.star(X, Y, s*.27, b, o+'3', 8, .5, -67)
    elif m == 1: [d.add(poly((X, Y), (x+u, y+v), (x+w, y+z)), (a, b, c, o+'1')[i % 4]) for i, (u, v, w, z) in enumerate(((0, 0, q, 0), (q, 0, s, 0), (s, 0, s, q), (s, q, s, s), (s, s, q, s), (q, s, 0, s), (0, s, 0, q), (0, q, 0, 0)))]
    elif m == 2: n = 6; [d.add(box(x+s*(.08+i*.42/n*.92), y+s*(.08+i*.42/n*.92), x+s-s*(.08+i*.42/n*.92), y+s-s*(.08+i*.42/n*.92)), (c, a, 'k', b, o+'3', o+'1')[i]) for i in range(n)]
    elif m == 3: [d.add(box(x+i*s/4, y+j*s/4, x+(i+1)*s/4, y+(j+1)*s/4), (a, b, c)[(i*2+j) % 3]) for i in range(4) for j in range(4) if (i+j) % 2 == 0]
    elif m == 4: d.flor(X, Y, s*.47, k)
    elif m == 5: [d.leaf(X, Y, 45+i*90, s*.62, s*.26, a, c) for i in range(4)]; [d.leaf(X, Y, i*90, s*.45, s*.2, o+'1', b) for i in range(4)]; d.add(circ(X, Y, s*.09), 'o')
    elif m == 6: [d.add(poly((x+u*s/3, y+v*s/3), (x+(u+1)*s/3, y+v*s/3), (x+u*s/3, y+(v+1)*s/3)), (a, b, c)[(u+v) % 3]) for u in range(3) for v in range(3)]
    elif m == 7: [d.add(circ(x+(i % 2)*s, y+(i//2)*s, s*f), g, box(x, y, x+s, y+s)) for f, g in ((.62, a), (.46, 'k'), (.32, b), (.17, k+'1')) for i in range(4)]
    elif m == 8: d.bandas(Quad((x, y), (x+s, y), (x+s, y+s), (x, y+s)), [a, 'k', b, c], ''.join(d.R.choice('zrtc') for _ in range(4)), 5)
    elif m == 9: d.mariposa(X, Y+s*.04, s*.5, 0, k, o, 0 if s < 180 else 1)
    else: [d.add(poly((X, y+s*g), (x+s*(1-g), Y), (X, y+s*(1-g)), (x+s*g, Y)), h) for g, h in ((0, a), (.14, 'k'), (.25, b), (.37, k+'1'))]
def f_colcha(*a):
    d = E(*a); R = d.R; k = d.rampa(); b = R.choice([0, 26, 50]); d.add(box(0, 0, 1000, 1250), k+'1:tela'); n = d.n(4, 5, 6); s = (1000-2*b)/n; nf = int((1250-2*b)/s); oy = (1250-nf*s)/2; ms = R.sample(range(11), R.randint(3, 6)); ks = R.sample(d.ac, 4); orden = R.randrange(3); mm = 4 if d.si(.3) else None
    if b: m = 40 if d.q else 28; [d.add(poly((i*1000/m, 0), ((i+1)*1000/m, 0), ((i+.5)*1000/m, max(b, oy)*.9)), 'o' if i % 2 else 'k') or d.add(poly((i*1000/m, 1250), ((i+1)*1000/m, 1250), ((i+.5)*1000/m, 1250-max(b, oy)*.9)), 'o' if i % 2 else 'k') for i in range(m)]
    for i in range(n):
        for j in range(nf):
            z = (i+j) if orden == 0 else (min(i, n-1-i)+min(j, nf-1-j)) if orden == 1 else R.randrange(20); g = R.choice([0, 6]) if i+j == 0 else (6 if b else 0); bloque(d, b+i*s+g, oy+j*s+g, s-2*g, ks[z % 4], ks[(z+1+j % 2) % 4], ms[z % len(ms)])
    if d.si(.45): t = R.randrange(4); X, Y = 500, 625; r = s*1.5; d.add(circ(X, Y, r+16), 'o'); d.add(circ(X, Y, r), 'k'); [lambda: d.flor(X, Y, r*.95, ks[0], 1), lambda: d.mariposa(X, Y+10, r*.9, 0), lambda: (d.hojas(X, Y, 14, r*.95, r*.3), d.flor(X, Y, r*.62, ks[1], 2)), lambda: d.star(X, Y, r*.96, ks[0]+'2', ks[1]+'3', 8, .55)][t]()
    return d

def f_vidriera(*a):
    d = E(*a); R = d.R; m = R.randrange(4); K = ordenar(d.ac, R)
    if m == 0: # rosetón
        d.add(box(0, 0, 1000, 1250), 'g2:piedra'); X, Y, r0 = 500, 560, 450; n = R.choice([8, 10, 12, 16]); d.add(circ(X, Y, r0+18), 'g1'); d.add(circ(X, Y, r0), K[0]+'1:piedra'); st = 360/n
        for j in range(n): p = polar(X, Y, r0*.79, j*st); q = min(r0*.19, 3.0*r0*.79/n); d.add(circ(*p, q), 'g1'); d.add(circ(*p, q*.88), K[j % 2]+'3'); d.flor(*p, q*.86, K[(j % 2)+1], [0, 5, 7][n % 3])
        d.add(circ(X, Y, r0*.58), 'g1'); d.add(circ(X, Y, r0*.56), K[1]+'2:piedra'); [d.leaf(X, Y, (j+.5)*st, r0*.55, 6*r0*.4/n, K[2]+'1', K[2]+'2', 1.8, .6) for j in range(n)]; [d.leaf(X, Y, j*st, r0*.5, 5*r0*.4/n, K[3]+'2', K[3]+'3', 1.9, .6) for j in range(n)]; d.add(circ(X, Y, r0*.2), 'o'); d.flor(X, Y, r0*.18, K[4], 1)
        for i in range(5): x = 60+i*180; V = box(x, 1095, x+160, 1235).union(ell(x+80, 1095, 80, 62)); d.add(V.buffer(9), 'g1'); d.add(V, K[i % 5]+'3:piedra'); d.flor(x+80, 1130, 62, K[(i+1) % 5])
    elif m == 1: # arco con flores
        d.add(box(0, 0, 1000, 1250), 'g3:ladr'); V = box(90, 480, 910, 1190).union(ell(500, 480, 410, 420)); d.add(V.buffer(26), 'g1'); i0 = len(d.layers); d.cielo_(1255); n = d.n(5, 7, 9); t = R.sample(range(9), 3)
        for i in range(n): x = 130+740*(i+.5)/n; y = d.u(330, 760); d.add(tube([(500+(x-500)*.35, 1200), (x, (y+1200)/2), (x, y)], 7, 2), 'v1'); [d.leaf(x+(500-x)*.1*z, y+150+z*110, d.el(-1, 1)*50-90, 150, 52, 'v1', 'v3') for z in range(3)]; d.flor(x, y, d.u(80, 115), None, R.choice(t))
        d.hierba(1200, (120, 220)); d.layers[i0:] = [(g.intersection(V), c) for g, c in d.layers[i0:]]; [d.flor(500+z*430, 1200, 60, K[0], 5) for z in (-1, 1)]
    elif m == 2: # teselas hexagonales
        s = d.n(118, 96, 78); d.add(box(0, 0, 1000, 1250), 'g1'); h = s*.866; ts = R.sample(range(5), 3); i = 0
        for r in range(-1, int(1250/(s*1.5))+2):
            for c in range(-1, int(1000/(2*h))+2):
                x, y = c*2*h+(h if r % 2 else 0), r*s*1.5; k = K[(c+r*2) % 5]; o = K[(c+r*2+2) % 5]; H = Polygon([polar(x, y, s*.96, 60*z+30) for z in range(6)]); d.add(H, k+'3'); t = ts[(c-r) % 3]
                if t == 0: [d.add(poly((x, y), polar(x, y, s*.95, 60*z+30), polar(x, y, s*.95, 60*z+90)), (k+'1', k+'2', k+'3')[z % 3]) for z in range(6)]
                elif t == 1: d.star(x, y, s*.9, o+'2', o+'1', 6, .5); d.star(x, y, s*.45, 'o2', 'o', 6, .5, -60)
                elif t == 2: d.flor(x, y, s*.8, o)
                elif t == 3: [d.add(affinity.scale(H, f, f), g) for f, g in ((.8, o+'2'), (.58, 'k'), (.36, k+'2'))]
                else: [d.leaf(x, y, 60*z+30, s*.9, s*.42, o+'1', o+'2') for z in range(6)]; d.add(circ(x, y, s*.16), 'o')
    else: # sol y ondas
        X, Y = d.u(350, 650), d.u(330, 470); n = R.choice([12, 16, 18, 20]); [d.add(sector(X, Y, 1500, j*180/n, (j+1)*180/n), (K[0]+'3', K[1]+'2', K[2]+'3', K[0]+'2')[j % 4]+':piedra') for j in range(2*n)]
        [d.leaf(X, Y, j*360/n, 330, 100, 'o3', 'o', 1.9, .7) for j in range(n)]; [d.leaf(X, Y, (j+.5)*360/n, 255, 80, K[3]+'2', 'o2', 1.8, .7) for j in range(n)]; [d.add(circ(X, Y, r), c) for r, c in ((160, K[3]+'1'), (146, 'o2'), (112, 'o'))]; d.flor(X, Y, 100, K[4], 1)
        d.colinas(800, 1250, 6, tuple(k+'2' for k in K)+('v2',), 'cielo'); [d.pez(d.u(120, 880), d.u(900, 1180), d.u(120, 190), d.si()) for _ in range(d.n(2, 3, 5))]; [d.nube(d.u(60, 940), d.u(90, 640), d.u(.7, 1)) for _ in range(3)]
    return d

def bola(d, x, y, r):
    k = d.rampa(); o = d.otra(k); m = d.R.randrange(5); C = circ(x, y, r); d.add(box(x-r*.25, y-r*1.25, x+r*.25, y-r*.8), 'o'); d.add(C, k+'2')
    if m == 0: d.add(box(x-r, y-r*.3, x+r, y+r*.3), o+'3', C); r > 34 and [d.add(circ(x+(i-1.5)*r*.45, y, r*.13), k+'1') for i in range(4)]
    elif m == 1: [d.add(sector(x, y, r, i*45, i*45+22), 'k') for i in range(8)]
    elif m == 2: d.star(x, y, r*.82, 'o', 'o2')
    elif m == 3: [d.add(petal(x, y-r, 90, 2*r, 2*r, 1, .6, q, q+.4), (o+'2', 'k', k+'3')[i]) for i, q in enumerate((-.8, -.2, .4))]
    else: d.flor(x, y, r*.8, o, 0)
def regalo(d, x, y, w, h):
    k = d.rampa(); o = d.otra(k); r = d.el('o', d.otra(o)+'2', 'a2'); d.add(box(x, y-h, x+w, y), k+'2'); d.bandas(Quad((x, y-h), (x+w, y-h), (x+w, y), (x, y)), [k+'2', k+'3', o+'2'], d.R.choice(['ppp', 'rrr', 'zzz', 'ttt', 'll', 'cc']), d.n(4, 5, 6)); d.add(box(x+w*.42, y-h, x+w*.58, y), r); d.add(box(x-w*.03, y-h, x+w*1.03, y-h*.82), k+'1'); d.add(box(x+w*.42, y-h, x+w*.58, y-h*.82), r)
    for t in (-150, -30): d.add(petal(x+w/2, y-h, t, w*.42, w*.27, 1.3, .6), r); d.add(petal(x+w/2, y-h, t, w*.28, w*.12, 1.3, .6), 'k')
    d.add(circ(x+w/2, y-h, w*.075), r)
def f_navidad(*a):
    d = E(*a, cielo='noche', verde=random.Random(a[2]).choice(['verano', 'pino', 'menta'])); R = d.R; m = R.randrange(4); d.pal.update(a1='#8f1a24', a2='#c9252f', a3='#ee8078')
    def arbol(x, y, H, n):
        d.add(box(x-H*.035, y-H*.1, x+H*.035, y), 'm1:madv')
        for r in range(n):
            f = r/n; yy = y-H*(.24+.74*f)*.96; w = H*.36*(1-f)**.9+H*.03; q = max(3, round(d.n(9, 12, 14)*(1-f)+1)); L = H*.17
            for cap in (1, 0):
                for i in range(q+cap): u = ((i+.5-cap*.5)/q)*2-1; d.leaf(x+u*w*.8, yy-(1-abs(u))*H*.02-cap*H*.018, 90-u*38, L*(1-.25*f), H*.072*(1-.2*f), *(('v1', 'v2') if cap else [('v1', 'v2'), ('v2', 'v3'), ('v1', 'v3')][(r+i) % 3]), .95, .6)
        for r in range(n-1):
            f = r/n; yy = y-H*(.24+.74*f)*.96; w = H*.36*(1-f)**.9+H*.03; s = 1 if r % 2 else -1; pts = [(x-w*.9+1.8*w*i/20, yy+H*.05+H*.04*math.sin(math.pi*i/20)-s*(i-10)*H*.0022) for i in range(21)]; L = LineString(pts); N = int(L.length/d.n(40, 28, 21)); [d.add(circ(*L.interpolate(i/N, True).coords[0], d.n(12, 10, 8.4)), 'o2' if i % 2 else 'o') for i in range(N+1)]
            q = max(2, d.n(4, 5, 6)-r+(r > 3)); [bola(d, x+(((i+.5+(r % 2)*.18)/q)*2-1)*w*.9, yy+H*.112, H*.031*(1-.25*f)) for i in range(q)]
        d.star(x, y-H*.99, H*.085, 'o', 'o2', R.choice([5, 6, 8]), .45)
    if m == 0:
        d.papel(870); d.suelo(860); d.add(ell(500, 1120, 460, 115), 'a2'); d.add(ell(500, 1120, 420, 100), 'k:tela')
        for x in (30, 720): 
            v = box(x+20, 170, x+230, 520); d.add(v.buffer(20, join_style=2), 'm3:madv'); i0 = len(d.layers); d.bands(150, 540, ['s0:cielo', 's1:cielo', 's2:cielo'], 10); d.add(box(x, 450, x+250, 540), 'w:cielo'); [d.arbol(x+d.u(40, 210), 475, d.u(70, 120), 2) for _ in range(3)]; [d.add(circ(d.u(x+20, x+230), d.u(180, 440), 7), 'w') for _ in range(10)]; d.layers[i0:] = [(g.intersection(v), c) for g, c in d.layers[i0:]]; d.add(box(x+118, 170, x+132, 520), 'm3'); d.add(box(x+20, 335, x+230, 349), 'm3')
        arbol(500, 1080, d.u(840, 900), d.n(6, 7, 8)); xs = [70, 230, 390, 560, 720, 850]; R.shuffle(xs); [regalo(d, x, 1090+(i % 2)*110, d.u(110, 150), d.u(80, 140)) for i, x in enumerate(xs)]
    elif m == 1: # corona
        d.papel(); X, Y = 500, 600; r = 330
        for q, L in ((1, 150), (0, 130), (2, 110)): n = d.n(26, 34, 42); [d.leaf(*polar(X, Y, r+(q-1)*42, i*360/n+q*3), i*360/n+(65 if (i+q) % 2 else 20)+(180 if q == 0 else 0), L, 44, *d.el(('v1', 'v2'), ('v2', 'v3'), ('v1', 'v3')), .8, .8) for i in range(n)]
        n = R.choice([7, 8, 9, 10]); t = R.randrange(9); [bola(d, *polar(X, Y, r+d.u(-20, 20), i*360/n), d.u(44, 58)) if i % 2 else d.flor(*polar(X, Y, r, i*360/n), 70, 'a', t) for i in range(n)]; [d.add(circ(*polar(X, Y, r+d.u(-70, 70), d.u(0, 360)), 14), 'a2') for _ in range(d.n(14, 22, 34))]
        d.corona = True; lz = R.choice(['a', 'a', 'v', 'b', 'c', 'd']); lz = lz if lz != 'v' else 'a'; by = R.choice([Y+r, Y+r, Y-r]); c = R.randrange(7)
        for t in range(0, 360, 30) if d.si(.35) else (): d.add(tube([polar(X, Y, r-95, t), polar(X, Y, r, t+9), polar(X, Y, r+95, t+18)], 11), lz+'2'); d.add(tube([polar(X, Y, r-90, t+1), polar(X, Y, r, t+10), polar(X, Y, r+90, t+19)], 4), lz+'3')
        if d.si(.85):
            q = d.u(.75, 1.1); [d.leaf(X, by, 90-z*d.u(18, 40), 280*q, 74*q, lz+'1', lz+'2', 1.2, .4) for z in (-1, 1)]
            for z in (-1, 1): d.add(petal(X, by, 90-z*100, 200*q, 120*q, 1.3, .6), lz+'2'); d.add(petal(X, by, 90-z*100, 130*q, 56*q, 1.3, .6), lz+'3')
            d.add(circ(X, by, 38*q), 'o')
        if c == 0: d.star(X, Y, 150, 'o', 'o2', R.choice([5, 6, 8, 12]), d.u(.35, .55))
        elif c == 1: d.pajaro(X, Y+110, 210, d.si()); d.rama(X-150, Y+125, 0, 280, 'v', 'a2')
        elif c == 2: d.casa(X-95, Y+120, 190, 150, None, None, R.choice(['pico', 'teja']), nieve=True); d.arbol(X-120, Y+125, 150, 2); d.arbol(X+125, Y+125, 130, 2)
        elif c == 3: # campanas
            for z in (-1, 1):
                with d.en(X+z*52, Y-70, 1.25, z*-14): d.add(circ(0, 118, 15), 'o3'); d.add(blob([(0, 0), (30, 14), (42, 66), (66, 108), (0, 118), (-66, 108), (-42, 66), (-30, 14)]), 'o'); d.add(box(-46, 62, 46, 76), 'a2'); d.star(0, 38, 17, 'o2', 'k')
        elif c == 4: # velas
            for z, h in ((-75, 130), (75, 130), (0, 210)): d.add(box(X+z-30, Y+120-h, X+z+30, Y+120), 'k' if z else 'a2'); d.add(petal(X+z, Y+125-h, -90, 82, 42, .7, .8), 'o3'); d.add(petal(X+z, Y+123-h, -90, 48, 22, .7, .8), 'o2')
            d.hojas(X, Y+125, 12, 170, 50, -200, 20); [d.add(circ(X+z*24, Y+125-abs(z)*6, 16), 'a2') for z in (-1, 0, 1)]
        elif c == 5: bola(d, X, Y+15, 135)
        else: d.hojas(X, Y, 12, 185, 58); d.flor(X, Y, 120, R.choice(['a', d.rampa()]), R.choice([0, 1, 2, 5]))
        [d.star(d.u(60, 940), d.el(d.u(40, 130), d.u(1090, 1210)), 26, 'o2', 'k') for _ in range(8)]
    elif m == 2: # estante con velas, bolas y casitas de jengibre
        d.papel(); d.add(box(0, 760, 1000, 800), 'm3:mad'); d.add(box(0, 796, 1000, 1250), 'g3:ladr')
        for i in range(d.n(18, 26, 32)): u = i/d.n(17, 25, 31); x = u*1000; y = 100+90*abs(math.sin(u*math.pi*3)); d.leaf(x, y, d.u(0, 180), 100, 40, 'v1', 'v3'); d.leaf(x, y, d.u(0, 180), 90, 36, 'v2', 'v4')
        for i in range(7): x = 70+i*143; y = 230+(i % 2)*90; d.ink([(x, 150), (x, y-60)], 2.5, False); bola(d, x, y, d.u(44, 60))
        for x in (40, 330, 640): w = d.u(190, 250); d.casa(x, 762, w, d.u(150, 200), 'm3', 'a', R.choice(['pico', 'teja', 'holandes']), nieve=True)
        for x in (290, 600, 930): [d.add(box(x+z-15, 760-h, x+z+15, 760), 'k' if z else 'a2') or d.add(petal(x+z, 763-h, -90, 48, 24, .7, .8), 'o3') or d.add(petal(x+z, 762-h, -90, 28, 13, .7, .8), 'o2') for z, h in ((-32, 100), (0, 150))]
        for i in range(4): # calcetines
            x = 60+i*240; k = R.choice(['a', d.rampa()]); S = blob([(x+20, 850), (x+100, 850), (x+100, 1010), (x+165, 1060), (x+150, 1110), (x+70, 1105), (x+18, 1050)]); d.add(S, k+'2'); i0 = len(d.layers); d.bandas(Quad((x, 880), (x+175, 880), (x+175, 1120), (x, 1120)), [k+'2', 'k', d.otra(k)+'2', k+'3'], ''.join(R.choice('zrtcp') for _ in range(d.n(4, 5, 6))), 7); d.layers[i0:] = [(g.intersection(S), c) for g, c in d.layers[i0:]]; d.add(box(x+8, 828, x+112, 872).buffer(6), 'w')
        [regalo(d, x, 1235, 120, d.u(60, 90)) for x in (60, 440, 800)]
    else: # noche nevada
        d.cielo_(700, nubes=2); d.montes(690, 4, 100, 240); d.colinas(640, 1250, 6, ('g3', 'w', 's4', 'w'), 'cielo'); [d.arbol(d.u(0, 1000), d.u(720, 800), d.u(120, 210), 2) for _ in range(d.n(6, 9, 13))]; [d.casa(60+i*330+d.u(-20, 20), 900+d.u(-10, 40), 180, 150, None, None, R.choice(['pico', 'teja']), nieve=True) for i in range(3)]; arbol(d.el(300, 500, 700), 1200, d.u(560, 640), d.n(5, 6, 7)); [regalo(d, x, 1235, 110, 80) for x in R.sample([40, 180, 760, 880], 3)]; [d.add(circ(d.u(10, 990), d.u(20, 1150), d.u(6, 9)), 'w') for _ in range(d.n(20, 40, 60))]
    return d

def f_bosque(*a):
    d = E(*a, verde='otono' if a[2] % 4 == 1 else None); R = d.R; d.cielo_(620, nubes=2); d.colinas(430, 700, 3, ('v1', 'v2', 'v1'), 'seto')
    for i in range(d.n(5, 8, 10)): d.arbol(d.u(-10, 1010), d.u(690, 800), d.u(330, 560), R.choice([1, 2, 3, 4]))
    d.colinas(740, 1250, 5, ('v2', 'v3', 'v2', 'v4', 'v1'))
    for z in (0, 1): # troncos laterales
        if d.si(.7): x = 1000 if z else 0; s = -1 if z else 1; T = Polygon(curve([(x, -10), (x+s*110, 200), (x+s*90, 700), (x+s*190, 1255)], False)+[(x, 1255)]).buffer(0); d.add(T, 'm2:madv'); [d.mata(x+s*d.u(0, 200), d.u(0, 130), d.u(70, 120), R.choice(['v1', 'v2', 'v3']), 'seto') for _ in range(5)]
    N = R.choice([1, 1, 2, 3])
    for i in range(N): # casas-seta
        x = {1: [500], 2: [300, 720], 3: [220, 510, 800]}[N][i]+d.u(-20, 20); y = d.u(1000, 1080); s = {1: 420, 2: 270, 3: 215}[N]/100*d.u(.9, 1.05); k = d.rampa(); o = d.otra(k)
        with d.en(x, y, s):
            d.add(blob([(-38, 0), (-30, -76), (30, -76), (40, 0), (0, 6)]), 'k:ladr'); C = blob([(-86, -66), (-74, -112), (-32, -150), (32, -150), (74, -112), (86, -66), (0, -52)]); d.add(C, k+'2'); d.scales(C, 13, [k+'2', k+'1', k+'3', k+'2'], .8) if d.si(.35) else [d.add(circ(p, q, r), 'w', C) for p, q, r in ((-46, -98, 15), (4, -124, 17), (50, -96, 14), (-8, -86, 11), (-70, -76, 8), (28, -74, 9))]
            d.add(box(-13, -34, 13, 2).union(circ(0, -34, 13)), 'm1'); d.add(box(-9, -32, -1, -2), o+'2'); d.add(box(1, -32, 9, -2), o+'2'); d.add(circ(6, -14, 1.9), 'o'); [d.add(circ(z*25, -54, 9.5), 'm2') or d.add(circ(z*25, -54, 7), 'o2') for z in (-1, 1)]; d.add(box(34, -164, 48, -128), 'g2') if d.si() else None
        d.farol(x-s*52, y+6, s*28)
    [d.seta(d.u(40, 960), d.u(1040, 1230), d.u(70, 170)) for _ in range(d.n(5, 8, 12))]; fl = R.sample(range(9), 2)
    [d.flor(d.u(20, 980), d.u(1080, 1230), d.u(24, 46), None, R.choice(fl)) for _ in range(d.n(5, 10, 16))]; d.hierba(1262, (60, 130)); [d.mariposa(d.u(150, 850), d.u(420, 760), d.u(60, 95), d.u(-35, 35)) for _ in range(R.randint(1, 4))]
    return d

def f_jardin(*a):
    d = E(*a); R = d.R; hz = d.u(520, 640); d.cielo_(hz+20); m = R.randrange(4); d.colinas(hz-60, 1250, 6, ('v1', 'v2', 'v3', 'v2', 'v4', 'v2')); [d.arbol(d.u(0, 1000), hz+d.u(20, 90), d.u(200, 360)) for _ in range(d.n(4, 6, 8))]
    if m == 0: # cenador
        k = d.rampa(); x, y = 500, 830; d.add(ell(x, y, 230, 40), 'g3'); [d.add(box(x+q-9, y-270, x+q+9, y), 'w') for q in (-190, -75, 75, 190)]; [d.rama(x+q, y-10, -90, 260, 'v', 'a2') for q in (-190, 190)]; [d.add(poly((x, y-450), (x-240+i*60, y-265), (x-180+i*60, y-265)), k+'123'[i % 3]) for i in range(8)]; [d.add(circ(x-210+i*60, y-262, 30), 'k' if i % 2 else k+'2', box(0, y-265, 1000, y)) for i in range(8)]; d.add(circ(x, y-456, 14), 'o')
    elif m == 1: d.casa(330, 830, 340, 270, None, None, R.choice(['teja', 'pico'])); [d.mata(330+i*85, 850, 46, R.choice(['v1', 'v3'])) for i in range(5)]
    elif m == 2: # estanque
        d.add(blob([(180, 860), (400, 780), (720, 790), (860, 880), (700, 960), (330, 960)]), 'g3'); d.add(blob([(205, 862), (405, 795), (710, 805), (835, 880), (690, 942), (340, 942)]), 'ag2:agua'); [d.add(ell(x, y, 52, 17), 'v3') or d.flor(x, y-14, 26, None, 5) for x, y in ((340, 860), (480, 910), (640, 850), (720, 900), (520, 830))]
        with d.en(570, 885, 1.1, 0, d.si()): d.add(blob([(-70, -8), (-86, -44), (-30, -44), (30, -40), (56, -20), (30, 4), (-30, 6)]), 'w'); d.add(tube([(40, -18), (66, -60), (46, -100), (62, -118)], 10), 'w'); d.leaf(66, -118, 15, 34, 14, 'o', 'tej2', .5); d.add(circ(62, -121, 3.6), 'n'); [d.leaf(20-i*6, -34+i*8, 190-i*6, 84, 20, 'g3', 'w') for i in range(3)]
    else: # sendero y arco
        d.add(poly((440, 790), (560, 790), (760, 1255), (240, 1255)), 'p2:piedra'); A = ell(500, 640, 200, 250).difference(ell(500, 640, 160, 212)).intersection(box(0, 0, 1000, 640)).union(box(300, 640, 340, 880)).union(box(660, 640, 700, 880)); d.add(A, 'w'); [d.leaf(*polar(500, 640, 200, t), t+d.u(-50, 50), 80, 32, 'v1', 'v3') for t in range(-180, 1, d.n(16, 12, 9))]; [d.flor(500+190*math.cos(math.radians(t)), 640+235*math.sin(math.radians(t)), d.u(26, 42)) for t in range(-180, 1, d.n(24, 18, 13))]
    if d.si(.5): [d.add(poly((x, 985), (x, 885), (x+14, 865), (x+28, 885), (x+28, 985)), 'w') for x in range(5, 1000, 48) if m != 3 or not 330 < x < 660]; 
    fs = R.sample(range(9), R.randint(3, 5)); filas = d.n(2, 3, 4)
    for r in range(filas):
        y = 1000+r*230/filas; n = d.n(7, 9, 11)-r; s = 34+r*52/filas
        for i in range(n):
            x = 1000*(i+.5)/n+d.u(-26, 26)
            if m == 3 and abs(x-500) < 110+r*35: continue
            d.add(tube([(x, y+130), (x+6, y+60), (x, y)], 4.5, 2), 'v1'); d.leaf(x, y+s*1.6, -150, s*1.5, s*.55, 'v1', 'v2'); d.leaf(x, y+s*1.7, -30, s*1.5, s*.55, 'v2', 'v3')
            if d.si(.14): d.tulip(x, y+s*.6, s*1.1, -90+d.u(-8, 8), *[(k := d.rampa())+q for q in '213'])
            else: d.flor(x, y, s*d.u(.85, 1.2), None, R.choice(fs))
    [d.mariposa(d.u(60, 940), d.u(200, 840), d.u(60, 100), d.u(-35, 35)) for _ in range(R.randint(1, 4))]; return d

def f_pavo(*a):
    d = E(*a); R = d.R; k, o = R.choice([(d.rampa(), d.rampa()), ('v', d.rampa()), ('v', d.rampa())]); o = o if o != k else d.otra(k); b = d.otra(k, o); d.cielo_(1080) if d.si(.7) else d.papel(1080); d.colinas(1040, 1250, 3); cx, cy = 500, d.u(870, 910); ab = d.u(170, 215); F = d.n(3, 4, 5); esc = d.u(780, 860); m = R.randrange(3); p1 = d.u(2.6, 3.6)
    for z in range(F):
        f = 1-z*.65/F; n = round(d.n(13, 16, 19)*(1-z*.1)); 
        for j in range(n):
            t = -90+(j-(n-1)/2)*ab/(n-1); A = math.radians(t); L = f/math.sqrt((math.cos(A)/485)**2+(math.sin(A)/esc)**2); W = min(L*math.radians(ab/n)*1.25, d.n(150, 125, 105)); d.leaf(cx, cy, t, L, W, k+'1', k+('2' if z % 2 else '3'), p1, .7); e = polar(cx, cy, L-W*.62, t)
            for r, c in (((.48, 'o2'), (.38, o+'2'), (.27, b+'2'), (.13, 'n')), ((.46, o+'3'), (.36, 'o'), (.24, o+'1')), ((.48, b+'3'), (.36, o+'2'), (.2, 'o2')))[m]: d.add(ell(*e, W*r, W*r*.86, t), c)
    d.hierba(1100); [d.add(tube([(x, 1060), (x+3, 1110), (x, 1160)], 8, 2), 'o3') or [d.add(petal(x, 1150, t, 46, 17, .8, .6), 'o3') for t in (50, 90, 130)] for x in (465, 533)]
    B = blob([(500, 640), (545, 690), (575, 790), (612, 900), (590, 1020), (500, 1080), (410, 1020), (388, 900), (425, 790), (455, 690)]); d.add(B, b+'2'); d.scales(B, d.n(36, 30, 24), [b+'2', b+'1', b+'3', o+'3'], .8); N = blob([(470, 560), (530, 560), (546, 650), (562, 740), (500, 790), (438, 740), (454, 650)]); d.add(N, b+'2'); d.scales(N, d.n(24, 19, 15), [b+'1', b+'2', o+'2'], .85)
    for i in range(-2, 3): t = polar(500, 545, 118-abs(i)*6, -90+i*17); d.ink([(500+i*5, 520), t], 3, False); d.add(petal(*polar(500, 545, 86, -90+i*17), -90+i*17, 48, 27, .8, .6), o+'2'); d.add(circ(*t, 8), 'o')
    d.add(blob([(500, 496), (545, 520), (552, 560), (530, 595), (500, 604), (470, 595), (448, 560), (455, 520)]), b+'2'); [d.add(ell(500+s*26, 550, 17, 24, s*-14), 'w') or d.add(circ(500+s*26, 551, 10), 'n') for s in (-1, 1)]; d.leaf(500, 552, 90, 46, 28, 'o', 'o3', .6)
    t = R.sample(range(9), 2); [d.flor(d.el(d.u(20, 380), d.u(620, 980)), d.u(1120, 1215), d.u(34, 60), None, R.choice(t)) for _ in range(d.n(5, 8, 12))]; return d

def f_dulces(*a):
    d = E(*a); R = d.R; d.papel(); m = R.randrange(3)
    if m == 0:
        f = d.n(3, 3, 4); al = 1190/f; n = d.n(3, 4, 5)
        for i in range(f):
            y = 40+(i+1)*al-20
            d.add(box(20, y, 980, y+20), 'm3:mad'); e = R.randrange(2)
            for j in range(n):
                x = 1000*(j+.5)/n; w = 1000/n; h = al-40
                [lambda: d.cupcake(x, y, min(w*.95, h*.78)), lambda: d.tarta(x, y-10, min(w*.6, h*.8)), lambda: d.cupcake(x, y, min(w*.9, h*.7)), lambda: frasco(d, x, y, w*.7, h*.8), lambda: (d.add(ell(x, y-6, w*.42, 13), 'w'), [d.fruta(x+z*w*.2, y-h*.16, w*.13, None) for z in (-1, 1, 0)]), lambda: rosquillas(d, x, y, w*.4)][R.randrange(6)]()
    elif m == 1:
        mantel(d, 960); d.tarta(500, 1130, 540); [d.cupcake(x, 1200, d.u(190, 230)) for x in (110, 890)]; [d.flor(x, y, r) for x, y, r in ((90, 960, 60), (910, 950, 60), (300, 1200, 44), (700, 1200, 44))]
        for i in range(12): x = i*90; d.add(poly((x, 40+math.sin(i)*12), (x+84, 40+math.sin(i+1)*12), (x+42, 150)), d.rampa()+'2') 
    else:
        n = d.n(3, 3, 4); s = 1000/n; ks = d.rampa()
        for i in range(n):
            for j in range(int(1250/s)+1):
                x, y = i*s, j*s; k = d.rampa(); d.add(box(x, y, x+s, y+s), k+'3' if (i+j) % 2 else 'k:tela'); d.add(circ(x+s/2, y+s/2, s*.44), 'w'); d.add(circ(x+s/2, y+s/2, s*.4), d.otra(k)+'3'); [lambda: d.cupcake(x+s/2, y+s*.78, s*.52), lambda: rosquillas(d, x+s/2, y+s*.74, s*.26, 1), lambda: d.tarta(x+s/2, y+s*.74, s*.42), lambda: d.cupcake(x+s/2, y+s*.78, s*.52), lambda: d.taza(x+s/2, y+s*.7, s*.42), lambda: d.fruta(x+s/2, y+s*.55, s*.22)][R.randrange(6)]()
    return d
def rosquillas(d, x, y, r, n=None):
    for i in range(n or 3): k = d.rampa(); X, Y = x+(0 if n else (i-1)*r*.72), y-r*(.95 if n else .62)-(0 if n or i != 1 else r*.55); q = r if n else r*.62; d.add(circ(X, Y, q), 'm3'); d.add(circ(X, Y, q*.88), k+'2'); [d.add(ell(*polar(X, Y, q*.64, j*40+15), q*.11, q*.055, j*77), ('k', 'o', d.otra(k)+'2')[j % 3]) for j in range(9)]; d.add(circ(X, Y, q*.36), 'm3'); d.add(circ(X, Y, q*.27), 'p1')
def frasco(d, x, y, w, h):
    k = d.rampa(); J = box(x-w/2, y-h*.82, x+w/2, y).buffer(4); d.add(J, 'ag4'); G = box(x-w/2+5, y-h*.68, x+w/2-5, y-4); r = w*.1; n = 0
    for i in range(int(h*.64/(r*1.75))):
        for j in range(5): d.add(circ(x+(j-2)*r*1.9+(r*.9 if i % 2 else 0), y-r*1.2-i*r*1.75, r), d.R.choice(d.ac)+d.R.choice('23'), G)
    d.add(box(x-w*.42, y-h, x+w*.42, y-h*.83), k+'2'); d.add(box(x-w*.3, y-h*.5, x+w*.3, y-h*.26), 'k'); d.star(x, y-h*.38, w*.12, 'a2', 'a3')

def f_matrioskas(*a):
    d = E(*a); R = d.R; d.papel(1000) if d.si() else d.cielo_(1000); mantel(d, 985); m = R.randrange(3)
    if m < 2:
        n = R.choice([3, 3, 4, 5]); hs = [820-i*(560/n) for i in range(n)]; orden = sorted(range(n), key=lambda i: abs(i-(0 if d.si() else n//2))); x = [None]*n; tot = sum(h*.56 for h in hs); c = (1000-min(960, tot))/2; f = min(1, 960/tot); L = list(range(n)); d.si() and R.shuffle(L)
        for i in L:
            h = hs[i]*f; w = h*.56; X = c+w/2; c += w; Y = 1140+(i % 2)*30; k = d.rampa(); o = d.otra(k)
            with d.en(X, Y, h/200):
                B = blob([(0, -200), (30, -190), (40, -158), (36, -132), (52, -90), (54, -40), (38, -4), (0, 2), (-38, -4), (-54, -40), (-52, -90), (-36, -132), (-40, -158), (-30, -190)]); d.add(B, k+'2'); i0 = len(d.layers); d.bandas(Quad((-56, -30), (56, -30), (56, 4), (-56, 4), 5), [o+'2', 'k', k+'1'], R.choice(['zt', 'rz', 'tr', 'pc']), 9); BT = d.T(B); d.layers[i0:] = [(g.intersection(BT), q) for g, q in d.layers[i0:]]
                P = blob([(0, -126), (30, -104), (34, -66), (20, -36), (0, -30), (-20, -36), (-34, -66), (-30, -104)]); d.add(P, 'k'); t = R.randrange(9); d.hojas(0, -76, 8, 36, 13); d.flor(0, -76, 24, o, t); [d.flor(z*20, -48, 9, d.otra(o), 0) for z in (-1, 1)]
                d.add(circ(0, -160, 29), o+'2'); d.add(circ(0, -160, 25), 'piel'); d.add(Polygon([(0, -186)]+curve([(-25, -164), (-15, -178), (0, -184), (15, -178), (25, -164)], False)+[(20, -182)]).convex_hull.difference(ell(0, -154, 22, 24)), R.choice(['m1', 'o3', 'm2', 'n'])); [d.add(ell(z*9, -160, 3, 3.8), 'n') or d.add(circ(z*14, -151, 4.4), 'ros') for z in (-1, 1)]; d.add(ell(0, -146, 5, 2.7), 'a2'); [d.leaf(0, -130, 90+z*52, 24, 12, o+'1', o+'2') for z in (-1, 1)]; d.add(circ(0, -130, 4.6), 'o'); [d.add(circ(z*(34-abs(j)*1), -182+j*12, 2.6), 'k', B) for z in (-1, 1) for j in range(3)] if d.q > 1 and h > 500 else None
    else: # huevos decorados
        n = R.choice([5, 6, 8])
        for i in range(n):
            fila = i % 2; X = 130+740*i/(n-1); H = d.u(330, 420) if not fila else d.u(260, 320); Y = 1060+fila*150; k = d.rampa(); o = d.otra(k); S = blob([(X, Y-H), (X+H*.25, Y-H*.78), (X+H*.36, Y-H*.38), (X+H*.24, Y-H*.06), (X, Y), (X-H*.24, Y-H*.06), (X-H*.36, Y-H*.38), (X-H*.25, Y-H*.78)]); i0 = len(d.layers); d.add(S, k+'2'); d.bandas(Quad((X-H*.38, Y-H), (X+H*.38, Y-H), (X+H*.38, Y), (X-H*.38, Y), 12), [k+'2', 'k', o+'2', k+'3', o+'3'], ''.join(R.choice('zrtcpl') for _ in range(d.n(5, 7, 9))), d.n(6, 7, 9)); d.layers[i0:] = [(g.intersection(S), c) for g, c in d.layers[i0:]]; d.si(.6) and (d.add(circ(X, Y-H*.45, H*.2), 'k'), d.flor(X, Y-H*.45, H*.18, o))
        [d.rama(d.u(0, 1000), d.u(200, 520), d.u(0, 360), 230, 'v', 'a2') for _ in range(5)]; [d.mariposa(d.u(100, 900), d.u(120, 500), 100, d.u(-30, 30)) for _ in range(3)]
    [d.flor(x, d.u(1170, 1225), d.u(34, 52)) for x in (50, 330, 640, 950)]; return d

def f_molino(*a):
    d = E(*a); R = d.R; hz = d.u(660, 740); d.cielo_(hz+20); d.montes(hz, 3, 60, 120, False, 'v') if d.si() else d.colinas(hz-60, hz+40, 2, ('v1', 'v2')); d.add(box(0, hz-6, 1000, 1250), 'v3:hoja'); [d.arbol(d.u(0, 1000), hz+30, d.u(70, 150)) for _ in range(8)]
    def molino(x, y, s):
        k = d.rampa(); o = d.otra(k); m = R.randrange(3)
        with d.en(x, y, s/100):
            T = Quad((-30, -170), (30, -170), (50, 0), (-50, 0)); n = 6; [d.add(T.cell(0, i/n, 1, (i+1)/n), (k+'2', 'w')[i % 2]+':ladr' if m else 'k:ladr') for i in range(n)]; d.add(Polygon(curve([(-37, -168), (-28, -196), (0, -210), (28, -196), (37, -168)], False)), k+'1'); d.add(box(-12, -34, 12, 0).union(circ(0, -34, 12)), 'm1'); [d.ventana(z, -128+i*46, 13, 20, o) for i, z in ((0, 0), (1, -16), (1, 16))]; d.add(box(-56, -62, 56, -54), 'm2'); a0 = d.u(0, 90)
            for i in range(4):
                A = a0+i*90; g = lambda b: affinity.rotate(affinity.translate(b, 0, -176), A, origin=(0, -176)); d.add(g(box(-2.6, -118, 2.6, 0)), 'm1'); [d.add(g(box(3+u*11, -114+v*16, 14+u*11, -98+v*16)), (o+'2', 'k')[(u+v) % 2]) for u in range(2) for v in range(6)]
            d.add(circ(0, -176, 8), 'o')
    N = R.choice([1, 1, 2, 3]); [molino(*p) for p in {1: [(d.u(300, 700), 960, d.u(270, 310))], 2: [(250, 860, 170), (690, 960, 235)], 3: [(180, 830, 130), (480, 860, 165), (800, 950, 215)]}[N]]
    if d.si(): d.casa(d.el(30, 800), 960, 170, 130)
    if d.si(.45): y = 960; d.mar_(y, 1070, 4); d.barco(d.u(200, 800), 1020, 66); y0 = 1065
    else: y0 = 950
    ks = R.sample(d.ac, d.n(3, 4, 5)); f = d.n(3, 4, 5); d.colinas(y0, 1250, f, ('v2', 'v3', 'v1', 'v2', 'v3')); t = R.choice([None, None, 4, 0])
    for r in range(f): # hileras de tulipanes
        y = y0+(1250-y0)*(r+.75)/f; s = 20+(y-y0)*.1; n = int(1000/(s*1.5)); k = ks[r % len(ks)]
        for i in range(n+1): x = i*1000/n+(8 if r % 2 else -8); d.add(box(x-2.8, y, x+2.8, y+s*1.8), 'v1'); d.leaf(x, y+s*1.7, -125, s*1.5, s*.42, 'v1', 'v2'); d.leaf(x, y+s*1.7, -55, s*1.5, s*.42, 'v2', 'v4'); (d.tulip(x, y+s*.45, s*.95, -90, k+'2', k+'1', k+'3') if t is None else d.flor(x, y, s*.8, k, t))
    return d

def f_ciudad(*a):
    d = E(*a, cielo=random.Random(a[2]).choice(['noche', 'noche', 'tarde', 'alba', 'oro', 'dia'])); R = d.R; Y = 900; d.cielo_(Y); m = R.randrange(3)
    for capa in range(d.n(2, 3, 3)):
        x = -20; e = (capa+1)/3
        while x < 1000:
            w = d.u(70, 125)*(1.25 if d.q == 0 else 1); h = d.u(260, 640)*(1.05-e*.42); k = d.rampa(); c = d.el(k+'1', k+'2', 'g1', 'g2', k+'2') if d.noche else d.el(k+'2', k+'3', 'g3', 'g2', 'k'); d.add(box(x, Y-h, x+w, Y), c); t = R.randrange(6)
            if t == 0: d.add(poly((x, Y-h), (x+w/2, Y-h-w*.9), (x+w/2, Y-h)), k+'2'); d.add(poly((x+w, Y-h), (x+w/2, Y-h-w*.9), (x+w/2, Y-h)), k+'1')
            elif t == 1: [d.add(box(x+w*.12*(i+1), Y-h-24*(i+1), x+w-w*.12*(i+1), Y-h-24*i), (k+'3', k+'2')[i % 2]) for i in range(3)]; d.add(box(x+w/2-3, Y-h-130, x+w/2+3, Y-h-70), 'n')
            elif t == 2: d.add(ell(x+w/2, Y-h, w/2, w*.42), k+'3', box(0, 0, 1000, Y-h)); [d.add(sector(x+w/2, Y-h, w*.42, 180+i*60, 210+i*60), k+'2', box(0, 0, 1000, Y-h)) for i in range(3)]
            elif t == 3: d.add(box(x+w*.2, Y-h-30, x+w*.5, Y-h), 'm2'); d.add(poly((x+w*.16, Y-h-30), (x+w*.35, Y-h-52), (x+w*.54, Y-h-30)), 'm1')
            v = R.randrange(4); nx = max(2, int(w/d.n(40, 32, 25))); ny = max(3, int(h/d.n(56, 44, 36))); L = ['o2', 'o', 'k'] if d.noche or d.cielo == 'tarde' else ['ag1', 'ag3', 'ag2', 'ag3']
            for i in range(nx):
                for j in range(ny):
                    p, q = x+w*(i+.18)/nx, Y-h+h*(j+.22)/ny; W, H = w*.64/nx, h*.56/ny; col = R.choice(L) if R.random() < .75 else 'n'
                    if v == 1: d.add(box(p, q, p+W, q+H).union(ell(p+W/2, q, W/2, W/2)), col)
                    elif v == 2 and i == 0: d.add(box(x+w*.1, q, x+w*.9, q+H*.8), col)
                    elif v != 2: d.add(box(p, q, p+W, q+H), col)
            x += w+(d.u(-6, 10))
    if m < 2:
        d.add(box(0, Y-22, 1000, Y+12), 'g2:ladr'); d.mar_(Y+8, 1255, 9)
        [d.add(ell(d.u(40, 960), d.u(Y+30, 1230), d.u(30, 60), 8), R.choice(['o2', 'o', 'a3', 'b3'])) for _ in range(d.n(8, 14, 22))]
        if m == 1: # puente
            k = d.rampa(); y = 1010; [d.add(box(x-20, 720, x+20, 1130), k+'1:ladr') for x in (280, 720)]; d.add(box(0, y, 1000, y+30), k+'2'); [d.add(box(i*50-3.5, max(y-250*(abs(((i*50-280) % 440)-220)/220)**2-14, y-250), i*50+3.5, y), 'n') for i in range(21)]; [d.add(tube([(280+(j-1)*440, 748), (280+(j-1)*440+110, 930), (280+(j-1)*440+220, 990), (280+(j-1)*440+330, 930), (280+j*440, 748)], 6), k+'2') for j in range(3)]; [d.add(poly((x-26, 722), (x, 672), (x+26, 722)), k+'2') for x in (280, 720)]
        [d.barco(d.u(100, 900), d.u(1080, 1200), d.u(80, 130)) for _ in range(R.randint(2, 4))]
    else:
        d.colinas(Y-20, 1250, 4); d.add(blob([(150, 1100), (420, 1040), (780, 1060), (880, 1130), (640, 1190), (280, 1180)]), 'ag2:agua'); [d.arbol(d.u(0, 1000), d.u(970, 1040), d.u(130, 220)) for _ in range(d.n(5, 8, 11))]; [d.arbol(x, 1235, d.u(230, 320)) for x in (60, 940)]; [d.farol(x, 1130, 80) or d.add(box(x-4, 1130, x+4, 1235), 'n') for x in (260, 740)]; [d.flor(d.u(20, 980), d.u(1190, 1235), d.u(24, 38)) for _ in range(d.n(5, 8, 12))]
    return d

def f_retrato(*a):
    """Animales de frente rodeados de flores."""
    d = E(*a); R = d.R; T = ['leon', 'zorro', 'oso', 'conejo', 'tigre', 'panda', 'perro', 'ciervo', 'elefante', 'koala'][a[2] % 10]; P = dict(leon=('#a3602a', '#e0a04a', '#f7d793'), zorro=('#a8421f', '#e2702f', '#fbe3c6'), oso=('#5f3a26', '#8f5d3a', '#d3a779'), conejo=('#8f8590', '#cfc6cf', '#f7f1f3'), tigre=('#2b2226', '#ea8b30', '#fdf0d8'), panda=('#23232b', '#f5f4f0', '#dcdce2'), perro=('#6d4630', '#c08a55', '#f3e0c4'), ciervo=('#7a4a2b', '#b97a48', '#eccfa4'), elefante=('#5c6a80', '#8f9fb5', '#c9d3df'), koala=('#5f6672', '#9aa2ae', '#dfe3e8'))[T]
    if d.si(.4): h, l, s = colorsys.rgb_to_hls(*(int(P[1][i:i+2], 16)/255 for i in (1, 3, 5))); k = d.rampa(); T != 'panda' and (P := (d.pal[k+'1'], d.pal[k+'2'], d.pal[k+'3']))
    for i, c in enumerate(P): d.pal[f'c_{i+1}'] = c
    if d.si(.5): d.tex['pelo'] = ('capas', d.base[1])
    R.choice([d.papel, lambda: d.cielo_(1255), lambda: d.add(box(0, 0, 1000, 1250), 'v1:seto')])(); X, Y = 500, 620; fl = R.sample(range(9), 3); ks = R.sample(d.ac, 3)
    n = d.n(12, 15, 18); [d.hojas(*polar(X, Y, 330, i*360/n), 3, 190, 64, i*360/n-55, i*360/n+55) for i in range(n)]; [d.flor(*polar(X, Y+20, 400+(i % 2)*40, i*360/n+8), d.u(56, 88), R.choice(ks), R.choice(fl)) for i in range(n)]
    with d.en(X, Y, 2.9):
        two = lambda f: [f(z) for z in (-1, 1)]
        if T == 'leon':
            for r, m, k in ((150, 24, ('c_1', 'tej2')), (128, 22, ('o3', 'o')), (110, 20, ('tej1', 'tej3'))): [d.leaf(0, 0, i*360/m+r, r, r*.36, *k, 1.8, .6) for i in range(m)]
        if T in ('elefante',): two(lambda z: (d.add(blob([(z*60, -60), (z*120, -96), (z*158, -50), (z*150, 20), (z*108, 56), (z*62, 30)]), 'c_1'), d.add(blob([(z*68, -48), (z*114, -76), (z*140, -42), (z*132, 10), (z*104, 36), (z*70, 18)]), 'ros:tela')))
        if T == 'conejo': two(lambda z: (d.add(petal(z*30, -60, -90+z*d.u(8, 24), 140, 54, .8, .5), 'c_2:pelo'), d.add(petal(z*32, -68, -90+z*16, 112, 28, .8, .5), 'ros')))
        elif T in ('oso', 'panda', 'leon', 'koala', 'tigre'): q = 40 if T == 'koala' else 28; two(lambda z: (d.add(circ(z*72, -70, q), 'c_1:pelo'), d.add(circ(z*72, -70, q*.62), 'ros' if T != 'panda' else 'g1')))
        elif T == 'zorro': two(lambda z: (d.add(poly((z*18, -72), (z*80, -150), (z*100, -20)).buffer(5), 'c_1:pelo'), d.add(poly((z*40, -74), (z*78, -126), (z*88, -40)), 'k')))
        elif T == 'perro': two(lambda z: d.add(blob([(z*50, -84), (z*96, -84), (z*124, -20), (z*112, 50), (z*84, 40), (z*74, -20)]), 'c_1:pelo'))
        elif T == 'ciervo': two(lambda z: (d.add(tube([(z*26, -76), (z*50, -130), (z*96, -170)], 7), 'm2'), d.add(tube([(z*50, -130), (z*36, -176)], 5.5), 'm2'), d.add(tube([(z*70, -150), (z*76, -192)], 5), 'm2'), d.leaf(z*62, -58, -90+z*66, 70, 32, 'c_1', 'ros')))
        H = {'zorro': [(0, -86), (58, -76), (100, -20), (60, 40), (20, 92), (0, 98)], 'ciervo': [(0, -86), (46, -78), (70, -30), (52, 30), (36, 88), (0, 100)], 'elefante': [(0, -92), (56, -80), (84, -24), (66, 36), (30, 60), (0, 64)]}.get(T, [(0, -90), (56, -80), (96, -30), (92, 28), (56, 76), (0, 88)]); H = blob(H+[(-x, y) for x, y in H[-2:0:-1]]); d.add(H, 'c_2:pelo')
        if T == 'tigre': [d.add(petal(q, -92, 90, 50-abs(q)*.4, 16, .8, .7), 'c_1', H) for q in (-34, -12, 12, 34)]; two(lambda z: [d.add(petal(z*102, -20+i*24, 90+z*(84+i*6), 52, 15, .7, .8), 'c_1', H) for i in range(4)])
        elif T in ('zorro',): two(lambda z: d.add(blob([(z*4, 20), (z*60, 0), (z*98, -18), (z*58, 44), (z*18, 90), (z*2, 60)]), 'c_3:pelo', H))
        elif T == 'elefante': d.add(tube([(0, 10), (0, 70), (-8, 120), (20, 140)], 23), 'c_2'); [d.add(ell(0-(i > 5)*3, 30+i*14, 23, 3.4), 'c_1') for i in range(6)]; two(lambda z: d.leaf(z*32, 48, 90-z*24, 62, 20, 'k', 'w', .6, .8))
        else: [d.leaf(0, -10, -90+(i-3)*16, 80, 21, 'c_1', 'c_3', 1.8, .7) for i in range(7)] if d.si() else None
        def ojo(z):
            x, y = z*(40 if T != 'ciervo' else 38), -14 if T != 'elefante' else -10
            if T == 'panda': d.add(ell(x+z*4, y+4, 30, 36, z*28), 'c_1')
            elif T != 'elefante': d.add(ell(x, y, 27, 29), 'c_3')
            d.add(circ(x, y, 19), 'n'); d.add(circ(x, y, 16.5), ('o', 'v3', 'tej2', 'ag2')[a[2] % 4]); d.add(circ(x, y, 10), 'n'); d.add(circ(x-4, y-5, 4), 'w')
        two(ojo)
        if T != 'elefante':
            two(lambda z: d.add(ell(z*18, 52, 28, 23), 'c_3' if T != 'zorro' else 'w')); d.add(ell(0, 74, 17, 11), 'c_3'); (d.add(ell(0, 26, 21, 30), 'g1') if T == 'koala' else d.add(blob([(-19, 26), (0, 20), (19, 26), (10, 42), (0, 47), (-10, 42)]), 'n' if T not in ('conejo', 'leon', 'tigre') else 'ros')); d.ink([(0, 48), (0, 60)], 3, False); d.ink([(-22, 64), (-9, 69), (0, 60), (9, 69), (22, 64)], 3)
            if T in ('conejo', 'tigre', 'leon'): two(lambda z: [d.ink([(z*36, 48+i*8), (z*84, 42+i*12), (z*132, 40+i*18)], 2) for i in range(3)])
    [d.flor(X+(i-2)*112, Y-225+abs(i-2)*36, 70 if i % 2 else 86, R.choice(ks), fl[0]) for i in (0, 4, 1, 3, 2)]
    if d.si(.6): [d.leaf(X, Y+320, 90+z*100, 180, 100, ks[0]+'1', ks[0]+'2', 1.3, .5) for z in (-1, 1)]; d.flor(X, Y+320, 62, ks[1], fl[1])
    [d.mariposa(d.u(90, 910), d.el(d.u(70, 150), d.u(1130, 1190)), 80, d.u(-30, 30)) for _ in range(R.randint(0, 3))]; return d

def f_terraza(*a):
    d = E(*a); R = d.R; hz = d.u(230, 300); d.cielo_(hz+30); d.montes(hz+15, 4, 60, 170, d.si()); d.mar_(hz, 640, 9); s = d.si(); M = (lambda x, w=0: 1000-x-w) if s else (lambda x, w=0: x); hill = lambda x: hz-90+x*.1+max(0, x-250)**1.25*.12+12*math.sin(x/47)
    d.add(Polygon([(M(x), hill(x)) for x in range(-10, 861, 10)]+[(M(860), 720), (M(-10), 720)]).buffer(0), 'v2:hoja'); it = []
    for r in range(d.n(5, 7, 8)):
        for k in range(d.n(6, 8, 9)):
            x = k*d.n(140, 108, 98)+(r % 2)*50-20+d.u(-12, 12); y = hill(max(0, x))+40+r*d.n(84, 64, 56)
            if x < 740 and y < 600: it.append((y, x))
    for y, x in sorted(it):
        w = d.u(52, 80)*d.n(1.35, 1.12, 1)
        if d.si(.78): d.casa(M(x, w), y, w, w*.72, None, None, d.el('teja', 'teja', 'pico'), False)
        else: d.arbol(M(x+20), y+8, d.u(80, 120), 0)
        [d.mata(M(x+d.u(-10, 95)), y+d.u(8, 20), d.u(18, 28)*d.n(1.4, 1.15, 1), R.choice(['v1', 'v2', 'v3'])) for _ in range(2)]
    [d.arbol(M(d.u(0, 600)), hill(300)+d.u(0, 40), d.u(90, 130), 0) for _ in range(6)]; d.colinas(560, 740, 2, ('v1', 'v2'), 'seto'); [d.mata(d.u(0, 1000), 570+i*7, d.u(42, 64), ('v2', 'v3', 'v4')[i % 3], 'seto') for i in range(d.n(12, 18, 24))]
    if d.si(.75): d.add(box(min(M(845), M(1005)), 0, max(M(845), M(1005)), 760), 'p2:ladr'); kk = d.rampa(); [d.add(box(min(M(900), M(990)), 20+i*30, max(M(900), M(990)), 44+i*30), kk+'123'[i % 3]) for i in range(23)]
    k = d.rampa(); t = d.el(4, 5, 0, 8, 2); C = M(d.u(790, 880)); [d.leaf(R.gauss(C, 95), R.gauss(400, 80), d.u(0, 360), 62, 28, 'v1', 'v3') for _ in range(d.n(30, 45, 60))]; [d.flor(R.gauss(C, 90), R.gauss(395, 78), d.u(22, 34)*d.n(1.4, 1.15, 1), k, t) for _ in range(d.n(26, 44, 70))]
    d.suelo(730); b = R.randrange(3)
    if b == 0: [d.add(box(8+i*d.n(70, 56, 48), 500, 15+i*d.n(70, 56, 48), 740), 'n') for i in range(d.n(15, 18, 21))]; d.add(box(-5, 486, 1005, 508), 'm1:mad')
    elif b == 1: [d.add(blob([(x-15, 740), (x-9, 690), (x-19, 630), (x-8, 560), (x-15, 516), (x+15, 516), (x+8, 560), (x+19, 630), (x+9, 690), (x+15, 740)]), 'w') for x in range(20, 1000, 66)]; d.add(box(-5, 490, 1005, 522), 'g3'); d.add(box(-5, 726, 1005, 748), 'g3')
    else: d.add(box(-5, 600, 1005, 745), 'p1:piedra'); d.add(box(-5, 584, 1005, 608), 'p2:ladr')
    for x in R.sample([90, 260, 420, 580, 740, 910], d.n(3, 4, 5)): w = d.u(90, 118); y = d.u(780, 810); d.maceta(x, y, w); d.hojas(x, y-w*.8, 11, w*.95, w*.27, -200, 20); q = R.randrange(9); kk = d.rampa(); [d.flor(x+d.u(-.55, .55)*w, y-w*d.u(1.0, 1.7), w*d.u(.17, .27), kk, q) for _ in range(d.n(4, 7, 11))]
    def silla(z):
        with d.en(1000 if z else 0, 0, 1, 0, z):
            [d.add(poly(*p), 'm2:madv') for p in (((248, 985), (268, 985), (262, 1105), (246, 1105)), ((40, 640), (62, 632), (102, 990), (76, 990)), ((238, 625), (260, 628), (276, 960), (252, 965)))]; d.add(Polygon(curve([(26, 652), (90, 618), (160, 606), (230, 612), (274, 634)], False)+curve([(272, 690), (160, 668), (32, 706)], False)).buffer(0), 'm4:mad'); ks = ordenar(d.ac, R); c = [ks[0]+'2', 'k', ks[1]+'2', ks[2]+'3', ks[3]+'2']
            Q = Quad((52, 716), (246, 694), (262, 905), (86, 928), 9); d.add(Q.cell(-.05, -.04, 1.05, 1.04), 'k'); d.bandas(Q, c, ''.join(R.choice('zrtcpl') for _ in range(d.n(4, 6, 7))), d.n(6, 8, 9)); S = Quad((88, 918), (290, 896), (345, 968), (112, 996), 6); d.add(S.cell(-.03, -.06, 1.03, 1.1), 'k'); d.bandas(S, c[2:]+c[:2], ''.join(R.choice('zrtcl') for _ in range(d.n(2, 3, 4))), d.n(7, 9, 11)); [d.add(poly(*p), q) for p, q in ((((104, 1000), (352, 974), (354, 1008), (106, 1036)), 'm3:mad'), (((106, 1010), (132, 1008), (130, 1215), (110, 1216)), 'm3:madv'), (((330, 985), (354, 983), (346, 1160), (328, 1160)), 'm3:madv'), (((112, 832), (134, 832), (134, 1012), (112, 1012)), 'm3:madv'))]; d.add(Polygon(curve([(34, 812), (90, 806), (150, 822), (164, 838), (150, 850), (90, 836), (36, 838)])).buffer(0), 'm4:mad')
    silla(False); silla(True); K = ordenar(d.ac, R); e = lambda t, q=1, dy=0: (500+290*q*math.cos(t), 960+92*q*math.sin(t)+dy); [d.add(box(x-13, 1070, x+13, 1215), 'm1') for x in (340, 660)]; n = d.n(22, 30, 40); L = d.u(70, 115)
    for i in range(n): t0, t1 = math.pi*i/n, math.pi*(i+1)/n; w0, w1 = 9*math.sin(i*1.9), 9*math.sin((i+1)*1.9); [d.add(poly(e(t0, 1, y0+w0*y0/90), e(t1, 1, y0+w1*y0/90), e(t1, 1, y1+w1*y1/90), e(t0, 1, y1+w0*y1/90)), c[i % 2]) for y0, y1, c in ((0, L*.4, (K[0]+'2', 'k')), (L*.4, L*.6, ('o', K[1]+'2')), (L*.6, L, ('k', K[0]+'3')))]; q = e((t0+t1)/2, 1.01, L+(w0+w1)*.4); d.add(petal(*q, 90, 28, 14, .8, .5), K[1]+'3')
    [d.add(ell(500, 960, 290*f, 92*f), c) for f, c in ((1, 'k'), (.93, K[0]+'2'), (.86, 'k'), (.62, 'o'), (.57, K[2]+'2'), (.3, 'k'))]; N = R.choice([20, 24, 30]); [d.add(poly(e(i*6.283/N, .85), e((i+.5)*6.283/N, .65), e((i+1)*6.283/N, .85)), (K[1]+'2', K[3]+'3', 'o2')[i % 3]) for i in range(N)]
    obj = R.sample(['taza', 'tarta', 'florero', 'tetera', 'fruta', 'cup'], 3)
    for x, y, o in zip((350, 655, 500), (965, 965, 1000), obj):
        if o == 'taza': d.taza(x, y, 92)
        elif o == 'tarta': d.tarta(x, y, 118)
        elif o == 'florero': y -= 30; d.hojas(x, y-165, 11, 105, 34, -200, 20); d.florero(x, y, 130); q = R.randrange(9); kk = d.rampa(); [d.flor(x+u, y-170+v, 34, kk, q) for u, v in ((-48, -18), (48, -18), (0, -58), (0, 0))]
        elif o == 'tetera': d.tetera(x, y, 100)
        elif o == 'cup': [d.cupcake(x+z*42, y+6*abs(z), 74) for z in (-1, 1, 0)]
        else: [d.fruta(x+u, y-52+v, 25) for u, v in ((-44, 0), (0, -4), (44, 0), (-20, -34), (22, -34))]; kk = d.rampa(); B = blob([(x-80, y-40), (x+80, y-40), (x+56, y), (x+26, y+14), (x-26, y+14), (x-56, y)]); d.add(B, kk+'2'); [d.add(petal(x-72+i*18, y-38, 90, 46, 16, .8, .7), 'k', B) for i in range(9)]
    return d

FAMILIAS = [('terraza', 'Terrazas', 'Terraza', f_terraza), ('mandala', 'Mandalas', 'Mandala', f_mandala), ('ramo', 'Flores', 'Ramo', f_ramo), ('mariposa', 'Mariposas', 'Mariposas', f_mariposa), ('pajaro', 'Pájaros', 'Pájaros', f_pajaros), ('gato', 'Gatos', 'Gato', f_gato), ('buho', 'Búhos', 'Búho', f_buho), ('retrato', 'Animales', 'Animal', f_retrato), ('pavo', 'Pavos reales', 'Pavo real', f_pavo),
    ('mar', 'Fondo del mar', 'Fondo del mar', f_mar), ('tortuga', 'Tortugas', 'Tortuga', f_tortuga), ('pueblo', 'Pueblos', 'Pueblo', f_pueblo), ('ciudad', 'Ciudades', 'Ciudad', f_ciudad), ('montana', 'Montañas', 'Montaña', f_montana), ('faro', 'Faros y barcos', 'Faro', f_faro), ('molino', 'Molinos', 'Molino', f_molino), ('globos', 'Globos', 'Globos', f_globos), ('jardin', 'Jardines', 'Jardín', f_jardin), ('bosque', 'Bosque encantado', 'Bosque', f_bosque),
    ('macetas', 'Plantas', 'Plantas', f_macetas), ('biblioteca', 'Bibliotecas', 'Biblioteca', f_biblioteca), ('bodegon', 'La merienda', 'Merienda', f_bodegon), ('dulces', 'Dulces', 'Dulces', f_dulces), ('matrioskas', 'Matrioskas y huevos', 'Colección', f_matrioskas), ('colcha', 'Colchas', 'Colcha', f_colcha), ('vidriera', 'Vidrieras', 'Vidriera', f_vidriera), ('navidad', 'Navidad', 'Navidad', f_navidad)]
