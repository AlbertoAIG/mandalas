from kit import *

def mandala():
    d = Drawing('mandala', 'Mandala de joyas', 1000, 1000, dict(marino='#1f2f6b', azul='#3f6fd1', cielo='#8fc1f2', turq='#1fa3a3', menta='#9fe0cf',
        morado='#6b3fa0', lila='#b79be6', rosa='#ef7fb0', fucsia='#c92c78', rojo='#d8412f', naranja='#f2913d', oro='#f7c843', crema='#fff0c4', verde='#4c9a4a', lima='#b7d65a', blanco='#ffffff', vino='#7c1f4b'), 3, base=('capas', 110), tex={'vino': ('piedra', 21), 'marino': ('piedra', 19)})
    c = 500
    d.add(box(0, 0, 1000, 1000), 'vino')
    for x, y in ((0, 0), (1000, 0), (0, 1000), (1000, 1000)):
        for j in range(12): d.leaf(x, y, j*30+15, 265, 74, 'fucsia', 'rosa', 1.2, .7)
        for j in range(12): d.add(petal(x, y, j*30, 215, 58, 1.2, .7), 'oro' if j % 2 else 'naranja')
        for r, k in ((120, 'morado'), (92, 'lila'), (60, 'turq'), (32, 'crema')): d.add(circ(x, y, r), k)
    d.add(circ(c, c, 492), 'oro'); d.add(circ(c, c, 474), 'marino')
    for j in range(24):
        a = j*15
        d.add(circ(*polar(c, c, 452, a+7.5), 15), 'crema' if j % 2 else 'naranja')
        d.leaf(c, c, a, 470, 96, 'azul', 'cielo', 3.2, .75)
        d.add(petal(c, c, a, 448, 52, 3.6, .75), 'turq' if j % 2 else 'fucsia')
        d.add(circ(*polar(c, c, 408, a), 9), 'blanco')
    d.add(circ(c, c, 372), 'morado')
    for j in range(24): d.add(sector(c, c, 360, j*15, j*15+7.5), 'lila'); d.add(sector(c, c, 360, j*15+7.5, j*15+15), 'morado')
    d.add(circ(c, c, 334), 'vino')
    for j in range(16): d.leaf(c, c, j*22.5+11.25, 345, 105, 'verde', 'lima', 2.2, .8)
    for j in range(16):
        a = j*22.5
        d.leaf(c, c, a, 325, 104, 'rojo', 'naranja', 2, .7); d.leaf(c, c, a, 290, 62, 'oro', 'crema', 2.4, .75)
        d.add(circ(*polar(c, c, 236, a), 10), 'rojo')
    d.add(circ(c, c, 205), 'marino')
    for j in range(16): d.add(circ(*polar(c, c, 186, j*22.5+11.25), 15), 'cielo'); d.add(circ(*polar(c, c, 186, j*22.5+11.25), 7), 'blanco')
    for j in range(16): d.leaf(c, c, j*22.5, 198, 50, 'turq', 'menta', 2, .8)
    d.add(circ(c, c, 134), 'oro'); d.add(circ(c, c, 124), 'vino')
    for j in range(8): d.leaf(c, c, j*45+22.5, 124, 72, 'morado', 'lila', 1.6, .7)
    for j in range(8): d.leaf(c, c, j*45, 114, 56, 'fucsia', 'rosa', 1.6, .7)
    for r, k in ((44, 'oro'), (33, 'rojo'), (21, 'crema'), (10, 'fucsia')): d.add(circ(c, c, r), k)
    return d

