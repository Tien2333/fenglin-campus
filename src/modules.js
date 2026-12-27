// Campus modules: every building or site layer is one pack; interiors are add-ons that carve their own opening.
// Coordinates in module files are "campus metres": x along the campus east-west axis, y north, z up.
import { assignRooms, RS } from './windows.js';

const TH = 22 * Math.PI / 180, C = Math.cos(TH), S = Math.sin(TH);
const toWorld = (x, y) => [x * C - y * S, x * S + y * C], toCampus = (X, Y) => [X * C + Y * S, -X * S + Y * C];

const gunzip = async b => new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
const fromB64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));

// at most six requests at a time, each tried three times: a small web server refuses a burst
let busy = 0; const queue = [];
async function pull(u) {
  while (busy >= 6) await new Promise(r => queue.push(r)); busy++;
  try { for (let n = 0; ; n++) try { const r = await fetch(u); if (!r.ok) throw new Error('找不到 ' + u); return new Uint8Array(await r.arrayBuffer()); } catch (e) { if (n > 1) throw e; await new Promise(r => setTimeout(r, 300 * (n + 1))); } }
  finally { busy--; queue.shift()?.(); }
}
// ---------- reading ----------
async function readPack(bytes) {
  const buf = await gunzip(bytes), hl = new DataView(buf).getUint32(0, true);
  const head = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, hl))), base = 4 * Math.ceil((4 + hl) / 4);
  const T = (Ty, a) => a && new Ty(buf.slice(base + a[0], base + a[0] + a[1] * Ty.BYTES_PER_ELEMENT));
  // format 2: byte planes -> zigzag -> running sums, column by column; positions in millimetres
  const Q = (a, k, div) => { if (!a) return a; const n = a[1], m = n / k, b = new Uint8Array(buf, base + a[0], n * 4), o = div ? new Float32Array(n) : new Uint32Array(n); for (let c = 0; c < k; c++) { let s = 0; for (let i = 0, j = c * m; i < m; i++, j++) { const z = (b[j] | b[j + n] << 8 | b[j + 2 * n] << 16 | b[j + 3 * n] << 24) >>> 0; s += (z >>> 1) ^ -(z & 1); o[i * k + c] = div ? s / div : s; } } return o; };
  const two = head.fmt === 2;
  for (const g of head.geo) { g.v = two ? Q(g.v, 3, g.q || 1000) : T(Float32Array, g.v); g.i = two ? Q(g.i, 3) : T(Uint32Array, g.i); g.uv = T(Float32Array, g.uv); g.rc = T(Float32Array, g.rc); }
  head.cells = T(Uint32Array, head.cells); head.cnt = T(Uint8Array, head.cnt); head.iv = T(Int16Array, head.iv);
  return head;
}

// A page built as one file carries the modules inside it; otherwise they are fetched one by one.
export async function loadModules(embedded, onProgress = () => {}) {
  const q = new URLSearchParams(location.search), plus = (q.get('add') || '').split(',').filter(Boolean), minus = (q.get('without') || '').split(',').filter(Boolean);
  let list, get;
  if (embedded) { const E = JSON.parse(embedded); list = E.modules; get = async (m, f) => fromB64(m.files[f]); }
  else {
    const J = async u => JSON.parse(new TextDecoder().decode(await pull(u)));
    const idx = await J('modules/index.json');
    list = await Promise.all(idx.modules.map(async m => ({ ...await J(`modules/${m.path}/module.json`), path: m.path, enabled: m.enabled !== false })));
    get = (m, f) => pull(`modules/${m.path}/${f}`);
  }
  list = list.filter(m => (m.enabled !== false || plus.includes(m.id)) && !minus.includes(m.id));
  let n = 0;
  const packs = await Promise.all(list.map(async m => { const r = { meta: m, head: m.pack ? await readPack(await get(m, m.pack)) : null, glb: m.glb ? await get(m, m.glb) : null, img: await Promise.all((m.decals || []).map(async d => ({ ...d, data: await get(m, d.image) }))) }; onProgress(++n / list.length, m.name); return r; }));
  const info = assignRooms(packs, toCampus); if (typeof window !== 'undefined') window.__rooms = info;
  return merge(packs);
}

