from kit import *

def ramo():
    d = Drawing('ramo', 'Ramo de flores', 1000, 1250, dict(p1='#f6ead9', p2='#eed7bd', p3='#d9b996', v1='#235642', v2='#3a8058', v3='#78ad63', v4='#bcd27f', rojo='#cf3440', coral='#f0705a', mel='#f9a887', rosa='#f08fb4', fucsia='#c53579', palido='#fbd3de', morado='#69409a', lila='#a98ad0', lav='#d5c4ec',
        amarillo='#fbcb3c', naranja='#f0922f', crema='#fff7df', marron='#6e4326', azul='#27549f', cel='#7db7e2', cla='#dcecf5', mesa='#b8574a'), 21, tex={**dict.fromkeys('p1 p2'.split(), ('ondas', 26, 120, 90)), **dict.fromkeys('mesa'.split(), ('rombos', 16))})
    for i in range(12):
        x = i*1000/12; d.add(box(x, 0, x+1000/12, 960), 'p1' if i % 2 else 'p2')
        for y in range(5):
            yy = 60+y*190+(95 if i % 2 else 0); d.leaf(x+42, yy+34, -90, 68, 30, 'p3', 'p2' if i % 2 else 'p1', 1, .8)
    d.add(box(0, 930, 1000, 1250), 'mesa')
    for i in range(5):
        for j in range(12):
            y0, y1 = 945+i*i*7+i*36, 945+(i+1)**2*7+(i+1)*36; f = lambda j, y: 500+(j-6)*(70+(y-930)*.16)*1.25
            d.add(poly((f(j, y0), y0), (f(j+1, y0), y0), (f(j+1, y1), y1), (f(j, y1), y1)), ['crema', 'mesa', 'mel'][(i+j) % 2+(i % 2)*((i+j) % 2)])
    d.add(ell(500, 1160, 215, 42), 'marron')
    for a in range(-170, 0, 11): # follaje exterior
        L = 440+40*(a % 3); x, y = polar(500, 560, L*.62, a); d.leaf(x, y, a, 175, 74, 'v1', 'v2', .8, .8); d.leaf(*polar(x, y, 20, a), a, 120, 30, 'v2', 'v3', .8, .8)
    for a in (-15, 5, 20, 160, 175, 195): x, y = polar(500, 640, 260, a); d.leaf(x, y, a, 170, 78, 'v2', 'v4', .8, .8)
    for a, L in ((-112, 545), (-68, 545), (-90, 600), (-140, 500), (-40, 500)):
        for i in range(9):
            t = polar(500, 640, L-i*24, a)
            for s in (-1, 1): d.add(petal(*t, a+s*42, 42, 26, .9, .6), 'morado' if (i+s) % 3 else 'lila')
    # jarrón
    prof = [(62, 700), (88, 735), (70, 775), (112, 830), (155, 910), (160, 985), (135, 1070), (98, 1130), (108, 1165)]
    r = curve(prof, False); vase = Polygon([(500+x, y) for x, y in r]+[(500-x, y) for x, y in reversed(r)]).buffer(0)
    d.add(vase, 'cla'); d.add(box(300, 690, 700, 748), 'azul', vase); d.add(box(300, 760, 700, 786), 'cel', vase)
    for i in range(11): d.leaf(330+i*34, 850, -90, 62, 34, 'azul', 'cel', .9, .6) if 380 < 330+i*34 < 620 else None
    d.add(box(300, 850, 700, 872), 'azul', vase)
    for i in range(12): d.add(poly((320+i*32, 880), (352+i*32, 880), (336+i*32, 912)), 'cel' if i % 2 else 'azul', vase)
    d.add(box(300, 918, 700, 926), 'cel', vase)
    for x in (400, 500, 600): d.daisy(x, 985, 48, 8, ['azul', 'cel'], ['amarillo', 'naranja'])
    for x in (450, 550): d.star(x, 985, 20, 'azul', 'cel', 4, .4)
    d.add(box(300, 1045, 700, 1062), 'cel', vase)
    for i in range(14): d.add(circ(318+i*28, 1080, 14), 'azul' if i % 2 else 'cel', vase)
    d.add(box(300, 1098, 700, 1175), 'azul', vase); d.add(box(300, 1128, 700, 1142), 'cel', vase)
    # flores de atrás hacia delante
    d.tulip(265, 335, 78, -112, 'coral', 'rojo', 'mel'); d.tulip(735, 335, 78, -68, 'amarillo', 'naranja', 'crema'); d.tulip(405, 215, 74, -98, 'rosa', 'fucsia', 'palido'); d.tulip(600, 210, 74, -82, 'coral', 'rojo', 'mel')
    d.sunflower(500, 300, 120, 'amarillo', 'naranja', 'marron', 'naranja', 'crema')
    d.dahlia(215, 505, 112, 4, 12, ['fucsia', 'rosa', 'palido'], 'amarillo'); d.dahlia(785, 505, 112, 4, 12, ['rojo', 'coral', 'mel'], 'amarillo')
    for a in (100, 150, 30, 80): d.leaf(500, 560, a, 230, 80, 'v1', 'v3')
    d.daisy(335, 390, 84, 13, ['crema', 'cla'], ['naranja', 'amarillo']); d.daisy(668, 390, 84, 13, ['crema', 'cla'], ['naranja', 'amarillo'])
    d.rose(180, 665, 82, ['mel', 'coral', 'crema']); d.rose(822, 660, 82, ['palido', 'rosa', 'fucsia'])
    d.sunflower(330, 670, 112, 'amarillo', 'naranja', 'marron', 'naranja', 'crema'); d.dahlia(665, 680, 112, 4, 12, ['morado', 'lila', 'lav'], 'amarillo')
    d.dahlia(500, 505, 130, 5, 14, ['rojo', 'fucsia', 'rosa', 'coral', 'palido'], 'amarillo')
    d.daisy(500, 690, 78, 12, ['cla', 'crema'], ['naranja', 'amarillo'])
    d.daisy(425, 585, 42, 8, ['lav', 'lila'], ['amarillo']); d.daisy(585, 600, 42, 8, ['lav', 'lila'], ['amarillo']); d.daisy(255, 600, 40, 8, ['cel', 'azul'], ['amarillo']); d.daisy(750, 610, 40, 8, ['cel', 'azul'], ['amarillo'])
    d.leaf(265, 1120, 160, 95, 38, 'v1', 'v3'); d.rose(300, 1130, 44, ['palido', 'rosa', 'fucsia']); d.leaf(745, 1185, 20, 90, 36, 'v1', 'v3'); d.rose(715, 1190, 40, ['mel', 'coral', 'crema'])
    return d