def pavo():
    d = Drawing('pavo-real', 'Pavo real', 1000, 1250, dict(ciel1='#fdf0d5', ciel2='#fbdcb8', ciel3='#f7c39c', ciel4='#ef9f86', v1='#1d5b45', v2='#2f8a5f', v3='#6fbf73', v4='#b9dc7c', oro='#e9b233', turq='#22a7b5', azul='#2459c4', marino='#1c2560',
        celeste='#7cc4ec', naranja='#e8793a', rosa='#ee86a6', fucsia='#c23b72', blanco='#ffffff', negro='#23222b', h1='#3f6d3a', h2='#86ad4c'), 5, tex={**dict.fromkeys('ciel1 ciel2 ciel3 ciel4'.split(), ('ondas', 30, 150)), **dict.fromkeys('h1 h2'.split(), ('hojas', 17))})
    d.bands(0, 1070, ['ciel1', 'ciel2', 'ciel1', 'ciel2', 'ciel3', 'ciel2', 'ciel3', 'ciel4', 'ciel3', 'ciel4'], 16)
    cx, cy = 500, 890
    for f, n, off in ((1, 19, 0), (.83, 18, 0), (.66, 15, 0), (.5, 12, 0), (.35, 9, 0)):
        for j in range(n):
            a = -90+(j-(n-1)/2)*204/(n-1)
            A = math.radians(a); L = f/math.sqrt((math.cos(A)/485)**2+(math.sin(A)/850)**2)
            W = L*3.7/n*1.18
            W = min(W, 105)
            k = 3.4
            ca, cb = ('v1', 'v2') if f in (1, .66, .35) else ('v2', 'v3')
            d.leaf(cx, cy, a, L, W, ca, cb, k, .7)
            e = polar(cx, cy, L-W*.62, a)
            for r, c in ((.4, 'v4'), (.31, 'oro'), (.22, 'turq')): d.add(ell(*e, W*r*1.2, W*r, a), c)
            d.add(circ(*polar(*e, -W*.05, a), W*.115), 'marino')
    d.bands(1040, 1250, ['h2', 'h1', 'h2', 'h1'], 12)
    for i in range(34):
        x = 15+i*30; d.leaf(x, 1080+d.R.random()*20, -90+d.R.uniform(-22, 22), d.R.uniform(60, 110), 22, 'v2', 'v3', .8, .8)
    for x in (462, 530):
        d.add(tube([(x, 1040), (x+4, 1100), (x, 1165)], 8, 2), 'naranja')
        for a in (50, 90, 130): d.add(petal(x, 1150, a, 48, 17, .8, .6), 'naranja')
    body = blob([(500, 640), (545, 690), (575, 790), (612, 900), (590, 1020), (500, 1080), (410, 1020), (388, 900), (425, 790), (455, 690)])
    d.add(body, 'azul'); d.scales(body, 25, ['azul', 'turq', 'azul', 'celeste'], .8)
    neck = blob([(470, 560), (530, 560), (546, 650), (562, 740), (500, 790), (438, 740), (454, 650)])
    d.add(neck, 'azul'); d.scales(neck, 15, ['azul', 'marino', 'azul', 'turq'], .85)
    for i in range(-2, 3):
        t = polar(500, 545, 118-abs(i)*6, -90+i*17); d.ink([(500+i*5, 520), t], 3, False)
        d.add(petal(*polar(500, 545, 88-abs(i)*6, -90+i*17), -90+i*17, 48, 27, .8, .6), 'turq'); d.add(circ(*t, 7.5), 'oro')
    d.add(blob([(500, 496), (545, 520), (552, 560), (530, 595), (500, 604), (470, 595), (448, 560), (455, 520)]), 'azul')
    for s in (-1, 1):
        d.add(ell(500+s*26, 550, 17, 24, s*-14), 'blanco'); d.add(circ(500+s*26, 551, 10), 'negro')
    d.add(petal(500, 552, 90, 46, 28, .6, .8, -1, 0), 'oro'); d.add(petal(500, 552, 90, 46, 28, .6, .8, 0, 1), 'naranja')
    for x, y, r, c in ((85, 1130, 52, 0), (205, 1185, 44, 1), (330, 1195, 36, 0), (690, 1190, 42, 1), (815, 1140, 50, 0), (930, 1185, 46, 1)):
        d.leaf(x, y, 200, r*1.7, r*.7, 'v1', 'v3'); d.leaf(x, y, -20, r*1.7, r*.7, 'v1', 'v3')
        if c: d.daisy(x, y, r, 9, ['blanco', 'ciel1', 'blanco'], ['oro', 'naranja'])
        else: d.dahlia(x, y, r, 3, 8, ['fucsia', 'rosa', 'ciel2'], 'oro')
    return d