// ---------- merging ----------
const keep = [];
const GRID = [-290, -300, 1440, 1360, .5];
function merge(packs) {
  const out = { mats: {}, alpha: {}, inst: [], veh: [], pits: [], geo: [], grid: GRID, modules: packs.map(p => p.meta), glbs: [], decals: [], spots: [] };
  const [X0, Y0, NX, NY, ST] = GRID, carve = [], by = new Map(), sol = [];
  for (const p of packs) {
    for (const c of p.meta.carve || []) carve.push(c);
    if (p.meta.spot) out.spots.push([p.meta.spot.name || p.meta.name, ...p.meta.spot.at, ...p.meta.spot.look]);
    if (p.glb) out.glbs.push({ data: p.glb, meta: p.meta });
    for (const d of p.img) { const [a, b, c] = p.meta.origin || [0, 0, 0]; out.decals.push({ ...d, at: [d.at[0] + a, d.at[1] + b, d.at[2] + c] }); }
    if (!p.head) continue;
    Object.assign(out.mats, p.head.mats); Object.assign(out.alpha, p.head.alpha);
    for (const i of p.head.inst) out.inst.push(i);
    out.veh.push(...p.head.veh); out.pits.push(...p.head.pits);
    for (const g of p.head.geo) { if (!by.has(g.m)) by.set(g.m, []); by.get(g.m).push(g); }
    if (p.head.cells) sol.push(p.head);
  }
  if (carve.length) for (const l of by.values()) for (let k = 0; k < l.length; k++) l[k] = carveGeo(l[k], carve);
  // add-ons written as plain boxes join after the carving, so they are never cut by themselves
  const extra = [];
  for (const p of packs) if (p.meta.boxes) { Object.assign(out.mats, p.meta.materials || {}); boxesToGeo(p.meta, by, extra); for (const q of p.meta.pits || []) out.pits.push(q); }
  for (const [m, l] of by) out.geo.push(l.length === 1 ? l[0] : join(m, l));
  // collision: height intervals per half-metre cell
  const N = NX * NY, tot = new Uint16Array(N);
  for (const h of sol) for (let i = 0; i < h.cells.length; i++) tot[h.cells[i]] += h.cnt[i];
  for (const [k] of extra) tot[k]++;
  const off = new Uint32Array(N + 1); for (let i = 0; i < N; i++) off[i + 1] = off[i] + tot[i];
  const tmp = new Int16Array(off[N] * 2), fill = new Uint16Array(N), put = (k, a, b) => { const o = (off[k] + fill[k]++) * 2; tmp[o] = a; tmp[o + 1] = b; };
  for (const h of sol) { let o = 0; for (let i = 0; i < h.cells.length; i++) for (let j = 0; j < h.cnt[i]; j++, o += 2) put(h.cells[i], h.iv[o], h.iv[o + 1]); }
  if (carve.length) carveCells(carve, tmp, off, fill);
  for (const [k, a, b] of extra) put(k, a, b);
  const over = new Map(); for (const [k, a, t] of keep.splice(0)) { if (!over.has(k)) over.set(k, []); over.get(k).push([a, t]); }
  const cnt = new Uint8Array(N), iv = [];
  for (let k = 0; k < N; k++) {
    if (!fill[k]) continue; const L = [];
    for (let j = 0; j < fill[k]; j++) { const o = (off[k] + j) * 2; if (tmp[o + 1] > tmp[o]) L.push([tmp[o], tmp[o + 1]]); }
    if (over.has(k)) L.push(...over.get(k));
    L.sort((a, b) => a[0] - b[0]); const M = [];
    for (const [a, b] of L) { const t = M[M.length - 1]; if (t && a - t[1] < 30) t[1] = Math.max(t[1], b); else M.push([a, b]); }
    cnt[k] = Math.min(14, M.length); for (let j = 0; j < cnt[k]; j++) iv.push(M[j][0], M[j][1]);
  }
  out.cnt = cnt; out.iv = Int16Array.from(iv); return out;
}
function join(m, l) {
  let nv = 0, ni = 0; const z = [0, 0, 0]; for (const g of l) { nv += g.v.length; ni += g.i.length; for (let t = 0; t < 3; t++) z[t] += g.z[t]; }
  const v = new Float32Array(nv), i = new Uint32Array(ni), uv = l[0].uv && new Float32Array(nv / 3 * 2), rc = l.some(g => g.rc) && new Float32Array(nv / 3 * RS);
  let o = 0; const at = [0, z[0] * 3, (z[0] + z[1]) * 3];
  for (const g of l) {
    v.set(g.v, o); if (uv && g.uv) uv.set(g.uv, o / 3 * 2); if (rc && g.rc) rc.set(g.rc, o / 3 * RS);
    let s = 0; for (let t = 0; t < 3; t++) { for (let k = 0; k < g.z[t] * 3; k++) i[at[t]++] = g.i[s++] + o / 3; }
    o += g.v.length;
  }
  return { m, z, v, i, uv, rc };
}

