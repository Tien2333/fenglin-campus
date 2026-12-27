"""Builds the walkable page. Needs only Python 3 (and node once, to bundle src/).
python3 tools/pack.py            -> dist/fenglin-campus.html (one file, opens with a double click)
python3 tools/pack.py --web      -> index.html that loads modules/ and assets/ (GitHub Pages or: python3 -m http.server)
options: --add id,id   --without id,id"""
import base64,json,os,re,subprocess,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(R);web='--web' in sys.argv
opt=lambda k:next((sys.argv[i+1].split(',') for i,a in enumerate(sys.argv) if a==k),[])
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode();rd=lambda f:open(f,encoding='utf8').read()
js='dist/campus.js'
loc=os.environ.get('ESBUILD','../work/tools/esbuild')          # a stand-alone esbuild next to the repo works without node
if os.path.exists(loc) and (not os.path.exists(js) or os.path.getmtime(js)<max(os.path.getmtime('src/'+f) for f in os.listdir('src'))):
    subprocess.run([loc,'src/main.js','--bundle','--format=esm','--minify','--target=es2022','--outfile='+js,'--log-level=error'],check=True,env={**os.environ,'NODE_PATH':os.path.abspath(os.path.dirname(loc)+'/node_modules')})
if os.path.isdir('node_modules/esbuild') and (not os.path.exists(js) or os.path.getmtime(js)<max(os.path.getmtime('src/'+f) for f in os.listdir('src'))):subprocess.run(['node','tools/bundle.mjs'],check=True)
idx=json.loads(rd('modules/index.json'));mods=[]
for m in idx['modules']:
    d='modules/'+m['path'];j=json.loads(rd(d+'/module.json'))
    if (m.get('enabled',True) or j['id'] in opt('--add')) and j['id'] not in opt('--without'):mods.append({**j,'enabled':True,'files':{f:b64(d+'/'+f) for f in [j.get('pack'),j.get('glb')]+[q['image'] for q in j.get('decals',[])] if f}} if not web else j)
h=rd('src/page.html')
h=re.sub(r'data:image/webp;base64,@TX_(\w+)@',lambda q:'assets/textures/tx_%s.webp'%q[1] if web else 'data:image/webp;base64,'+b64('assets/textures/tx_%s.webp'%q[1]),h)
h=re.sub(r'data:image/jpeg;base64,@MAP@',lambda q:'assets/map.jpg' if web else 'data:image/jpeg;base64,'+b64('assets/map.jpg'),h)
pv='assets/pvs.z';h=h.replace('@PVS@',b64(pv) if os.path.exists(pv) else '')
h=h.replace('@LABELS@',rd('assets/labels.json')).replace('@VEH@','' if web else b64('assets/vehicles.gz')).replace('@MODS@','' if web else json.dumps({'modules':mods},ensure_ascii=False).replace('</','<\\/'))
h=h.replace('<script type="module">@JS@</script>','<script type="module" src="dist/campus.js"></script>' if web else '<script type="module">'+rd(js).replace('</script','<\\/script')+'</script>')
assert '@JS@' not in h and '@TX_' not in h and '@MAP@' not in h
os.makedirs('dist',exist_ok=True);out='index.html' if web else 'dist/fenglin-campus.html';open(out,'w',encoding='utf8').write(h);print(out,round(len(h.encode())/1e6,1),'MB, modules',len(mods))