def buho():
    d = Drawing('buho', 'Búho a la luz de la luna', 1000, 1250, dict(n1='#141d4a', n2='#223274', n3='#364da0', n4='#5a78c8', n5='#8ea6e3', luna='#fff3c2', luna2='#f3dc8c', luna3='#d9b95c', b1='#4e2f22', b2='#7d4a2c', b3='#b27540', b4='#dca765', b5='#f4d9ab', crema='#fff6e3',
        naranja='#ef8b2c', negro='#1c1720', h1='#1f5a4a', h2='#3f9068', h3='#8bc48a', rojo='#cf3b3f', lila='#b48bd0'), 7, tex={**dict.fromkeys('n1 n2 n3 n4 n5'.split(), ('ondas', 27, 120)), **dict.fromkeys('luna'.split(), ('piedra', 44)), **dict.fromkeys('rama'.split(), ('ondas', 9, 90, -4))})
    d.bands(0, 1250, ['n1', 'n2', 'n1', 'n2', 'n3', 'n2', 'n3', 'n4', 'n3', 'n4', 'n5', 'n4'], 26, 1.2)
    mx, my = 740, 250
    for r, c in ((228, 'n3'), (205, 'n4'), (182, 'luna2')): d.add(circ(mx, my, r), c)
    d.add(circ(mx-12, my-8, 162), 'luna')
    for x, y, r in ((-80, -70, 30), (60, -100, 22), (90, 10, 34), (-20, -20, 20), (30, 90, 26), (-100, 40, 18), (120, -60, 14), (0, -130, 13)):
        d.add(circ(mx+x, my+y, r), 'luna2'); d.add(circ(mx+x+r*.15, my+y+r*.15, r*.6), 'luna3')
    for x, y, r in ((90, 90, 34), (230, 190, 24), (330, 70, 28), (70, 330, 26), (170, 470, 22), (900, 560, 26), (950, 80, 20), (860, 700, 20), (60, 640, 24), (440, 150, 18), (180, 730, 18), (930, 850, 24)):
        d.star(x, y, r, 'luna', 'luna2')
    br = Polygon(curve([(-20, 1040), (200, 1010), (480, 1030), (760, 1000), (1020, 960)], False)+[(1020, 1050), (760, 1085), (480, 1110), (200, 1085), (-20, 1130)]).buffer(0)
    for a, L in ((98, 190), (90, 215), (82, 190)): d.leaf(500+(90-a)*5, 940, a, L+40, 74, 'b2', 'b3', .9, .5)
    d.add(br, 'b2:rama')
    for i, c in enumerate(['b1', 'b3', 'b2', 'b1']):
        y = 1040+i*19; d.add(tube([(-20, y+20), (200, y-14), (480, y+4), (760, y-26), (1020, y-62)], 7), c+':rama', br)
    d.add(ell(200, 1048, 38, 20), 'b3'); d.add(ell(200, 1048, 24, 11), 'b1')
    d.add(ell(835, 1022, 34, 18, -8), 'b3'); d.add(ell(835, 1022, 20, 10, -8), 'b1')
    body = blob([(500, 330), (640, 380), (720, 560), (725, 760), (660, 950), (500, 1040), (340, 950), (275, 760), (280, 560), (360, 380)])
    d.add(body, 'b4'); d.scales(body.intersection(box(320, 540, 680, 1100)), 32, ['b5', 'crema', 'b5', 'b4'], .75, 'b3')
    for s in (-1, 1):
        for row, (y, n, L) in enumerate([(850, 4, 200), (760, 5, 190), (670, 5, 175), (590, 4, 160), (520, 3, 135)]):
            for i in range(n):
                x = 500+s*(238-i*(33)+(-row*3)); a = 90+s*(i*4-2)
                p, q = [('b1', 'b2'), ('b2', 'b3'), ('b1', 'b3')][(row+i) % 3]
                d.leaf(x, y-60+i*10, a, L, 56, p, q, .95, .5)
                d.add(petal(x, y-60+i*10+L*.62, a, L*.24, 20, .9, .6), 'b5' if row % 2 else 'b4')
        d.add(blob([(500+s*q[0], q[1]) for q in ((225, 470), (262, 540), (240, 600), (180, 585), (140, 520), (165, 465))]), 'b2')
        for i in range(3): d.leaf(500+s*(180+i*20), 465+i*18, 90+s*5, 95, 42, 'b3', 'b4', .9, .5)
    for s in (-1, 1):
        for i, (a, L) in enumerate([(-52, 215), (-62, 200), (-72, 170)]):
            d.leaf(500+s*60, 380, a if s > 0 else 180-a, L+30, 66, 'b1' if i != 1 else 'b2', 'b3', .9, .8)
    head = blob([(500, 262), (600, 270), (690, 330), (718, 430), (670, 530), (580, 580), (500, 600), (420, 580), (330, 530), (282, 430), (310, 330), (400, 270)])
    d.add(head, 'b3')
    for i in range(9):
        a = -90+(i-4)*15; d.leaf(500, 480, a, 235 if i % 2 else 218, 58, 'b2', 'b4', 2, .7)
    for s in (-1, 1):
        x, y = 500+s*98, 430
        d.add(circ(x, y, 124), 'b1')
        for j in range(20): d.add(sector(x, y, 114, j*18, j*18+18), ['b5', 'b4', 'crema', 'b3'][j % 4])
        d.add(circ(x, y, 82), 'b2')
        for j in range(16): d.add(petal(x, y, j*22.5, 78, 27, 1.8, .7), 'crema' if j % 2 else 'b5')
        for r, c in ((56, 'negro'), (49, 'naranja'), (39, 'luna2')): d.add(circ(x, y, r), c)
        for j in range(8): d.add(sector(x, y, 39, j*45, j*45+22), 'luna3')
        d.add(circ(x, y, 24), 'negro'); d.add(circ(x-8, y-9, 8), 'crema')
    d.leaf(500, 300, 90, 130, 62, 'b1', 'b2', .7, .8); d.leaf(500, 305, 90, 95, 30, 'b4', 'b5', .7, .8)
    d.leaf(500, 440, 90, 105, 50, 'luna3', 'naranja', .7, .8)
    for x in (430, 570):
        for i in (-1, 0, 1): d.leaf(x+i*26, 1000, 90+i*-6, 68, 28, 'luna3', 'naranja', .8, .5)
    R = d.R
    for x, y, a in ((60, 1060, -120), (110, 1050, -70), (160, 1110, 70), (60, 1120, 110), (250, 1100, 100), (330, 1110, 60), (700, 1090, 110), (780, 1080, 70), (870, 1050, 95), (930, 1040, 50), (900, 970, -60), (960, 970, -110), (830, 990, -100), (20, 1150, 60), (980, 1070, 100)):
        d.leaf(x, y, a, R.uniform(105, 135), 56, 'h1', 'h2', .85, .8); d.leaf(*polar(x, y, 15, a), a, 80, 24, 'h2', 'h3', .85, .8)
    for x, y in ((205, 1130), (232, 1150), (185, 1158), (735, 1120), (762, 1140), (725, 1152), (905, 1120), (930, 1142)):
        d.add(circ(x, y, 19), 'rojo'); d.add(circ(x-5, y-5, 6.5), 'crema')
    return d

