import bpy,bmesh,math,random,numpy as np,warnings
from mathutils import Vector as V,Matrix as MX,Quaternion as Q
warnings.filterwarnings('ignore')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;R=sc.render
pi=math.pi
def lin(h):
    if not isinstance(h,str):return tuple(h)
    h=h.lstrip('#');return tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in(int(h[i:i+2],16)/255 for i in(0,2,4)))
MATS={}
FOG=dict(on=None)
def mat(c,r=.55,ss=0,metal=0,em=0,bump=0,bs=30,coat=0,sheen=0,alpha=1,var=0,key=None):
    k=(str(c),r,ss,metal,em,bump,bs,coat,sheen,alpha,var)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new('m%d'%len(MATS));m.use_nodes=True;N=m.node_tree.nodes;Lk=m.node_tree.links;b=N['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=(*lin(c),1);I['Roughness'].default_value=r;I['Metallic'].default_value=metal
    if ss:I['Subsurface Weight'].default_value=ss;I['Subsurface Radius'].default_value=(1,.35,.2);I['Subsurface Scale'].default_value=.05
    if em:I['Emission Color'].default_value=(*lin(c),1);I['Emission Strength'].default_value=em
    if coat:I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.08
    if sheen:I['Sheen Weight'].default_value=sheen;I['Sheen Roughness'].default_value=.4;I['Sheen Tint'].default_value=(*[min(1,x*1.5+.15) for x in lin(c)],1)
    if alpha<1:I['Alpha'].default_value=alpha
    if bump or var:
        tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=bs;n.inputs['Detail'].default_value=3;Lk.new(tc.outputs['Object'],n.inputs['Vector'])
        if bump:
            bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02;Lk.new(n.outputs['Fac'],bp.inputs['Height']);Lk.new(bp.outputs['Normal'],I['Normal'])
        if var:
            n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.7;Lk.new(tc.outputs['Object'],n2.inputs['Vector'])
            h=N.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=(*lin(c),1);mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=.7;mr.inputs['To Min'].default_value=1-var;mr.inputs['To Max'].default_value=1+var
            Lk.new(n2.outputs['Fac'],mr.inputs['Value']);Lk.new(mr.outputs['Result'],h.inputs['Value']);Lk.new(h.outputs['Color'],I['Base Color'])
    m.cycles.emission_sampling='NONE'
    MATS[k]=m;return m
def eyemat(iris,glow=0):
    m=bpy.data.materials.new('eye');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF']
    tc=N.new('ShaderNodeTexCoord');nv=N.new('ShaderNodeVectorMath');nv.operation='NORMALIZE';L.new(tc.outputs['Object'],nv.inputs[0]);s=N.new('ShaderNodeSeparateXYZ');L.new(nv.outputs[0],s.inputs[0])
    ac=N.new('ShaderNodeMath');ac.operation='ARCCOSINE';ng=N.new('ShaderNodeMath');ng.operation='MULTIPLY';ng.inputs[1].default_value=-1;L.new(s.outputs['Y'],ng.inputs[0]);L.new(ng.outputs[0],ac.inputs[0])
    sz=N.new('ShaderNodeMath');sz.operation='DIVIDE';sz.inputs[1].default_value=1;sz.name='size';L.new(ac.outputs[0],sz.inputs[0])
    cr=N.new('ShaderNodeValToRGB');L.new(sz.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;c=lin(iris);dk=tuple(x*.25 for x in c);lt=tuple(min(1,x*1.7+.05) for x in c)
    e[0].position=0;e[0].color=(.004,.004,.008,1);e[1].position=1;e[1].color=(.93,.93,.95,1)
    for p,q in[(.30,(.004,.004,.008)),(.33,dk),(.40,c),(.56,lt),(.63,c),(.665,dk),(.70,(.93,.93,.95))]:
        x=cr.color_ramp.elements.new(p);x.color=(*q,1)
    L.new(cr.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.12;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.02
    if glow:L.new(cr.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=glow
    else:L.new(cr.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.10
    return m
COL=sc.collection
def link(o,parent=None,col=None):
    (col or COL).objects.link(o)
    if parent:o.parent=parent
    return o
def empty(parent=None,loc=(0,0,0),name='e'):
    o=bpy.data.objects.new(name,None);o.location=loc;return link(o,parent)
def meshobj(v,f,m,parent=None,smooth=True,name='o'):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(x) for x in v],[],f);me.update()
    if m:me.materials.append(m)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return link(bpy.data.objects.new(name,me),parent)
def setv(o,v):
    o.data.vertices.foreach_set('co',np.asarray(v,dtype=np.float32).ravel());o.data.update()
def gridfaces(n,m,closed=True,cap=True):
    f=[]
    for i in range(n-1):
        for j in range(m if closed else m-1):
            k=(j+1)%m;f.append((i*m+j,i*m+k,(i+1)*m+k,(i+1)*m+j))
    if cap:f.append(tuple(range(m))[::-1]);f.append(tuple((n-1)*m+j for j in range(m)))
    return f
def loft_v(C,A,B,ra,rb,m=20,sq=1.0,ph=0):
    # rings: centers C[n,3], axes A,B, radii ra, rb ; sq<1 squarer
    a=np.linspace(0,2*pi,m,endpoint=False)+ph;c,s=np.cos(a),np.sin(a)
    if sq!=1:c=np.sign(c)*abs(c)**sq;s=np.sign(s)*abs(s)**sq
    return (C[:,None]+A[:,None]*(ra[:,None]*c)[...,None]+B[:,None]*(rb[:,None]*s)[...,None]).reshape(-1,3)
def frames(P,up=(0,-1,0)):
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    A=[];u=np.array(up,float);a=np.cross(u,T[0])
    if np.linalg.norm(a)<1e-3:a=np.cross((1,0,0),T[0])
    a/=np.linalg.norm(a)
    for t in T:
        a=a-t*a.dot(t);a/=np.linalg.norm(a)+1e-9;A.append(a.copy())
    A=np.array(A);return A,np.cross(T,A)
def tube_v(P,r,m=16,flat=1.0,up=(0,-1,0)):
    P=np.asarray(P,float);A,B=frames(P,up);r=np.broadcast_to(np.asarray(r,float),(len(P),));return loft_v(P,A,B,r,r*flat,m)
def tube(P,r,m,mt,parent=None,flat=1.0,up=(0,-1,0),name='tube'):
    return meshobj(tube_v(P,r,m,flat,up),gridfaces(len(P),m),mt,parent,name=name)
def bez(p,n):
    p=[np.asarray(x,float) for x in p];t=np.linspace(0,1,n)[:,None]
    if len(p)==3:return (1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2]
    return (1-t)**3*p[0]+3*t*(1-t)**2*p[1]+3*t*t*(1-t)*p[2]+t**3*p[3]
def crom(P,n):
    P=np.asarray(P,float);k=len(P)-1;u=np.linspace(0,k-1e-9,n);i=u.astype(int);f=(u-i)[:,None] if P.ndim>1 else u-i
    g=lambda j:P[np.clip(j,0,k)]
    a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
def ball(r,loc,m,parent=None,scale=(1,1,1),seg=32,name='ball'):
    v=[];n=seg//2
    th=np.linspace(0,pi,n+1);a=np.linspace(0,2*pi,seg,endpoint=False)
    v=np.stack([np.outer(np.sin(th),np.cos(a)),np.outer(np.sin(th),np.sin(a)),np.outer(np.cos(th),np.ones(seg))],-1).reshape(-1,3)*r*np.array(scale)
    o=meshobj(v,gridfaces(n+1,seg,cap=False),m,parent,name=name);o.location=loc;return o
def box(s,loc,m,parent=None,bev=.03,rot=None,seg=3,name='box'):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:v.co=V((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))
    if bev:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(s)*.49),segments=seg,affect='EDGES',profile=.5)
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();me.materials.append(m)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=link(bpy.data.objects.new(name,me),parent);o.location=loc
    if rot:o.rotation_euler=rot
    return o
def cyl(r1,r2,h,loc,m,parent=None,seg=32,bev=.02,rot=None):
    b=min(bev,h*.4,max(r1,r2)*.4);z=[0,0,b*.3,b,h-b,h-b*.3,h,h];rr=[max(r1-b,.001)*0+.001,r1-b,r1-b*.3,r1+(r2-r1)*b/h,r2-(r2-r1)*b/h,r2-b*.3,r2-b,.001]
    C=np.array([[0,0,q] for q in z]);n=len(z);A=np.tile([1.,0,0],(n,1));B=np.tile([0,1.,0],(n,1));o=meshobj(loft_v(C,A,B,np.array(rr),np.array(rr),seg),gridfaces(n,seg),m,parent);o.location=loc
    if rot:o.rotation_euler=rot
    return o
def torus(R0,r,loc,m,parent=None,rot=None,n=40,k=12,scale=(1,1,1)):
    v=[];
    for i in range(n):
        a=2*pi*i/n
        for j in range(k):
            b=2*pi*j/k;v.append(((R0+r*math.cos(b))*math.cos(a)*scale[0],(R0+r*math.cos(b))*math.sin(a)*scale[1],r*math.sin(b)*scale[2]))
    f=[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)]
    o=meshobj(v,f,m,parent);o.location=loc
    if rot:o.rotation_euler=rot
    return o
