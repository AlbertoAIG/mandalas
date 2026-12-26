'use strict';
const $ = id => document.getElementById(id);
const NEGRO = '#15171c', FONDO = '#f3f1ec';
const leer = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } };
const escribir = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch { return false; } };
const num = n => n.toLocaleString('es-ES');
const quieto = matchMedia('(prefers-reduced-motion:reduce)').matches;
const opciones = Object.assign({ resaltar: true, arrastrar: false }, leer('opciones', {}));

/* ---------- datos ---------- */
const NIVELES = ['Menos complejos', 'Complejos', 'Muy complejos'], POR_LOTE = 24;
let cat = null, especiales, familias;
const ESPERA = 12000; // sin recibir nada durante este tiempo, la red se da por perdida
/** Descarga completa o error: nunca devuelve un archivo a medias, ni la página de bienvenida de una wifi pública */
async function bajarEntero(url) {
  const corte = new AbortController(); let reloj; const seguir = () => { clearTimeout(reloj); reloj = setTimeout(() => corte.abort(), ESPERA); };
  try {
    seguir(); const r = await fetch(url, { signal: corte.signal }), tipo = r.headers.get('content-type') || '';
    if (!r.ok || tipo.includes('html')) throw new Error('respuesta inesperada ' + r.status);
    const trozos = [], l = r.body.getReader(); for (;;) { seguir(); const { done, value } = await l.read(); if (done) break; trozos.push(value); }
    const b = new Blob(trozos, { type: tipo }), n = +r.headers.get('content-length'); if (!b.size || (n && !r.headers.get('content-encoding') && n !== b.size)) throw new Error('incompleto');
    return b;
  } finally { clearTimeout(reloj); }
}
/** 'lotes/faro-3.1a2b3c4d.bin' -> 'faro-3.bin': lo que no cambia de una versión a otra */
const pieza = url => String(url).split('/').pop().replace(/\.[0-9a-f]{8}\./, '.');
/** Copia guardada de una versión anterior del mismo lote (mismos dibujos, otros colores) */
async function anterior(c, url) { const k = c && (await c.keys()).find(q => pieza(q.url) === pieza(url)); return k && c.match(k); }
/** Lee un archivo grande guardándolo en el dispositivo la primera vez */
async function archivo(url, soloSiFalta) {
  let c = null; try { c = await caches.open('colorines-lotes'); } catch { /* navegación privada o sin https */ }
  const g = c && await caches.match(url);
  if (g) return soloSiFalta ? null : g;
  let b; try { try { b = await bajarEntero(url); } catch (e) { if (!navigator.onLine || e.name === 'AbortError') throw e; await new Promise(r => setTimeout(r, 800)); b = await bajarEntero(url); } } catch (e) { const v = !soloSiFalta && await anterior(c, url).catch(() => null); if (v) return v; throw e; }
  if (c) { try { await c.put(url, new Response(b)); } catch (e) { if (soloSiFalta) throw Object.assign(new Error('sin espacio'), { lleno: true }); } }
  return new Response(b);
}
/** Cambia los lotes guardados de versiones anteriores por los actuales; hasta tener el nuevo no se borra el viejo */
let renovando = false;
async function renovar() {
  if (renovando || !('caches' in window)) return; renovando = true;
  try {
    const c = await caches.open('colorines-lotes'), hoy = new Map(cat.flatMap(q => q.lotes.map((l, a) => [q, l, a])).flatMap(([q, l, a]) => ['.bin', '.webp'].map(x => [pieza(rutaLote(l) + x), { u: rutaLote(l) + x, q, l, a }])));
    for (const k of await c.keys()) {
      const n = hoy.get(pieza(k.url)); if (n && k.url === new URL(n.u, location.href).href) continue;
      if (n) { await archivo(n.u, true); if (n.u.endsWith('.bin')) await repintar(n); }
      await c.delete(k);
    }
  } catch { /* sin conexión o sin espacio: se intenta otra vez al volver la red o al abrir */ } finally { renovando = false; }
}
/** Rehace con los colores nuevos las miniaturas de los dibujos empezados de un lote */
async function repintar({ q, l, a }) {
  if (ultimoLote.f === l.f) ultimoLote = {};
  for (let i = 0; i < l.n.length; i++) { const id = q.ids ? q.ids[i] : `${q.id}-${a * POR_LOTE + i + 1}`; if (d && d.id === id) continue; cargados.delete(id); if (leer('p:' + id, {}).n) try { const x = await cargar(id); x.cambiado = true; await guardarMini(x); } catch { /* se rehará al abrirlo */ } }
}
const rutaLote = l => `lotes/${l.f}`;
/** Dónde está un dibujo: colección, lote, posición, nombre y número de zonas */
function buscar(id) {
  const e = especiales.ids.indexOf(id); if (e >= 0) return { id, col: especiales, lote: especiales.lotes[0], i: e, nombre: especiales.nombres[e], n: especiales.lotes[0].n[e] };
  const [, f, k] = /^(.+)-(\d+)$/.exec(id) || [], col = familias.find(q => q.id === f), lote = col && k > 0 && col.lotes[(k - 1) / POR_LOTE | 0], i = (k - 1) % POR_LOTE;
  return lote && lote.n[i] ? { id, col, lote, i, nombre: `${col.uno} ${k}`, n: lote.n[i] } : null;
}
let ultimoLote = {};
async function bytes(m) {
  if (ultimoLote.f !== m.lote.f) ultimoLote = { f: m.lote.f, b: await (await archivo(rutaLote(m.lote) + '.bin')).arrayBuffer() };
  const b = ultimoLote.b, n = new DataView(b).getUint32(0, true), t = new Uint32Array(b.slice(4, 4 + n * 4));
  let o = 4 + n * 4; for (let i = 0; i < m.i; i++) o += t[i];
  return new Uint8Array(await new Response(new Blob([new Uint8Array(b, o, t[m.i])]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());
}
const cargados = new Map();
async function cargar(id) {
  if (cargados.has(id)) return cargados.get(id);
  const m = buscar(id); let b;
  try { b = await bytes(m); } catch (e) {
    // Si lo guardado estaba dañado, se borra y se vuelve a descargar
    ultimoLote = {}; const c = await caches.open('colorines-lotes').catch(() => null); if (!c || !await c.delete(rutaLote(m.lote) + '.bin')) throw e; b = await bytes(m);
  }
  let i = 0;
  const u = () => { let n = 0, s = 0, c; do { c = b[i++]; n |= (c & 127) << s; s += 7; } while (c > 127); return n; }, z = () => { const n = u(); return n & 1 ? -(n + 1 >> 1) : n >> 1; };
  // Un trazo: puntos en quintos de unidad, cada uno como diferencia con el anterior
  let X = 0, Y = 0;
  const trazo = (p, x, y) => {
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; const n = u();
    for (let k = 0; k < n; k++) { x += z(); y += z(); if (k) p.lineTo(x / 5, y / 5); else { p.moveTo(x / 5, y / 5); X = x; Y = y; } if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
    return [x0 / 5, y0 / 5, x1 / 5, y1 / 5];
  };
  const lee2 = d => { // Obras de arte: las fronteras se guardan una sola vez y cada zona encadena las suyas
    const n = u(), C = Array.from({ length: n }, u); let x = 0, y = 0;
    for (const c of C) { x += z(); y += z(); d.zonas.push({ c, x: x / 5, y: y / 5, r: u() / 5 }); }
    const A = []; let m = 0; for (let k = u(); k--;) { m += z(); const t = u(), o = m - (t >> 2); A.push({ i: t & 2 ? m : o, d: t & 2 ? o : m, g: t & 1 }); }
    for (const a of A) a.p = new Int32Array(2 * u());
    let X = 0, Y = 0; const S = d.zonas.map(() => new Map()), pon = (q, k, v) => { if (q >= 0) { const l = S[q].get(k); if (l) l.push(v); else S[q].set(k, [v]); } };
    A.forEach((a, e) => { const p = a.p; let q = X, w = Y; for (let k = 0; k < p.length; k += 2) { p[k] = q += z(); p[k + 1] = w += z(); } [X, Y] = p; const s = X * 1e5 + Y, f = q * 1e5 + w; pon(a.i, s, [e, f]); pon(a.d, f, [-e - 1, s]); });
    d.zonas.forEach((o, q) => {
      const s = S[q], P = new Path2D(), b = [1e9, 1e9, -1e9, -1e9];
      for (const [k0, l0] of s) while (l0.length) {
        let k = k0, l, ini = true;
        while ((l = s.get(k)) && l.length) {
          const [e, sig] = l.pop(), p = A[e < 0 ? -e - 1 : e].p, N = p.length; k = sig;
          for (let h = ini ? 0 : 2; h < N; h += 2) { const h2 = e < 0 ? N - 2 - h : h, x = p[h2] / 5, y = p[h2 + 1] / 5; if (ini) { P.moveTo(x, y); ini = false; } else P.lineTo(x, y); if (x < b[0]) b[0] = x; if (x > b[2]) b[2] = x; if (y < b[1]) b[1] = y; if (y > b[3]) b[3] = y; }
        }
        P.closePath();
      }
      o.p = P; o.b = b;
    });
    for (const a of A) if (a.g) { const p = new Path2D(), b = [1e9, 1e9, -1e9, -1e9]; for (let h = 0; h < a.p.length; h += 2) { const x = a.p[h] / 5, y = a.p[h + 1] / 5; if (h) p.lineTo(x, y); else p.moveTo(x, y); b[0] = Math.min(b[0], x); b[1] = Math.min(b[1], y); b[2] = Math.max(b[2], x); b[3] = Math.max(b[3], y); } d.tinta.push({ w: 1.7, p, b }); }
  };
  const n = u(), j = JSON.parse(new TextDecoder().decode(b.subarray(i, i + n))); i += n;
  if (j.id !== id) throw new Error('lote equivocado');
  const d = { id, nombre: j.name, w: j.w, h: j.h, v: j.v, colores: j.colors, zonas: [], gruesas: [], tinta: [] };
  if (j.t === 2) lee2(d); else {
    let c = 0, x = 0, y = 0;
    for (let k = u(); k--;) { c += z(); x += z(); y += z(); const r = u() / 5, p = new Path2D(); let caja; for (let a = u(), q = 0; q < a; q++) { const e = trazo(p, x, y); p.closePath(); caja ??= e; } d.zonas.push({ c, x: x / 5, y: y / 5, r, p, b: caja }); }
    X = Y = 0; for (let k = u(); k--;) { const p = new Path2D(), e = trazo(p, X, Y); p.closePath(); d.gruesas.push({ p, b: e }); }
    X = Y = 0; for (let k = u(); k--;) { const w = u() / 5, p = new Path2D(); d.tinta.push({ w, p, b: trazo(p, X, Y) }); }
  }
  d.zonas.forEach(repetir);
  d.hechas = new Uint8Array(d.zonas.length);
  const g = leer('p:' + id, null);
  if (g && g.v === d.v) for (const i of descomprimir(g.h)) if (i < d.hechas.length) d.hechas[i] = 1;
  cargados.set(id, d); if (cargados.size > 2) cargados.delete(cargados.keys().next().value);
  return d;
}
// Las zonas muy largas llevan el número repetido, para verlo sin tener que desplazarse
const ayuda = document.createElement('canvas').getContext('2d');
function repetir(z) {
  const w = z.b[2] - z.b[0], h = z.b[3] - z.b[1], ancha = w > h, L = Math.max(w, h), paso = Math.max(70, z.r * 9);
  if (L < paso * 1.6) return;
  const [l0, t0, t1] = ancha ? [z.b[0], z.b[1], z.b[3]] : [z.b[1], z.b[0], z.b[2]], c0 = ancha ? z.x : z.y, m = z.r * .6; z.mas = [];
  for (let l = c0 - Math.floor((c0 - l0) / paso) * paso; l < l0 + L; l += paso) {
    if (Math.abs(l - c0) < paso / 2) continue;
    for (let t = t0 + m; t < t1; t += z.r / 3) {
      const [x, y] = ancha ? [l, t] : [t, l];
      if ([[0, 0], [m, 0], [-m, 0], [0, m], [0, -m], [m * .7, m * .7], [-m * .7, m * .7], [m * .7, -m * .7], [-m * .7, -m * .7]].every(([a, b]) => ayuda.isPointInPath(z.p, x + a, y + b, 'evenodd'))) { z.mas.push([x, y]); break; }
    }
  }
}
// El progreso se guarda como tramos: "0-12,15,20-31"
function comprimir(h) { const o = []; for (let i = 0; i < h.length; i++) if (h[i]) { const a = i; while (h[i + 1]) i++; o.push(a === i ? '' + a : a + '-' + i); } return o.join(','); }
function descomprimir(s) { const o = []; for (const t of (s || '').split(',')) if (t) { const [a, b = a] = t.split('-').map(Number); for (let i = a; i <= b; i++) o.push(i); } return o; }
let avisado = false;
function guardar(d) {
  const n = d.hechas.reduce((a, b) => a + b, 0);
  const ok = escribir('p:' + d.id, { v: d.v, n, h: comprimir(d.hechas), f: Math.round(Date.now() / 1000) });
  d.cambiado = true;
  if (!ok && !avisado) { avisado = true; aviso('No se puede guardar el progreso en este navegador'); }
}

/* ---------- dibujo ---------- */
let cuadros;
function patron(ctx, k) {
  if (!cuadros) { cuadros = document.createElement('canvas'); cuadros.width = cuadros.height = 20; const g = cuadros.getContext('2d'); g.fillStyle = '#eceef2'; g.fillRect(0, 0, 20, 20); g.fillStyle = '#b4b9c6'; g.fillRect(0, 0, 10, 10); g.fillRect(10, 10, 10, 10); }
  const p = ctx.createPattern(cuadros, 'repeat'); p.setTransform(new DOMMatrix().scale(1 / k)); return p;
}
const fuera = (b, v) => b[2] < v[0] || b[0] > v[2] || b[3] < v[1] || b[1] > v[3];
/** Pinta el dibujo. k = píxeles reales por unidad; x,y = origen en píxeles reales; e = píxeles reales por píxel CSS */
function pintar(ctx, d, k, x, y, e, o) {
  const W = ctx.canvas.width, H = ctx.canvas.height, v = [-x / k, -y / k, (W - x) / k, (H - y) / k];
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = o.fondo || '#fff'; ctx.fillRect(0, 0, W, H);
  ctx.setTransform(k, 0, 0, k, x, y); ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, d.w, d.h);
  const vis = []; for (let i = 0; i < d.zonas.length; i++) if (!fuera(d.zonas[i].b, v)) vis.push(i);
  const pat = o.sel >= 0 && patron(ctx, k);
  for (const i of vis) {
    const z = d.zonas[i];
    if (o.todo || d.hechas[i]) ctx.fillStyle = d.colores[z.c];
    else if (z.c === o.sel) ctx.fillStyle = pat;
    else if (o.velo) { ctx.globalAlpha = o.velo; ctx.fillStyle = d.colores[z.c]; ctx.fill(z.p, 'evenodd'); ctx.globalAlpha = 1; continue; }
    else continue;
    ctx.fill(z.p, 'evenodd');
  }
  lineas(ctx, d, k, e, v, vis, o.mini);
  if (!o.numeros) return;
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  let f = 0; ctx.fillStyle = '#31353f'; ctx.lineJoin = 'round'; ctx.strokeStyle = '#fff';
  for (const i of vis) {
    if (d.hechas[i]) continue;
    const z = d.zonas[i], t = Math.round(Math.min(z.r * (z.c > 8 ? 1.12 : 1.4) * k, 24 * e));
    if (t < 7 * e) continue;
    if (t !== f) { f = t; ctx.font = `600 ${t}px ui-rounded,-apple-system,"Segoe UI",system-ui,sans-serif`; }
    const poner = (a, b) => { const X = a * k + x, Y = b * k + y + t * .05; if (z.c === o.sel) { ctx.lineWidth = t * .28; ctx.strokeText(z.c + 1, X, Y); } ctx.fillText(z.c + 1, X, Y); };
    poner(z.x, z.y); if (z.mas && t > 10 * e) for (const q of z.mas) poner(q[0], q[1]);
  }
}
function lineas(ctx, d, k, e, v, vis, mini) {
  ctx.strokeStyle = NEGRO; ctx.lineJoin = ctx.lineCap = 'round';
  if (mini) ctx.globalAlpha = .4;
  ctx.lineWidth = (mini ? .5 : Math.min(Math.max(.9 * k, .55 * e), 1.3 * e)) / k; for (const i of vis) ctx.stroke(d.zonas[i].p);
  if (mini) ctx.globalAlpha = .8;
  ctx.lineWidth = (mini ? .9 : Math.min(2 * k, 3 * e)) / k; for (const g of d.gruesas) if (!fuera(g.b, v)) ctx.stroke(g.p);
  for (const t of d.tinta) if (!fuera(t.b, v)) { ctx.lineWidth = Math.min(t.w, 6 * e / k); ctx.stroke(t.p); }
  ctx.globalAlpha = 1;
}
/** Colorea una sola zona encima de lo ya pintado (r = radio de la mancha, para la animación) */
function mancha(ctx, d, i, k, x, y, e, m) {
  const z = d.zonas[i]; ctx.save(); ctx.setTransform(k, 0, 0, k, x, y); ctx.clip(z.p, 'evenodd'); ctx.fillStyle = d.colores[z.c];
  if (m) { ctx.beginPath(); ctx.arc(m.x, m.y, m.r, 0, 7); ctx.fill(); } else ctx.fillRect(z.b[0], z.b[1], z.b[2] - z.b[0], z.b[3] - z.b[1]);
  lineas(ctx, d, k, e, z.b, [i]); ctx.restore();
}

/* ---------- galería ---------- */
let guardando = {}, turno = 0, urls = [], ultimaVista = '';
const nuevo = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; };
/** Miniatura con lo ya coloreado, para reconocer los dibujos empezados */
async function guardarMini(q) {
  if (!q?.cambiado) return; q.cambiado = false; await new Promise(r => setTimeout(r, 60)); // primero, que se vea la galería
  const c = document.createElement('canvas'); c.width = 400; c.height = 500; const k = Math.min(400 / q.w, 500 / q.h);
  pintar(c.getContext('2d'), q, k, (400 - q.w * k) / 2, (500 - q.h * k) / 2, 1, { velo: .3, mini: true });
  try { const b = await new Promise(r => c.toBlob(r, 'image/jpeg', .82)); await (await caches.open('colorines-minis')).put('mini/' + q.id, new Response(b)); } catch { /* se usa la miniatura normal */ }
}
function tarjeta(m) {
  const g = leer('p:' + m.id, {}), n = Math.min(g.n || 0, m.n), pc = n === m.n ? 100 : Math.min(99, Math.floor(n / m.n * 100)), b = nuevo('button', 'tarjeta'), f = nuevo('span', 'foto');
  b.append(f, nuevo('b', '', m.nombre), nuevo('small', '', n === 0 ? `${num(m.n)} zonas` : n === m.n ? 'Terminado' : `${pc} %, faltan ${num(m.n - n)}`));
  if (n) { const r = nuevo('span', 'barra'), i = nuevo('i'); i.style.width = Math.max(pc, 2) + '%'; r.append(i); b.append(r); }
  b.onclick = () => { location.hash = m.id; };
  return { m, n, b, f };
}
function recorte(f, url, i, col, fil) { f.style.backgroundImage = `url(${url})`; f.style.backgroundSize = `${col * 100}% ${fil * 100}%`; f.style.backgroundPosition = `${i % col / Math.max(1, col - 1) * 100}% ${Math.floor(i / col) / Math.max(1, fil - 1) * 100}%`; }
/** Pone las miniaturas: la propia si está empezado, si no la de la hoja del lote */
async function fotos(ts, t) {
  const hojas = new Map(); let fallo = false;
  await Promise.all(ts.map(async q => {
    try {
      if (guardando.id === q.m.id) await guardando.p;
      const r = q.n && await caches.match('mini/' + q.m.id).catch(() => null);
      if (r) { const u = URL.createObjectURL(await r.blob()); if (t !== turno) return URL.revokeObjectURL(u); urls.push(u); return recorte(q.f, u, 0, 1, 1); }
      const l = q.m.lote; if (!hojas.has(l.f)) hojas.set(l.f, archivo(rutaLote(l) + '.webp').then(r => r.blob()).then(b => { const u = URL.createObjectURL(b); urls.push(u); return u; }));
      recorte(q.f, await hojas.get(l.f), q.m.i, 6, Math.ceil(l.n.length / 6));
    } catch { fallo = true; }
  }));
  return !fallo;
}
const rejilla = (ts, c) => { const g = nuevo('div', 'tarjetas ' + (c || '')); g.append(...ts.map(q => q.b)); return g; };
/** Dibujos con progreso, del más reciente al más antiguo */
function conProgreso() {
  const o = []; for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (!k.startsWith('p:')) continue; const g = leer(k, {}), m = g.n && buscar(k.slice(2)); if (m) o.push({ m, f: g.f || 0, fin: g.n >= m.n }); }
  return o.sort((a, b) => b.f - a.f);
}
function mostrar(titulo, ...nodos) {
  $('lienzo').hidden = true; $('galeria').hidden = false; d = null; document.title = titulo ? titulo + ' · Colorines' : 'Colorines';
  urls.forEach(u => URL.revokeObjectURL(u)); urls = [];
  $('atras').hidden = !titulo; $('titulo').textContent = titulo || 'Colorines'; $('instalar').hidden = !!titulo || !pedirInstalar(); $('vista').replaceChildren(...nodos.filter(Boolean));
}
const seccion = (h, ...n) => { const s = nuevo('section'); if (h) s.append(nuevo('h2', '', h)); s.append(...n.filter(Boolean)); return s; };
const boton = (x, f, c) => { const b = nuevo('button', c, x); b.onclick = f; return b; };
async function inicio() {
  const t = ++turno, p = conProgreso(), curso = p.filter(q => !q.fin), fin = p.filter(q => q.fin), T1 = curso.slice(0, 4).map(q => tarjeta(q.m)), T2 = especiales.ids.map(id => tarjeta(buscar(id)));
  const cubiertas = (L, hoja) => { const cols = nuevo('div', 'tarjetas pocas'); L.forEach((c, i) => {
    const b = nuevo('button', 'tarjeta'), f = nuevo('span', 'foto'), h = fin.filter(q => q.m.col === c).length, n = c.lotes.reduce((a, l) => a + l.n.length, 0); recorte(f, hoja, i, 6, Math.ceil(L.length / 6));
    b.append(f, nuevo('b', '', c.nombre), nuevo('small', '', h ? `${num(h)} de ${num(n)} terminados` : `${num(n)} dibujos`)); b.onclick = () => { location.hash = `c/${c.id}`; }; cols.append(b);
  }); return cols; }, arte = familias.filter(c => c.arte), otras = familias.filter(c => !c.arte);
  mostrar('', curso.length > 0 && seccion('Sigue coloreando', rejilla(T1, 'pocas'), curso.length > 4 && boton(`Ver los ${num(curso.length)} empezados`, () => { location.hash = 'e/empezados'; })),
    arte.length > 0 && seccion('Obras de arte', nuevo('p', 'nota', 'Cuadros, estampas y telas de verdad, de las colecciones abiertas del Metropolitan Museum de Nueva York.'), cubiertas(arte, 'portadas-arte.webp')), seccion('Los más especiales', rejilla(T2, 'pocas')), seccion('Más colecciones', cubiertas(otras, 'portadas.webp')),
    fin.length > 0 && seccion('', boton(fin.length > 1 ? `Ver mis ${num(fin.length)} terminados` : 'Ver mi dibujo terminado', () => { location.hash = 'e/terminados'; })), descarga(familias, 'Guardar todos los dibujos en el iPad'));
  fotos([...T1, ...T2], t);
}
function lista(cual, pag) {
  const t = ++turno, L = conProgreso().filter(q => q.fin === (cual === 'terminados')), N = Math.max(1, Math.ceil(L.length / POR_LOTE)), k = Math.min(Math.max(1, pag || 1), N), T = L.slice((k - 1) * POR_LOTE, k * POR_LOTE).map(q => tarjeta(q.m));
  mostrar(cual === 'terminados' ? 'Terminados' : 'Empezados', L.length ? rejilla(T) : nuevo('p', 'vacio', 'Aquí aparecerán tus dibujos.'), paginas(k, N, q => `e/${cual}/${q}`)); fotos(T, t);
}
function paginas(k, N, ir) {
  if (N < 2) return null;
  const n = nuevo('nav', 'paginas'), a = boton('Anterior', () => { location.hash = ir(k - 1); }), b = boton('Siguiente', () => { location.hash = ir(k + 1); }); a.disabled = k === 1; b.disabled = k === N;
  n.append(a, nuevo('span', '', `Página ${k} de ${N}`), b); return n;
}
async function coleccion(c, nivel, pag) {
  const t = ++turno, hay = NIVELES.map((_, q) => c.lotes.filter(l => l.q === q)); nivel = hay[nivel]?.length ? nivel : 2;
  const L = hay[nivel], k = Math.min(Math.max(1, pag || 1), L.length), l = L[k - 1], i0 = c.lotes.indexOf(l) * POR_LOTE, T = l.n.map((_, i) => tarjeta(buscar(`${c.id}-${i0 + i + 1}`)));
  const s = nuevo('div', 'niveles'); s.setAttribute('role', 'group'); NIVELES.forEach((x, q) => { const b = boton(x, () => { escribir('nivel', q); location.hash = `c/${c.id}/${q}/1`; }); b.setAttribute('aria-pressed', q === nivel); s.append(b); });
  const g = rejilla(T); mostrar(c.nombre, s, g, paginas(k, L.length, q => `c/${c.id}/${nivel}/${q}`), descarga([c], 'Guardar esta colección en el iPad'));
  const bien = await fotos(T, t); if (t !== turno) return;
  if (!bien) return g.before(nuevo('p', 'vacio', 'Esta página no está guardada en el iPad. Conéctate a internet para verla.'));
  try { await archivo(rutaLote(l) + '.bin', true); } catch { /* se pedirá al abrir un dibujo */ } // la página queda entera sin conexión
}
let bajando = null;
/** Botón que guarda colecciones enteras para usarlas sin conexión */
function descarga(cs, texto) {
  if (!('caches' in window)) return null;
  const caja = nuevo('div', 'descarga'), b = nuevo('button'), p = nuevo('p'); p.setAttribute('role', 'status'); caja.append(b, p); b.hidden = true;
  const todos = cs.flatMap(c => c.lotes).flatMap(l => [[rutaLote(l) + '.webp', l.kw], [rutaLote(l) + '.bin', l.kb]]), mb = L => Math.max(1, Math.round(L.reduce((a, q) => a + q[1], 0) / 1000));
  const faltan = async () => { const h = new Set((await (await caches.open('colorines-lotes')).keys()).map(r => pieza(r.url))); return todos.filter(q => !h.has(pieza(q[0]))); };
  const ver = async nota => { const F = await faltan().catch(() => todos); b.hidden = !F.length; b.textContent = `${texto} (${num(mb(F))} MB)`; b.onclick = () => bajar(F); p.textContent = nota || (F.length ? 'Los dibujos que abres se guardan solos. Con este botón los tienes todos sin internet.' : 'Todo guardado. Se puede usar sin internet.'); };
  async function bajar(F) {
    bajando?.parar(); let hechos = 0, parado = false, fallo = null; const total = mb(F), yo = bajando = { parar: () => { parado = true; } }; b.textContent = 'Parar'; b.onclick = yo.parar;
    const cola = [...F], pinta = () => { p.textContent = `Guardando: ${num(Math.round(hechos / 1000))} de ${num(total)} MB. No cierres la app.`; }; pinta();
    let luz; try { luz = await navigator.wakeLock?.request('screen'); } catch { /* la pantalla puede apagarse */ }
    await Promise.all([0, 1, 2, 3].map(async () => { while (cola.length && !parado && !fallo) { const [u, k] = cola.shift(); try { await archivo(u, true); hechos += k; pinta(); } catch (e) { fallo = e; } } }));
    luz?.release().catch(() => { }); if (bajando === yo) bajando = null;
    ver(fallo ? (fallo.lleno ? 'No queda espacio en el iPad para guardar más dibujos.' : 'Se ha cortado la conexión. Lo ya guardado se conserva; toca otra vez para seguir.') : '');
  }
  ver(); return caja;
}