def pueblo():
    d = Drawing('pueblo', 'Pueblo junto al mar', 1000, 1250, dict(c1='#cfe9f4', c2='#a4d3ea', c3='#79b7dc', sol='#fcd34f', nar='#f3a03c', blanco='#ffffff', nube='#e6eef5', w1='#fdf1d8', w2='#f8d9a5', w3='#f3b98a', w4='#ef9191', w5='#f7e08a', w6='#bfe0cd', w7='#c9c2e6', tej='#c8553a', tej2='#a43f2f', tej3='#e58a5c',
        azul='#255d9e', verde='#2f7a5b', verde2='#86b35c', marron='#734a2e', vid='#3d5a80', m1='#0f5d86', m2='#1f86ab', m3='#52b3c9', m4='#a5dfe0', piedra='#b9ab98', piedra2='#8f8273', rojo='#d3343f', rosa='#e8649a'), 31, tex={**dict.fromkeys('c1 c2 c3'.split(), ('ondas', 22, 120)), **dict.fromkeys('verde verde2'.split(), ('hojas', 14)), **dict.fromkeys('m1 m2 m3 m4'.split(), ('ondas', 9, 60)), **dict.fromkeys('w1 w2 w3 w4 w5 w6 w7 blanco'.split(), ('ladrillo', 44, 17))})
    R = d.R
    d.bands(0, 620, ['c3', 'c2', 'c3', 'c2', 'c1', 'c2', 'c1', 'w1'], 14)
    for j in range(20): d.add(sector(810, 130, 122, j*18, j*18+9), 'w5')
    d.add(circ(810, 130, 74), 'nar'); d.add(circ(810, 130, 60), 'sol')
    for x, y, k in ((170, 110, 1), (560, 60, .7), (930, 270, .7)):
        b = box(0, 0, 1000, y+24*k)
        for dy, sc, c in ((0, 1, 'blanco'), (18, .74, 'nube')): d.add(unary_union([circ(x+a*k, y+(e+dy)*k, r*k*sc) for a, e, r in ((-80, 6, 34), (-35, -16, 46), (22, -26, 54), (76, 0, 38))]), c, b)
    for pts, c in (([(0, 430), (150, 330), (330, 400), (520, 300), (700, 380), (860, 320), (1000, 390)], 'verde2:h'), ([(0, 480), (200, 400), (420, 460), (650, 380), (850, 440), (1000, 400)], 'verde:h')):
        d.add(Polygon(curve(pts, False)+[(1000, 900), (0, 900)]).buffer(0), c)
    def cyp(x, y, h): d.add(box(x-4, y-10, x+4, y+20), 'marron'); d.leaf(x, y, -90, h, h*.26, 'verde', 'verde2', .7, .6)
    def win(x, y, w, h, sh, pot=False, arch=False):
        d.add(box(x-w*.62-w*.5, y, x-w*.5, y+h), sh); d.add(box(x+w*.5, y, x+w*.5+w*.62, y+h), sh)
        g = box(x-w/2, y, x+w/2, y+h)
        if arch: g = g.union(ell(x, y, w/2, w/2))
        d.add(g, 'vid'); d.add(box(x-w*.36, y+h*.12, x-w*.04, y+h*.46), 'c1'); d.add(box(x+w*.04, y+h*.54, x+w*.36, y+h*.88), 'c1')
        if pot:
            for i in range(3): d.add(circ(x+(i-1)*w*.5, y+h*.93, w*.27), 'rojo' if i % 2 else 'rosa')
            d.add(box(x-w*.8, y+h, x+w*.8, y+h*1.22), 'tej3')
    def house(x, y, w, h, c, sh, cols, rows, roof='tej', door=True, balc=False):
        """y = suelo"""
        t = y-h; d.add(box(x, t, x+w, y), c)
        if roof == 'gable':
            d.add(poly((x-8, t+4), (x+w/2, t-w*.36), (x+w+8, t+4)), 'tej'); d.add(poly((x+w*.12, t+4), (x+w/2, t-w*.24), (x+w*.88, t+4)), c); d.add(circ(x+w/2, t-w*.08, w*.07), 'vid')
        elif roof == 'flat':
            d.add(box(x-5, t-12, x+w+5, t+4), 'piedra'); 
            for i in range(int(w/26)): d.add(box(x+6+i*26, t-30, x+20+i*26, t-10), 'piedra2')
        else:
            n = max(4, round(w/20)); s = (w+16)/n
            for i in range(n): d.add(poly((x-8+i*s+ (w/2-i*s)*.12, t-34), (x-8+(i+1)*s+(w/2-(i+1)*s)*.12, t-34), (x-8+(i+1)*s, t+3), (x-8+i*s, t+3)), ('tej', 'tej3', 'tej2')[i % 3])
        dh = 66 if door else 0; cw = w/cols; rh = (h-dh-14)/rows; ww = min(cw*.38, 30); hh = min(rh*.58, 48)
        for r in range(rows):
            for k in range(cols): win(x+cw*(k+.5), t+16+r*rh+rh*.12, ww, hh, sh, pot=(r+k) % 2 == 0)
        if door:
            q = x+w*(.5 if cols % 2 else .28); d.add(box(q-19, y-58, q+19, y).union(circ(q, y-58, 19)), 'marron'); d.add(box(q-12, y-52, q-2, y-8), sh); d.add(box(q+2, y-52, q+12, y-8), sh)
            if w > 110: win(x+w*.76, y-56, 26, 30, sh)
    d.add(box(0, 760, 1000, 1020), 'piedra')
    for x, y, h in ((40, 540, 130), (75, 550, 100), (930, 520, 140), (965, 540, 110), (300, 470, 90), (690, 450, 90)): cyp(x, y, h)
    # iglesia
    d.add(box(425, 330, 575, 620), 'w1'); d.add(Polygon([polar(500, 330, 82, a) for a in range(180, 361, 10)]), 'azul')
    for i in range(5): d.add(sector(500, 330, 82, 180+i*36+9, 180+i*36+27), 'c3')
    d.add(box(412, 322, 588, 342), 'piedra'); d.add(box(488, 218, 512, 252), 'blanco'); d.ink([(500, 218), (500, 188)], 4, False); d.ink([(489, 200), (511, 200)], 4, False)
    d.add(circ(500, 400, 27), 'vid')
    for i in range(6): d.add(sector(500, 400, 22, i*60, i*60+60), 'sol' if i % 2 else 'rojo')
    d.add(box(335, 250, 412, 620), 'w2'); d.add(poly((325, 252), (373, 172), (422, 252)), 'tej'); d.add(poly((373, 172), (422, 252), (373, 252)), 'tej2')
    for y in (285, 370): d.add(box(354, y, 393, y+42).union(circ(373.5, y, 19.5)), 'vid')
    d.add(petal(373, 288, 90, 40, 34, 1.6, .6), 'sol')
    d.add(circ(373, 450, 24), 'blanco'); d.add(circ(373, 450, 17), 'w5'); d.ink([(373, 450), (373, 437)], 3, False); d.ink([(373, 450), (382, 454)], 3, False)
    # filas de casas
    for a in ((110, 600, 120, 150, 'w4', 'verde', 2, 2, 'tej', False), (225, 610, 105, 185, 'w5', 'azul', 2, 2, 'gable', False), (590, 610, 110, 205, 'w6', 'rojo', 2, 3, 'tej', False), (700, 600, 120, 170, 'w3', 'azul', 2, 2, 'gable', False), (822, 610, 105, 200, 'w7', 'verde', 2, 3, 'flat', False)): house(*a)
    for a in ((-20, 780, 130, 235, 'w3', 'azul', 2, 3, 'flat', False), (112, 780, 128, 200, 'blanco', 'azul', 2, 2, 'tej', False), (242, 780, 118, 240, 'w7', 'marron', 2, 3, 'tej', False), (362, 780, 130, 190, 'w2', 'verde', 2, 2, 'gable', False), (494, 780, 122, 235, 'w4', 'blanco', 2, 3, 'tej', False), (618, 780, 118, 195, 'w1', 'rojo', 2, 2, 'flat', False), (738, 780, 130, 225, 'w5', 'verde', 2, 3, 'tej', False), (870, 780, 140, 200, 'w6', 'azul', 2, 2, 'gable', False)): house(*a)
    for a in ((10, 960, 150, 240, 'w5', 'verde', 2, 2, 'tej'), (164, 960, 132, 215, 'w4', 'azul', 2, 2, 'gable'), (300, 960, 160, 250, 'w6', 'tej2', 3, 2, 'tej'), (464, 960, 134, 205, 'w1', 'azul', 2, 2, 'flat'), (602, 960, 150, 255, 'w3', 'verde', 2, 2, 'tej'), (756, 960, 120, 210, 'blanco', 'rojo', 2, 2, 'gable'), (880, 960, 130, 245, 'w7', 'azul', 2, 2, 'tej')): house(*a)
    # muelle y mar
    d.add(box(0, 955, 1000, 1020), 'piedra')
    for r in range(3):
        for i in range(17): d.add(box(i*62-(31 if r % 2 else 0), 962+r*20, i*62+62-(31 if r % 2 else 0), 982+r*20), ['piedra', 'piedra2', 'w1'][(i*2+r) % 3])
    d.bands(1012, 1250, ['m4', 'm3', 'm4', 'm3', 'm2', 'm3', 'm2', 'm1', 'm2', 'm1'], 7, 4)
    for i, c in enumerate(['w5', 'w4', 'w6', 'w1', 'w3', 'blanco', 'w7']):
        for k in range(3): d.add(ell(85+i*142+R.uniform(-14, 14), 1040+k*24, 44-k*10, 6.5), c)
    def boat(x, y, s, c, c2, sail):
        if sail:
            d.add(box(x-3, y-150*s, x+3, y), 'marron'); d.add(Polygon(curve([(x+6, y-145*s), (x+60*s, y-70*s), (x+78*s, y-14*s)], False)+[(x+6, y-14*s)]), 'blanco')
            for i in range(2): d.add(box(x+6, y-(56+i*46)*s, x+90*s, y-(36+i*46)*s), c, Polygon(curve([(x+6, y-145*s), (x+60*s, y-70*s), (x+78*s, y-14*s)], False)+[(x+6, y-14*s)]))
            d.add(poly((x-6, y-130*s), (x-6, y-14*s), (x-62*s, y-14*s)), c2)
        else:
            d.add(box(x-26*s, y-48*s, x+30*s, y), 'blanco'); d.add(box(x-34*s, y-58*s, x+38*s, y-46*s), c2)
            for q in (-18, 6): d.add(box(x+q*s, y-38*s, x+(q+16)*s, y-18*s), 'vid')
        h = Polygon(curve([(x-96*s, y-10*s), (x-60*s, y-4*s), (x+50*s, y-4*s), (x+104*s, y-18*s)], False)+curve([(x+78*s, y+34*s), (x, y+42*s), (x-72*s, y+34*s)], False)).buffer(0)
        d.add(h, c); d.add(box(x-200, y+4*s, x+200, y+15*s), c2, h); d.add(box(x-200, y+27*s, x+200, y+60*s), 'marron', h)
        for q in (-1, 0, 1): d.add(ell(x+q*62*s, y+48*s, 26*s, 6), 'm4')
    boat(210, 1110, 1.05, 'rojo', 'sol', True); boat(520, 1100, .9, 'azul', 'nar', False); boat(800, 1135, 1.15, 'verde', 'blanco', True); boat(430, 1195, .9, 'nar', 'blanco', False)
    for x, y in ((640, 190), (690, 215), (270, 220), (120, 260)): d.ink([(x-16, y-8), (x-6, y-10), (x, y), (x+6, y-10), (x+16, y-8)], 2.5)
    return d