def fuse(objs,m,vox=.012,smooth=8,parent=None,name='fused',fac=.5):
    """union several meshes into one soft sculpted mesh"""
    dg=bpy.context.evaluated_depsgraph_get();bpy.context.view_layer.update();bm=bmesh.new()
    for o in objs:
        t=o.data.copy();t.transform(o.matrix_world);bm.from_mesh(t);bpy.data.meshes.remove(t)
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=link(bpy.data.objects.new(name,me))
    a=o.modifiers.new('r','REMESH');a.mode='VOXEL';a.voxel_size=vox;b=o.modifiers.new('s','SMOOTH');b.iterations=smooth;b.factor=fac
    dg=bpy.context.evaluated_depsgraph_get();dg.update();n=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=n;n.materials.clear();n.materials.append(m)
    n.polygons.foreach_set('use_smooth',[True]*len(n.polygons))
    for x in objs:bpy.data.objects.remove(x)
    if parent:o.parent=parent
    return o
def text(s,size,loc,m,parent=None,rot=(pi/2,0,0),ext=.012,font='/home/claude/kit/fredoka.ttf',align='CENTER'):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=size;c.extrude=ext;c.bevel_depth=ext*.3;c.align_x=align;c.align_y='CENTER'
    try:c.font=bpy.data.fonts.load(font,check_existing=True)
    except Exception:pass
    c.materials.append(m);o=link(bpy.data.objects.new('t',c),parent);o.location=loc;o.rotation_euler=rot;return o