/* ---------- lienzo ---------- */
const cv = $('c'), cx = cv.getContext('2d', { alpha: false });
const foto = document.createElement('canvas'), fx = foto.getContext('2d', { alpha: false });
const mapa = document.createElement('canvas'), mx = mapa.getContext('2d', { alpha: false });
let d = null, sel = -1, W = 0, H = 0, D = 1, vista = { s: 1, x: 0, y: 0 }, vf = null, coste = 20, ultima = 0, moviendo = false, sucio = true, pedido = 0;
let manchas = [], pulso = null, viaje = null, quedan = [], total = 0, botones = [];

const margen = () => ({ a: 92, b: $('paleta').hidden ? $('fin').offsetHeight + 16 : $('paleta').offsetHeight + 14 });
function ajuste() { const m = margen(), s = Math.min((W - 24) / d.w, (H - m.a - m.b) / d.h); return { s, x: (W - d.w * s) / 2, y: m.a + (H - m.a - m.b - d.h * s) / 2 }; }
function limitar(v) {
  const f = ajuste(), m = margen(); v.s = Math.min(Math.max(v.s, f.s * .9), Math.max(f.s * 18, 9));
  const w = d.w * v.s, h = d.h * v.s, L = W, A = H - m.a - m.b, hol = 70;
  v.x = w <= L ? Math.min(Math.max(v.x, 0), L - w) : Math.min(hol, Math.max(L - w - hol, v.x));
  v.y = h <= A ? Math.min(Math.max(v.y, m.a), m.a + A - h) : Math.min(m.a + hol, Math.max(H - m.b - h - hol, v.y));
  return v;
}
function medir() {
  const r = cv.getBoundingClientRect(); if (!r.width || !d) return;
  const entero = !W || vista.s <= ajuste().s * 1.02, c = [(W / 2 - vista.x) / vista.s, (H / 2 - vista.y) / vista.s];
  W = r.width; H = r.height; D = Math.min(devicePixelRatio || 1, 2);
  cv.width = foto.width = Math.round(W * D); cv.height = foto.height = Math.round(H * D);
  if (entero) vista = ajuste(); else { vista.x = W / 2 - c[0] * vista.s; vista.y = H / 2 - c[1] * vista.s; limitar(vista); }
  sucio = true; pedir();
}
function pedir() { if (!pedido) pedido = requestAnimationFrame(cuadro); }
const resaltada = () => opciones.resaltar ? sel : -1;
function hacerFoto() {
  const t = performance.now();
  pintar(fx, d, vista.s * D, vista.x * D, vista.y * D, D, { fondo: FONDO, sel: resaltada(), numeros: true });
  vf = { ...vista }; sucio = false; ultima = performance.now(); coste = ultima - t;
}
function hacerMapa() { const k = 1300 / Math.max(d.w, d.h); mapa.width = d.w * k; mapa.height = d.h * k; pintar(mx, d, k, 0, 0, 1, { sel: resaltada() }); }
const suave = t => t < .5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2;
function cuadro(t) {
  pedido = 0; if (!d) return;
  if (viaje) {
    const q = Math.min(1, (t - viaje.t) / viaje.d), e = suave(Math.max(0, q)), s = viaje.a.s * (viaje.b.s / viaje.a.s) ** e;
    // El punto de destino se acerca al ritmo del zoom para que el trayecto sea recto
    const f = Math.abs(viaje.b.s - viaje.a.s) < 1e-4 ? e : (1 / viaje.a.s - 1 / s) / (1 / viaje.a.s - 1 / viaje.b.s);
    const ce = v => [(W / 2 - v.x) / v.s, (H / 2 - v.y) / v.s], A = ce(viaje.a), B = ce(viaje.b);
    vista = { s, x: W / 2 - (A[0] + (B[0] - A[0]) * f) * s, y: H / 2 - (A[1] + (B[1] - A[1]) * f) * s };
    if (q >= 1) { vista = viaje.b; viaje = null; }
  }
  const mov = moviendo || !!viaje, cambio = !vf || vf.s !== vista.s || vf.x !== vista.x || vf.y !== vista.y;
  if (sucio || (cambio && (!mov || performance.now() - ultima > Math.max(110, coste * 5)))) hacerFoto();
  cx.setTransform(1, 0, 0, 1, 0, 0);
  if (vf.s !== vista.s || vf.x !== vista.x || vf.y !== vista.y) {
    cx.fillStyle = FONDO; cx.fillRect(0, 0, cv.width, cv.height);
    cx.drawImage(mapa, vista.x * D, vista.y * D, d.w * vista.s * D, d.h * vista.s * D);
    const q = vista.s / vf.s; cx.drawImage(foto, (vista.x - vf.x * q) * D, (vista.y - vf.y * q) * D, cv.width * q, cv.height * q);
  } else cx.drawImage(foto, 0, 0);
  const K = vista.s * D;
  manchas = manchas.filter(m => {
    const q = Math.min(1, (t - m.t) / 320);
    if (q >= 1) { mancha(fx, d, m.i, vf.s * D, vf.x * D, vf.y * D, D); mancha(cx, d, m.i, K, vista.x * D, vista.y * D, D); return false; }
    mancha(cx, d, m.i, K, vista.x * D, vista.y * D, D, { x: m.x, y: m.y, r: m.r * (1 - (1 - Math.max(0, q)) ** 2) }); return true;
  });
  if (pulso) {
    const q = (t - pulso.t) / 1000, z = d.zonas[pulso.i];
    if (q > 7 || d.hechas[pulso.i]) pulso = null;
    else if (q >= 0) {
      const o = quieto ? 0 : Math.sin(q * 5) * 5, r = (Math.hypot(z.b[2] - z.b[0], z.b[3] - z.b[1]) / 2 * vista.s + 14 + o) * D;
      const X = ((z.b[0] + z.b[2]) / 2 * vista.s + vista.x) * D, Y = ((z.b[1] + z.b[3]) / 2 * vista.s + vista.y) * D;
      for (const [w, c] of [[9, '#fff'], [5, '#9c2348']]) { cx.lineWidth = w * D; cx.strokeStyle = c; cx.beginPath(); cx.arc(X, Y, r, 0, 7); cx.stroke(); }
    }
  }
  if (viaje || manchas.length || pulso || (mov && (vf.s !== vista.s || vf.x !== vista.x || vf.y !== vista.y))) pedir();
}
function viajar(b, ms = 600) { viaje = { a: { ...vista }, b: limitar(b), t: performance.now(), d: quieto ? 1 : ms }; pedir(); }

