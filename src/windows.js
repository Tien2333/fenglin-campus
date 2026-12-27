// What you see behind every window. Neighbouring windows on one storey are first grouped into rooms, each room gets a use
// from its building and floor, and the shader below draws that one room through all of its windows.
// To correct a building, edit USE (or put "rooms": "dorm" in its module.json).
const K = { office: 0, class: 1, dorm: 2, lab: 3, library: 4, canteen: 5, lobby: 6, stair: 7, frost: 8, gym: 9, store: 10, empty: 11, shop: 12, meeting: 13, home: 14 };
const WIDTH = [4.4, 9, 3.5, 8, 400, 400, 400, 3, 3, 400, 400, 400, 6, 7, 4];
export const RS = 13; // floats per window vertex: pane centre, half width, half height | room centre x y, half width, floor | ceiling, use, seed, bay

// f = storey counted from 1, z = height of the window centre, x,y = campus metres. Return a use, or [use, floor, ceiling] for tall halls.
const USE = {
  'w-dorm-canteen': (f, z, x) => z < -1 ? 'canteen' : z < 9.2 ? (x > -20 ? 'canteen' : 'meeting') : 'dorm',      // canteen B1-2F east, student activities west, dormitory from 3F
  'w-library': (f, z, x, y) => f <= 7 ? 'library' : (Math.floor((x + y + 400) / 11) + f) % 4 == 0 ? 'class' : 'office',                                              // 1-7 library, above that offices and medical teaching rooms (user, 2026-12-23)
  'w-sac': (f, z) => z < 4.6 ? 'class' : z < 9.1 ? ['gym', 4.8, 9] : ['gym', 9.2, 17.2],                         // clubs, table tennis and fitness, full-height hall
  'w-lab-animal': () => 'lab', 'w-teaching-1': () => 'class', 'w-teaching-2': () => 'class', 'w-continuing-edu': () => 'class',
  'w-stadium': (f, z) => z < 5 ? ['gym', .1, 5.2] : 'office', 'w-05-union': (f, z) => z < 4.4 ? 'canteen' : 'dorm', 'w-06-culture': () => 'meeting',
  'w-07': (f, z) => z > 14 ? 'meeting' : 'office', 'w-08-public-health': () => 'office', 'w-13': () => 'lab', 'w-20': () => 'dorm', 'w-21': () => 'dorm',
  'w-express': (f, z) => z < 3.4 ? 'store' : 'office', 'w-shops': (f, z) => z < 4 ? 'shop' : 'office',
  'e-01': (f, z, x, y, w) => w > 3.3 ? 'meeting' : 'office', 'e-02-fuxing': f => f == 1 ? 'office' : 'lab', 'e-03-zhidao': () => 'office', 'e-03': () => 'office', 'e-04': () => 'office',
  'e-05': () => 'lab', 'e-05-forensic': f => f == 1 ? 'office' : 'lab', 'e-07-mingdao': (f, z) => z < 13 ? 'meeting' : 'lab', 'e-09': f => f == 1 ? 'frost' : 'lab', 'e-11': () => 'office',
  'e-research-a': () => 'lab', 'e-research-b': () => 'lab', 'w-cafe': () => 'shop',
};
const CORE = new Set(['w-teaching-1', 'w-teaching-2', 'w-continuing-edu', 'w-07', 'w-08-public-health', 'w-13', 'w-lab-animal', 'e-01', 'e-02-fuxing', 'e-03-zhidao', 'e-05', 'e-05-forensic', 'e-research-a', 'e-research-b']);
const hash = (a, b, c) => { const s = Math.sin(a * 12.9898 + b * 78.233 + c * 37.719) * 43758.5453; return s - Math.floor(s); };