# ------------------------------------------------------------------ hands
HAND={}
def hand_mesh(shape):
    if shape in HAND:return HAND[shape]
    m=mat('#ffffff')
    # finger curls in degrees at 3 joints; spread; thumb
    S=dict(open=([5,8,8],1.35,[-52,8,8]),relax=([22,28,22],.75,[-28,18,12]),fist=([78,92,60],.35,[8,40,38]),point=([78,92,60],.35,[8,40,38]),grip=([48,52,38],.55,[-5,34,34]),flat=([3,4,4],.35,[-20,8,5]))[shape]
    o=[ball(.055,(0,0,.058),m,scale=(1.0,.52,1.12),seg=20)]
    o.append(tube(bez([(0,0,-.035),(0,0,0),(0,0,.04)],5),[.034,.036,.038,.04,.04],12,m))
    for i in range(4):
        x=-.042+i*.028;L=[.036,.041,.038,.030][i]*1.06;r=[.0165,.0172,.0168,.0150][i]
        cu=S[0]
        if shape=='point' and i==0:cu=[2,4,4]
        a=0;sp=(i-1.5)*.13*S[1];p=np.array([x*1.0,0,.102+(-.004 if i in(0,3) else .003)]);P=[p-np.array([0,0,.02]),p]
        for k,c in enumerate(cu):
            a+=math.radians(c);d=np.array([math.sin(sp)*math.cos(a),-math.sin(a),math.cos(a)*math.cos(sp)]);p=p+d*L*(1-.12*k);P.append(p)
        Pt=crom(P,14);o.append(tube(Pt,np.linspace(r*1.04,r*.92,14),12,m,up=(1,0,0)));o.append(ball(r*.95,tuple(P[-1]),m,seg=14))
    th=S[2];p=np.array([-.036,-.006,.03]);P=[p+np.array([.02,0,-.005]),p];a=math.radians(-th[0]);cx=0
    d0=V((-math.sin(a)*.9,-.35,math.cos(a))).normalized();ax=V((0,-1,0)).cross(d0).normalized()
    d=d0
    for k,L in enumerate((.040,.034,.027)):
        if k:d=(Q((.35,-.2,-1),math.radians(-th[k])) @ d).normalized()
        p=p+np.array(d)*L;P.append(p)
    o.append(tube(crom(P,12),np.linspace(.0205,.0175,12),12,m,up=(1,0,0)));o.append(ball(.0175,tuple(P[-1]),m,seg=14))
    f=fuse(o,m,.0052,5,name='hand_'+shape);me=f.data;bpy.data.objects.remove(f);HAND[shape]=me;return me
# ------------------------------------------------------------------ springs and keys
class Keys:
    """pose keys that drive springs, so every move has anticipation, overshoot and drag"""
    def __init__(s,base,fps=24):
        s.k=[];s.base=dict(base);s.v={};s.x={};s.fps=fps
    def at(s,t,**p):s.k.append((t,p));s.k.sort(key=lambda q:q[0]);return s
    F=dict(head=(3.3,.62),torso=(2.7,.68),hand=(3.4,.60),face=(6.5,.85),root=(2.6,.9),eye=(11,1.0))
    def group(s,n):
        if n[0]=='h' and n[1] in 'pyr' and len(n)==2:return 'head'
        if n in('lean','side','twist','sq','hz','hx'):return 'torso'
        if n[:2] in('Lx','Ly','Lz','Rx','Ry','Rz','Lr','Rr','Lb','Rb'):return 'hand'
        if n in('gx','gy'):return 'eye'
        if n in('x','y','z','yaw'):return 'root'
        return 'face'
    def target(s,t):
        T=dict(s.base)
        for a,p in s.k:
            if a<=t:T.update(p)
        return T
    def run(s,dur):
        out=[];T=s.target(-1e-6 if any(a<0 for a,_ in s.k) else 0);x={k:v for k,v in T.items() if not isinstance(v,str)};vel={k:0. for k in x};n=int(dur*s.fps)+3;sub=6;h=1/s.fps/sub
        for i in range(n):
            T=s.target(i/s.fps)
            out.append({**T,**x})
            for _ in range(sub):
                for k in x:
                    f,z=s.F[s.group(k)];w=2*pi*f;a=w*w*(T[k]-x[k])-2*z*w*vel[k];vel[k]+=a*h;x[k]+=vel[k]*h
        s.out=out;return out
