from kit import *

def terraza():
    d = Drawing('terraza', 'Terraza frente al mar', 1000, 1250, dict(c1='#f7efcf', c2='#dbe9f3', c3='#b5d3ec', mt='#7fa6d8', mt2='#5b86c4', s1='#6f9fdd', s2='#4f7fcb', s3='#3a63ad', s4='#a5c8ec', v1='#1f5a37', v2='#2f8248', v3='#58ab58', v4='#96cc77', w1='#f8e7b8', w2='#f2c257', w3='#e9918f', w4='#ffffff', w5='#c9c6d2', w6='#e9b98a',
        tej='#dc6f38', tej2='#b84f2c', vid='#2f4462', pie='#dcc99c', pie2='#bfa674', b1='#163f63', b2='#1f6b86', b3='#37a0a8', mar='#6a2620', mar2='#94452f', r1='#d11f3c', r2='#f0476a', r3='#a3123c', r4='#f79ab4', am='#f7c63c', nar='#ee8d2c', mad='#cdb27c', mad2='#a98a55', mad3='#e6d2a2', t1='#8fcfcb', t2='#4a9fa8', t3='#f5ead0', t4='#d8a13a', t5='#b3375a',
        f1='#ead9c3', f2='#cf9f86', f3='#a96f5e', blanco='#ffffff', mo='#7d4f9f', li='#c3a0da', ne='#2a2024'), 71,
        tex={**dict.fromkeys(['c1', 'c2', 'c3'], ('ondas', 34, 130)), **dict.fromkeys(['mt', 'mt2'], ('piedra', 40)), **dict.fromkeys(['s1', 's2', 's3', 's4'], ('ondas', 10, 80)), **dict.fromkeys(['v1:h', 'v2:h', 'v3:h', 'v4:h'], ('hojas', 13)), **dict.fromkeys(['v1:g', 'v2:g', 'v3:g', 'v4:g'], ('hojas', 19)),
             **dict.fromkeys(['pie', 'pie2'], ('ladrillo', 30, 13)), **dict.fromkeys(['b1:p', 'b2:p', 'b3:p'], ('piedra', 27)), 'b1': ('ondas', 13, 90, 80), **dict.fromkeys(['mad', 'mad2', 'mad3'], ('ondas', 9, 70, 82)), 'mad:h': ('ondas', 9, 80), 'mad2:h': ('ondas', 9, 80), 'mad3:h': ('ondas', 9, 80)})
    R = d.R
    d.bands(0, 300, ['c3', 'c2', 'c1', 'c2', 'c1', 'c1'], 16, 1.3)
    d.add(Polygon(curve([(250, 225), (420, 175), (560, 130), (680, 160), (800, 185), (1000, 215)], False)+[(1000, 260), (250, 260)]).buffer(0), 'mt'); d.add(Polygon(curve([(250, 245), (480, 215), (640, 232), (820, 214), (1000, 238)], False)+[(1000, 262), (250, 262)]).buffer(0), 'mt2')
    d.bands(248, 640, ['s2', 's1', 's2', 's3', 's2', 's1', 's3', 's2', 's4', 's1', 's2', 's4'], 4, 4)
    hill = lambda x: 70+x*.12+max(0, x-250)**1.25*.105+14*math.sin(x/47)
    H = Polygon([(x, hill(x)) for x in range(-10, 861, 10)]+[(860, 720), (-10, 720)]).buffer(0); d.add(H, 'v2:h')
    def bush(x, y, r, c='v2', t='h'):
        g = unary_union([circ(x+math.cos(a)*r*.62, y+math.sin(a)*r*.45, r*R.uniform(.45, .62)) for a in [i*6.283/7 for i in range(7)]]+[circ(x, y, r*.6)]); d.add(g, c+':'+t)
        d.add(affinity.translate(affinity.scale(g, .6, .5), -r*.15, -r*.24), {'v1': 'v2', 'v2': 'v3', 'v3': 'v4', 'v4': 'v4'}[c]+':'+t)
    def cyp(x, y, h): d.leaf(x, y, -90, h, h*.2, 'v1', 'v2', .72, .55)
    def casa(x, y, w, h, c):
        side = {'w1': 'w6', 'w2': 'w6', 'w3': 'tej2', 'w4': 'w5', 'w5': 'mt2', 'w6': 'pie2'}[c]; q = w*.3
        d.add(box(x, y-h, x+w, y), c); d.add(poly((x+w, y-h), (x+w+q, y-h-q*.25), (x+w+q, y-q*.25), (x+w, y)), side)
        d.add(poly((x-5, y-h+2), (x+w*.2, y-h-w*.3), (x+w+q*.55, y-h-w*.3), (x+w+3, y-h+2)), 'tej'); d.add(poly((x+w+3, y-h+2), (x+w+q*.55, y-h-w*.3), (x+w+q+5, y-h-q*.22)), 'tej2')
        for i in range(1, 4): d.ink([(x-5+i*(w+8)/4, y-h+1), (x+w*.2+i*(w*.8+q*.55)/4, y-h-w*.3)], 1, False)
        n = 3 if w > 62 else 2; m = 2 if h > 50 else 1; ww = w*.15; hh = min(h/m*.42, 20)
        for i in range(n):
            for j in range(m):
                wx = x+w*(i+.5)/n; wy = y-h+h*(j+.28)/m; d.add(box(wx-ww/2, wy, wx+ww/2, wy+hh), 'vid')
                if w > 56: d.add(box(wx-ww*1.05, wy, wx-ww/2, wy+hh), 'v2' if (i+j) % 2 else 'b2'); d.add(box(wx+ww/2, wy, wx+ww*1.05, wy+hh), 'v2' if (i+j) % 2 else 'b2')
        if w > 56: d.add(box(x+w*.4, y-h*.24, x+w*.56, y), 'mar2')
    for x, h in ((40, 95), (70, 75), (150, 80), (262, 110), (286, 90), (330, 95), (352, 118), (380, 84), (470, 80), (540, 60)): cyp(x, hill(x)+34, h)
    items = []
    for r in range(8):
        for k in range(9):
            x = k*98+(r % 2)*46-30+R.uniform(-12, 12); y = hill(max(x, 0))+38+r*56+R.uniform(-8, 8)
            if x < 740 and y < 600: items.append((y, x, (r*3+k*2) % 5 != 0))
    for y, x, isc in sorted(items):
        if isc: casa(x, y, R.uniform(50, 78), R.uniform(38, 66), R.choice(['w1', 'w2', 'w3', 'w4', 'w5', 'w6', 'w1']))
        else: cyp(x+20, y+8, R.uniform(70, 105)); cyp(x+42, y+10, R.uniform(55, 80))
        for _ in range(2): bush(x+R.uniform(-10, 95), y+R.uniform(6, 18), R.uniform(17, 27), R.choice(['v1', 'v2', 'v3']))
    d.add(poly((-10, 440), (230, 425), (240, 470), (-10, 490)), 'pie'); [d.add(box(i*28-6, 420-i*.6, i*28+10, 442-i*.6), 'pie2') for i in range(9)]
    d.add(Polygon(curve([(0, 560), (140, 520), (300, 545), (480, 520), (640, 560), (800, 540), (1000, 570)], False)+[(1000, 760), (0, 760)]).buffer(0), 'v1:g')
    for i in range(34): bush(R.uniform(0, 880), 548+i*5, R.uniform(40, 60), ['v2', 'v3', 'v4', 'v2'][i % 4], 'g')
    # muro y contraventana azul
    d.add(box(838, 0, 1000, 760), 'b2:p'); d.add(box(868, 0, 886, 740), 'mad2'); d.add(box(886, 0, 1000, 740), 'b1')
    for i in range(24): d.add(poly((898, 14+i*29), (980, 6+i*29), (980, 24+i*29), (898, 32+i*29)), ['b2', 'b3', 'b1'][i % 3])
    d.add(box(982, 0, 1000, 740), 'mad2')
    # buganvilla
    for i in range(70): x, y = R.gauss(845, 95), R.gauss(440, 62); d.leaf(min(x, 990), y, R.uniform(0, 360), 58, 27, 'v1', 'v3', .8, .8)
    fl = [(R.gauss(835, 100), R.gauss(425, 66)) for _ in range(120)]
    for x, y in sorted(fl, key=lambda q: q[1]):
        r = R.uniform(17, 25); o = R.uniform(0, 120); cs = R.choice([('r1', 'r2'), ('r3', 'r1'), ('r2', 'r4'), ('r1', 'r3')])
        for k in range(3): d.leaf(x, y, o+k*120, r*1.35, r*1.25, *cs, .9, .7)
        d.add(circ(x, y, r*.24), 'am')
    # suelo en perspectiva
    d.add(box(0, 735, 1000, 1250), 'f1'); f = lambda i, y: 500+(i-9)*(52+(y-735)*.2)*1.3; ys = [735+515*(k/11)**1.35 for k in range(12)]
    for r in range(11):
        for i in range(-2, 20):
            c = ['f1', 'f2', 'f1', 'f3'][(i+2*(r % 2)) % 4]; Q = Quad((f(i, ys[r]), ys[r]), (f(i+1, ys[r]), ys[r]), (f(i+1, ys[r+1]), ys[r+1]), (f(i, ys[r+1]), ys[r+1]))
            d.add(Q.cell(0, 0, 1, 1), c)
            if r > 2: d.add(Q.dia(.5, .5, .36, .36), {'f1': 'f3', 'f2': 'f1', 'f3': 'f2'}[c])
    # barandilla
    for i in range(19):
        x = 14+i*48; d.add(box(x-3.2, 500, x+3.2, 742), 'ne'); d.add(circ(x, 560, 8), 'ne')
        if i % 2 == 0:
            for s in (-1, 1): d.ink([(x, 660), (x+s*18, 640), (x+s*20, 612), (x+s*8, 604), (x+s*5, 618)], 4); d.ink([(x, 660), (x+s*18, 682), (x+s*17, 706), (x+s*6, 708)], 4)
    d.add(box(-5, 486, 905, 506), 'mar'); d.add(box(-5, 728, 905, 744), 'mar')
    # macetas junto a la barandilla
    def maceta(x, y, w, c, c2, kind):
        for i in range(17): a = -90+(i-8)*21; d.leaf(x+R.uniform(-8, 8), y-w*.95, a, w*R.uniform(.75, 1.1), w*.28, *R.choice([('v1', 'v3'), ('v2', 'v4')]), .85, .8)
        for i in range(13):
            q = polar(x, y-w*1.3, w*.66*math.sqrt(R.random()), R.uniform(0, 360)); r = w*R.uniform(.17, .25)
            if kind == 0: d.dahlia(*q, r, 2, 8, ['mo', 'li'], 'am')
            elif kind == 1: d.daisy(*q, r, 8, ['blanco', 't3'], ['am'])
            else: d.daisy(*q, r, 6, ['nar', 'am'], ['mar2'])
        d.add(poly((x-w*.42, y-w*.8), (x+w*.42, y-w*.8), (x+w*.3, y), (x-w*.3, y)), c)
        Q = Quad((x-w*.4, y-w*.6), (x+w*.4, y-w*.6), (x+w*.35, y-w*.25), (x-w*.35, y-w*.25)); [d.add(Q.dia((i+.5)/6, .5, .08, .45), c2) for i in range(6)]
        d.add(box(x-w*.5, y-w*.95, x+w*.5, y-w*.74), c2); d.add(ell(x, y, w*.4, w*.07), c2)
    maceta(355, 800, 98, 'tej', 'w6', 0); maceta(500, 790, 86, 'b2', 't1', 1); maceta(640, 800, 98, 'tej2', 'am', 2); maceta(905, 760, 92, 'blanco', 'b2', 1); maceta(70, 770, 84, 't4', 'mar', 2)
    # sillas
    def silla(s, cols, cols2, mot, mot2):
        d.xf = [lambda g: mirror(g, 500)] if s else None
        d.add(poly((248, 985), (268, 985), (262, 1105), (246, 1105)), 'mad2'); d.add(poly((92, 990), (112, 990), (104, 1120), (88, 1120)), 'mad2')
        d.add(poly((40, 640), (62, 632), (102, 990), (76, 990)), 'mad'); d.add(poly((238, 625), (260, 628), (276, 960), (252, 965)), 'mad')
        d.add(Polygon(curve([(26, 652), (90, 618), (160, 606), (230, 612), (274, 634)], False)+curve([(272, 690), (160, 668), (32, 706)], False)).buffer(0), 'mad3:h'); d.add(ell(150, 640, 17, 9), 'mar')
        for i in range(5): d.add(poly((72+i*38, 690-i*3), (88+i*38, 688-i*3), (100+i*36, 960), (84+i*36, 962)), 'mad3' if i % 2 else 'mad')
        Q = Quad((52, 716), (246, 694), (262, 905), (86, 928), 9); d.add(Q.cell(-.05, -.04, 1.05, 1.04), 't3'); d.bandas(Q, cols, mot, 9)
        S = Quad((88, 918), (290, 896), (345, 968), (112, 996), 6); d.add(S.cell(-.03, -.06, 1.03, 1.1), 't3'); d.bandas(S, cols2, mot2, 11)
        for i in range(17): a, b = S((i)/17, 1.02), S((i+1)/17, 1.02); d.add(poly(a, b, (b[0]-2, b[1]+27), (a[0]+3, a[1]+27)), [cols2[0], 't3'][i % 2])
        d.add(poly((104, 1016), (352, 990), (354, 1008), (106, 1036)), 'mad:h')
        d.add(poly((106, 1010), (132, 1008), (130, 1215), (110, 1216)), 'mad'); d.add(poly((330, 985), (354, 983), (346, 1160), (328, 1160)), 'mad'); d.add(poly((112, 1108), (336, 1078), (336, 1094), (112, 1126)), 'mad2:h')
        d.add(poly((112, 832), (134, 832), (134, 1012), (112, 1012)), 'mad'); d.add(Polygon(curve([(34, 812), (90, 806), (150, 822), (164, 838), (150, 850), (90, 836), (36, 838)])).buffer(0), 'mad3:h')
        d.xf = None
    silla(0, ['t5', 'am', 't3', 'b2', 'r4'], ['t2', 't3', 't5', 't1'], 'zrtcprz', 'tlrl'); silla(1, ['b2', 't1', 't3', 't4', 'mo'], ['t4', 't3', 'tej2', 'am'], 'crztrpc', 'lrtl')
    # alfombra
    A = Quad((265, 1085), (735, 1085), (900, 1262), (100, 1262)); d.add(A.cell(-.03, -.03, 1.03, 1), 't3'); d.bandas(A, ['t5', 't3', 'b1', 't4', 't1'], 'trzcrt', 15)
    # mesa con mantel
    for x in (330, 660): d.add(blob([(x-14, 1080), (x+14, 1080), (x+20, 1110), (x+9, 1135), (x+18, 1160), (x+8, 1195), (x+14, 1215), (x-14, 1215), (x-8, 1195), (x-18, 1160), (x-9, 1135), (x-20, 1110)]), 'mar')
    n = 40; ex = lambda a, k=1, dy=0: (500+300*k*math.cos(a), 960+92*k*math.sin(a)+dy)
    for i in range(n):
        a0, a1 = math.pi*i/n, math.pi*(i+1)/n; w0, w1 = 9*math.sin(i*1.9), 9*math.sin((i+1)*1.9)
        for k, (y0, y1) in enumerate(((0, 38), (38, 58), (58, 96), (96, 112))):
            g = poly(ex(a0, 1+y0*.0004, y0+w0*y0/90), ex(a1, 1+y0*.0004, y0+w1*y0/90), ex(a1, 1+y1*.0004, y1+w1*y1/90), ex(a0, 1+y1*.0004, y1+w0*y1/90)); d.add(g, [('t1', 't3'), ('t4', 'am'), ('t3', 't2'), ('t5', 't5')][k][i % 2])
        q = ex((a0+a1)/2, 1.04, 112+(w0+w1)*.6); 
        for z in (-5, 5): d.add(petal(q[0]+z, q[1], 90, 30, 11, .8, .5), 't3' if z < 0 else 't4')
    for k, c in ((1, 't3'), (.93, 't2'), (.86, 't3'), (.62, 't4'), (.57, 't1'), (.3, 't3')): d.add(ell(500, 960, 300*k, 92*k), c)
    for i in range(30): a = i*math.pi/15; b = a+math.pi/30; c = a+math.pi/15; d.add(poly(ex(a, .85), ex(b, .65), ex(c, .85)), ['t1', 'am', 't5'][i % 3]); d.add(ell(*ex(b, .965), 9, 3.8), 't5')
    for i in range(20): a = i*math.pi/10; d.add(poly(ex(a, .54), ex(a+.157, .33), ex(a+.314, .54), ex(a+.157, .57)), 't2' if i % 2 else 'am')
    def taza(x, y):
        d.add(ell(x, y+3, 42, 13), 'blanco'); d.add(ell(x, y+1, 30, 8), 'b2'); d.add(ell(x+27, y-22, 13, 13), 'blanco'); d.add(ell(x+27, y-22, 7, 7), 't1')
        d.add(blob([(x-26, y-38), (x+26, y-38), (x+22, y-10), (x+12, y+2), (x-12, y+2), (x-22, y-10)]), 'blanco'); [d.add(petal(x-15+i*10, y-28, 90, 22, 9, .8, .6), 'b2' if i % 2 else 'r1') for i in range(4)]
        d.add(ell(x, y-38, 27, 8), 't3'); d.add(ell(x, y-37, 21, 5.5), 'mar2')
    taza(330, 975); taza(655, 985)
    # frutero
    for x, y, r, c, e in ((425, 938, 23, 'nar', 'am'), (468, 932, 24, 'r1', 'r2'), (446, 910, 24, 'v3', 'v4'), (500, 940, 22, 'nar', 'am'), (484, 906, 21, 'am', 't3')): d.add(circ(x, y, r), c); d.add(circ(x-6, y-7, r*.42), e)
    for i in range(9): d.add(circ(520+(i % 3)*13-(i//3)*4, 925+(i//3)*13, 8.5), 'mo' if i % 2 else 'li')
    B = blob([(392, 944), (552, 944), (532, 984), (498, 1004), (446, 1004), (412, 984)]); d.add(B, 'b2'); [d.add(petal(404+i*17, 948, 90, 44, 15, .8, .7), 'blanco' if i % 2 else 't1', B) for i in range(9)]; d.add(box(390, 944, 554, 953), 'blanco', B); d.add(ell(472, 1007, 36, 8), 'blanco')
    # jarra
    d.add(ell(610, 875, 26, 34).difference(ell(607, 875, 15, 22)), 'am'); J = blob([(548, 818), (594, 818), (588, 846), (612, 890), (606, 940), (590, 958), (550, 958), (534, 940), (528, 890), (554, 846)])
    for i in range(9): q = polar(571, 790, 30, -150+i*30); d.leaf(571, 815, -160+i*17.5, 82, 24, 'v1', 'v3'); 
    for i in range(6): d.dahlia(*polar(571, 768, 34, i*60), 21, 2, 7, ['r1', 'r4'], 'am')
    d.dahlia(571, 768, 22, 2, 8, ['r2', 'r4'], 'am')
    d.add(J, 'blanco'); d.add(box(520, 862, 620, 874), 'am', J); d.add(box(520, 922, 620, 934), 'b2', J)
    for i in range(8): d.add(poly((522+i*13, 922), (535+i*13, 922), (528.5+i*13, 902)), 'b2', J); d.add(poly((522+i*13, 875), (535+i*13, 875), (528.5+i*13, 894)), 't4', J)
    d.add(ell(571, 818, 25, 7), 'am')
    # pastel
    d.add(ell(560, 1020, 56, 15), 'blanco'); d.add(ell(560, 1018, 46, 11), 't1'); d.add(poly((522, 1012), (598, 1004), (598, 984), (522, 992)), 'w6'); d.add(poly((522, 1001), (598, 993), (598, 988), (522, 996)), 'r1'); d.add(poly((522, 992), (598, 984), (572, 972), (530, 976)), 'blanco'); d.add(circ(562, 972, 9), 'r1')
    return d

def biblioteca():
    lib = ['l1', 'l2', 'l3', 'l4', 'l5', 'l6', 'l7', 'l8', 'l9', 'l0']
    d = Drawing('biblioteca', 'Rincón de lectura', 1000, 1250, dict(w1='#5e3220', w2='#84492b', w3='#a9673a', w4='#cf9355', f='#3a1f17', l1='#a62b36', l2='#1f5d57', l3='#d9a035', l4='#2c4a80', l5='#7c4078', l6='#c9683a', l7='#e8d6ae', l8='#5b8a5a', l9='#7fb0c9', l0='#d98a97', oro='#eec352', c1='#fbe6b7', c2='#f8cf94', c3='#f3ab78', c4='#e58878', o1='#d9562b', o2='#ef9030', o3='#f6c544', o4='#9f3423', v1='#24553c', v2='#4a8a50', v3='#93bd66',
        s1='#23636b', s2='#38919a', s3='#83c5c2', cr='#fdf4dd', cr2='#ead7b4', r1='#8f2438', r2='#c84a55', gr='#8b8a93', gr2='#5c5b68', gr3='#c7c6cd', bl='#ffffff', ne='#241a1c', ros='#ee9aa0'), 83,
        tex={**dict.fromkeys(['w1', 'w2', 'w3', 'w4'], ('ondas', 11, 110)), 'w2:v': ('ondas', 10, 110, 90), 'w3:v': ('ondas', 10, 110, 90), **dict.fromkeys(['c1', 'c2', 'c3', 'c4'], ('ondas', 22, 90)), **dict.fromkeys(['o1:h', 'o2:h', 'o3:h', 'o4:h', 'v1:h', 'v2:h', 'v3:h'], ('hojas', 12)), **dict.fromkeys(['s1:r', 's2:r'], ('rombos', 27)), **dict.fromkeys(['gr:p', 'gr2:p', 'gr3:p'], ('ondas', 12, 34, 20)), 'cr:k': ('zigzag', 15, 9), 'r2:k': ('zigzag', 15, 9), 's3:k': ('zigzag', 15, 9)})
    R = d.R
    d.add(box(0, 0, 1000, 900), 'w2:v'); d.add(box(0, 0, 1000, 34), 'w3'); d.add(box(0, 34, 1000, 46), 'w1')
    def libros(x0, x1, y0, y1, obj=None):
        d.add(box(x0, y0, x1, y1), 'f'); x = x0+3; last = None; h = y1-y0; mid = (x0+x1)/2
        while x < x1-12:
            if obj and mid-32 < x < mid+34: obj(mid+3, y1); x = mid+38; continue
            w = min(R.uniform(12, 23), x1-3-x); hh = h*R.uniform(.66, .93); c = R.choice([q for q in lib if q != last]); last = c; b = R.choice([q for q in lib+['oro', 'cr'] if q != c]); k = R.randrange(5)
            fl = (lambda g: g)
            if R.random() < .1 and x+w+20 < x1 and w < 19: fl = lambda g, x=x: affinity.rotate(g, -9, origin=(x, y1)); x += 9
            d.add(fl(box(x, y1-hh, x+w, y1)), c)
            bnd = {0: [(.1, .17), (.8, .9)], 1: [(.2, .5)], 2: [(.12, .18), (.24, .3), (.76, .83)], 3: [(.62, .86)], 4: [(.08, .15), (.4, .6), (.84, .91)]}[k]
            for a, e in bnd: d.add(fl(box(x, y1-hh*(1-a), x+w, y1-hh*(1-e))), b)
            if k in (1, 3): z = .35 if k == 1 else .74; d.add(fl(ell(x+w/2, y1-hh*(1-z), w*.27, hh*.07)), 'oro')
            x += w
    def reloj(x, y): d.add(blob([(x-30, y), (x-30, y-42), (x, y-78), (x+30, y-42), (x+30, y)], 5), 'w4'); d.add(circ(x, y-40, 22), 'oro'); d.add(circ(x, y-40, 17), 'cr'); d.ink([(x, y-40), (x, y-52)], 2.5, False); d.ink([(x, y-40), (x+9, y-36)], 2.5, False)
    def globo(x, y): d.add(box(x-20, y-8, x+20, y), 'w4'); d.add(box(x-3, y-22, x+3, y-6), 'oro'); C = circ(x, y-48, 29); d.add(C, 'l9'); d.add(blob([(x-20, y-62), (x-2, y-70), (x+4, y-52), (x-10, y-38), (x-18, y-46)]), 'v2', C); d.add(blob([(x+8, y-50), (x+24, y-58), (x+26, y-36), (x+10, y-30)]), 'v3', C)
    def planta(x, y):
        for i in range(11): d.leaf(x, y-26, -90+(i-5)*24, 46, 16, 'v1', 'v3')
        d.add(poly((x-20, y-32), (x+20, y-32), (x+14, y), (x-14, y)), 'l6'); d.add(box(x-23, y-36, x+23, y-26), 'c3')
    def marco(x, y): d.add(box(x-28, y-78, x+28, y), 'oro'); d.add(box(x-20, y-70, x+20, y-8), 'l9'); d.add(poly((x-20, y-8), (x-6, y-38), (x+6, y-20), (x+12, y-28), (x+20, y-8)), 'v2'); d.add(circ(x+8, y-56, 7), 'o3')
    def jarron(x, y):
        for i in range(5): d.daisy(x+(i-2)*12, y-72-(i % 2)*9, 13, 6, ['ros', 'r2'], ['oro'])
        J = blob([(x-9, y-62), (x+9, y-62), (x+24, y-30), (x+14, y), (x-14, y), (x-24, y-30)]); d.add(J, 'cr'); [d.add(petal(x-18+i*9, y-44, 90, 30, 9), 'l4' if i % 2 else 'l9', J) for i in range(5)]
    def vela(x, y): 
        for q, h in ((-20, 40), (4, 56), (24, 32)): d.add(box(x+q-8, y-h, x+q+8, y), 'cr'); d.add(petal(x+q, y-h+2, -90, 22, 12, .7, .8), 'o2'); d.add(petal(x+q, y-h+1, -90, 13, 6.5, .7, .8), 'o3')
    ob = [reloj, None, globo, planta, None, marco, None, vela, jarron, None, planta, globo, None, reloj, vela, None, jarron, None]
    k = 0
    for x0, x1 in ((22, 292), (708, 978)):
        for i in range(7): y0 = 60+i*112; libros(x0, x1, y0, y0+96, ob[k % len(ob)]); k += 1; d.add(box(x0-8, y0+96, x1+8, y0+112), 'w3')
        for x in (x0-14, x1): d.add(box(x, 46, x+14, 850), 'w4' if x < x1 else 'w3:v')
    libros(322, 678, 60, 146); d.add(box(306, 146, 694, 162), 'w3')
    # ventana en arco con otoño
    V = box(332, 330, 668, 690).union(ell(500, 330, 168, 152)); d.add(V.buffer(20), 'w4'); d.add(V.buffer(8), 'w1'); d.bands(170, 700, ['l9', 'c1', 'c1', 'c2', 'c1', 'c2', 'c3', 'c4'], 10, 1, 320, 680, V)
    d.add(circ(585, 330, 34), 'cr', V); d.add(circ(585, 330, 25), 'o3', V)
    for pts, c in (([(330, 520), (420, 470), (520, 510), (670, 460)], 'l5'), ([(330, 580), (450, 540), (560, 575), (670, 540)], 'v1:h'), ([(330, 640), (480, 600), (670, 630)], 'v3:h')): d.add(Polygon(curve(pts, False)+[(670, 700), (330, 700)]).buffer(0), c, V)
    for x, y, r, c, e in ((390, 480, 62, 'o1', 'o2'), (610, 500, 58, 'o2', 'o3'), (500, 540, 44, 'o4', 'o1'), (350, 580, 46, 'o3', 'o2'), (655, 600, 40, 'o4', 'o1'), (450, 610, 34, 'o2', 'o3')):
        d.add(box(x-6, y, x+6, y+r*1.9), 'w1', V); 
        for sx, sy, s, q in ((0, 0, 1, c), (-.45, .3, .6, c), (.45, .3, .6, c), (-.15, -.25, .6, e), (.2, .1, .45, e)): d.add(ell(x+sx*r, y+sy*r, r*s, r*s*.9), q+':h', V)
    for _ in range(14): d.leaf(R.uniform(345, 640), R.uniform(230, 650), R.uniform(0, 360), 24, 14, 'o1', 'o3')
    for g in (box(493, 176, 507, 692), box(330, 322, 670, 334), box(330, 505, 670, 517)): d.add(g, 'w4', V)
    # cortinas cortas y banco con cojines
    for s in (0, 1):
        d.xf = [lambda g: mirror(g, 500)] if s else None
        for i in range(5): x = 306+i*15; d.add(Polygon(curve([(x, 172), (x-i*2, 400), (x-i*7, 540), (x-i*2, 700)], False)+curve([(x+15, 172), (x+13-i*2, 400), (x+8-i*7, 540), (x+13-i*2, 700)], False)[::-1]).buffer(0), 'r2' if i % 2 else 'r1')
        d.add(box(300, 528, 352, 545), 'oro')
        d.xf = None
    d.add(box(296, 160, 704, 176), 'oro')
    d.add(box(300, 690, 700, 740), 'l4'); 
    for i in range(12): d.add(box(300+i*33.4, 690, 317+i*33.4, 740), 'l9')
    d.add(box(300, 740, 700, 860), 'w3'); [d.add(box(312+i*97, 756, 397+i*97, 846), 'w1') or d.add(box(322+i*97, 766, 387+i*97, 836), 'w4') for i in range(4)]
    for (x, y, a, cs, m) in ((350, 640, -10, ['r1', 'cr', 'oro', 's1'], 'trzt'), (440, 645, 7, ['s1', 'oro', 'cr', 'l6'], 'crrc'), (630, 640, 10, ['l5', 'cr', 'l0', 'oro'], 'zrpz')):
        d.xf = [lambda g, a=a, x=x, y=y: affinity.rotate(g, a, origin=(x, y))]; Q = Quad((x-48, y-44), (x+48, y-44), (x+48, y+46), (x-48, y+46), 6); d.add(Q.cell(-.06, -.06, 1.06, 1.06), cs[2]); d.bandas(Q, cs, m, 6); d.xf = None
    # suelo y alfombra
    d.add(box(0, 850, 1000, 1250), 'w2'); [d.add(box(0, 850+i*50, 1000, 875+i*50), 'w3') for i in range(8)]; d.add(box(0, 842, 1000, 862), 'w4')
    ex = lambda a, k=1: (500+470*k*math.cos(a), 1085+140*k*math.sin(a))
    for f, c in ((1, 'r1'), (.95, 'oro'), (.91, 's1'), (.72, 'cr2'), (.68, 'r2'), (.45, 'oro'), (.41, 'l4')): d.add(ell(500, 1085, 470*f, 140*f), c)
    for i in range(40):
        a = i*math.pi/20; b = a+math.pi/40; d.add(poly(ex(a, .9), ex(b, .75), ex(a+math.pi/20, .9)), 's3' if i % 2 else 'cr'); d.add(poly(ex(a, .67), ex(b, .57), ex(a+math.pi/20, .67)), 'cr'); d.add(poly(ex(a+.03, .56), ex(b, .47), ex(a+.13, .56)), 'l6')
        q = ex(b, 1.0); d.add(petal(*q, math.degrees(math.atan2(math.sin(b)*140, math.cos(b)*470)), 25, 15, .8, .5), 'cr')
    # sillón orejero
    for x in (105, 385): d.add(poly((x, 1090), (x+30, 1090), (x+22, 1160), (x+8, 1160)), 'w1')
    d.add(blob([(100, 700), (130, 590), (200, 545), (270, 535), (340, 545), (410, 590), (440, 700), (430, 860), (420, 960), (120, 960), (110, 860)]), 's1'); d.add(blob([(140, 720), (160, 620), (215, 580), (270, 572), (325, 580), (380, 620), (400, 720), (395, 960), (145, 960)]), 's2:r')
    for j in range(5):
        for i in range(6): x = 160+i*38+(19 if j % 2 else 0); y = 640+j*48; d.add(circ(x, y, 5.5), 'oro') if 165 < x < 380 else None
    d.add(blob([(140, 930), (270, 915), (400, 930), (412, 985), (270, 1000), (128, 985)]), 's3'); d.add(box(115, 985, 425, 1095), 's1'); [d.add(petal(130+i*28, 985, 90, 108, 26, .9, .4), 's2') for i in range(11)]
    for s in (0, 1):
        d.xf = [lambda g: mirror(g, 270)] if s else None
        d.add(blob([(70, 860), (100, 832), (140, 850), (152, 900), (148, 1000), (150, 1100), (72, 1100), (64, 980)]), 's2'); d.add(circ(108, 880, 36), 's1'); d.add(circ(108, 880, 25), 's3'); d.add(circ(108, 880, 12), 's1'); [d.add(circ(108, 945+i*32, 5), 'oro') for i in range(5)]
        d.xf = None
    # manta
    M = Quad((300, 560), (420, 610), (438, 900), (300, 870)); d.add(M.cell(-.04, 0, 1.04, 1), 'cr'); d.bandas(M, ['r2', 'cr', 'oro', 'v2', 'l6'], 'crzcrtcr', 5)
    for i in range(13): a, b = M(i/13, 1), M((i+1)/13, 1); d.add(poly(a, b, (b[0], b[1]+28), (a[0]+2, a[1]+28)), ['cr', 'r2', 'oro'][i % 3])
    Q = Quad((165, 800), (262, 790), (270, 905), (160, 910), 7); d.add(Q.cell(-.06, -.06, 1.06, 1.06), 'oro'); d.bandas(Q, ['l5', 'cr', 'l0', 'oro'], 'trcrt', 6)
    d.add(poly((282, 922), (330, 908), (384, 926), (334, 944)), 'l1'); d.add(poly((288, 918), (331, 904), (333, 936)), 'cr'); d.add(poly((331, 904), (378, 921), (333, 936)), 'cr2')
    # mesita con lámpara y té
    for x, a in ((660, 12), (790, -12)): d.add(poly((x-8, 900), (x+8, 900), (x+8-a, 1080), (x-8-a, 1080)), 'w1')
    d.add(ell(725, 905, 120, 30), 'w1'); d.add(ell(725, 897, 120, 30), 'w4'); d.add(ell(725, 896, 88, 20), 'cr'); [d.add(ell(725+76*math.cos(i*.628), 896+16*math.sin(i*.628), 11, 4.5), 'ros') for i in range(10)]
    d.add(blob([(752, 885), (770, 850), (756, 815), (772, 780), (788, 780), (804, 815), (790, 850), (808, 885), (780, 896)]), 'l4'); d.add(ell(780, 832, 27, 11), 'oro'); d.add(box(775, 740, 785, 785), 'oro')
    P = lambda u, v: (780+(u-.5)*(90+110*v), 610+145*v+10*math.sin(math.pi*u)*(1 if v else -.6)); 
    for i in range(10): u, w = i/10, (i+1)/10; d.add(Polygon([P(u, 0), P(w, 0), P(w, 1), P(u, 1)]), 'c1' if i % 2 else 'o3'); d.add(Polygon([P(u, .78), P(w, .78), P(w, .9), P(u, .9)]), 'o1' if i % 2 else 'r1'); d.add(petal(*P((u+w)/2, 1), 90, 22, 12, .8, .6), 'oro' if i % 2 else 'r2')
    d.add(ell(672, 902, 42, 11), 'bl'); d.add(ell(698, 874, 13, 13), 'bl'); d.add(ell(698, 874, 7, 7), 'w4'); d.add(blob([(646, 856), (698, 856), (692, 886), (682, 899), (662, 899), (652, 886)]), 'bl'); [d.add(petal(655+i*11, 864, 90, 26, 9), 'r2' if i % 2 else 'v2') for i in range(4)]; d.add(ell(672, 856, 27, 8), 'cr2'); d.add(ell(672, 857, 21, 5.5), 'o4')
    d.ink([(664, 842), (658, 826), (668, 812), (660, 794)], 2.2); d.ink([(680, 842), (674, 826), (684, 812), (678, 798)], 2.2)
    y = 1135
    for w, h, c, b in ((118, 26, 'l1', 'oro'), (100, 22, 'l4', 'cr'), (110, 24, 'l3', 'l5'), (86, 20, 'l8', 'cr')): x = 868-w/2+R.uniform(-9, 9); d.add(box(x, y-h, x+w, y), c); d.add(box(x+w*.12, y-h, x+w*.24, y), b); d.add(box(x+w*.74, y-h, x+w*.86, y), b); d.add(box(x+w*.94, y-h+3, x+w+5, y-3), 'cr'); y -= h
    # gato dormido
    d.add(blob([(420, 1130), (450, 1070), (530, 1040), (620, 1046), (680, 1090), (690, 1140), (650, 1175), (540, 1185), (450, 1172)]), 'gr:p'); G = d.layers[-1][0]
    for i in range(6): d.add(petal(545+i*27, 1036+i*4, 92+i*5, 66, 20, .8, .8), 'gr2', G)
    T = tube([(676, 1110), (690, 1165), (610, 1192), (520, 1188), (470, 1176)], 17); d.add(T, 'gr:p'); [d.add(ell(655-i*36, 1180+i*2, 7, 26, 8), 'gr2', T) for i in range(5)]; d.add(circ(474, 1177, 17), 'bl', T)
    d.add(poly((414, 1112), (412, 1052), (458, 1084)), 'gr2'); d.add(poly((486, 1086), (524, 1050), (528, 1112)), 'gr2'); d.add(poly((421, 1100), (420, 1066), (448, 1086)), 'ros'); d.add(poly((494, 1090), (518, 1066), (520, 1100)), 'ros')
    d.add(blob([(470, 1076), (520, 1092), (536, 1130), (512, 1164), (470, 1172), (428, 1164), (404, 1130), (420, 1092)]), 'gr3:p'); [d.add(petal(470+q*15, 1072+abs(q)*4, 90, 32, 11), 'gr2') for q in (-1, 0, 1)]
    d.add(ell(456, 1148, 17, 12), 'bl'); d.add(ell(484, 1148, 17, 12), 'bl'); d.add(poly((462, 1134), (478, 1134), (470, 1143)).buffer(2), 'ros'); d.ink([(430, 1124), (440, 1131), (452, 1125)], 3); d.ink([(488, 1125), (500, 1131), (510, 1124)], 3)
    for s in (-1, 1): [d.ink([(470+s*24, 1145+i*5), (470+s*80, 1140+i*10)], 1.6, False) for i in range(3)]
    # ovillo
    d.add(circ(800, 1175, 38), 'r2'); C = d.layers[-1][0]; [d.add(ell(800, 1175, 38, 6+i*8, 35).difference(ell(800, 1175, 38, 2+i*8, 35)), 'ros', C) for i in (0, 1, 2, 3)]; d.ink([(830, 1198), (880, 1215), (930, 1200), (980, 1222)], 4)
    return d

SCENES = [terraza, biblioteca]