def gato():
    d = Drawing('gato', 'Gato en la ventana', 1000, 1250, dict(c1='#d9eefa', c2='#aed7f0', c3='#84bbe3', sol='#fbd35a', blanco='#ffffff', nube='#e7edf5', m1='#7f9fbe', v1='#2c6247', v2='#4f8f56', v3='#8dbd62', v4='#c8da83', mad1='#7a4a2c', mad2='#a9713f', mad3='#d3a064', t1='#b83c4b', t2='#de6b6b', t3='#f3a79a', crema='#fff3dc',
        g1='#c96a22', g2='#ec9a3f', g3='#f8c57c', ojo='#6fae4a', negro='#241d22', rosa='#ee8fa2', azul='#2f5c9c', cel='#7fa9d8', morado='#70478f', lila='#b594cf', pared='#e9dcc7', pared2='#d9c5a6', maceta='#c5583a', mac2='#e58960'), 41, tex={**dict.fromkeys('c1 c2 c3'.split(), ('ondas', 22, 110)), **dict.fromkeys('v1 v2 v3 v4 m1'.split(), ('hojas', 17)), **dict.fromkeys('mad1 mad2 mad3'.split(), ('ondas', 11, 120)), **dict.fromkeys('t1 t2 t3'.split(), ('ondas', 15, 110, 88)), **dict.fromkeys('g1 g2 g3'.split(), ('ondas', 15, 46, 80)), **dict.fromkeys('pared pared2'.split(), ('zigzag', 22, 14))})
    R = d.R
    for i in range(10): d.add(box(i*100, 0, i*100+100, 1250), 'pared' if i % 2 else 'pared2')
    d.add(box(95, 60, 905, 900), 'mad1'); d.add(box(108, 72, 892, 890), 'mad3'); v = box(135, 98, 865, 880)
    d.bands(98, 600, ['c3', 'c2', 'c3', 'c2', 'c1', 'c2', 'c1'], 12, 1.4, clip=v)
    d.add(circ(300, 230, 62), 'crema'); d.add(circ(300, 230, 46), 'sol')
    for x, y, k in ((700, 190, .9), (420, 330, .7), (780, 370, .6)):
        for dy, sc, c in ((0, 1, 'blanco'), (18, .74, 'nube')): d.add(unary_union([circ(x+a*k, y+(e+dy)*k, r*k*sc) for a, e, r in ((-80, 6, 34), (-35, -16, 46), (22, -26, 54), (76, 0, 38))]), c, box(0, 0, 1000, y+24*k).intersection(v))
    for pts, c in (([(100, 470), (260, 390), (420, 470), (620, 370), (800, 460), (900, 430)], 'm1'), ([(100, 540), (280, 480), (500, 550), (720, 470), (900, 530)], 'v1'), ([(100, 610), (300, 560), (560, 620), (900, 560)], 'v2'), ([(100, 690), (400, 630), (650, 690), (900, 640)], 'v3'), ([(100, 760), (350, 720), (700, 770), (900, 720)], 'v4')):
        d.add(Polygon(curve(pts, False)+[(900, 900), (100, 900)]).buffer(0), c, v)
    for x, y, h in ((190, 620, 90), (225, 640, 70), (790, 600, 100), (750, 620, 74), (680, 610, 60)): d.add(box(x-4, y-8, x+4, y+14), 'mad1'); d.leaf(x, y, -90, h, h*.5, 'v1', 'v2', .75, .6)
    for i in range(18): x, y = R.uniform(150, 850), R.uniform(690, 860); d.daisy(x, y, 15, 5, [R.choice(['t2', 'blanco', 'lila', 'sol'])], ['g1'])
    for g in (box(486, 90, 514, 890), box(130, 440, 870, 462)): d.add(g, 'mad3')
    # cortinas
    d.add(box(40, 40, 960, 62), 'mad2'); d.add(circ(34, 51, 22), 'mad1'); d.add(circ(966, 51, 22), 'mad1')
    for s in (0, 1):
        old = d.xf; d.xf = [lambda g: mirror(g, 500)] if s else None
        for i in range(6):
            x0, x1 = 55+i*36, 91+i*36; f = lambda x, t: 60+(x-55)*(1-.78*t)+0
            pts = lambda x: [(x, 56), (x-(x-55)*.12, 250), (f(x, .6), 450), (62+(x-55)*.28, 600)]
            d.add(Polygon(curve(pts(x0), False)+curve(pts(x1), False)[::-1]).buffer(0), ['t1', 't2', 't3'][i % 3])
            lo = lambda x: [(62+(x-55)*.28, 600), (50+(x-55)*.5, 760), (45+(x-55)*.62, 960)]
            d.add(Polygon(curve(lo(x0), False)+curve(lo(x1), False)[::-1]).buffer(0), ['t2', 't1', 't3'][i % 3])
            for k in range(3): d.add(circ(x0+18-(x0-40)*.1*k, 120+k*85+(i % 2)*40, 10), 'crema')
        d.add(blob([(48, 580), (90, 588), (132, 584), (134, 612), (90, 620), (48, 616)]), 'sol')
        d.xf = old
    # alféizar
    d.add(box(30, 880, 970, 912), 'mad3'); d.add(box(30, 906, 970, 940), 'mad2'); d.add(box(60, 940, 940, 960), 'mad1')
    d.bands(960, 1250, ['mad2', 'mad3', 'mad2', 'mad1'], 0)
    # banco con colcha de retales
    q = blob([(60, 1010), (250, 985), (500, 992), (750, 985), (940, 1010), (960, 1130), (945, 1260), (55, 1260), (40, 1130)], 8)
    d.add(q, 'crema')
    pal = [('azul', 'cel'), ('morado', 'lila'), ('t1', 't3'), ('v1', 'v3'), ('g1', 'sol')]
    for r in range(3):
        for c in range(10):
            x, y = 42+c*92, 984+r*90; a, b = pal[(c*2+r*3) % 5]; k = (c+r) % 4; B = box(x, y, x+92, y+90)
            d.add(B, 'crema' if k != 2 else a, q)
            if k == 0: [d.add(poly((x+46, y+45), *z), a if i % 2 else b, q) for i, z in enumerate([((x, y), (x+92, y)), ((x+92, y), (x+92, y+90)), ((x+92, y+90), (x, y+90)), ((x, y+90), (x, y))])]
            elif k == 1:
                d.add(poly((x+46, y+6), (x+86, y+45), (x+46, y+84), (x+6, y+45)), a, q); d.add(poly((x+46, y+24), (x+68, y+45), (x+46, y+66), (x+24, y+45)), b, q)
            elif k == 2: [d.add(box(x+i*31, y+j*30, x+i*31+31, y+j*30+30), b if (i+j) % 2 else a, q) for i in range(3) for j in range(3)]
            else:
                for i in range(6): d.add(petal(x+46, y+45, i*60+30, 40, 26, 1.2, .6), a if i % 2 else b, q)
                d.add(circ(x+46, y+45, 9), 'sol', q)
    # macetas
    def pot(x, y, w, c, c2):
        d.add(poly((x-w*.42, y-w*.8), (x+w*.42, y-w*.8), (x+w*.32, y), (x-w*.32, y)), c); d.add(box(x-w*.36, y-w*.5, x+w*.36, y-w*.3), c2); d.add(box(x-w*.5, y-w*.95, x+w*.5, y-w*.72), c2)
    for a in (-160, -140, -120, -105, -90, -75, -60, -40, -20): d.leaf(205, 795, a, 135+(a % 3)*14, 40, 'v1', 'v3', .8, .8)
    for x, y in ((130, 700), (180, 655), (240, 660), (285, 710), (205, 730)): d.daisy(x, y, 32, 7, ['t2', 't1'], ['sol'])
    pot(205, 890, 110, 'maceta', 'mac2')
    for a in range(-165, -10, 14): d.leaf(800, 800, a, 150 if a % 4 else 175, 30, 'v2', 'v4', .7, .8)
    d.dahlia(765, 670, 40, 2, 8, ['morado', 'lila'], 'sol'); d.dahlia(840, 680, 40, 2, 8, ['morado', 'lila'], 'sol'); d.dahlia(803, 615, 38, 2, 8, ['morado', 'lila'], 'sol')
    pot(800, 890, 112, 'azul', 'cel')
    # gato
    X = 500
    tail = [(640, 1035), (740, 1060), (800, 1010), (790, 930), (740, 900), (725, 860)]
    T = tube(tail, 30); d.add(T, 'g2'); cv = LineString(curve(tail, False))
    for i in range(8): p = cv.interpolate((i+.6)/8, True); q2 = cv.interpolate((i+.62)/8, True); a = math.degrees(math.atan2(q2.y-p.y, q2.x-p.x)); d.add(ell(p.x, p.y, 11, 60, a), 'g1' if i < 7 else 'crema', T)
    B = blob([(X, 560), (590, 610), (640, 760), (672, 900), (668, 1010), (610, 1062), (X, 1072), (390, 1062), (332, 1010), (328, 900), (360, 760), (410, 610)])
    d.add(B, 'g2')
    for s in (-1, 1):
        for i in range(6): d.add(petal(X+s*185, 690+i*58, 90+s*(78-i*4), 125, 34, .7, .8), 'g1', B)
        d.add(ell(X+s*118, 1000, 72, 66), 'g3', B)
        for i in range(3): d.add(petal(X+s*195, 965+i*30, 90+s*85, 75, 20, .7, .8), 'g1', B)
    ch = blob([(X, 640), (575, 690), (580, 780), (548, 880), (X, 930), (452, 880), (420, 780), (425, 690)])
    d.add(ch, 'g3'); d.scales(ch, 24, ['crema', 'g3', 'blanco'], .85)
    for s in (-1, 1):
        L = blob([(X+s*14, 850), (X+s*70, 840), (X+s*82, 930), (X+s*76, 1030), (X+s*84, 1070), (X+s*50, 1088), (X+s*12, 1076), (X+s*8, 960)])
        d.add(L, 'g2'); [d.add(petal(X+s*88, 885+i*42, 90+s*88, 52, 20, .7, .8), 'g1', L) for i in range(4)]
        d.add(ell(X+s*46, 1066, 42, 25), 'crema'); d.ink([(X+s*34, 1064), (X+s*34, 1088)], 2.5, False); d.ink([(X+s*58, 1064), (X+s*58, 1088)], 2.5, False)
    for s in (-1, 1):
        d.add(Polygon(curve([(X+s*165, 480), (X+s*172, 380), (X+s*158, 288)], False)+curve([(X+s*100, 325), (X+s*40, 385)], False)).buffer(0), 'g1')
        d.add(poly((X+s*148, 440), (X+s*146, 322), (X+s*70, 385)), 'rosa'); d.add(poly((X+s*110, 420), (X+s*146, 322), (X+s*70, 385)), 't3')
    H = blob([(X, 358), (590, 372), (668, 440), (680, 530), (630, 612), (560, 652), (X, 662), (440, 652), (370, 612), (320, 530), (332, 440), (410, 372)])
    d.add(H, 'g2')
    for i, (dx, L) in enumerate(((0, 92), (-42, 76), (42, 76))): d.add(petal(X+dx, 350, 90, L, 30, .8, .7), 'g1', H)
    for s in (-1, 1):
        for i in range(3): d.add(petal(X+s*190, 500+i*40, 90+s*(86-i*-7), 82, 24, .7, .8), 'g1', H)
        d.add(blob([(X+s*84, 412), (X+s*135, 448), (X+s*134, 520), (X+s*85, 545), (X+s*32, 520), (X+s*34, 450)]), 'g3')
        x, y = X+s*84, 482; d.add(petal(x-s*48, y+10, 0 if s > 0 else 180, 98, 78, 1, .55), 'negro'); d.add(petal(x-s*43, y+9, 0 if s > 0 else 180, 88, 66, 1, .55), 'ojo')
        d.add(petal(x-s*43, y+9, 0 if s > 0 else 180, 88, 66, 1, .55, -1 if s > 0 else 0, 0 if s > 0 else 1), 'v3')
        d.add(ell(x, y+8, 12, 27), 'negro'); d.add(circ(x-6, y-6, 6.5), 'blanco')
    d.add(petal(X, 440, 90, 125, 46, 1.3, .6), 'g3')
    for s in (-1, 1): d.add(ell(X+s*32, 588, 42, 33), 'crema')
    d.add(ell(X, 624, 28, 16), 'g3'); d.add(poly((X-21, 548), (X+21, 548), (X, 572)).buffer(4), 'rosa'); d.ink([(X, 575), (X, 598)], 3, False); d.ink([(X-26, 606), (X-10, 611), (X, 598), (X+10, 611), (X+26, 606)], 3)
    for s in (-1, 1):
        for i in range(3): d.ink([(X+s*50, 582+i*12), (X+s*120, 574+i*17), (X+s*200, 572+i*26)], 2)
    d.add(tube([(410, 652), (X, 684), (590, 652)], 13), 'azul'); d.add(circ(X, 700, 20), 'sol'); d.add(circ(X, 703, 8), 'g1')
    return d

