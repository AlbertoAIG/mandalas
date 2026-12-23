"""Miniaturas de un dibujo ya calculado (Pillow)."""
from PIL import Image, ImageDraw
def mini(j, w=280, h=350, fuerza=.45, ss=3, fondo='#ffffff'):
    k = min(w/j['w'], h/j['h'])*ss; im = Image.new('RGB', (w*ss, h*ss), fondo); g = ImageDraw.Draw(im); ox, oy = (w*ss-j['w']*k)/2, (h*ss-j['h']*k)/2
    p = lambda a: [(a[i]*k/10+ox, a[i+1]*k/10+oy) for i in range(0, len(a), 2)]
    mez = lambda c: tuple(round(255+(int(c[i:i+2], 16)-255)*fuerza) for i in (1, 3, 5)); cs = [mez(c) for c in j['colors']]
    def tam(r): a = r[4][0]; return -(max(a[0::2])-min(a[0::2]))*(max(a[1::2])-min(a[1::2]))
    lin = tuple(round(v+(255-v)*(1-fuerza)*.75) for v in (70, 72, 82)); neg = tuple(round(v+(255-v)*(1-fuerza)*.5) for v in (21, 23, 28))
    for r in sorted(j['regions'], key=tam): q = p(r[4][0]); g.polygon(q, fill=cs[r[0]]); g.line(q+q[:1], fill=lin, width=1)
    for a in j['bold']: q = p(a); g.line(q+q[:1], fill=neg, width=max(1, round(1.7*k)))
    for t, a in j['ink']: g.line(p(a), fill=neg, width=max(1, round(t*k)))
    return im.resize((w, h), Image.LANCZOS)