/* ---------- partida ---------- */
async function abrir(id) {
  const t = ++turno, lento = setTimeout(() => { if (t === turno) { $('abriendo').hidden = false; } }, 350); let q;
  try { q = await cargar(id); } catch {
    clearTimeout(lento); if (t === turno) $('abriendo').hidden = true; if (t !== turno) return; volver(); setTimeout(() => { const p = nuevo('p', 'vacio', window.DecompressionStream ? 'Ese dibujo aún no está guardado en el iPad y no se ha podido descargar. Comprueba la conexión y vuelve a tocarlo.' : 'Para abrir los dibujos hay que actualizar el iPad (Ajustes, General, Actualización de software).'); $('vista').prepend(p); p.scrollIntoView({ block: 'center' }); }, 50); return; }
  clearTimeout(lento); if (t !== turno) return;
  $('abriendo').hidden = true; d = q; $('galeria').hidden = true; $('lienzo').hidden = false; $('fin').hidden = true; $('pista').hidden = false; $('fiesta').hidden = true; $('paleta').hidden = false; document.title = d.nombre + ' · Colorines';
  manchas = []; pulso = viaje = null; vf = null; W = 0;
  contar(); hacerPaleta();
  sel = -1; const s = leer('sel:' + id, 0); const lib = quedan.findIndex(n => n > 0);
  if (lib < 0) terminado(false); else elegir(quedan[s] > 0 ? s : lib, true);
  medir(); hacerMapa(); textoFaltan();
}
function contar() { quedan = d.colores.map(() => 0); total = 0; d.zonas.forEach((z, i) => { if (!d.hechas[i]) { quedan[z.c]++; total++; } }); d.porColor = d.colores.map(() => 0); d.zonas.forEach(z => d.porColor[z.c]++); }
function hacerPaleta() {
  const p = $('paleta'); p.textContent = '';
  botones = d.colores.map((c, i) => {
    const b = document.createElement('button'), [r, g, a] = [1, 3, 5].map(j => parseInt(c.slice(j, j + 2), 16));
    b.className = 'color'; b.innerHTML = `<span>${i + 1}</span>`;
    b.style.setProperty('--col', c); b.style.setProperty('--num', r * .299 + g * .587 + a * .114 > 140 ? '#1d2028' : '#fff');
    b.onclick = () => { elegir(i); }; return b;
  });
  botones.forEach((b, i) => { estadoColor(i); if (quedan[i]) p.append(b); });
  botones.forEach((b, i) => { if (!quedan[i]) p.append(b); }); // los terminados, al final
}
function estadoColor(i) {
  const b = botones[i]; b.disabled = !quedan[i]; b.style.setProperty('--p', 100 * (1 - quedan[i] / d.porColor[i]));
  b.setAttribute('aria-label', quedan[i] ? `Color ${i + 1}, quedan ${quedan[i]} zonas` : `Color ${i + 1}, terminado`);
}
function elegir(i, ya) {
  if (sel >= 0) botones[sel].setAttribute('aria-pressed', 'false');
  sel = i; pulso = null;
  if (i >= 0) { const b = botones[i]; b.setAttribute('aria-pressed', 'true'); escribir('sel:' + d.id, i); const p = $('paleta'); p.scrollTo({ left: b.offsetLeft - p.clientWidth / 2 + b.offsetWidth / 2, behavior: ya || quieto ? 'auto' : 'smooth' }); }
  textoFaltan(); if (W) { hacerMapa(); sucio = true; pedir(); }
}
function textoFaltan() {
  $('faltan').innerHTML = !total ? 'Terminado' : `${total === 1 ? 'Falta 1 zona' : `Faltan ${num(total)} zonas`}` + (sel >= 0 ? `<small>${quedan[sel] === 1 ? 'Queda 1' : `Quedan ${num(quedan[sel])}`} del ${sel + 1}</small>` : '');
}
const dentro = (i, x, y) => { const z = d.zonas[i], b = z.b; return x >= b[0] && x <= b[2] && y >= b[1] && y <= b[3] && ayuda.isPointInPath(z.p, x, y, 'evenodd'); };
function zonaEn(x, y, filtro) { for (let i = 0; i < d.zonas.length; i++) if ((!filtro || filtro(i)) && dentro(i, x, y)) return i; return -1; }
const util = i => !d.hechas[i] && d.zonas[i].c === sel;
function tocar(px, py, tol, callar) {
  if (sel < 0 || !total) return;
  const x = (px - vista.x) / vista.s, y = (py - vista.y) / vista.s, i = zonaEn(x, y);
  if (i >= 0 && util(i)) return colorear(i, x, y);
  // Si el toque cae justo al lado de una zona correcta, se da por bueno
  for (const r of [tol / 2, tol]) for (let a = 0; a < 6.28; a += Math.PI / 6) { const X = x + Math.cos(a) * r / vista.s, Y = y + Math.sin(a) * r / vista.s, j = zonaEn(X, Y, util); if (j >= 0) return colorear(j, X, Y); }
  if (!callar && i >= 0 && !d.hechas[i]) aviso(`Aquí va el ${d.zonas[i].c + 1}`, px, py);
}
function colorear(i, x, y) {
  const z = d.zonas[i]; d.hechas[i] = 1; quedan[z.c]--; total--; guardar(d);
  const r = Math.max(...[[0, 1], [2, 1], [0, 3], [2, 3]].map(([a, b]) => Math.hypot(z.b[a] - x, z.b[b] - y)));
  manchas.push({ i, x, y, r, t: performance.now() - (quieto ? 999 : 0) });
  const k = mapa.width / d.w; mancha(mx, d, i, k, 0, 0, 1);
  estadoColor(z.c);
  if (!total) { textoFaltan(); setTimeout(() => d && !total && terminado(true), quieto ? 0 : 450); }
  else if (!quedan[z.c]) {
    // Color agotado: se deshabilita, pasa al final y se elige el siguiente
    let s = z.c; do s = (s + 1) % quedan.length; while (!quedan[s]);
    setTimeout(() => { if (!d || sel !== z.c) return; $('paleta').append(botones[z.c]); elegir(s); aviso(`Color ${z.c + 1} terminado. Ahora, el ${s + 1}`); }, quieto ? 0 : 380);
  }
  textoFaltan(); pedir();
}
function pista() {
  if (sel < 0 || !total) return;
  const m = margen(), c = [W / 2, m.a + (H - m.a - m.b) / 2], X = (c[0] - vista.x) / vista.s, Y = (c[1] - vista.y) / vista.s;
  let mejor = -1, dist = 1e18;
  d.zonas.forEach((z, i) => { if (!util(i) || (pulso && pulso.i === i && quedan[sel] > 1)) return; const q = (z.x - X) ** 2 + (z.y - Y) ** 2; if (q < dist) { dist = q; mejor = i; } });
  if (mejor < 0) return;
  const z = d.zonas[mejor], s = Math.max(vista.s, ajuste().s * 3, 20 / z.r), v = limitar({ s, x: 0, y: 0 });
  viajar({ s: v.s, x: c[0] - z.x * v.s, y: c[1] - z.y * v.s }); pulso = { i: mejor, t: performance.now() };
}
let cuenta;
function aviso(t, x, y) {
  const a = $('aviso'); a.textContent = t; const w = a.offsetWidth / 2 + 10;
  a.style.left = Math.min(Math.max(x ?? innerWidth / 2, w), innerWidth - w) + 'px'; a.style.top = Math.max(y === undefined ? 150 : y - 26, 60) + 'px';
  a.classList.add('on'); clearTimeout(cuenta); cuenta = setTimeout(() => a.classList.remove('on'), x === undefined ? 2200 : 1100);
}
function terminado(fiesta) {
  sel = -1; pulso = null; $('paleta').hidden = $('pista').hidden = true; $('fin').hidden = false; textoFaltan();
  if (W) { hacerMapa(); sucio = true; viajar(ajuste(), 900); }
  if (fiesta && !quieto) confeti();
}
function confeti() {
  const c = $('fiesta'), g = c.getContext('2d'); c.hidden = false; c.width = innerWidth; c.height = innerHeight; const de = d, t0 = performance.now();
  const p = Array.from({ length: 170 }, () => ({ x: Math.random() * c.width, y: -20 - Math.random() * c.height * .6, v: 170 + Math.random() * 200, w: 7 + Math.random() * 9, a: Math.random() * 6, g: Math.random() * 6 - 3, c: de.colores[Math.random() * de.colores.length | 0] }));
  requestAnimationFrame(function f(t) {
    const s = (t - t0) / 1000; g.clearRect(0, 0, c.width, c.height); if (s > 5 || d !== de) { c.hidden = true; return; }
    for (const q of p) { g.save(); g.translate(q.x + Math.sin(s * 2 + q.a) * 24, q.y + q.v * s); g.rotate(q.a + q.g * s); g.fillStyle = q.c; g.fillRect(-q.w / 2, -q.w / 3, q.w, q.w * .66); g.restore(); }
    requestAnimationFrame(f);
  });
}
async function guardarImagen() {
  const c = document.createElement('canvas'), k = 2400 / Math.max(d.w, d.h), nombre = d.id + '.png'; c.width = d.w * k; c.height = d.h * k;
  pintar(c.getContext('2d'), d, k, 0, 0, 2, {});
  const b = await new Promise(r => c.toBlob(r, 'image/png')), f = new File([b], nombre, { type: 'image/png' });
  if (navigator.canShare?.({ files: [f] }) && matchMedia('(pointer:coarse)').matches) { try { await navigator.share({ files: [f] }); return; } catch (e) { if (e.name === 'AbortError') return; } }
  const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = nombre; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 9000);
}