def mariposa():
    d = Drawing('mariposa', 'Mariposa en el jardín', 1000, 1250, dict(f1='#eef7e6', f2='#d3ebcf', f3='#b2dac0', f4='#8cc4b3', v1='#1f5c4d', v2='#3a8a63', v3='#7db865', v4='#bdd878', noche='#221c3f', morado='#5a2f91', violeta='#8a55c4', lila='#c3a2e6', azul='#2a62c9', cel='#6fb4ee', cla='#c9e8fb', naranja='#f58a2e', amarillo='#fdd043', crema='#fff6d6',
        rojo='#d9363e', coral='#f6776b', rosa='#f49ac0', fucsia='#cd2f83', palido='#fcd6e4'), 51, tex={**dict.fromkeys('f1 f2 f3 f4'.split(), ('ondas', 28, 120)), **dict.fromkeys('noche'.split(), ('piedra', 24))})
    R = d.R
    d.bands(0, 1250, ['f1', 'f2', 'f1', 'f2', 'f3', 'f2', 'f3', 'f2', 'f3', 'f4', 'f3', 'f4', 'f3', 'f4'], 24, 1.4)
    # tallos y hojas
    for x, y, h, a in ((60, 1250, 520, 5), (170, 1250, 330, -4), (310, 1250, 250, 6), (450, 1250, 200, -6), (600, 1250, 230, 5), (735, 1250, 280, -4), (850, 1250, 400, 4), (950, 1250, 560, -5)):
        d.add(tube([(x, y), (x+a*2, y-h/2), (x+a*4, y-h)], 6, 2), 'v1')
        for i in range(int(h/70)): s = 1 if i % 2 else -1; d.leaf(x+a*2, y-40-i*66, -90+s*58, 105, 40, 'v1' if i % 3 else 'v2', 'v3' if i % 3 else 'v4', .85, .8)
    for i in range(30): d.leaf(i*35, 1260, -90+R.uniform(-28, 28), R.uniform(80, 150), 28, 'v2', 'v3', .8, .8)
    for x, y, s in ((80, 90, 1), (930, 80, -1)):
        for i in range(7): t = polar(x-s*110, y-120, 60+i*42, 48 if s > 0 else 132); d.leaf(*t, 0 if s > 0 else 180, 100, 40, 'v1', 'v3'); d.leaf(*t, 95, 100, 40, 'v2', 'v4')
    X, Y = 500, 560
    fore = [(12, -30), (60, -150), (160, -270), (300, -350), (420, -355), (455, -290), (425, -190), (400, -90), (330, -20), (190, 15), (60, 20)]
    hind = [(10, 10), (120, 10), (260, 25), (350, 90), (365, 190), (310, 285), (262, 300), (245, 370), (205, 385), (190, 310), (120, 260), (50, 140)]
    for s in (0, 1):
        d.xf = [lambda g: mirror(g, X)] if s else None
        for pts, rt, a0, a1, n, cols, spots in ((hind, (8, 20), -4, 84, 8, [('noche',), ('morado', 'violeta'), ('naranja', 'coral'), ('amarillo', 'crema'), ('fucsia', 'rosa'), ('violeta', 'lila')], 9), (fore, (8, -20), -74, 10, 9, [('noche',), ('azul', 'morado'), ('cel', 'azul'), ('cla', 'cel'), ('violeta', 'lila'), ('naranja', 'amarillo')], 11)):
            W = blob([(X+x, Y+y) for x, y in pts], 9); O = (X+rt[0], Y+rt[1]); d.add(W, 'noche')
            for f, c in zip((.865, .7, .53, .37, .2), cols[1:]):
                w = affinity.scale(W, f, f, origin=O)
                for i in range(n):
                    b0, b1 = a0-8+(a1-a0+16)*i/n, a0-8+(a1-a0+16)*(i+1)/n
                    g = w.intersection(sector(*O, 900, b0, b1))
                    if f > .8: g = g.buffer(-3.2)
                    d.add(g, c[i % len(c)])
            ring = affinity.scale(W, .935, .935, origin=O).exterior; got = []
            for i in range(60):
                p = ring.interpolate(i/60, True)
                if math.dist((p.x, p.y), O) > 215 and all(math.dist((p.x, p.y), q) > 44 for q in got): got.append((p.x, p.y)); d.add(circ(p.x, p.y, 9.5), 'crema')
        e = (X+205, Y+175); [d.add(circ(*e, r), c) for r, c in ((40, 'noche'), (33, 'amarillo'), (24, 'azul'), (13, 'crema'))]
        e = (X+300, Y-245); [d.add(circ(*e, r), c) for r, c in ((42, 'noche'), (35, 'crema'), (25, 'fucsia'), (13, 'amarillo'))]
    d.xf = None
    ab = blob([(X, 520), (520, 560), (522, 660), (510, 760), (X, 795), (490, 760), (478, 660), (480, 560)]); d.add(ab, 'noche')
    for i in range(9): d.add(box(400, 590+i*22, 600, 601+i*22), 'amarillo' if i % 2 else 'naranja', ab)
    d.add(ell(X, 520, 27, 58), 'morado'); d.add(ell(X, 505, 15, 28), 'lila'); d.add(circ(X, 445, 25), 'noche')
    for s in (-1, 1):
        d.add(circ(X+s*15, 440, 9), 'cel'); d.ink([(X+s*8, 424), (X+s*30, 360), (X+s*75, 300), (X+s*105, 285)], 4); d.add(circ(X+s*108, 284, 9), 'naranja')
    d.dahlia(80, 740, 78, 4, 11, ['rojo', 'coral', 'palido'], 'amarillo'); d.daisy(155, 925, 74, 12, ['crema', 'cla'], ['naranja', 'amarillo']); d.rose(335, 1010, 74, ['rosa', 'fucsia', 'palido'])
    d.sunflower(480, 1070, 86, 'amarillo', 'naranja', 'morado', 'naranja', 'crema'); d.dahlia(625, 1025, 78, 4, 11, ['violeta', 'lila', 'crema'], 'amarillo'); d.rose(725, 975, 62, ['coral', 'rojo', 'palido'])
    d.daisy(865, 855, 78, 12, ['palido', 'rosa'], ['fucsia', 'amarillo']); d.dahlia(925, 695, 74, 4, 11, ['fucsia', 'rosa', 'crema'], 'amarillo')
    for x, y, r, c in ((60, 1060, 44, 0), (240, 1135, 42, 1), (370, 1170, 38, 0), (590, 1165, 42, 1), (745, 1130, 44, 0), (860, 1080, 46, 1), (955, 1020, 40, 0), (150, 1180, 38, 1), (690, 1215, 30, 0), (930, 1180, 38, 0)): d.daisy(x, y, r, 8, [('cel', 'azul'), ('coral', 'rojo')][c], ['amarillo', 'naranja'])
    def mini(x, y, k, a, c1, c2):
        d.xf = [lambda g: affinity.rotate(affinity.scale(affinity.translate(g, x, y), k, k, origin=(x, y)), a, origin=(x, y))]
        for s in (0, 1):
            f = (lambda g: mirror(g, 0)) if s else (lambda g: g); 
            for ang, L, W in ((40, 62, 48), (-38, 84, 60)):
                for q, c in ((1, 'noche'), (.84, c1), (.5, c2)): d.add(f(petal(0, 0, ang, L*q, W*q, 1.5, .55)), c)
        d.add(ell(0, 2, 6, 32), 'noche'); d.xf = None
    mini(215, 200, .95, -22, 'naranja', 'amarillo'); mini(790, 170, .9, 20, 'fucsia', 'palido'); mini(500, 130, .8, 8, 'cel', 'cla'); mini(250, 830, .7, 28, 'violeta', 'crema'); mini(770, 790, .7, -28, 'coral', 'crema')
    return d

