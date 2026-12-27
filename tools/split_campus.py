"""Splits the whole-campus Blender file into modules (one folder per building or site layer).
blender -b campus.blend -P tools/split_campus.py -- <repo> [module-id ...]      add -noblend to refresh only the web packs"""
import bpy,sys,os,json,math,time,shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from campus_export import export
from mathutils import Vector
av=sys.argv[sys.argv.index('--')+1:];repo=av[0];only=[a for a in av[1:] if a[0]!='-'];T0=time.time();D=bpy.data;sc=bpy.context.scene
th=math.radians(22);C,S=math.cos(th),math.sin(th);table=json.load(open(repo+'/tools/modules.json',encoding='utf8'))
bpy.context.view_layer.update()
skip={o.name for c in D.collections if c.name[:2] in('10','11') for o in c.objects}
def box(o):
    p=[o.matrix_world@Vector(q) for q in o.bound_box];x=[C*q.x+S*q.y for q in p];y=[-S*q.x+C*q.y for q in p];return min(x),max(x),min(y),max(y)
B=[m for m in table if 'area' in m];B.sort(key=lambda m:(m['area'][1]-m['area'][0])*(m['area'][3]-m['area'][2]))
CAFE=('w-cafe',)
IDS={m['id'] for m in table}
def pick(o):
    if o.get('bld') in IDS:return o['bld']           # the tag decides; name and position are only the fallback
    n=o.name;x0,x1,y0,y1=box(o);cx,cy=(x0+x1)/2,(y0+y1)/2
    for m in table:
        if n.split('.')[0] in m.get('exact',()):return m['id']
        if 'names' in m and n.startswith(tuple(m['names'])) and not n.startswith(tuple(m.get('not',['\0']))):return m['id']
    for m in B:
        a=m['area'];p=m.get('pad',2.6)
        if a[0]-p<=cx<=a[1]+p and a[2]-p<=cy<=a[3]+p and x1-x0<=a[1]-a[0]+14 and y1-y0<=a[3]-a[2]+14:return m['id']
    if cx<-181 or cx>361 or cy>219 or cy<-236:return 'site-surroundings'
    return 'site-street-west' if cx<140 else 'site-street-east'
G={m['id']:[] for m in table}
for o in D.objects:
    if o.name in skip or o.type not in('MESH','CURVE','FONT'):continue
    G[pick(o)].append(o)
veh=json.loads(sc.get('veh','[]'));V={m['id']:[] for m in table}
for v in veh:V['site-fence' if v[0]=='fence' else 'w-cafe' if v[0].startswith('p_') else 'site-vehicles'].append(v)
# -changed: export only modules whose content differs from the last split (signatures kept outside the repo in $FL_SIG)
SIGF=os.environ.get('FL_SIG','/tmp/fenglin_sig.json');SIG=json.load(open(SIGF)) if os.path.exists(SIGF) else {}
def sig(k):
    import hashlib,numpy as np
    h=hashlib.md5(json.dumps(V[k]).encode());h.update(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'campus_export.py'),'rb').read());h.update((sc.get('voids','')+sc.get('voids_keep','')).encode())
    if k=='site-ground':h.update(sc.get('pits','').encode())
    for o in sorted(G[k],key=lambda o:o.name):
        h.update((o.name+str([round(c,4) for r in o.matrix_world for c in r])+str([(s.material.name if s.material else '') for s in o.material_slots])+str(o.hide_render)).encode())
        for t in [o]+[getattr(q,'object',None) for q in o.modifiers]:
            if not t:continue
            d=t.data
            if t.type=='MESH':
                if d.name in DH:h.update(DH[d.name]);continue
                a=np.empty(len(d.vertices)*3,'f4');d.vertices.foreach_get('co',a);b=np.empty(len(d.loops),'i4');d.loops.foreach_get('vertex_index',b);DH[d.name]=hashlib.md5(a.tobytes()+b.tobytes()).digest();h.update(DH[d.name])
            elif t.type=='FONT':h.update(f'{d.body}{d.size}{d.extrude}{d.resolution_u}{d.bevel_resolution}{d.bevel_depth}'.encode())
            if t is not o:h.update(str([round(c,4) for r in t.matrix_world for c in r]).encode())
    return h.hexdigest()
