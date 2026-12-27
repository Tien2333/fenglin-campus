"""Turns Blender objects into one web pack (shell.bin.gz): meshes by material, foliage instances, collision intervals."""
import bpy,json,gzip,struct,math,time
import numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
D=bpy.data;TIER=(.16,.55);X0,Y0,NX,NY,ST=-290.,-300.,1440,1360,.5
nocol=('windows','sills','AC ','空调','端部','带窗','窗','proxy bays','铁艺','Canopy','玻璃','题字 ','竖杆','Reed','瓦','屋脊','椽','leaf','Leaf','场地线','跑道线','直道线','球门','Baluster','Handrail','Mullion','檐线','转角','窗间','水面','Drying','Stand','徽记','遮阳','楼板线','Wing','Roof tile','Arch','Recess','Spandrel','灌木','龙柏','绿篱','Boxwood','弧形边','parapet','南侧门','南入口玻璃','门厅','west door','felt','苇草','窗框','百叶','交叉杆','立杆','灯带','卷帘帘','汀步','校名','扶手','棚','护栏','栏板','压顶','楼梯','感应','门梃','雨棚','字架','椅','桌腿','书架 书','限高','砖墙格构','层间线','幕墙顶','花架 椽','花架 横','花架 纵','踏步','显示','警示','轨道','缘石','中线','防滑','分道')
leafname=lambda o:o.name.startswith(('Canopy','灌木')) and o.type=='MESH' and len(o.data.vertices)==10442
def canon(o):return o.name.split('.')[0]
import math
C_,S_=math.cos(math.radians(22)),math.sin(math.radians(22))
def export(objs,path,veh=(),pits=()):
    T0=time.time();dg=bpy.context.evaluated_depsgraph_get();geo={};inst=[];solids=[]
    for o in objs:
        if o.type=='FONT':o.data.resolution_u=3;o.data.render_resolution_u=0;o.data.bevel_resolution=0
    dg.update()
    for o in objs:
        if o.type not in('MESH','CURVE','FONT') or (o.hide_render and not o.name.startswith('碰撞体')):continue
        if '窗框R' in o.name:continue
        isleaf=leafname(o)
        if isleaf:
            m=o.material_slots[0].material;inst.append([round(v,3) for r in o.matrix_world[:3] for v in r]+[m.name]);continue
        ghost=o.name.startswith('碰撞体')
        e=o.evaluated_get(dg);me=e.to_mesh()
        if not me or not len(me.polygons):e.to_mesh_clear();continue
        me.calc_loop_triangles();n=len(me.vertices);v=np.empty(n*3,'f4');me.vertices.foreach_get('co',v);v=v.reshape(-1,3)
        M=np.array(o.matrix_world,'f4');v=v@M[:3,:3].T+M[:3,3]
        t=np.empty(len(me.loop_triangles)*3,'i4');me.loop_triangles.foreach_get('vertices',t)
        mi=np.empty(len(me.loop_triangles),'i4');me.loop_triangles.foreach_get('material_index',mi);t=t.reshape(-1,3)
        slots=[s.material for s in e.material_slots] or [None]
        if np.linalg.det(M[:3,:3])<0:t=t[:,::-1]
        for k in (set() if ghost else set(mi.tolist())):
            m=slots[min(k,len(slots)-1)];tt=t[mi==k];nm=m.name if m else 'x';g=geo.setdefault(nm,{'v':[],'t':[],'n':0,'uv':[],'rc':[],'z':[]})
            if len(v)%8==0 and len(v)>8 and o.type=='MESH' and 'text' not in o and len(me.loop_triangles)*8==len(v)*12:bx_=v.reshape(-1,8,3);dm_=(bx_.max(1)-bx_.min(1)).max(1);sz_=dm_[tt[:,0]//8]
            elif o.type=='FONT' or 'text' in o:sz_=np.full(len(tt),float((v.max(0)-v.min(0))[2])*1.4)
            else:sz_=np.full(len(tt),float((v.max(0)-v.min(0)).max()))
            g['z'].append(np.where(sz_<TIER[0],2,np.where(sz_<TIER[1],1,0)).astype('u1'))
            if nm in('V4 Perforated brick screen','V4 Rain stain'):
                uv=np.empty(len(me.loops)*2,'f4');me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
                lt=np.empty(len(me.loop_triangles)*3,'i4');me.loop_triangles.foreach_get('loops',lt)
                g['v'].append(v[tt.reshape(-1)]);g['uv'].append(uv[lt]);g['t'].append(np.arange(len(tt)*3,dtype='i4')+g['n']);g['n']+=len(tt)*3;continue
            if (nm.startswith('V4 Glass') or nm=='Window recess') and len(v)%8==0 and not o.name.startswith(('下沉','水榭')):
                bx=v.reshape(-1,8,3);ce=bx.mean(1);sz=bx.max(1)-bx.min(1);hz=np.max(np.linalg.norm(bx[:,:4,:2]-ce[:,None,:2],axis=2),axis=1);rc=np.c_[ce,hz,sz[:,2]/2].astype('f4');g['rc'].append(np.repeat(rc,8,axis=0)[np.unique(tt.reshape(-1))])
            elif (nm.startswith('V4 Glass') or nm=='Window recess'):
                lo_,hi_=v.min(0),v.max(0);g['rc'].append(np.repeat(np.r_[(lo_+hi_)/2,np.linalg.norm((hi_-lo_)[:2])/2,(hi_-lo_)[2]/2][None].astype('f4'),len(np.unique(tt.reshape(-1))),axis=0))
            u,inv=np.unique(tt.reshape(-1),return_inverse=True);g['v'].append(v[u]);g['t'].append(inv.astype('i4').reshape(-1)+g['n']);g['n']+=len(u)
        nm=canon(o);lo,hi=v.min(0),v.max(0)
        if nm.startswith(('围栏','围墙','东安路','校内道路','斜土路','宿舍 ','梯级')) or '梯级' in nm or '钢梯' in nm and '平台' not in nm or '自行车' in nm:
            e.to_mesh_clear();continue
        if (o['col'] if 'col' in o else (ghost or not any(k in o.name for k in nocol) or '白色压顶' in o.name or ('砖' in o.name and '窗' not in o.name and '格构' not in o.name and '层间' not in o.name))):              # tag set by work/patches/lib_tag.py; the name rule is the fallback
            if ghost or hi[2]>.35 or lo[2]<-1 and not nm.startswith('Study') or '坡道' in nm:
                if '白色压顶' in nm:v=v.copy();v[v[:,2]<12.75,2]=5.8;lo=v.min(0)
                solids.append((o.name,v,t,lo,hi))
        e.to_mesh_clear()
    cells={}
    # scene property "voids": openings the collision grid must keep free, [[x0,x1,y0,y1,z0,z1], ...] in campus axes. Objects named in "voids_keep" still collide.
    VO=json.loads(bpy.context.scene.get('voids','[]'));KP=tuple(json.loads(bpy.context.scene.get('voids_keep','["\\u0000"]')));vc={}
    for x0,x1,y0,y1,z0,z1 in VO:
        px=[C_*x-S_*y for x in(x0,x1) for y in(y0,y1)];py=[S_*x+C_*y for x in(x0,x1) for y in(y0,y1)]
        for i in range(max(0,int((min(px)-X0)/ST)-1),min(NX-1,int((max(px)-X0)/ST)+1)+1):
            for j in range(max(0,int((min(py)-Y0)/ST)-1),min(NY-1,int((max(py)-Y0)/ST)+1)+1):
                wx,wy=X0+(i+.5)*ST,Y0+(j+.5)*ST;x,y=C_*wx+S_*wy,-S_*wx+C_*wy
                if x0<=x<=x1 and y0<=y<=y1:vc.setdefault(j*NX+i,[]).append((z0,z1))
    def put_(k,a,c,nm):
        P=[(a,c)]
        if k in vc and not nm.startswith(KP):
            for z0,z1 in vc[k]:P=[q for a,c in P for q in((a,min(c,z0)),(max(a,z1),c)) if q[1]-q[0]>.02]
        if P:cells.setdefault(k,[]).extend(P)
    for nm,v,t,lo,hi in solids:
        i0,i1=max(0,int((lo[0]-X0)/ST)),min(NX-1,int((hi[0]-X0)/ST));j0,j1=max(0,int((lo[1]-Y0)/ST)),min(NY-1,int((hi[1]-Y0)/ST))
        if i1<i0 or j1<j0:continue
        if min(hi[0]-lo[0],hi[1]-lo[1])<.5 and hi[2]-lo[2]<.5:continue
        small=(i1-i0+1)*(j1-j0+1)<=4
        if len(v)==8 and abs(v[0][2]-v[3][2])<1e-3 and abs(v[4][2]-v[7][2])<1e-3 and np.allclose(v[0,:2],v[4,:2],atol=1e-3):
            c0=v[:4,:2].mean(0);a1=v[1,:2]-v[0,:2];a2=v[3,:2]-v[0,:2];l1,l2=np.linalg.norm(a1),np.linalg.norm(a2)
            if l1>1e-4 and l2>1e-4 and abs(a1@a2)<1e-2*l1*l2:
                a1,a2=a1/l1,a2/l2;I,J=np.meshgrid(np.arange(max(0,i0-1),min(NX,i1+2)),np.arange(max(0,j0-1),min(NY,j1+2)));Px=X0+(I+.5)*ST-c0[0];Py=Y0+(J+.5)*ST-c0[1]
                thin=lambda l:max(l/2,.27);ok=(abs(Px*a1[0]+Py*a1[1])<=thin(l1))&(abs(Px*a2[0]+Py*a2[1])<=thin(l2))
                for k in (J[ok]*NX+I[ok]).tolist():put_(k,float(lo[2]),float(hi[2]),nm)
                continue
        bv=BVHTree.FromPolygons([tuple(map(float,q)) for q in v],[tuple(map(int,q)) for q in t.reshape(-1,3)]);dn=Vector((0,0,-1));top=float(hi[2])+1
        for i in range(i0,i1+1):
            for j in range(j0,j1+1):
                if small:put_(j*NX+i,float(lo[2]),float(hi[2]),nm);continue
                x,y=X0+(i+.5)*ST+.003,Y0+(j+.5)*ST+.004;z=top;hs=[]
                for _ in range(12):
                    p=bv.ray_cast(Vector((x,y,z)),dn)[0]
                    if p is None:break
                    hs.append(p.z);z=p.z-.004
                if len(hs)<2:continue
                if len(hs)%2:hs=[hs[0],hs[-1]]
                for a in range(0,len(hs),2):put_(j*NX+i,hs[a+1],hs[a],nm)
    ks=[];cnt=[];iv=[]
    for k in sorted(cells):
        m=[]
        for a,c in sorted(cells[k]):
            if m and a-m[-1][1]<.3:m[-1][1]=max(m[-1][1],c)
            else:m.append([a,c])
        m=m[:12];ks.append(k);cnt.append(len(m))
        for a,c in m:iv+=[max(-3000,int(a*100)),min(32000,int(c*100))]
    mats={}
    for k in list(geo)+[i[-1] for i in inst]:
        m=D.materials.get(k)
        if m and k not in mats:
            c=m.diffuse_color[:3];bs=m.node_tree.nodes.get('Principled BSDF') if m.node_tree else None
            mats[k]=[round(x,4) for x in c]+[round(bs.inputs['Roughness'].default_value,2) if bs else .8]
    blob=bytearray();head={'fmt':2,'mats':mats,'geo':[],'inst':inst,'veh':list(veh),'pits':list(pits),'alpha':{k:D.materials[k]['alpha'] for k in mats if 'alpha' in D.materials[k]}}
    def putq(a,k,scale=None):        # columns -> millimetres -> differences -> byte planes: gzip then finds the repetition
        q=(np.round(a.astype('f8')*scale) if scale else a.astype('i8')).astype('i4').reshape(-1,k);q=np.diff(q,axis=0,prepend=np.zeros((1,k),'i4')).astype('i4');z=((q<<1)^(q>>31)).astype('<u4').T.reshape(-1)
        while len(blob)%4:blob.append(0)
        o=len(blob);blob.extend(z.view('u1').reshape(-1,4).T.tobytes());return [o,z.size]
    def put(a):
        while len(blob)%4:blob.append(0)
        o=len(blob);blob.extend(a.tobytes());return [o,a.size]
    QV=lambda k:6000 if 'bust' in k or 'figure' in k or 'Name stone' in k else 1000   # finer steps for carved faces
    for k,g in geo.items():
        z_=np.concatenate(g['z']);ix_=np.concatenate(g['t']).astype('u4').reshape(-1,3);or_=np.argsort(z_,kind='stable');ix_=ix_[or_].reshape(-1)
        head['geo'].append({'m':k,'z':[int((z_==q).sum()) for q in (0,1,2)],'q':QV(k),'v':putq(np.concatenate(g['v']).reshape(-1),3,QV(k)),'i':putq(ix_,3),'uv':put(np.concatenate(g['uv']).astype('f4').reshape(-1)) if g['uv'] else None,'rc':put(np.concatenate(g['rc']).astype('f4').reshape(-1)) if g['rc'] else None})
    if ks:head['cells']=put(np.array(ks,'u4'));head['cnt']=put(np.array(cnt,'u1'));head['iv']=put(np.array(iv,'i2'))
    h=json.dumps(head,ensure_ascii=False,separators=(',',':')).encode();pack=struct.pack('<I',len(h))+h;pack+=b' '*((4-len(pack)%4)%4)
    out=gzip.compress(bytes(pack)+bytes(blob),9,mtime=0);open(path,'wb').write(out);return len(out),len(inst),round(time.time()-T0,1)
