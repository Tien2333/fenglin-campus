const KIND = ['太宽', '太窄', '位置不对', '颜色不对', '样子不对', '多余，删掉', '缺东西', '悬空或穿插', '高低不对'];
export async function initMarks({ THREE, scene, cam, cv, P, Lc, draw, where, toast, state }) {
  // The original tour server remains optional. File and static builds use IndexedDB.
  let list = [], server = false, db, temporary = false;
  if (location.hostname === '127.0.0.1' && location.port === '8471') {
    try {
      const r = await fetch('/marks', {cache:'no-store'});
      const rows = r.ok && await r.json();
      if (Array.isArray(rows)) { list = rows; server = true; }
    } catch {}
  }
  function local(op, value) {
    return new Promise((resolve,reject)=>{
      const tx=db.transaction('marks',op==='getAll'?'readonly':'readwrite');
      const store=tx.objectStore('marks');
      const req=op==='getAll'?store.getAll():store[op](value);
      tx.oncomplete=()=>resolve(req.result);
      tx.onabort=()=>reject(tx.error);
    });
  }
  if (!server) try {
    db=await new Promise((resolve,reject)=>{
      const req=indexedDB.open('fenglin-tour-v1:'+location.pathname,1);
      req.onupgradeneeded=()=>req.result.createObjectStore('marks',{keyPath:'id',autoIncrement:true});
      req.onsuccess=()=>resolve(req.result);
      req.onerror=req.onblocked=()=>reject();
    });
    list=await local('getAll');
  } catch { temporary=true; }
  async function save(rec) {
    if(server) {
      const r=await fetch('/mark',{method:'POST',body:JSON.stringify(rec)});
      if(!r.ok) throw Error();
      return r.json();
    }
    rec.done=false;
    if(!temporary) try { rec.id=await local('add',rec); } catch { temporary=true; }
    if(temporary) rec.id=list.reduce((n,m)=>Math.max(n,m.id),0)+1;
    return rec;
  }
  const css = document.createElement('style');
  css.textContent = `#mk{position:fixed;left:18px;bottom:18px;width:min(540px,45vw);min-width:320px;padding:18px 20px;border-radius:8px;background:rgba(28,24,21,.93);color:#f6f1e7;z-index:5}
#mk h2{margin:0 0 2px;font-size:19px}#mk p{margin:0 0 12px;color:#ddd3c3;font-size:14px}#mk .k{display:flex;flex-wrap:wrap;gap:7px;margin-bottom:12px}
#mk .k button{background:rgba(255,255,255,.13);padding:7px 13px}#mk .k button[aria-pressed=true]{background:#d8301c;color:#fff;font-weight:700}
#mk textarea{width:100%;height:66px;font:inherit;padding:8px 10px;border:0;border-radius:6px;resize:none;background:#fff;color:#1d2420}
#mk .b{display:flex;gap:10px;margin-top:12px;align-items:center}#mk .b button{padding:9px 24px;background:rgba(255,255,255,.13)}#mk .b .s{background:#a34a37;color:#fff;font-weight:700}#mk .b span{color:#ddd3c3;font-size:13px}
#mkd{position:fixed;left:50%;top:50%;width:26px;height:26px;transform:translate(-50%,-50%);border:3px solid #d8301c;border-radius:50%;box-shadow:0 0 0 2px #fff;pointer-events:none;z-index:4}
#mkl{margin:16px 0}#mkl ol{list-style:none;margin:8px 0 0;padding:0;max-height:30vh;overflow:auto}#mkl li{display:flex;gap:8px;align-items:center;margin-bottom:5px}#mkl li button:first-child{flex:1;text-align:left;background:rgba(255,255,255,.13);padding:7px 11px}#mkl li button:last-child{background:rgba(255,255,255,.13);padding:7px 11px}#mkl .d{opacity:.6}`;
  document.head.append(css);
  const el = (t, a = {}, ...c) => { const e = document.createElement(t); Object.assign(e, a); e.append(...c); return e; };
  // ---- 红牌
  const pins = new Map();
  function pin(m) {
    unpin(m.id); const c = document.createElement('canvas'); c.width = 64; c.height = 96; const x = c.getContext('2d');
    x.fillStyle = m.done ? '#2f8f4e' : '#d8301c'; x.strokeStyle = '#fff'; x.lineWidth = 5; x.beginPath(); x.arc(32, 32, 27, Math.PI * .85, Math.PI * 2.15); x.lineTo(32, 93); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#fff'; x.font = 'bold 30px sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(m.id, 32, 33);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, depthWrite: false, toneMapped: false, alphaTest: .1, fog: false })); s.center.set(.5, 0); s.scale.set(.5, .75, 1); s.position.set(...m.world); s.renderOrder = 12; s.updateMatrixWorld(); scene.add(s); pins.set(m.id, s);
  }
  function unpin(id) { const s = pins.get(id); if (s) { scene.remove(s); s.material.map.dispose(); s.material.dispose(); pins.delete(id); } }
  // ---- 菜单里的清单
  const box = el('div', { id: 'mkl' }); document.querySelector('#places').after(box);
  let review=[];
  const download=el('button',{textContent:'导出标记 JSON'});
  download.onclick=()=>{
    const url=URL.createObjectURL(new Blob([JSON.stringify(list)],{type:'application/json'}));
    const a=el('a',{href:url,download:'fenglin-marks-'+Date.now()+'.json'});
    document.body.append(a); a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),30000);
  };
  const file=el('input',{type:'file',accept:'.json',hidden:true});
  const read=el('button',{textContent:'查看他人标记',onclick:()=>file.click()});
  file.onchange=async()=>{
    const f=file.files[0];if(!f)return;
    try{
      if(f.size>100e6) throw Error();
      const data=JSON.parse(await f.text());
      if(!Array.isArray(data)||data.length>1500)throw Error();
      review=data.map(m=>{
        const {X,Y,z,yaw,pitch,fly}=m.cam;
        if(![X,Y,z,yaw,pitch].every(Number.isFinite)||Math.max(Math.abs(X),Math.abs(Y),Math.abs(z))>3000||
          !Array.isArray(m.world)||m.world.length!==3||!m.world.every(Number.isFinite)||!Array.isArray(m.kinds))throw Error();
        return {cam:{X,Y,z,yaw,pitch,fly:!!fly},world:m.world,label:[m.id,m.where,...m.kinds,m.note].join(' ').slice(0,600)};
      });
      unpin('*');menu();
    }catch{alert('无法读取，请选用漫游导出的 JSON 文件（最多 100 MB、1500 条）。');}
    file.value='';
  };
  css.textContent+='#mkl>button{margin:7px 8px 4px 0;background:#ffffff24;padding:7px 12px}#mkl small{display:block;color:#e4dbc9}#mkl button{overflow-wrap:anywhere}#mk{max-height:90vh;overflow:auto}';
  function menu() {
    const n = list.filter(m => !m.done).length; box.replaceChildren(el('strong', { textContent: list.length ? `标过的地方（待改 ${n} 处）` : '还没有标过的地方' }));
    download.disabled=!list.length;
    box.append(el('br'),download,read,file,el('small',{textContent:server?'本机标错服务已连接':temporary?'仅本次有效，关闭前请导出！':'仅保存在当前浏览器，分享或换版本前请导出。'}));
    if(review.length){
      box.append(el('button',{textContent:'关闭外部清单',onclick:()=>{review=[];unpin('*');menu();}}));
      const other=el('ol');
      for(const r of review)other.append(el('li',{},el('button',{textContent:'外部 · '+r.label,onclick:()=>{
        pin({id:'*',world:r.world});Object.assign(P,r.cam);P.vz=0;state.start();
      }})));
      box.append(other);
    }
    const ol = el('ol'); for (const m of [...list].reverse()) {
      const g = el('button', { type: 'button', textContent: `${m.id}. ${m.where}：${[...m.kinds, m.note].filter(Boolean).join('，') || '没写说明'}${m.done ? '（已改）' : ''}` }); if (m.done) g.className = 'd';
      g.onclick = () => { Object.assign(P, m.cam); P.vz = 0; state.start(); };
      const d = el('button', { type: 'button', textContent: '删除' }); d.onclick = async () => { if(!confirm('删除第 '+m.id+' 条标记？'))return;
        try{if(server){if(!(await fetch('/del',{method:'POST',body:JSON.stringify({id:m.id})})).ok)throw Error();}
        else if(db)await local('delete',m.id);}catch{return toast('删除失败，请重试');} list = list.filter(q => q.id !== m.id); unpin(m.id); menu(); };
      ol.append(el('li', {}, g, d));
    } box.append(ol);
  }
  list.forEach(pin); menu();
  // ---- 准星打到什么
  const ray = new THREE.Raycaster(), o0 = new THREE.Vector2(0, 0);
  function pick() {
    cam.updateMatrixWorld(); ray.setFromCamera(o0, cam); ray.far = 400; ray.near = .05;
    const S = scene.children.filter(o => o.visible && o.isMesh && !o.userData.veh && !o.material?.isShaderMaterial && o !== window.__fall);
    const V = scene.children.filter(o => o.visible && o.isMesh && o.userData.veh); let h = ray.intersectObjects(S, false).concat(V.length ? ray.intersectObjects(V, false) : []).sort((a, b) => a.distance - b.distance)[0];
    return h;
  }
  // ---- 记录框
  let open = false;
  function ask() {
    if (open) return; open = true; const h = pick(); if (!h) { open = false; toast('这里是天空，没有东西可以标'); return; }
    draw(); const w = Math.min(1440, cv.width), k = w / cv.width, pic = document.createElement('canvas'); pic.width = w; pic.height = Math.round(cv.height * k); const g = pic.getContext('2d'); g.drawImage(cv, 0, 0, pic.width, pic.height);
    g.lineWidth = 6; g.strokeStyle = '#fff'; g.beginPath(); g.arc(w / 2, pic.height / 2, 20, 0, 7); g.stroke(); g.lineWidth = 3; g.strokeStyle = '#d8301c'; g.stroke();
    const p = h.point, [x, y] = Lc(p.x, -p.z), nm = h.face ? h.face.normal.clone().transformDirection(h.object.matrixWorld) : { x: 0, y: 0, z: 0 }, pl = where();
    const rec = { where: pl, campus: [x, y, p.y].map(v => +v.toFixed(2)), world: [p.x, p.y, p.z].map(v => +v.toFixed(3)), normal: [nm.x, -nm.z, nm.y].map(v => +v.toFixed(2)), dist: +h.distance.toFixed(1), material: h.object.userData.mat || h.object.material?.name || (h.object.userData.veh ? '车' : ''), cam: { X: P.X, Y: P.Y, z: P.z, yaw: P.yaw, pitch: P.pitch, fly: P.fly } };
    state.freeze(true);
    const on = new Set(), ks = el('div', { className: 'k' }), ta = el('textarea', { placeholder: '哪里不对？也可以不写，直接按回车', ariaLabel: '说明' }), dot = el('div', { id: 'mkd' });
    for (const n of KIND) { const b = el('button', { type: 'button', textContent: n }); b.setAttribute('aria-pressed', 'false'); b.onclick = () => { on.has(n) ? on.delete(n) : on.add(n); b.setAttribute('aria-pressed', on.has(n)); ta.focus(); }; ks.append(b); }
    const ok = el('button', { type: 'button', className: 's', textContent: '记录' }), no = el('button', { type: 'button', textContent: '取消' });
    const d = el('div', { id: 'mk' }, el('h2', { textContent: `标记这里 · ${pl}` }), el('p', { textContent: `离你 ${rec.dist} 米` }), ks, ta, el('div', { className: 'b' }, ok, no, el('span', { textContent: '回车记录，Esc 取消' })));
    d.setAttribute('role', 'dialog'); document.body.append(dot, d); ta.focus();
    const close = () => { d.remove(); dot.remove(); open = false; state.freeze(false); };
    no.onclick = () => { if(!ok.disabled){close();state.relock();} };
    ok.onclick = async () => {
      if (ok.disabled) return; ok.disabled = true; rec.kinds = [...on]; rec.note = ta.value.trim(); rec.time = new Date().toLocaleString('zh-CN', { hour12: false });
      const sent=save({...rec,image:pic.toDataURL('image/jpeg',.82)}).catch(()=>null);
      state.relock();
      const m=await sent;
      if(!m){document.exitPointerLock?.();ok.disabled=false;toast('保存失败，请重试');return;}
      list.push(m); pin(m); menu(); close(); toast(temporary ? "仅本次有效，请按 Esc 导出" : `第 ${m.id} 处已记录 · Esc 查看`);
    };
    d.addEventListener('keydown', e => { e.stopPropagation(); if (e.isComposing) return; if (e.key === 'Enter' && !e.shiftKey && e.target.tagName !== 'BUTTON') { e.preventDefault(); ok.click(); } if (e.key === 'Escape') { e.preventDefault(); no.click(); } });
  }
  cv.addEventListener('contextmenu',e=>e.preventDefault());
  cv.addEventListener('mousedown', e => { if (e.button === 2 && state.live()) {e.preventDefault();ask();} });
  window.__mark = { ask, list: () => list };
}