DH={};NEW={k:sig(k) for k in G}
MATS={m.name:[round(c,3) for c in m.diffuse_color] for m in D.materials};NEW['mats']=json.dumps(MATS,sort_keys=True)
OLDM=json.loads(SIG.get('mats') or '{}');SAME=bool(OLDM) and all(MATS.get(k,v)==v for k,v in OLDM.items())       # a new or dropped material touches nobody; a changed one touches everybody
if '-changed' in av and SAME:only=[k for k in G if SIG.get(k)!=NEW[k] or not os.path.exists(repo+'/modules/'+next(m['path'] for m in table if m['id']==k)+'/shell.bin.gz')] or ['none']
elif '-changed' in av:only=[]
print('SPLIT modules',' '.join(only) or 'all');SIG.update({k:v for k,v in NEW.items() if not only or k in only or k=='mats'});json.dump(SIG,open(SIGF,'w'))
idx=[]
for m in table:
    k=m['id'];d=repo+'/modules/'+m['path'];idx.append(m['path'])
    if only and k not in only:continue
    if not G[k] and not V[k]:print('SPLIT empty',k);continue
    os.makedirs(d,exist_ok=True);n,ni,t=export(G[k],d+'/shell.bin.gz',V[k],json.loads(sc.get('pits','[]')) if k=='site-ground' else [])
    meta={'id':k,'name':m['name'],'type':m['type'],'pack':'shell.bin.gz'}
    if 'area' in m:meta['area']=m['area']
    if 'note' in m:meta['note']=m['note']
    old=d+'/module.json'
    if os.path.exists(old):
        e=json.load(open(old,encoding='utf8'));meta={**e,**meta}
    json.dump(meta,open(old,'w',encoding='utf8'),ensure_ascii=False,indent=2)
    print('SPLIT',k,'objects',len(G[k]),'inst',ni,'KB',n//1024,'s',t)
if '-publish' in av:                       # copies for other people (lettering as plain mesh). source.blend is the working original: never written here
    print('SPLIT images',sum(i.packed_file.size for i in D.images if i.packed_file)//1048576,'MB',len(D.images))
    dg=bpy.context.evaluated_depsgraph_get()
    for k,l in G.items():                                  # lettering becomes plain mesh: system fonts must not travel with the files
        if only and k not in only:continue
        for j,o in enumerate(l):
            if o.type!='FONT':continue
            me=D.meshes.new_from_object(o.evaluated_get(dg));q=D.objects.new(o.name+' ',me);q.matrix_world=o.matrix_world.copy();q['text']=o.data.body;q.hide_render=o.hide_render;l[j]=q
    for i in list(D.images):D.images.remove(i)          # preview textures only; the web page has its own in assets/textures
    for m in table:
        k=m['id']
        if only and k not in only or not G[k]:continue
        s=D.scenes.new('module');c=D.collections.new(m['path'].split('/')[-1]);s.collection.children.link(c)
        for o in G[k]:c.objects.link(o)
        hid=D.collections.new('cutters (do not export)');s.collection.children.link(hid);seen=set()
        for o in G[k]:
            for md in getattr(o,'modifiers',[]):
                q=getattr(md,'object',None)
                if q and q.name not in seen:seen.add(q.name);hid.objects.link(q);q.hide_render=True;q.display_type='WIRE'
        s['module']=k;s['voids']=sc.get('voids','[]');s['voids_keep']=sc.get('voids_keep','[]');s['veh']=json.dumps(V[k]);s['pits']=sc.get('pits','[]') if k=='site-ground' else '[]';f=repo+'/modules/'+m['path']+'/public.blend';t_='/tmp/fenglin_module.blend';D.libraries.write(t_,{s},compress=True);shutil.move(t_,f)      # written elsewhere first: a .blend remembers its path
        print('SPLIT blend',k,os.path.getsize(f)//1024,'KB');D.scenes.remove(s);D.collections.remove(c);D.collections.remove(hid)
print('SPLIT done',round(time.time()-T0,1))