// ---------- carving: [x0,y0,z0,x1,y1,z1] in campus metres is emptied out of every shell ----------
function carveGeo(g, boxes) {
  const n = g.v.length / 3, P = new Float32Array(n * 3); let lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
  for (let i = 0; i < n; i++) { const [x, y] = toCampus(g.v[i * 3], g.v[i * 3 + 1]); P[i * 3] = x; P[i * 3 + 1] = y; P[i * 3 + 2] = g.v[i * 3 + 2]; for (let a = 0; a < 3; a++) { lo[a] = Math.min(lo[a], P[i * 3 + a]); hi[a] = Math.max(hi[a], P[i * 3 + a]); } }
  boxes = boxes.filter(b => b[0] < hi[0] && b[3] > lo[0] && b[1] < hi[1] && b[4] > lo[1] && b[2] < hi[2] && b[5] > lo[2]);
  if (!boxes.length) return g;
  const nv = [], nu = [], nr = [], z = [0, 0, 0], idx = [[], [], []], W = g.uv ? 5 : 3; let t0 = 0, cut = false;
  for (let tier = 0; tier < 3; tier++) for (let t = 0; t < g.z[tier]; t++, t0 += 3) {
    const q = [g.i[t0], g.i[t0 + 1], g.i[t0 + 2]], vs = q.map(k => { const r = [P[k * 3], P[k * 3 + 1], P[k * 3 + 2]]; if (g.uv) r.push(g.uv[k * 2], g.uv[k * 2 + 1]); return r; });
    let parts = [vs], hit = false;
    for (const b of boxes) {
      const next = [];
      for (const poly of parts) {
        if ([0, 1, 2].some(a => poly.every(p => p[a] <= b[a] + 1e-4) || poly.every(p => p[a] >= b[a + 3] - 1e-4))) { next.push(poly); continue; }
        let inn = poly; const outs = [];
        for (let a = 0; a < 3 && inn.length > 2; a++) for (const [lim, s] of [[b[a], 1], [b[a + 3], -1]]) { const [i2, o2] = split(inn, a, lim, s); if (o2.length > 2) outs.push(o2); inn = i2; if (inn.length < 3) break; }
        if (inn.length < 3) next.push(poly); else { hit = true; next.push(...outs); }
      }
      parts = next;
    }
    if (!hit) { idx[tier].push(q[0], q[1], q[2]); continue; }
    cut = true;
    for (const poly of parts) { const k = n + nv.length / 3; for (const p of poly) { const [X, Y] = toWorld(p[0], p[1]); nv.push(X, Y, p[2]); if (g.uv) nu.push(p[3], p[4]); if (g.rc) for (let r = 0; r < RS; r++) nr.push(g.rc[q[0] * RS + r]); } for (let j = 1; j < poly.length - 1; j++) idx[tier].push(k, k + j, k + j + 1); }
  }
  if (!cut) return g;
  const cat = (a, b) => { const r = new Float32Array(a.length + b.length); r.set(a); r.set(b, a.length); return r; };
  return { m: g.m, z: idx.map(l => l.length / 3), v: cat(g.v, nv), i: Uint32Array.from(idx[0].concat(idx[1], idx[2])), uv: g.uv && cat(g.uv, nu), rc: g.rc && cat(g.rc, nr) };
}
function split(poly, a, lim, s) {
  const I = [], O = [];
  for (let i = 0; i < poly.length; i++) {
    const p = poly[i], q = poly[(i + 1) % poly.length], dp = (p[a] - lim) * s, dq = (q[a] - lim) * s;
    if (dp >= 0) I.push(p); if (dp <= 0) O.push(p);
    if (dp * dq < 0) { const t = dp / (dp - dq), m = p.map((x, k) => x + (q[k] - x) * t); I.push(m); O.push(m); }
  }
  return [I, O];
}
const cellsIn = (b, f) => {
  const [X0, Y0, NX, NY, ST] = GRID, c = [[b[0], b[1]], [b[3], b[1]], [b[3], b[4]], [b[0], b[4]]].map(p => toWorld(...p));
  const i0 = Math.max(0, Math.floor((Math.min(...c.map(p => p[0])) - X0) / ST)), i1 = Math.min(NX - 1, Math.floor((Math.max(...c.map(p => p[0])) - X0) / ST)), j0 = Math.max(0, Math.floor((Math.min(...c.map(p => p[1])) - Y0) / ST)), j1 = Math.min(NY - 1, Math.floor((Math.max(...c.map(p => p[1])) - Y0) / ST));
  for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) { const [x, y] = toCampus(X0 + (i + .5) * ST, Y0 + (j + .5) * ST); f(j * NX + i, x, y); }
};
function carveCells(boxes, tmp, off, fill) {
  for (const b of boxes) cellsIn(b, (k, x, y) => {
    if (x < b[0] || x > b[3] || y < b[1] || y > b[4]) return; const z0 = b[2] * 100, z1 = b[5] * 100;
    // intervals are split in place; the upper remainder reuses the slot, the lower one keeps the floor
    for (let j = 0, n = fill[k]; j < n; j++) { const o = (off[k] + j) * 2, a = tmp[o], t = tmp[o + 1]; if (t <= z0 || a >= z1) continue; if (a >= z0 && t <= z1) tmp[o + 1] = tmp[o]; else if (a < z0 && t > z1) { tmp[o + 1] = z0; keep.push([k, z1, t]); } else if (a < z0) tmp[o + 1] = z0; else tmp[o] = z1; }
  });
}