/* ---------- lápiz, dedos y ratón ---------- */
const dedos = new Map(); let toque = null, lapiz = null, finLapiz = -1e9, trazo = false;
const suelta = () => { dedos.clear(); toque = null; moviendo = false; };
cv.addEventListener('pointerdown', e => {
  if (!d || (e.pointerType === 'mouse' && e.button)) return;
  // La palma apoyada no cuenta mientras se usa el lápiz
  if (e.pointerType === 'touch' && (lapiz !== null || performance.now() - finLapiz < 400)) return;
  if (e.pointerType === 'pen') { suelta(); lapiz = e.pointerId; trazo = opciones.arrastrar; }
  try { cv.setPointerCapture(e.pointerId); } catch { }
  viaje = null;
  if (e.pointerType === 'pen' && trazo) { tocar(e.clientX, e.clientY, 8); return; }
  dedos.set(e.pointerId, { x: e.clientX, y: e.clientY });
  toque = dedos.size === 1 ? { x: e.clientX, y: e.clientY, id: e.pointerId, tipo: e.pointerType } : null;
});
cv.addEventListener('pointermove', e => {
  if (!d) return;
  if (e.pointerId === lapiz && trazo) { for (const q of (e.getCoalescedEvents?.() || [e])) tocar(q.clientX, q.clientY, 0, true); return; }
  const p = dedos.get(e.pointerId); if (!p) return;
  if (toque) { if (Math.hypot(e.clientX - toque.x, e.clientY - toque.y) < 12) return; toque = null; p.x = e.clientX; p.y = e.clientY; moviendo = true; return; }
  const a = [...dedos.values()].slice(0, 2).map(q => ({ ...q })); p.x = e.clientX; p.y = e.clientY; const b = [...dedos.values()].slice(0, 2);
  moviendo = true;
  if (b.length === 1) { vista = limitar({ s: vista.s, x: vista.x + b[0].x - a[0].x, y: vista.y + b[0].y - a[0].y }); }
  else {
    const l = q => Math.hypot(q[0].x - q[1].x, q[0].y - q[1].y) || 1, m = q => [(q[0].x + q[1].x) / 2, (q[0].y + q[1].y) / 2], A = m(a), B = m(b);
    const v = { ...vista }; zoomEn(v, l(b) / l(a), A[0], A[1]); v.x += B[0] - A[0]; v.y += B[1] - A[1]; vista = limitar(v);
  }
  pedir();
});
function zoomEn(v, f, x, y) { const s0 = v.s, s = limitar({ ...v, s: v.s * f }).s; v.x = x - (x - v.x) * s / s0; v.y = y - (y - v.y) * s / s0; v.s = s; }
function fin(e, cancelado) {
  if (e.pointerId === lapiz) { lapiz = null; finLapiz = performance.now(); }
  if (!dedos.delete(e.pointerId)) return;
  if (toque && toque.id === e.pointerId && !cancelado) tocar(toque.x, toque.y, toque.tipo === 'touch' ? 14 : 8);
  toque = null; if (!dedos.size) { moviendo = false; pedir(); }
}
cv.addEventListener('pointerup', e => fin(e)); cv.addEventListener('pointercancel', e => fin(e, true));
let paraRueda;
cv.addEventListener('wheel', e => { e.preventDefault(); if (!d) return; viaje = null; const v = { ...vista }; zoomEn(v, Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0016)), e.clientX, e.clientY); vista = limitar(v); moviendo = true; clearTimeout(paraRueda); paraRueda = setTimeout(() => { moviendo = false; pedir(); }, 140); pedir(); }, { passive: false });
for (const t of ['gesturestart', 'gesturechange', 'dblclick']) document.addEventListener(t, e => e.preventDefault());
cv.addEventListener('touchstart', e => e.preventDefault(), { passive: false }); // evita la lupa y Scribble
new ResizeObserver(medir).observe(cv);

