"""Genera los 12 dibujos especiales en la misma carpeta de trabajo que generar.py. Uso: python3 tools/build.py carpeta [id ...]
OJO: si cambian las zonas de un dibujo, se pierde el progreso guardado de ese dibujo."""
import sys, os, json; from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenes_a, scenes_b, scenes_c; from mini import mini; from formato import codificar, decodificar; from generar import revisar
S = [*scenes_c.SCENES, *scenes_a.SCENES, *scenes_b.SCENES]; out = sys.argv[1]
def one(f):
    d = f()
    if len(sys.argv) > 2 and d.id not in sys.argv[2:]: return True
    try:
        j = d.build(); c = codificar(j); revisar(decodificar(c)); b = f'{out}/{d.id}'; mini(j, 480, 600).save(b+'.png'); open(b+'.bin', 'wb').write(c)
        open(b+'.json', 'w').write(json.dumps([d.id, d.name, len(j['regions']), len(j['colors'])], ensure_ascii=False)); print(d.id, len(j['regions']), len(j['colors']), len(c), flush=True); return True
    except Exception as e: print('ERROR', d.id, repr(e)[:300], flush=True); return False
if __name__ == '__main__':
    os.makedirs(out, exist_ok=True)
    with Pool(min(len(S), os.cpu_count() or 2)) as p: sys.exit(0 if all(p.map(one, S, 1)) else 'Hay dibujos con errores')