def tortuga():
    d = Drawing('tortuga', 'Tortuga marina', 1000, 1250, dict(a1='#dff6f2', a2='#aee6e6', a3='#6fcbd8', a4='#3aa3c6', a5='#2273ab', a6='#1a4b85', v1='#1f4f3c', v2='#3b7d4d', v3='#79ad58', v4='#c0d47c', o1='#6a4421', o2='#a86f30', o3='#dba24a', o4='#f4d488', crema='#fff5dc',
        c1='#e4575c', c2='#f58f7c', c3='#f7b9b0', morado='#7d4aa1', lila='#bd93d8', blanco='#ffffff', negro='#1e2430', amarillo='#fbd43c', arena='#f0dcae'), 11, tex={**dict.fromkeys('a1 a2 a3 a4 a5 a6'.split(), ('ondas', 24, 110)), **dict.fromkeys('arena'.split(), ('piedra', 20))})
    R = d.R
    d.bands(0, 1250, ['a1', 'a2', 'a1', 'a2', 'a3', 'a2', 'a3', 'a4', 'a3', 'a4', 'a5', 'a4', 'a5', 'a6', 'a5', 'a6'], 20, 1.6)
    d.bands(1130, 1250, ['arena', 'o4', 'arena'], 12, 1.3)
    # algas y corales
    for x, h, c, e in ((60, 420, 'v1', 'v2'), (130, 300, 'v2', 'v3'), (945, 460, 'v1', 'v2'), (870, 320, 'v2', 'v3')):
        for i in range(int(h/42)):
            y = 1190-i*42; dx = 14*math.sin(i*.8)
            d.leaf(x+dx, y, -90-48, 88, 34, c, e, .9, .7); d.leaf(x+dx, y, -90+48, 88, 34, c, e, .9, .7)
    def coral(x, y, s, c, e):
        def br(x, y, a, L, w, k):
            q = polar(x, y, L, a); d.add(LineString([(x, y), q]).buffer(w), c if k % 2 else e)
            d.add(circ(*q, w*1.25), e if k % 2 else c)
            if k: [br(*q, a+o, L*.8, w*.82, k-1) for o in (-34, 30)]
        br(x, y, -92, s, s*.24, 3)
    coral(250, 1225, 72, 'c1', 'c2'); coral(745, 1225, 78, 'morado', 'lila'); coral(500, 1245, 56, 'c2', 'c3')
    for x, y, r, c in ((365, 1205, 40, 'o3'), (620, 1212, 36, 'c1'), (60, 1225, 36, 'amarillo'), (930, 1225, 34, 'c2')): d.star(x, y, r, c, 'crema' if c != 'o3' else 'o4', 5, .5, -80)
    # tortuga (vertical y luego girada)
    cx, cy = 500, 610; d.xf = [lambda g: affinity.rotate(g, 24, origin=(cx, cy))]
    def patch(g, n, cols, edge):
        d.add(g, edge); g2 = g.buffer(-8.5); x0, y0, x1, y1 = g.bounds; sd = []
        while len(sd) < n:
            p = (R.uniform(x0, x1), R.uniform(y0, y1))
            if g.contains(Point(p)) and all(math.dist(p, q) > math.sqrt(g.area/n)*.72 for q in sd): sd.append(p)
        for i, v in enumerate(voro(sd, g2)): d.add(v, cols[i % len(cols)])
    front = [(150, -150), (235, -235), (335, -270), (420, -225), (465, -130), (450, -40), (415, -100), (355, -150), (280, -140), (205, -80)]
    back = [(120, 190), (185, 235), (235, 320), (225, 385), (165, 380), (110, 320), (75, 250)]
    for s in (-1, 1):
        patch(blob([(cx+s*x, cy+y) for x, y in front]), 34, ['v2', 'v3', 'v4', 'v3', 'o3'], 'v1')
        patch(blob([(cx+s*x, cy+y) for x, y in back]), 14, ['v3', 'v2', 'v4'], 'v1')
    d.leaf(cx, cy+240, 90, 90, 36, 'v1', 'v3', .7)
    head = blob([(cx, cy-450), (cx+52, cy-425), (cx+72, cy-365), (cx+60, cy-300), (cx+55, cy-230), (cx-55, cy-230), (cx-60, cy-300), (cx-72, cy-365), (cx-52, cy-425)])
    patch(head, 17, ['v3', 'v4', 'v2', 'o4'], 'v1')
    for s in (-1, 1):
        d.add(ell(cx+s*51, cy-372, 17, 22, s*-15), 'crema'); d.add(circ(cx+s*54, cy-374, 11), 'negro')
    d.add(ell(cx, cy, 236, 292), 'v1')
    O, I = ell(cx, cy, 228, 284), ell(cx, cy, 182, 236)
    for j in range(26): d.add(sector(cx, cy, 400, j*360/26, (j+1)*360/26), ['o3', 'o2', 'o4'][j % 3] if j < 25 else 'o2', O)
    d.add(I.buffer(4), 'o1')
    sd = [(cx, cy+y) for y in (-190, -95, 0, 95, 190)]+[(cx+s*x, cy+y) for s in (-1, 1) for x, y in ((118, -145), (128, -48), (128, 48), (118, 145))]
    for v in voro(sd, I):
        v = v.buffer(-3); c = v.centroid
        for j in range(6): d.add(sector(c.x, c.y, 200, j*60, j*60+60), 'v2' if j % 2 else 'v1', v)
        for f, k in ((.74, 'v3'), (.52, 'o3'), (.3, 'o4')): d.add(affinity.scale(v, f, f, origin=c), k)
    d.xf = None
    for x, y, L, a, b, f in ((150, 130, 130, 10, ['amarillo', 'blanco', 'amarillo', 'negro', 'amarillo'], ['o3', 'amarillo']), (505, 165, 95, -8, ['c1', 'c3', 'c1', 'c3', 'c2'], ['c2', 'c1']),
        (140, 890, 125, -12, ['morado', 'lila', 'morado', 'amarillo'], ['amarillo', 'lila']), (830, 930, 130, 188, ['c2', 'blanco', 'c1', 'blanco', 'c2'], ['c1', 'c2']), (490, 1090, 100, 5, ['a6', 'a2', 'a6', 'amarillo'], ['amarillo', 'a4']), (880, 90, 95, 170, ['c1', 'c3', 'c1', 'c3'], ['c2', 'c1']), (75, 420, 90, 14, ['amarillo', 'blanco', 'amarillo', 'negro'], ['o3', 'amarillo'])):
        if 90 < a < 270:
            d.xf = [lambda g, x=x: mirror(g, x)]; d.fish(x, y, L, a-180, b, f)
        else: d.fish(x, y, L, a, b, f)
        d.xf = None
    for x, y, r in ((390, 90, 22), (425, 50, 13), (360, 140, 12), (930, 230, 20), (960, 190, 12), (60, 260, 18), (90, 225, 11), (700, 1020, 20), (725, 980, 12), (290, 1010, 18), (310, 970, 11), (930, 620, 16)):
        d.add(circ(x, y, r), 'blanco'); d.add(circ(x+r*.15, y+r*.15, r*.68), 'a2')
    return d

