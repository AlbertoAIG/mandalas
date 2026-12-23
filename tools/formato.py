"""Formato compacto de los dibujos: cabecera JSON + enteros varint (diferencias en zigzag), todo en deflate-raw.
Las coordenadas van en quintos de unidad; en el JSON, los anillos van en décimas (siempre pares)."""
import json, zlib
def codificar(j):
    o = bytearray()
    def u(n):
        while n > 127: o.append(n & 127 | 128); n >>= 7
        o.append(n)
    z = lambda n: u(n*2 if n >= 0 else -n*2-1); q = lambda v: round(v*5)
    def pts(a, x, y):
        u(len(a)//2)
        for i in range(0, len(a), 2): X, Y = a[i]//2, a[i+1]//2; z(X-x); z(Y-y); x, y = X, Y
    h = json.dumps(dict(id=j['id'], name=j['name'], w=j['w'], h=j['h'], v=j['v'], colors=j['colors']), ensure_ascii=False, separators=(',', ':')).encode(); u(len(h)); o += h
    u(len(j['regions'])); c0 = x0 = y0 = 0
    for c, x, y, r, an in j['regions']:
        x, y = q(x), q(y); z(c-c0); z(x-x0); z(y-y0); u(q(r)); u(len(an)); c0, x0, y0 = c, x, y
        for a in an: pts(a, x, y)
    u(len(j['bold'])); x0 = y0 = 0
    for a in j['bold']: pts(a, x0, y0); x0, y0 = a[0]//2, a[1]//2
    u(len(j['ink'])); x0 = y0 = 0
    for w, a in j['ink']: u(q(w)); pts(a, x0, y0); x0, y0 = a[0]//2, a[1]//2
    k = zlib.compressobj(9, zlib.DEFLATED, -15, 9); return k.compress(bytes(o))+k.flush()
def decodificar(b):
    b = zlib.decompress(b, -15); i = 0
    def u():
        nonlocal i; n = s = 0
        while True:
            c = b[i]; i += 1; n |= (c & 127) << s; s += 7
            if c < 128: return n
    def z(): n = u(); return n >> 1 if n % 2 == 0 else -(n+1 >> 1)
    def pts(x, y):
        a = []
        for _ in range(u()): x += z(); y += z(); a += [x*2, y*2]
        return a
    n = u(); j = json.loads(b[i:i+n]); i += n; j['regions'] = []; c = x = y = 0
    for _ in range(u()): c += z(); x += z(); y += z(); r = u(); j['regions'].append([c, x/5, y/5, r/5, [pts(x, y) for _ in range(u())]])
    j['bold'] = []; x = y = 0
    for _ in range(u()): a = pts(x, y); x, y = a[0]//2, a[1]//2; j['bold'].append(a)
    j['ink'] = []; x = y = 0
    for _ in range(u()): w = u()/5; a = pts(x, y); x, y = a[0]//2, a[1]//2; j['ink'].append([w, a])
    assert i == len(b); return j