def navidad():
    d = Drawing('navidad', 'Noche de Navidad', 1000, 1250, dict(p1='#f3dfc1', p2='#e7c79b', p3='#c9a06c', n1='#17234f', n2='#2b3f80', n3='#4d6bb0', nieve='#ffffff', nieve2='#d8e6f5', luna='#fff0b0', v1='#134634', v2='#1f6b49', v3='#3f9460', v4='#86bf74', rojo='#c9252f', rojo2='#e85a51', rosa='#f5a5a0', oro='#f3bd38', oro2='#fbe08a', nar='#e8842c', azul='#2d6fc0', cel='#86bdea', morado='#74439b', lila='#bd9bdc',
        mad1='#5f3620', mad2='#8d5630', mad3='#b97d49', crema='#fff6e0'), 61, tex={**dict.fromkeys('n1 n2 n3 nieve nieve2'.split(), ('ondas', 20, 80)), **dict.fromkeys('mad1 mad2 mad3'.split(), ('ondas', 12, 120)), **dict.fromkeys('p1 p2'.split(), ('zigzag', 24, 12)), **dict.fromkeys('v2:x'.split(), ('hojas', 12))})
    R = d.R
    for i in range(14): d.add(box(i*72, 0, i*72+72, 900), 'p1' if i % 2 else 'p2')
    for i in range(14):
        for k in range(5): d.star(i*72+36, 70+k*180+(90 if i % 2 else 0), 17, 'p3', 'crema', 4, .4)
    d.add(box(0, 800, 1000, 900), 'mad3')
    for i in range(10): d.add(box(8+i*100, 818, 92+i*100, 884), 'mad2'); d.add(box(22+i*100, 830, 78+i*100, 872), 'mad3')
    d.add(box(0, 790, 1000, 806), 'mad1')
    d.bands(900, 1250, ['mad3', 'mad2', 'mad3', 'mad2', 'mad3', 'mad2', 'mad1'], 0)
    for r in range(7):
        for x in range(4): xx = (x*290+r*110) % 1080; d.ink([(xx, 900+r*50), (xx, 950+r*50)], 2, False)
    for s, x in ((0, 45), (1, 705)): # ventanas
        d.add(box(x-20, 150, x+270, 560), 'mad1'); d.add(box(x-8, 162, x+258, 548), 'mad3'); v = box(x+8, 178, x+242, 532)
        d.bands(178, 532, ['n1', 'n2', 'n1', 'n2', 'n3'], 10, 1, x, x+250, v)
        if not s: d.add(circ(x+70, 245, 40), 'oro2'); d.add(circ(x+66, 241, 31), 'luna')
        else: d.star(x+170, 240, 28, 'luna', 'oro2')
        d.add(Polygon(curve([(x, 440), (x+90, 400), (x+170, 440), (x+250, 410)], False)+[(x+250, 540), (x, 540)]), 'nieve2', v); d.add(Polygon(curve([(x, 490), (x+80, 470), (x+170, 495), (x+250, 465)], False)+[(x+250, 540), (x, 540)]), 'nieve', v)
        for q, h in ((45, 70), (205, 86), (165, 56)):
            for i in range(3): w = (h*.32)*(1-i*.22); y = 470-i*h*.27; d.add(poly((x+q-w, y), (x+q, y-h*.45), (x+q+w, y)), ('v1', 'v2')[i % 2], v)
        if s: d.add(box(x+62, 425, x+122, 478), 'rojo2', v); d.add(poly((x+52, 428), (x+92, 386), (x+132, 428)), 'nieve'); d.add(box(x+82, 442, x+102, 466), 'oro')
        for i in range(17): d.add(circ(x+R.uniform(20, 230), R.uniform(190, 425), R.uniform(5, 7.5)), 'nieve', v)
        d.add(box(x+118, 170, x+132, 540), 'mad3'); d.add(box(x, 345, x+250, 359), 'mad3'); d.add(box(x-32, 545, x+282, 572), 'mad2')
        for i in range(8): # guirnalda de la ventana
            a = i/7; q = (x-14+278*a, 150+52*math.sin(math.pi*a)); d.leaf(*q, 35, 48, 22, 'v2', 'v4'); d.leaf(*q, 145, 48, 22, 'v2', 'v4'); d.add(circ(*q, 11), 'rojo' if i % 2 else 'oro')
    # alfombra
    for f, c in ((1, 'rojo'), (.92, 'oro'), (.85, 'rojo'), (.68, 'v2'), (.6, 'crema')): d.add(ell(500, 1120, 470*f, 122*f), c)
    for i in range(30): a = i*12; d.star(500+360*math.cos(math.radians(a)), 1120+93*math.sin(math.radians(a)), 13, 'oro', 'oro2', 4, .5)
    # árbol
    X = 500; d.add(box(X-34, 960, X+34, 1080), 'mad1'); d.add(box(X-8, 960, X+14, 1080), 'mad2')
    rows = [(860, 300, 14), (775, 262, 12), (690, 226, 11), (605, 190, 9), (520, 152, 8), (435, 114, 6), (350, 76, 5), (275, 42, 3)]
    for r, (y, w, n) in enumerate(rows):
        for layer in (1, 0):
            for i in range(n+layer):
                u = ((i+.5-layer*.5)/n)*2-1; x = X+u*w*.8; a = 90-u*38
                c = [('v1', 'v2'), ('v2', 'v3'), ('v1', 'v3')][(r+i) % 3] if not layer else ('v1', 'v2')
                d.leaf(x, y-(1-abs(u))*18-layer*16, a, 142-r*5, 62-r*2.4, *c, .95, .6)
    def ball(x, y, r, c1, c2, k):
        C = circ(x, y, r); d.add(box(x-r*.25, y-r*1.25, x+r*.25, y-r*.8), 'oro'); d.add(C, c1)
        if k == 0: d.add(box(x-r, y-r*.28, x+r, y+r*.28), c2, C); d.add(circ(x, y, r*.2), c1)
        elif k == 1: [d.add(sector(x, y, r, a, a+45), c2) for a in range(0, 360, 90)]
        else: d.star(x, y, r*.8, c2, 'crema')
        d.add(circ(x-r*.45, y-r*.5, r*.17), 'nieve', C)
    for r, (y, w, n) in enumerate(rows[:-1]): # guirnaldas de perlas y bolas
        pts = [(X-w*.95+1.9*w*i/24, y+40+36*math.sin(math.pi*i/24)-(i-12)*2.2) for i in range(25)]; L = LineString(pts); m = int(L.length/21)
        for i in range(m+1): p = L.interpolate(i/m, True); d.add(circ(p.x, p.y, 8.5), 'oro2' if i % 2 else 'oro')
    pal = [('rojo', 'oro'), ('azul', 'cel'), ('morado', 'lila'), ('nar', 'oro2'), ('rojo2', 'crema'), ('cel', 'nieve')]; k = 0
    for r, (y, w, n) in enumerate(rows[:-1]):
        m = max(2, 6-r+ (r > 3)); 
        for i in range(m):
            u = (i+.5+(r % 2)*.18)/m*2-1; k += 1; ball(X+u*w*.92, y+92-abs(u)*8, 29-r*1.6, *pal[k % 6], k % 3)
    d.star(X, 238, 82, 'oro', 'oro2', 5, .45); d.star(X, 238, 38, 'nar', 'oro', 5, .45)
    # regalos
    def gift(x, y, w, h, c, c2, rib, k):
        B = box(x, y-h, x+w, y); d.add(B, c)
        if k == 0: [d.add(box(x+i*w/6, y-h, x+(i+.5)*w/6, y), c2) for i in range(6)]
        elif k == 1: [d.add(circ(x+(i+.5)*w/5, y-h+(j+.5)*h/4, w*.055), c2, B) for i in range(5) for j in range(4)]
        elif k == 2: [d.add(poly((x+i*w/4, y-h+j*h/4), (x+(i+.5)*w/4, y-h+(j+.5)*h/4), (x+i*w/4, y-h+(j+1)*h/4), (x+(i-.5)*w/4, y-h+(j+.5)*h/4)), c2, B) for i in range(5) for j in range(4)]
        else: [d.star(x+(i+.5)*w/4, y-h+(j+.5)*h/3, w*.09, c2, 'crema') for i in range(4) for j in range(3)]
        d.add(box(x+w*.42, y-h, x+w*.58, y), rib); d.add(box(x-w*.03, y-h, x+w*1.03, y-h*.8), rib if k % 2 else c2); d.add(box(x+w*.42, y-h, x+w*.58, y-h*.8), rib)
        for a in (-150, -30): d.add(petal(x+w/2, y-h, a, w*.42, w*.27, 1.3, .6), rib); d.add(petal(x+w/2, y-h, a, w*.29, w*.12, 1.3, .6), 'crema')
        d.add(circ(x+w/2, y-h, w*.075), rib)
    gift(150, 1085, 140, 125, 'azul', 'cel', 'oro', 3); gift(715, 1080, 135, 140, 'morado', 'lila', 'oro2', 0); gift(590, 1110, 125, 90, 'rojo2', 'crema', 'v3', 1); gift(300, 1115, 120, 105, 'v3', 'v4', 'rojo', 2)
    gift(75, 1190, 135, 100, 'nar', 'oro2', 'rojo', 1); gift(420, 1190, 165, 110, 'rojo', 'rosa', 'oro', 0); gift(790, 1195, 140, 108, 'cel', 'nieve', 'azul', 2); gift(240, 1215, 120, 72, 'lila', 'crema', 'morado', 1); gift(630, 1215, 125, 78, 'v2', 'v4', 'oro', 3)
    return d

SCENES = [ramo, pueblo, gato, mariposa, navidad]