def globos():
    d = Drawing('globos', 'Globos sobre el valle', 1000, 1250, dict(s1='#fff2cf', s2='#ffdcab', s3='#ffc09a', s4='#f7a08f', s5='#d98aa4', s6='#a583b8', s7='#7d7fc0', blanco='#ffffff', nube='#f4e3ec', m1='#4b5590', m2='#7580b5', m3='#a9b0d6', v1='#24604b', v2='#3f8a57', v3='#7cb460', v4='#bcd36d', v5='#ecdf84',
        rojo='#d93a3a', naranja='#f08a2b', amarillo='#fbcf3f', azul='#2b62bd', cel='#74bdea', turq='#1f9a97', morado='#6d3c98', rosa='#ef79a3', marron='#8a5530', ocre='#c98f4f'), 13, tex={**dict.fromkeys('s1 s2 s3 s4 s5 s6 s7'.split(), ('ondas', 24, 130)), **dict.fromkeys('v1 v2 v3 v4 v5'.split(), ('hojas', 14)), **dict.fromkeys('m1 m2 m3'.split(), ('piedra', 34)), **dict.fromkeys('azul:l cel:l'.split(), ('ondas', 10, 60))})
    d.bands(0, 900, ['s7', 's6', 's7', 's6', 's5', 's6', 's5', 's4', 's5', 's4', 's3', 's4', 's3', 's2', 's3', 's2', 's1'], 20, 1.3)
    sx, sy = 610, 800
    for j in range(24): d.add(sector(sx, sy, 210, j*15, j*15+7.5), 's1')
    for r, c in ((115, 's2'), (92, 'naranja'), (74, 'amarillo')): d.add(circ(sx, sy, r), c)
    def cloud(x, y, k):
        o = [(-95, 8, 34), (-50, -14, 48), (6, -30, 60), (62, -8, 46), (105, 12, 30)]
        base = box(x-120*k, y-90*k, x+140*k, y+30*k)
        d.add(unary_union([circ(x+a*k, y+b*k, r*k) for a, b, r in o]), 'blanco', base)
        d.add(unary_union([circ(x+a*k+10*k, y+b*k+22*k, r*k*.72) for a, b, r in o]), 'nube', base)
        d.add(unary_union([circ(x+a*k+14*k, y+b*k+34*k, r*k*.5) for a, b, r in o]), 'm3', base)
    for q in ((130, 90, 1), (880, 390, .85), (150, 560, .9), (520, 60, .7), (880, 60, .6), (400, 640, .6)): cloud(*q)
    def mount(x, y, w, h, a, b, c):
        t = (x, y-h); rid = [t, (x+w*.05, y-h*.72), (x-w*.06, y-h*.45), (x+w*.07, y-h*.2), (x, y)]
        d.add(poly((x-w/2, y), t, (x+w/2, y)), a); d.add(poly(*rid, (x+w/2, y)), b)
        d.add(poly((x+w*.05, y-h*.72), (x+w*.2, y-h*.3), (x+w*.1, y), (x-w*.02, y-h*.45)), c)
        d.add(poly((x-w*.2, y-h*.6), (x-w*.32, y), (x-w*.14, y), (x-w*.1, y-h*.35)), c)
        n = lambda q: (x+q*w, 0)
        d.add(poly(t, (x-w*.15, y-h*.7), (x-w*.08, y-h*.76), (x-w*.03, y-h*.66), (x+w*.05, y-h*.72)), 'blanco')
        d.add(poly(t, (x+w*.05, y-h*.72), (x+w*.09, y-h*.77), (x+w*.14, y-h*.72)), 'nube')
    for q in ((90, 930, 430, 260), (930, 940, 460, 300), (330, 940, 360, 190), (680, 940, 330, 150)): mount(*q, 'm2', 'm1', 'm3')
    d.bands(900, 1250, ['v1', 'v2', 'v1', 'v3', 'v2', 'v4', 'v5', 'v3'], 22, 1.1)
    # campos de cultivo
    for (x, y, a, n, cs) in ((250, 1130, -14, 9, ['v4', 'v2', 'v5']), (780, 1120, 12, 9, ['v5', 'v3', 'ocre']), (500, 1230, 3, 8, ['v3', 'v1', 'v4'])):
        E = ell(x, y, 235, 72, a)
        for i in range(n):
            x0 = x-240+480*i/n; d.add(poly((x0+90, y-110), (x0+480/n+70, y-110), (x0+480/n-30, y+110), (x0-30, y+110)), cs[i % 3], E)
    lake = blob([(430, 1010), (560, 985), (690, 1010), (650, 1050), (520, 1062), (440, 1045)]); d.add(lake, 'azul'); d.add(affinity.scale(lake, .75, .65), 'cel'); d.add(affinity.scale(lake, .4, .35), 's1')
    def house(x, y, s, c):
        d.add(box(x, y-s*.7, x+s, y), c); d.add(poly((x-s*.14, y-s*.66), (x+s*.2, y-s*1.2), (x+s*.8, y-s*1.2), (x+s*1.14, y-s*.66)), 'rojo')
        d.add(box(x+s*.4, y-s*.42, x+s*.62, y), 'marron'); d.add(box(x+s*.12, y-s*.5, x+s*.3, y-s*.25), 'cel'); d.add(box(x+s*.72, y-s*.5, x+s*.9, y-s*.25), 'cel')
    for q in ((330, 1030, 46, 'blanco'), (390, 1045, 40, 's2'), (720, 1035, 48, 'blanco'), (100, 1050, 42, 's2')): house(*q)
    for x, y, h in ((40, 1060, 90), (70, 1075, 70), (290, 1045, 74), (460, 1000, 50), (690, 1000, 54), (800, 1040, 84), (840, 1050, 66), (940, 1050, 100), (975, 1070, 76), (30, 1245, 120), (90, 1250, 92), (950, 1250, 130), (890, 1250, 96)):
        d.add(box(x-4, y-h*.25, x+4, y), 'marron'); d.leaf(x, y-h*.12, -90, h, h*.42, 'v1', 'v2', .62, .7)
    def balloon(x, y, r, cols, style):
        y0 = y+r*1.42; H = r*2.45; n = 8; edge = [math.sin(math.pi*(i/n-.5)) for i in range(n+1)]
        g = lambda i, t0, t1, c: d.add(petal(x, y0, -90, H, r*2, 1.35, .62, edge[i], edge[i+1], t0, t1, 14), c)
        ts = [0, .16, .3, .44, .58, .72, .86, 1]
        for i in range(n):
            for k in range(7):
                if style == 0: c = cols[i % len(cols)] if k not in (2, 4) else cols[(i+1) % len(cols)]
                elif style == 1: c = cols[(i+k) % len(cols)]
                else: c = cols[k % len(cols)] if i % 2 else cols[(k+1) % len(cols)]
                g(i, ts[k], ts[k+1], c)
        b = r*.27
        d.add(box(x-b*.6, y0-r*.22, x+b*.6, y0+r*.02), cols[0])
        for q in (-1, 1): d.ink([(x+q*b*.55, y0), (x+q*b*.9, y0+r*.34)], 2, False)
        by = y0+r*.3
        for i in range(4):
            for j in range(2): d.add(box(x-b+i*b/2, by+j*b*.6, x-b+(i+1)*b/2, by+(j+1)*b*.6), 'marron' if (i+j) % 2 else 'ocre')
        d.add(box(x-b*1.12, by-b*.2, x+b*1.12, by+b*.12), 'marron')
    balloon(330, 290, 190, ['rojo', 'amarillo', 'naranja', 'blanco'], 1)
    balloon(745, 235, 140, ['azul', 'cel', 'blanco'], 0)
    balloon(800, 610, 92, ['morado', 'rosa', 'amarillo'], 2)
    balloon(110, 760, 74, ['turq', 'blanco', 'amarillo'], 0)
    balloon(560, 560, 78, ['rosa', 'blanco', 'rojo'], 1)
    for x, y in ((520, 330), (560, 350), (500, 370), (930, 480), (60, 400), (95, 420)): d.ink([(x-15, y-7), (x-6, y-9), (x, y), (x+6, y-9), (x+15, y-7)], 2.5)
    return d

SCENES = [mandala, pavo, buho, tortuga, globos]
