"""Hoja de muestras: python3 tools/muestra.py salida.png nivel|-1 n familia..."""
import sys, os, time, traceback; from multiprocessing import Pool; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import familias; from mini import mini; from PIL import Image
F = {f[0]: f for f in familias.FAMILIAS}
def uno(t):
    fam, i, q = t; t0 = time.time()
    try: j = F[fam][3](f'{fam}-{i}', f'{F[fam][2]} {i}', i, q).build(); return t, mini(j, 360, 450, 1), len(j['regions']), len(j['colors']), time.time()-t0
    except Exception as e: return t, None, traceback.format_exc()[-600:], 0, 0
if __name__ == '__main__':
    out, q, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); fs = sys.argv[4:]; T = [(f, i, q if q >= 0 else i % 3) for f in fs for i in range(1, n+1)]
    with Pool(4) as p: R = p.map(uno, T, 1)
    im = Image.new('RGB', (365*n, 455*len(fs)), 'gray')
    for k, (t, m, r, c, s) in enumerate(R):
        if m is None: print('ERROR', t, r); continue
        im.paste(m, (365*(k % n), 455*(k//n))); print(t, r, c, round(s, 1), end=' | ')
    im.save(out); print()