export function assignRooms(packs, toCampus) {
  const sites = packs.map(p => p.meta).filter(m => /^[wea]-/.test(m.id) && m.area), W = [], byB = new Map();
  for (const p of packs) for (const g of p.head?.geo || []) {
    if (!g.rc) continue;
    const n = g.rc.length / 5, R = new Float32Array(n * RS);
    for (let i = 0; i < n;) {
      let e = i + 1; while (e < n && e - i < 8 && [0, 1, 2, 3, 4].every(k => g.rc[e * 5 + k] === g.rc[i * 5 + k])) e++;
      const [X, Y, z, hw, hh] = g.rc.subarray(i * 5, i * 5 + 5), [x, y] = toCampus(X, Y); let tx = 1, ty = 0, L = 0;
      for (const [a, b] of [[0, 1], [1, 2], [0, 3]]) if (i + b < e) { const q = toCampus(g.v[(i + b) * 3] - g.v[(i + a) * 3], g.v[(i + b) * 3 + 1] - g.v[(i + a) * 3 + 1]), l = Math.hypot(...q); if (l > L) { L = l; tx = q[0] / l; ty = q[1] / l; } }
      if (tx < -.001 || Math.abs(tx) <= .001 && ty < 0) { tx = -tx; ty = -ty; }
      let site = null, best = 1e9; for (const m of sites) { const [x0, x1, y0, y1] = m.area, d = Math.max(x0 - x, x - x1, y0 - y, y - y1); if (d < 2.5) { const s = (x1 - x0) * (y1 - y0) * (USE[m.id] ? 1 : 1e3); if (s < best) { best = s; site = m; } } }
      const b = site ? site.id : /city|surround|outside/.test(p.meta.id) ? 'off' + Math.round(x / 40) + '_' + Math.round(y / 40) : 'other';
      const w = { R, i, e, X, Y, x, y, z, hw, hh, tx, ty, s: x * tx + y * ty, p: -x * ty + y * tx, lo: z - hh, hi: z + hh, b, site }; W.push(w); if (!byB.has(b)) byB.set(b, []); byB.get(b).push(w); i = e;
    }
    g.rc5 = g.rc; g.rc = R;
  }
  const count = {}; let bi = 0;
  for (const [b, ws] of byB) {
    bi++; const lows = ws.filter(w => w.hh > .55 && w.lo > -.5).map(w => w.lo).sort((a, c) => a - c), fl = []; for (const l of lows) if (!fl.length || l - fl[fl.length - 1] > 1.9) fl.push(l);
    const cx = ws.reduce((a, w) => a + w.x, 0) / ws.length, cy = ws.reduce((a, w) => a + w.y, 0) / ws.length, F = new Map();
    for (const w of ws) { const a = Math.round(Math.atan2(w.ty, w.tx) / .12), k = a + '|' + Math.round((w.p + .013) / .7); if (!F.has(k)) F.set(k, []); F.get(k).push(w); }
    let fi = 0;
    for (const L of F.values()) {
      fi++; const smin = Math.min(...L.map(w => w.s - w.hw)), smax = Math.max(...L.map(w => w.s + w.hw)), w0 = L[0], out = ((w0.x - cx) * -w0.ty + (w0.y - cy) * w0.tx) * w0.tx > 0; // facade looks north
      L.sort((a, c) => a.z - c.z); const rows = []; for (const w of L) { const r = rows[rows.length - 1]; if (r && w.z - r.z < .5) r.l.push(w); else rows.push({ z: w.z, l: [w] }); }
      rows.forEach((r, ri) => {
        const lo = Math.min(...r.l.map(w => w.lo)), hi = Math.max(...r.l.map(w => w.hi)), tall = hi - lo > 2.45; r.floor = lo - (tall ? .12 : .9); if (lo > 0 && r.floor < .05) r.floor = .05; r.top = hi;
      });
      rows.forEach((r, ri) => {
        const nx = rows.slice(ri + 1).find(q => q.floor > r.top - .3); r.ceil = Math.min(r.top + 1.1, Math.max(r.top + .12, nx ? nx.floor - .3 : r.top + .5));
        let f = 0; while (f < fl.length && fl[f] <= r.l[0].lo + .5) f++; f = Math.max(1, f);
        const use = w => {
          if (w.lo < .6 && w.lo > -.5 && w.hh > 1.15 && w.hw < 1.7 && !/library|research|shops|express/.test(w.b)) return ['lobby']; // glazed entrance doors
          let u = w.site?.rooms || (USE[w.b] ? USE[w.b](f, w.z, w.x, w.y, w.hw * 2) : w.b.startsWith('off') ? 'home' : 'office'); if (typeof u == 'string') u = [u];
          if (CORE.has(w.b) && out && smax - smin > 24 && L.length > 7) { if (w.s + w.hw - smin < 3.6) return ['stair']; if (w.s + w.hw - smin < 7.4 && w.hw < 1.4) return ['frost']; } return u;
        };
        const l = r.l.map(w => ({ w, u: use(w) })).sort((a, c) => a.w.s - c.w.s), G = []; let cur = null;
        for (const q of l) {
          const k = K[q.u[0]] ?? 0, a = q.w.s - q.w.hw, e = q.w.s + q.w.hw;
          if (cur && cur.k === k && a - cur.e < (WIDTH[k] > 99 ? 9 : 3.4) && e - cur.a <= WIDTH[k] * 1.12) { cur.l.push(q.w); cur.e = Math.max(cur.e, e); } else G.push(cur = { k, u: q.u, a, e, l: [q.w] });
        }
        for (let i = 1; i < G.length; i++) if (G[i].k === G[i - 1].k && G[i].k !== 2 && G[i].a - G[i - 1].e < 3 && G[i].e - G[i].a < WIDTH[G[i].k] * .4) { const q = G.splice(i--, 1)[0]; G[i].l.push(...q.l); G[i].e = q.e; } // a leftover narrow bay joins its neighbour
        G.forEach((q, i) => {
          const pr = G[i - 1], nx2 = G[i + 1], A = pr && q.a - pr.e < 3 ? (q.a + pr.e) / 2 + .06 : q.a - .7, E = nx2 && nx2.a - q.e < 3 ? (q.e + nx2.a) / 2 - .06 : q.e + .7, hw = Math.max(.6, (E - A) / 2), sc = (A + E) / 2, // seeded by where the room is, never by its place in a list: editing one building must not reshuffle the others
            o0 = q.l[0], dd = sc - o0.s, sd = hash(Math.round((o0.x + o0.tx * dd) * 2) % 97, Math.round((o0.y + o0.ty * dd) * 2) % 89, Math.round(r.floor * 2) + 7), W2 = WIDTH[q.k], bay = W2 < 99 && hw * 2 > W2 * 1.6 ? hw * 2 / Math.round(hw * 2 / W2) : 0; count[q.u[0]] = (count[q.u[0]] || 0) + 1;
          for (const w of q.l) {
            const d = sc - w.s, th = 22 * Math.PI / 180, ux = w.tx * Math.cos(th) - w.ty * Math.sin(th), uy = w.tx * Math.sin(th) + w.ty * Math.cos(th);
            const v = [w.X, w.Y, w.z, w.hw, w.hh, w.X + ux * d, w.Y + uy * d, hw, q.u[1] ?? r.floor, q.u[2] ?? r.ceil, q.k, sd, bay]; for (let j = w.i; j < w.e; j++) w.R.set(v, j * RS);
          }
        });
      });
    }
  }
  return { windows: W.length, rooms: count };
}