// ---------- add-ons made of boxes ----------
function boxesToGeo(meta, by, extra) {
  const [ox, oy, oz] = meta.origin || [0, 0, 0], rot = (meta.rotate || 0) * Math.PI / 180, cr = Math.cos(rot), sr = Math.sin(rot), tmp = new Map();
  const list = []; for (const b of meta.boxes) { const rp = b.repeat || [1, [0, 0, 0]], rq = b.repeat2 || [1, [0, 0, 0]]; for (let i = 0; i < rp[0]; i++) for (let j = 0; j < rq[0]; j++) list.push({ ...b, at: b.at.map((v, a) => v + i * rp[1][a] + j * rq[1][a]) }); }
  for (const b of list) {
    const [w, d, h] = b.size, r2 = (b.rotate || 0) * Math.PI / 180, c2 = Math.cos(r2 + rot), s2 = Math.sin(r2 + rot);
    const cx = ox + b.at[0] * cr - b.at[1] * sr, cy = oy + b.at[0] * sr + b.at[1] * cr, z = oz + b.at[2];
    const P = (u, v) => [cx + u * c2 - v * s2, cy + u * s2 + v * c2], co = [P(-w / 2, -d / 2), P(w / 2, -d / 2), P(w / 2, d / 2), P(-w / 2, d / 2)];
    if (b.material) {
      const g = tmp.get(b.material) || { v: [], i: [[], [], []] }; tmp.set(b.material, g); const k = g.v.length / 3, t = Math.max(w, d, h) < .16 ? 2 : Math.max(w, d, h) < .55 ? 1 : 0;
      for (const zz of [z, z + h]) for (const p of co) { const [X, Y] = toWorld(...p); g.v.push(X, Y, zz); }
      for (const f of [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]) g.i[t].push(k + f[0], k + f[1], k + f[2], k + f[0], k + f[2], k + f[3]);
    }
    if (b.solid !== false) {
      const xs = co.map(p => p[0]), ys = co.map(p => p[1]), hw = Math.max(w / 2, .27), hd = Math.max(d / 2, .27);
      cellsIn([Math.min(...xs) - .3, Math.min(...ys) - .3, 0, Math.max(...xs) + .3, Math.max(...ys) + .3, 0], (k, x, y) => { const u = (x - cx) * c2 + (y - cy) * s2, v = -(x - cx) * s2 + (y - cy) * c2; if (Math.abs(u) <= hw && Math.abs(v) <= hd) extra.push([k, Math.round(z * 100), Math.round((z + h) * 100)]); });
    }
  }
  for (const [m, g] of tmp) { if (!by.has(m)) by.set(m, []); by.get(m).push({ m, z: g.i.map(l => l.length / 3), v: Float32Array.from(g.v), i: Uint32Array.from(g.i.flat()), uv: null, rc: null }); }
}