/* ---------- botones ---------- */
function volver() { location.hash = ultimaVista; }
$('volver').onclick = $('otro').onclick = volver; $('atras').onclick = () => { location.hash = ''; };
document.addEventListener('visibilitychange', () => { if (document.hidden) guardarMini(d); });
$('pista').onclick = pista; $('entero').onclick = () => { pulso = null; viajar(ajuste()); };
$('ajustes').onclick = () => { $('menuNombre').textContent = d.nombre; $('oResaltar').checked = opciones.resaltar; $('oArrastrar').checked = opciones.arrastrar; $('menu').showModal(); };
$('oResaltar').onchange = e => { opciones.resaltar = e.target.checked; escribir('opciones', opciones); hacerMapa(); sucio = true; pedir(); };
$('oArrastrar').onchange = e => { opciones.arrastrar = e.target.checked; escribir('opciones', opciones); };
$('cerrarMenu').onclick = () => $('menu').close(); $('imagen').onclick = $('guardar').onclick = guardarImagen;
$('reiniciar').onclick = () => { $('menu').close(); $('confirmar').showModal(); };
$('noBorrar').onclick = () => $('confirmar').close();
$('siBorrar').onclick = () => { $('confirmar').close(); d.hechas.fill(0); guardar(d); abrir(d.id); };
const pedirInstalar = () => navigator.standalone === false && !leer('visto', 0);
$('cerrarInstalar').onclick = () => { $('instalar').hidden = true; escribir('visto', 1); };
const alturas = {};
function ruta() {
  for (const q of ['menu', 'confirmar']) if ($(q).open) $(q).close();
  $('abriendo').hidden = true; suelta(); lapiz = null; const h = decodeURIComponent(location.hash.slice(1));
  if (!$('galeria').hidden) alturas[ultimaVista] = scrollY;
  if (buscar(h)) return abrir(h);
  const antes = d; if (antes) guardando = { id: antes.id, p: guardarMini(antes) };
  const [a, b, c, e] = h.split('/'), col = a === 'c' && familias.find(q => q.id === b); ultimaVista = h;
  if (col) coleccion(col, c === undefined ? leer('nivel', 2) : +c, +e); else if (a === 'e') lista(b, +c); else { ultimaVista = ''; inicio(); }
  scrollTo(0, antes ? alturas[ultimaVista] || 0 : 0);
}
addEventListener('hashchange', ruta);
$('dejar').onclick = () => { volver(); };
// Al volver la conexión, lo que no se pudo mostrar se completa solo
addEventListener('online', () => setTimeout(() => { if (!d && document.querySelector('.vacio')) ruta(); if (cat) renovar(); }, 500));

/* ---------- arranque ---------- */
(async () => {
  try { cat = await (await fetch('catalogo.json')).json(); [especiales, ...familias] = cat; } catch { $('offline').textContent = 'No se han podido cargar los dibujos. Comprueba la conexión y vuelve a abrir la app.'; return; }
  navigator.storage?.persist?.().catch(() => { });
  ruta();
  setTimeout(renovar, 1500);
  if ('serviceWorker' in navigator && window.isSecureContext) {
    const txt = t => { $('offline').textContent = t; };
    try {
      const habia = !!navigator.serviceWorker.controller; if (!habia) txt('Preparando la app para usarla sin conexión…');
      const r = await navigator.serviceWorker.register('sw.js'), w = r.installing;
      if (!habia && w) w.addEventListener('statechange', () => { if (w.state === 'redundant') txt('La preparación no ha terminado. Vuelve a abrir la app con conexión.'); });
      await navigator.serviceWorker.ready; txt('Lista para usar sin conexión');
    } catch { txt(''); }
  }
})();