// ---------- shader ----------
export const roomCommon = `
varying vec3 wp;varying vec4 vRc;varying float vHh;varying vec4 vRm;varying vec4 vRk;vec3 room=vec3(0.);
float rh(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
float r1(float a){return fract(sin(a*91.17+3.1)*43758.5453);}
void bx(vec3 o,vec3 d,vec3 a,vec3 b,vec3 k,float m,inout float t,inout vec3 c,inout float q){vec3 i=1./d,u=(a-o)*i,v=(b-o)*i,l=min(u,v),g=max(u,v);float n=max(max(l.x,l.y),l.z),f=min(min(g.x,g.y),g.z);if(n<f&&n>0.&&n<t){t=n;q=m;float y=o.y+d.y*n,z=o.z+d.z*n;c=k*(y>b.y-.008?1.25:z<a.z+.008?1.:.66);}}
vec3 books(vec2 p,float s,float far){vec2 b=vec2(floor(p.x/.05),floor(p.y/.34));float g=rh(b+s);vec3 c=mix(vec3(.62,.58,.50),vec3(.16+.5*rh(b+s+4.),.17+.33*rh(b+s+8.),.18+.36*rh(b+s+2.)),.8);c=mix(c,vec3(.40,.36,.31),far);float y=fract(p.y/.34);return y<.12?vec3(.50,.38,.25):y>.74+.2*g?vec3(.10,.08,.06):c;}
// o: point on the glass (x along the wall from the room centre, y above the floor, z inwards); d: direction; k: use; s: seed
vec3 inside(vec3 o,vec3 d,float RW,float H,float k,float s,float sun,float dist){
 float D=k<.5?5.2:k<1.5?7.6:k<2.5?5.6:k<3.5?7.4:k<4.5?13.:k<5.5?14.:k<6.5?6.5:k<7.5?3.7:k<9.5?21.:k<10.5?9.:k<11.5?13.:k<12.5?6.:k<13.5?6.2:4.6;
 float on=step(1.-(k<.5?.34:k<1.5?.45:k<2.5?.14:k<3.5?.72:k<4.5?1.01:k<5.5?.92:k<6.5?1.:k<7.5?.8:k<9.5?.75:k<10.5?.35:k<11.5?0.:k<12.5?1.:k<13.5?.3:.18),r1(s+.7)),far=smoothstep(22.,60.,dist);
 d+=vec3(1e-5);d.z=max(d.z,.002);float tx=((d.x>0.?RW:-RW)-o.x)/d.x,ty=((d.y>0.?H:0.)-o.y)/d.y,tz=D/d.z,t=min(min(tx,ty),tz),q=0.;vec3 h=o+d*t,c;
 vec3 wall=k>10.5&&k<11.5?vec3(.42,.41,.39):mix(vec3(.76,.74,.69),vec3(.70,.74,.75),step(.55,r1(s+2.)));bool cl=k>.5&&k<1.5,st=k>6.5&&k<7.5,back=t==tz;
 if(t==ty){
  if(d.y>0.){c=k>10.5&&k<11.5?vec3(.33):vec3(.80);vec2 g=k<.5||k>12.5?vec2(1.8,2.1):cl?vec2(2.6,2.4):k>2.5&&k<3.5?vec2(2.4,1.7):vec2(3.,2.6),u=abs(fract(vec2(h.x,h.z-.2)/g)-.5)*g;bool lp=k>1.5&&k<2.5||k>13.5?length(vec2(h.x,h.z-D*.5))<.2:u.x<(cl||k>2.5&&k<3.5?.09:.28)&&u.y<(k>8.5&&k<9.5?.3:.55);if(lp&&!(k>10.5&&k<11.5))c=mix(vec3(.88),vec3(3.4,3.25,2.95),on);}
  else{c=cl||st?vec3(.47,.48,.45):k>1.5&&k<2.5?vec3(.55,.51,.45):k>2.5&&k<3.5?vec3(.40,.47,.45):k>3.5&&k<4.5?vec3(.42,.30,.19):k>8.5&&k<9.5?(H>6.?vec3(.60,.42,.22):vec3(.16,.36,.28)):k>10.5&&k<11.5?vec3(.30):k<.5?mix(vec3(.42,.31,.21),vec3(.52,.51,.48),step(.5,r1(s+5.))):vec3(.55,.53,.49);
   if(k>8.5&&k<9.5&&far<.9){vec2 l=abs(fract(vec2(h.x/6.7,(h.z-2.)/13.4))-.5);if(max(l.x*6.7,l.y*13.4)>.0&&(abs(l.x-.45)<.004||abs(l.y-.46)<.002))c=vec3(.8);}
   c*=1.+1.3*sun*smoothstep(2.4,.2,h.z);}
 }else{c=wall*(back?.86:.70);if((cl||st)&&h.y<1.15)c=vec3(.40,.55,.47)*(back?.86:.70);
  if(back&&(k<3.5||k>12.5)){float e=cl?abs(abs(h.x)-RW+.95):abs(h.x-(s>.5?1.:-1.)*max(RW-.85,0.));if(e<.45&&h.y<2.08)c=e>.39||h.y>2.02?vec3(.62,.58,.50):vec3(.36,.22,.13);else if(e<.45&&h.y<2.6)c=vec3(.75,.80,.80);}
  if(cl){if(h.x>0.!=back&&!back&&h.y>.95&&h.y<2.15&&h.z>1.3&&h.z<5.6)c=h.z<1.36||h.z>5.54||h.y<1.||h.y>2.1?vec3(.55):vec3(.055,.13,.09);if(back&&h.y>1.25&&h.y<2.05&&abs(h.x+RW*.1)<1.5)c=abs(h.x+RW*.1)>1.45||h.y>2.||h.y<1.3?vec3(.60):mix(vec3(.46,.36,.24),vec3(.72,.70,.64),step(.45,rh(floor(h.xy/vec2(.42,.36))+s))*(1.-far));}
  if(k<.5&&back&&abs(h.x)<RW*.55&&h.y<2.&&s<.62)c=h.y<.75?vec3(.50,.48,.43):books(h.xy,s,far)*.85;
  if(k>2.5&&k<3.5&&back&&abs(h.x)<RW-1.7&&h.y<2.35)c=h.y<.85?vec3(.66,.68,.68):h.y>1.95?vec3(.60,.62,.63):fract(h.x/1.7)<.05?vec3(.7):vec3(.17,.23,.25);
  if(k>4.5&&k<5.5&&back&&h.y<3.){c=h.y<1.05?vec3(.56,.55,.53):h.y<2.05?vec3(1.25,1.05,.72)*(.6+.4*r1(floor(h.x/.8))):h.y<2.75?mix(vec3(.46,.13,.09),vec3(.60,.40,.16),step(.5,r1(floor(h.x/3.4)+s*7.))):c;}
  if(k>8.5&&k<9.5&&h.y<2.)c=mix(vec3(.50,.33,.17),vec3(.12,.24,.38),step(6.,H)*0.+step(H,6.));
  if(k>11.5&&k<12.5){float r=fract(h.y/.42);c=r<.1?vec3(.72):h.y<2.1?mix(vec3(.2+.6*rh(floor(vec2(h.x+h.z,h.y)/vec2(.16,.42))+s),.2+.5*rh(floor(vec2(h.x+h.z,h.y)/vec2(.16,.42))+s+3.),.25+.4*rh(floor(vec2(h.x+h.z,h.y)/vec2(.16,.42))+s+6.)),vec3(.5,.42,.36),far)*(r>.75?.35:1.):wall*.85;}
  if(k>5.5&&k<6.5&&back&&abs(h.x)<1.6&&h.y>1.&&h.y<2.4)c=vec3(.12,.24,.42);
 }
 if(dist<110.){
  if(k<.5){for(int i=-1;i<=1;i++){float x=float(i)*2.5+(RW<2.6?(s-.5)*.7:0.);if(abs(x)>RW-.55)continue;float e=r1(s+float(i)*.31);bx(o,d,vec3(x-.72,.71,.75),vec3(x+.72,.76,1.45),vec3(.52,.42,.30),1.,t,c,q);bx(o,d,vec3(x-.68,.0,.78),vec3(x+.68,.71,.82),vec3(.44,.36,.27),1.,t,c,q);if(e<.8)bx(o,d,vec3(x-.28,.86,1.02),vec3(x+.28,1.20,1.05),vec3(.05,.055,.06),1.,t,c,q);if(e>.25)bx(o,d,vec3(x+.30,.76,.85),vec3(x+.58,.80+.25*e,1.15),vec3(.70,.68,.62),1.,t,c,q);bx(o,d,vec3(x-.24,.46,1.75),vec3(x+.24,1.05,1.82),vec3(.08,.09,.11),1.,t,c,q);}}
  else if(cl){for(int i=0;i<4;i++){float z=1.1+float(i)*1.45;float t0=t,q0=q;vec3 c0=c;bx(o,d,vec3(-RW+.9,.70,z),vec3(RW-2.2,.75,z+.45),vec3(.60,.46,.28),2.,t,c,q);if(t<t0){float x=o.x+d.x*t;if(fract(x/1.5)>.80){t=t0;c=c0;q=q0;}}t0=t;c0=c;q0=q;bx(o,d,vec3(-RW+.9,.42,z+.62),vec3(RW-2.2,.88,z+.66),vec3(.50,.37,.22),2.,t,c,q);if(t<t0){float x=o.x+d.x*t;if(fract(x/.75+.1)>.62){t=t0;c=c0;q=q0;}}}
   bx(o,d,vec3(RW-1.5,0.,2.6),vec3(RW-.9,1.05,3.7),vec3(.46,.33,.20),2.,t,c,q);}
  else if(k<2.5&&k>1.5){for(int j=0;j<2;j++){float g=j==0?-1.:1.,a=g*RW,b=g*(RW-.92);vec3 e=vec3(min(a,b),0.,0.),f=vec3(max(a,b),0.,0.);for(int i=0;i<2;i++){float z=.75+float(i)*2.15,u=r1(s+float(i)*.4+g);vec3 bd=u<.25?vec3(.50,.58,.70):u<.5?vec3(.68,.55,.55):u<.75?vec3(.70,.68,.60):vec3(.42,.50,.46);
     bx(o,d,vec3(e.x,1.58,z),vec3(f.x,1.66,z+2.),vec3(.60,.48,.32),1.,t,c,q);bx(o,d,vec3(e.x+.05,1.66,z+.05),vec3(f.x-.05,1.86,z+1.95),bd,1.,t,c,q);bx(o,d,vec3(b-.02,1.66,z),vec3(b+.02,1.98,z+2.),vec3(.55,.57,.58),1.,t,c,q);
     bx(o,d,vec3(e.x,.70,z+.7),vec3(f.x-(g<0.?.3:0.),.75,z+2.),vec3(.62,.50,.33),1.,t,c,q);bx(o,d,vec3(e.x,0.,z),vec3(f.x,1.58,z+.62),vec3(.64,.53,.37),1.,t,c,q);}}
   if(r1(s+8.)>.35){float w=.42;for(int i=-2;i<=2;i++){float x=float(i)*w;if(abs(x)>RW-.5||r1(s+float(i)*.77)<.3)continue;float u=r1(s*3.+float(i));bx(o,d,vec3(x-.15,H-1.25-.25*u,.32),vec3(x+.15,H-.55,.36),u<.3?vec3(.75):u<.5?vec3(.10,.12,.17):u<.7?vec3(.22,.33,.52):u<.85?vec3(.55,.20,.20):vec3(.40,.42,.36),1.,t,c,q);}}}
  else if(k<3.5&&k>2.5){for(int i=-1;i<=1;i++){float x=float(i)*3.1;if(abs(x)>RW-.9)continue;bx(o,d,vec3(x-.72,.84,.9),vec3(x+.72,.90,5.3),vec3(.10,.11,.12),1.,t,c,q);bx(o,d,vec3(x-.66,0.,.95),vec3(x+.66,.84,5.25),vec3(.70,.72,.72),1.,t,c,q);bx(o,d,vec3(x-.14,1.22,1.1),vec3(x+.14,1.25,5.1),vec3(.72),1.,t,c,q);bx(o,d,vec3(x-.14,1.58,1.1),vec3(x+.14,1.61,5.1),vec3(.72),1.,t,c,q);
    for(int j=0;j<4;j++){float u=r1(s+float(j)*.37+x),z=1.25+float(j)*.95;bx(o,d,vec3(x-.10,1.25,z),vec3(x+.10,1.36+.17*u,z+.55),u<.3?vec3(.50,.28,.10):u<.6?vec3(.62,.68,.70):vec3(.20,.36,.52),1.,t,c,q);if(u>.45)bx(o,d,vec3(x+.22,.90,z),vec3(x+.6,1.08+.25*u,z+.4),vec3(.74,.75,.73),1.,t,c,q);}}}
  else if(k<4.5&&k>3.5){for(int i=0;i<5;i++){float z=3.6+float(i)*1.7;bx(o,d,vec3(-RW+1.2,0.,z),vec3(RW-1.2,2.1,z+.46),vec3(.5),5.,t,c,q);}
   if(q>4.5){vec3 g=o+d*t;float al=fract((g.x+s*9.)/7.6);if(al>.84){float z=D-.3;t=min(z/d.z,tx);g=o+d*t;c=vec3(.30,.25,.19);q=0.;}else c=books(g.xy,s,far)*.95;}
   float t0=t;vec3 c0=c;bx(o,d,vec3(-RW+.6,.71,.9),vec3(RW-.6,.76,2.),vec3(.62,.44,.26),1.,t,c,q);if(t<t0&&fract((o.x+d.x*t)/2.6)>.84){t=t0;c=c0;}t0=t;c0=c;bx(o,d,vec3(-RW+.6,.44,2.2),vec3(RW-.6,.92,2.25),vec3(.36,.24,.14),1.,t,c,q);if(t<t0&&fract((o.x+d.x*t)/.86)>.55){t=t0;c=c0;}}
  else if(k<5.5&&k>4.5){for(int i=0;i<4;i++){float z=1.+float(i)*2.5,t0=t;vec3 c0=c;bx(o,d,vec3(-RW+.6,.71,z),vec3(RW-.6,.75,z+.75),vec3(.74,.68,.56),1.,t,c,q);if(t<t0&&fract((o.x+d.x*t)/2.)>.70){t=t0;c=c0;}for(int j=0;j<2;j++){float y=z+(j==0?-.42:1.12);t0=t;c0=c;bx(o,d,vec3(-RW+.6,.42,y),vec3(RW-.6,.84,y+.05),mix(vec3(.72,.30,.08),vec3(.20,.38,.30),step(.5,r1(s+float(i)))),1.,t,c,q);if(t<t0&&(fract((o.x+d.x*t)/2.)>.70||fract((o.x+d.x*t)/.7)>.62)){t=t0;c=c0;}}}}
  else if(k<6.5&&k>5.5){bx(o,d,vec3(-1.3,0.,3.9),vec3(1.1,1.08,4.5),vec3(.45,.34,.23),1.,t,c,q);bx(o,d,vec3(-RW,0.,2.),vec3(-RW+.45,.45,4.),vec3(.30,.20,.13),1.,t,c,q);}
  else if(st){float w=2.*RW;for(int i=0;i<2;i++){float a=i==0?1.:-1.,y0=i==0?-.1:H*.5-.1,z0=i==0?1.9:.55;float m=a*H*.5/w,b=y0+(a>0.?RW:RW)*H*.5/w;float tt=(b-o.y+m*o.x)/(d.y-m*d.x);vec3 g=o+d*tt;if(tt>0.&&tt<t&&abs(g.x)<RW&&g.z>z0&&g.z<z0+1.25){t=tt;c=d.y>m*d.x?vec3(.62,.61,.57):vec3(.45,.46,.44)*(.8+.4*step(.5,fract(g.x/.3)));}float yr=.95,b2=b+yr;float t2=(z0+(i==0?.02:1.23))/d.z;vec3 r=o+d*t2;float dy=r.y-(r.x*m+b);if(t2<t&&abs(r.x)<RW&&(abs(dy-.95)<.035||dy>0.&&dy<.95&&fract(r.x/.32)<.09)){t=t2;c=vec3(.20,.11,.07);}}}
  else if(k<9.5&&k>8.5&&H<6.){for(int i=-3;i<=3;i++){float x=float(i)*4.4;if(abs(x)>RW-1.)continue;bx(o,d,vec3(x-.76,.70,2.4),vec3(x+.76,.76,5.1),vec3(.06,.20,.38),1.,t,c,q);bx(o,d,vec3(x-.8,.76,3.73),vec3(x+.8,.91,3.76),vec3(.7),1.,t,c,q);}}
  else if(k<10.5&&k>9.5){for(int i=0;i<3;i++){float z=1.6+float(i)*2.2;bx(o,d,vec3(-RW+.8,0.,z),vec3(RW-.8,2.15,z+.9),vec3(.36,.38,.39),6.,t,c,q);}if(q>5.5){vec3 g=o+d*t;c*=fract(g.x/.9)<.04?.4:1.;}}
  else if(k<11.5&&k>10.5){for(int i=-3;i<=3;i++){float x=float(i)*7.8+2.;if(abs(x)>RW)continue;bx(o,d,vec3(x-.4,0.,5.),vec3(x+.4,H,5.8),vec3(.40,.39,.37),1.,t,c,q);}}
  else if(k<12.5&&k>11.5){bx(o,d,vec3(-RW*.5,0.,2.4),vec3(RW*.35,1.,3.),vec3(.55,.42,.28),1.,t,c,q);}
  else if(k<13.5&&k>12.5){bx(o,d,vec3(-RW+1.3,.70,1.9),vec3(RW-1.3,.77,3.5),vec3(.42,.26,.15),1.,t,c,q);for(int j=0;j<2;j++){float z=j==0?1.45:3.85,t0=t;vec3 c0=c;bx(o,d,vec3(-RW+1.3,.44,z),vec3(RW-1.3,1.02,z+.07),vec3(.10,.10,.11),1.,t,c,q);if(t<t0&&fract((o.x+d.x*t)/.8)>.62){t=t0;c=c0;}}}
  else if(k>13.5){bx(o,d,vec3(-RW+.2,0.,1.6),vec3(-RW+1.1,.78,3.6),vec3(.55,.48,.42),1.,t,c,q);bx(o,d,vec3(RW-.7,0.,1.2),vec3(RW-.1,1.9,2.7),vec3(.50,.37,.24),1.,t,c,q);}
 }
 float z=(o+d*t).z;c*=(.50+.50*smoothstep(D*1.05,0.,z))*mix(.17,k>3.5&&k<4.5?1.05:k>2.5&&k<3.5||k>5.5&&k<6.5||k>11.5&&k<12.5?.74:.60,on)*(1.+.75*smoothstep(1.9,0.,z));return mix(c,c*vec3(1.08,1.,.88),on);
}
// blinds and curtains hang on the pane; the kind follows the use, the drop follows the room and the sun
vec4 shade(vec2 p,float hw,float hh,float k,float s,float sun,vec2 id){
 float e=abs(p.x)/hw,w=rh(id),v=clamp((hh-p.y)/(2.*hh),0.,1.);
 if(k>1.5&&k<2.5||k>13.5){float u=r1(s+4.);vec3 a=k>13.5?mix(vec3(.62,.56,.46),vec3(.52,.50,.52),step(.5,u)):u<.4?vec3(.42,.50,.60):u<.7?vec3(.62,.58,.50):vec3(.50,.42,.46);float g=w<.24+.18*sun?0.:.80-.35*r1(s+w);bool one=w>.7;return(one?p.x/hw*.5+.5:e)>g?vec4(a*(.80+.20*sin(p.x*46.+w*9.)),1.):vec4(0.);}
 if(k>.5&&k<1.5){float g=sun>.5&&r1(s+6.)>.5?.45:.84;return e>g?vec4(vec3(.24,.36,.52)*(.80+.20*sin(p.x*40.)),1.):vec4(0.);}
 if(k<.5||k>12.5){float g=clamp(.06+.42*sun+.75*(r1(s+w*.15+1.)-.45),0.,.95);return v<g?vec4(vec3(.66,.66,.62)*(.72+.28*step(.35,fract(p.y/.05))),v>g-.02?1.:.88):vec4(0.);}
 if(k>2.5&&k<4.5||k>9.5&&k<10.5){float g=k>9.?(r1(s+w)<.8?1.:.5):k>3.5?.38*sun:clamp(.10+.35*sun+.35*(r1(s+1.)-.4),0.,.8);return v<g?vec4(v>g-.03?vec3(.45):vec3(.68,.68,.65),.97):vec4(0.);}
 return vec4(0.);
}`;
export const roomMain = (frame, cur) => `{
 vec3 N=normalize(cross(dFdx(wp),dFdy(wp)));if(abs(N.y)<.6){vec3 T=normalize(cross(vec3(0.,1.,0.),N)),V=normalize(wp-cameraPosition);float dist=length(wp-cameraPosition);
 vec2 p=vec2(dot(wp-vRc.xyz,T),wp.y-vRc.y);float hw=vRc.w,hh=vHh;vec2 id=floor(vRc.xz*7.)+vec2(vRc.y*13.,0.);
 float RW=vRm.z,fy=vRm.w,H=vRk.x-fy,k=floor(vRk.y+.5),s=vRk.z,x=dot(wp.xz-vRm.xy,T.xz);if(RW<.1){RW=hw+.6;fy=vRc.y-hh-.9;H=2.*hh+1.4;x=p.x;k=0.;s=rh(id);}
 float y=wp.y-fy;
 if(H>5.6&&!(k>5.5&&k<6.5||k>8.5&&k<9.5)){float n=max(1.,floor(H/3.7+.5)),sh=H/n,c=clamp(floor(y/sh),0.,n-1.);y-=c*sh;s=fract(s+c*.371);H=sh-.25;p.y=y-sh*.5;hh=sh*.5;id+=c*5.1;if(y>H)y=H;}
 if(vRk.w>.5){float c=clamp(floor((x+RW)/vRk.w),0.,floor(2.*RW/vRk.w+.5)-1.);x-=(c+.5)*vRk.w-RW;RW=vRk.w*.5-.05;s=fract(s+c*.617);}
 if(hw>2.6){float n=floor(hw*2./2.4+.5),w=hw*2./n,c=floor((p.x+hw)/w);p.x-=(c+.5)*w-hw;hw=w*.5;id+=c*17.3;}
 vec2 fq=abs(p);${cur?'bool fr=fq.x>hw-.10||fq.y>hh-.10||fq.x<.045||(hw>.9&&abs(fq.x-hw*.5)<.04)||(hh>.7&&abs(p.y-hh*.42)<.045);':'bool fr=fq.x>hw-.06||fq.y>hh-.06||(hw>.55&&fq.x<.027)||(hh>.7&&abs(p.y-hh*.42)<.027);'}
 if(fr&&dist<140.){diffuseColor.rgb=${frame};}else{
 float sun=max(0.,dot(N,normalize(vec3(.788,0.,.616))));vec3 c;
 if(k>7.5&&k<8.5)c=vec3(.19,.215,.22)*(.80+.25*(p.y/hh*.5+.5));
 else{vec4 sh=shade(p,hw,hh,k,s,sun,id);c=vec3(0.);if(sh.a<.99)c=inside(vec3(clamp(x,-RW+.01,RW-.01),clamp(y,.01,H-.01),0.),vec3(dot(V,T),V.y,-dot(V,N)),RW,H,k,s,sun,dist);c=mix(c,sh.rgb*(.30+.20*sun),sh.a);}
${cur?'float cu=rh(id+8.1);if(cu<.62&&(cu<.22||p.x*(cu-.42)>0.))c=mix(c,vec3(.62,.63,.60)*(.85+.15*sin(p.x*38.)),.86);':''}
 // mirror image: what stands opposite at this height. Low panes see trees and buildings, high panes look over them.
 vec3 wn=normalize(N+T*(rh(id+1.3)-.5)*.085+vec3(0.,(rh(id+2.9)-.5)*.070,0.)+.010*vec3(sin(wp.y*2.1+rh(id)*40.),.5*sin(wp.y*1.3+rh(id)*20.),sin(wp.x*1.7+wp.z*1.3)));float cs=clamp(-dot(V,wn),0.,1.),F=.080+.86*pow(1.-cs,4.0);vec3 rf=reflect(V,wn);
 float el=rf.y/max(length(rf.xz),.05),az=atan(rf.z,rf.x)+dot(wp.xz,T.xz)*.012,tr=10.5+2.2*sin(az*17.)+1.3*sin(az*41.+1.)+.7*sin(az*97.),bq=floor(az*7.),bh=9.+26.*r1(bq+2.)*step(.35,r1(bq+7.));
 vec3 sk=mix(vec3(.60,.72,.84),vec3(.15,.33,.64),pow(clamp(rf.y,0.,1.),.5))*1.35;
 float eb=(bh-wp.y)/95.,et=(tr-wp.y)/32.,eg=-wp.y/32.;
 vec3 bc=mix(vec3(.40,.38,.35),vec3(.36,.20,.15),step(.6,r1(bq+11.)))*(.80+.2*step(.45,fract((wp.y+el*95.)/3.4)));sk=mix(sk,bc,smoothstep(eb+.012,eb-.012,el));
 sk=mix(sk,vec3(.085,.115,.055)*(.75+.5*rh(floor(vec2(az*60.,el*40.)))),smoothstep(et+.03,et-.03,el));sk=mix(sk,vec3(.20,.21,.18),smoothstep(eg+.02,eg-.02,el));
 // Nearby elevations use the model's own skyline. Distant panes retain the original procedural fallback.
 vec2 campusPos=campusXY(wp);
 bool east=campusPos.x>145.;
 bool north=east?campusPos.y>94.:campusPos.y>-16.;
 vec2 anchor=east?(north?vec2(263.,120.):vec2(250.,64.)):(north?vec2(58.,17.):vec2(-15.,-49.));
 float areaWeight=(1.-smoothstep(18.,70.,distance(campusPos,anchor)))*(1.-smoothstep(8.,25.,wp.y));
 if(areaWeight>.001){
   vec3 viewR=normalize(rf+vec3(0.,(wp.y-5.)*.018,0.));
   sk=environmentAt(wp,viewR,east?(north?4.:5.):(north?7.:6.),anchor,52.,sk,.72*areaWeight);
   F=mix(F,.095+.83*pow(1.-cs,4.6),reflectionMix*areaWeight);
 }
 diffuseColor.rgb=vec3(0.);float hz=.80+.35*rh(id+3.7);room=c*mix(.30,.50,smoothstep(26.,6.,dist))*vec3(.90,.97,1.)*(1.-F)*hz+sk*F;}}}`;
