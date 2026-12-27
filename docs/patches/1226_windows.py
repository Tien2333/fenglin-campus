import bpy, math, mathutils,collections
from mathutils.bvhtree import BVHTree
V=mathutils.Vector
M=mathutils.Matrix.Rotation(math.radians(-22),4,'Z')
D=bpy.data
sc=next(s for s in D.scenes if 'module' in s)
bpy.context.window.scene=sc
def pts(o):return [M@o.matrix_world@v.co for v in o.data.vertices]
def tree(o):return BVHTree.FromPolygons(pts(o),[list(f.vertices) for f in o.data.polygons])
names=['04 东1号楼','04 | Central hall']
walls=list(map(lambda n:tree(D.objects[n]),names))
bays=[]
for o in list(D.objects):
 if not o.name.startswith(('Wing window','04 | Wings','High windows')):continue
 t=int(o.name.startswith('High'))
 p=pts(o);stats=[]
 for i in range(0,len(p),8):
  a=p[i:i+8];c=sum(a,V())/8
  u=V((1,0,0)) if max(r.x for r in a)-min(r.x for r in a)>1 else V((0,1,0))
  n=V((-u.y,u.x,0))
  cand=[]
  for s in [1,-1]:
   q,g,idx,d=walls[t].ray_cast(c+n*s*1.2,-n*s,2.4)
   if q and abs(g.dot(n))>.94 and g.dot(n*s)>.9:cand.append((d,q,g))
  if not cand:stats.append(999);continue
  d,q,g=min(cand,key=lambda r:abs(r[0]-1.2))
  stats.append(round((c-q).dot(g),2))
  h=V((0,0,1)).cross(g).normalized()
  w=max((v-c).dot(h) for v in a)*2
  bays.append((o,i,t,q,g,h,w,max(v.z for v in a)-min(v.z for v in a)))
 if not o.name.startswith('Wing window'): print(o.name,collections.Counter(stats))
print('bays',len(bays),collections.Counter([o.name.split('.')[0] for o,*_ in bays]))
print('material',[(o.name,len(o.data.vertices)) for o in D.objects if o.type=='MESH' and o.active_material and o.active_material.name=='Window recess' and not o.name.startswith(('Wing','High','04','Recess'))][:12])
p=pts(D.objects['High windows | proxy bays'])
print([tuple(round(k,2) for k in (sum(p[i:i+8],V())/8)) for i in range(0,len(p),8)])
print('centres',[(o.name,tuple(round(k,2) for k in q),round(w,2)) for o,i,t,q,g,h,w,H in bays if t and not '.' in o.name])
import os,bmesh
from pathlib import Path
out=Path('campus/modules/buildings/e-01/source.blend').resolve()
Z=V((0,0,1))
groups=collections.defaultdict(list)
def box(k,x0,x1,y0,y1,z0,z1):
 groups[k].append([M.inverted()@(q+h*x+g*y+Z*z) for z in (z0,z1) for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))])
def obj(k,name,mt=None):
 data=D.meshes.new(name)
 data.from_pydata([v for block in groups[k] for v in block],[],[tuple(j+8*i for j in reversed(face)) for i in range(len(groups[k])) for face in ((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]);data.update()
 ob=D.objects.new(name,data);D.objects[names[0]].users_collection[0].objects.link(ob);ob['bld']='e-01'
 if mt:data.materials.append(D.materials[mt])
 return ob
assert len(bays)==273
# Leave the rooftop doorway free. The annex repeats the outer wall behind three south openings.
bays=[r for r in bays if not(r[2] and abs(r[3].y-93.55)<1.5 and abs(r[4].x)>.9)]
for o,i,t,q,g,h,w,H in bays:
 a=w*.5;b=H*.5
 box(t,-a,a,-.215,.36,-b,b)
 box('glass',-a+.03,a-.03,-.164,-.124,-b+.035,b-.035)
 for x in (-a,a-.066):box('frame',x,x+.066,-.16,-.041,-b,b)
 for z in (-b,b-.066):box('frame',-a+.066,a-.066,-.16,-.041,z,z+.066)
 for x in (-.5*a,0,.5*a):
  r=.026 if x==0 else .014
  box('frame',x-r,x+r,-.125,-.075,-b+.066,b-.066)
 for z in (-.30*b,.40*b):box('frame',-a+.066,a-.066,-.123,-.079,z-.018,z+.018)
 box('sill',-a-.054,a+.054,-.185,.095,-b-.078,-b+.01)
 box('sill',-a-.04,a+.04,.018,.083,-b-.095,-b-.078)
for o in list(D.objects):
 if o.name.startswith(('04 | Wings | proxy bays','Wing window','Wing muntin','Wing sill','东一 窗框 空调','High windows | proxy bays')):D.objects.remove(o,do_unlink=True)
for t,name in enumerate(names):
 wall=D.objects[name];cut=obj(t,'temp')
 ghost=wall.copy();ghost.data=wall.data.copy();ghost.name='碰撞体 东一 '+name;ghost.hide_render=True;ghost['col']=True
 wall.users_collection[0].objects.link(ghost);wall['col']=False
 bpy.context.view_layer.update()
 mod=wall.modifiers.new('recess','BOOLEAN');mod.object=cut;mod.operation='DIFFERENCE';mod.solver='EXACT'
 bpy.context.view_layer.objects.active=wall
 bpy.ops.object.modifier_apply(modifier=mod.name)
 D.objects.remove(cut,do_unlink=True)
 print('cut',name,len(wall.data.polygons))
 bm=bmesh.new();bm.from_mesh(wall.data);print('open edges',sum(not e.is_manifold for e in bm.edges));bm.free()
 walls[t]=tree(wall)
obj('glass','东一 钢窗 windows','Window recess')
obj('frame','东一 窗框 空调','V4 Old casement render')
obj('sill','东一 窗台 滴水','V4 White granite')
bad=[]
for _,i,t,q,g,h,w,H in bays:
 for x,z in ((0,0),(-.42,-.38),(.42,-.38),(-.42,.38),(.42,.38)):
  p=q+x*w*h+z*H*Z
  hit=walls[t].ray_cast(p+.35*g,-g,.8)
  if hit[0] is None or abs(hit[3]-.565)>.01:bad.append((list(q),hit[3]))
print('verified',len(bays)*5,'bad',len(bad),bad[:4])
assert not bad
# The inner facade is completely enclosed within the original brick volume.
for ob in sc.objects:
 if ob.name.startswith('04 东一 南侧附楼') and ob.type=='MESH':
  A=M@ob.matrix_world
  for vert in ob.data.vertices:
   u=A@vert.co
   if u.y<72.85:
    u.y=72.65+.32*(u.y-72.27)
    vert.co=A.inverted()@u
  ob.data.update()
D.libraries.write(str(out),{sc},compress=True)
