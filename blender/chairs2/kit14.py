"""Too Many Chairs, part 2: the forgotten people (gold rims), crowds, threads, chairs that vanish"""
import p1
from p1 import *
P1=dict(SHOTS);SHOTS.clear()
# ---------------------------------------------------------------- the forgotten: a thin rim of gold light
GHK=1.0
def ghostm(m,g_=1.0):
    k=('GHOST',m.name,g_)
    if k in MATS:return MATS[k]
    g=m.copy();g.name=m.name+'_g';N=g.node_tree.nodes;L=g.node_tree.links;out=next(n for n in N if n.type=='OUTPUT_MATERIAL');src=out.inputs['Surface'].links[0].from_socket
    lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.30;pw=N.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=1.7;L.new(lw.outputs['Facing'],pw.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.name='gh';mu.inputs[1].default_value=2.1*GHK*g_;L.new(pw.outputs[0],mu.inputs[0]);em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(*lin('#ffb53a'),1);L.new(mu.outputs[0],em.inputs[1]);ad=N.new('ShaderNodeAddShader');L.new(src,ad.inputs[0]);L.new(em.outputs[0],ad.inputs[1]);L.new(ad.outputs[0],out.inputs['Surface']);g.cycles.emission_sampling='NONE';MATS[k]=g;return g
def ghost(p,k=None):
    for o in p.root.children_recursive:
        if o.type in('MESH','CURVES') and not o.name.startswith('nomask'):
            for i,m in enumerate(o.data.materials):
                if m and not m.name.endswith('_g'):
                    o.data.materials[i]=ghostm(m,.16 if o.type=='CURVES' else .45 if o.name.startswith(('scalp','face','head')) else 1.0)
    return p
def mb(g=1):
    p=barearm(milo8(),1);p.thr.hide_render=True;return ghost(p) if g else p
def jg():return ghost(june8())
def rg():return ghost(rex8())
class Motes:
    """sparks of gold that rise round every forgotten person: call(t, [(x,y,z0,height)..])"""
    def __init__(s,n=40,m=1,seed=1,k=.0065):s.n=n;s.m=m;g=np.random.default_rng(seed);s.r=g.random((m,n,4));s.G=Glit(n*m,5);s.k=k
    def __call__(s,t,L_):
        P_=np.zeros((s.m,s.n,3))-99;K_=np.zeros((s.m,s.n))
        for i,(x,y,z,h) in enumerate(L_[:s.m]):
            r=s.r[i];u=(r[:,0]+t*(.22+.25*r[:,1]))%1;a=r[:,2]*6.283+t*.5;R_=.30+.22*r[:,3];P_[i]=np.stack([x+R_*np.cos(a),y+R_*np.sin(a)*.8,z+u*h*1.25],1);K_[i]=s.k*(.5+r[:,1])*np.sin(np.pi*u)
        s.G(P_.reshape(-1,3),K_.reshape(-1))
# ---------------------------------------------------------------- crowds: one figure, many copies
class Baked:
    def __init__(s,p):
        bpy.context.view_layer.update();O=[];s.c=[]
        for o in list(p.root.children_recursive):
            if o.hide_render or o.name.startswith('nomask'):continue
            if o.type=='MESH' and len(o.data.polygons):q=o.copy();link(q);q.parent=None;q.matrix_world=o.matrix_world.copy();O.append(q)
            elif o.type=='CURVES':s.c.append((o.data,o.matrix_world.copy()))
        s.m=join(O,'baked');s.m.hide_render=True
        for o in p.root.children_recursive:o.hide_render=True
    def put(s,pos,yaw=0,k=1.0):
        e=empty(None,pos);e.rotation_euler=(0,0,yaw);e.scale=(k,)*3;q=bpy.data.objects.new('nomask_crowd',s.m.data);link(q,e)
        for d,M in s.c:h=bpy.data.objects.new('nomask_crowdh',d);link(h,e);h.matrix_parent_inverse=MX.Identity(4);h.matrix_basis=M
        return e
def seated(p,**k):
    A=Act(p,x=0,y=-.02,z=sitz(p)).K(-1,k.pop('pose','rest'),k.pop('face','smile'),**SIT,**{**dict(Lp=.55,Rp=.55,Le=.35,Re=.35),**k}).go();A(0);bpy.context.view_layer.update();return Baked(ghost(p))
def crowd(n=6):
    U=dict(Rp=2.3,Re=.7,Ro=.45,Rf=.05);B=[seated(folk8(0),face='joy',**U),seated(folk8(1),face='smile'),seated(folk8(2),face='laugh',hy=.2,**U),seated(folk8(3),face='calm',hy=-.2),seated(folk8(4),face='joy',Lp=2.4,Le=.6,Lo=.45,Lf=.05),seated(folk8(1),face='grin',hr=.15,**U)];return B[:n]
# ---------------------------------------------------------------- threads
def yarnG(e=2.4):return pbr('yarnG%.1f'%e,'#ffb81c',.8,Emission_Color='#ffb020',Emission_Strength=e)
class Yarn:
    def __init__(s,n=60,r=.012,e=2.4,k=8):s.n=n;s.r=r;s.k=k;s.o=tube(np.zeros((n,3))+np.linspace(0,1,n)[:,None],r,k,yarnG(e),None,name='nomask_yarn');s.o.visible_shadow=False
    def __call__(s,P_,r=None):P_=np.asarray(P_,float);setv(s.o,tube_v(P_,s.r if r is None else r,s.k))
    def line(s,a,b,sag=.5,t=0,w_=.05,r=None):
        q=np.linspace(0,1,s.n);a,b=np.array(a,float),np.array(b,float);P_=a+(b-a)*q[:,None];P_[:,2]-=sag*4*q*(1-q);P_[:,0]+=w_*np.sin(q*9+t*3)*np.sin(np.pi*q);P_[:,2]+=w_*np.sin(q*13-t*4)*np.sin(np.pi*q);s(P_,r);s.P=P_;return P_
class Cut:
    """many threads, every one goes up from a person and ends in the air"""
    def __init__(s,B,h=(3,6),k=22,r=.010,seed=1,e=2.4):
        g=np.random.default_rng(seed);s.B=np.array(B,float);n=len(s.B);s.n=n;s.k=k;s.h=g.uniform(*h,n);s.f=g.uniform(0,6.28,(n,3));s.o=curves(np.zeros((n,k,3)),r*np.linspace(1.0,.6,k),yarnG(e),None,'nomask_cut');s.o.visible_shadow=False
    def __call__(s,t,grow=1.0):
        u=np.linspace(0,1,s.k)[None];g=(grow(s.B) if callable(grow) else np.full(s.n,grow))[:,None];h=s.h[:,None]*g;q=u;f=s.f;x=.35*np.sin(q*4.0+f[:,:1]+t*.9)*q+.16*np.sin(q*11+f[:,1:2]-t*1.6)*q;y=.30*np.cos(q*3.4+f[:,2:3]+t*.7)*q;z=h*q-.9*np.clip(q-.78,0,1)*h*(1+.6*np.sin(f[:,:1]+t))      # the cut end hangs over
        setc(s.o,s.B[:,None]+np.stack([x*g,y*g,z],2))
# ---------------------------------------------------------------- chairs that vanish
class ChairsGone:
    """O: chairs; T0: second at which each one goes"""
    def __init__(s,O,T0,n=240,seed=1,k=.012,e=6):
        n=int(n)
        bpy.context.view_layer.update();g=np.random.default_rng(seed);s.O=O;s.T0=np.array(T0,float);P_=[]
        for o in O:
            me=o.data;v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);e_=np.empty(len(me.edges)*2,np.int32);me.edges.foreach_get('vertices',e_);e_=e_.reshape(-1,2);l=np.linalg.norm(v[e_[:,0]]-v[e_[:,1]],axis=1);i=g.choice(len(e_),n,p=l/l.sum());u=g.random((n,1));q=v[e_[i,0]]*(1-u)+v[e_[i,1]]*u;M=np.array(o.matrix_world);P_.append(q@M[:3,:3].T+M[:3,3])
        s.P=np.concatenate(P_);N=len(s.P);s.t=np.repeat(s.T0,n);s.r=g.random((N,3));s.q=g.normal(size=(N,3));s.G=Glit(N,e);s.k=k
    def __call__(s,t,wind=(1.2,.4,1.5)):
        for o,a in zip(s.O,s.T0):o.hide_render=bool(t>=a)
        x=np.maximum(0,t-s.t-.18*s.r[:,0]);on=(t>=s.t);w_=np.array(wind,float);P_=s.P+w_[None]*((x**1.6)*(.5+.9*s.r[:,1]))[:,None]+s.q*(.10*x+.25*x*x)[:,None];s.G(P_,s.k*(.6+.8*s.r[:,2])*np.clip(1.15-x*.7,0,1)*on)
def lie(p,x,y,z,**k):return Act(p,x=x,y=y,z=z,pitch=-pi/2,**k)
def nohat(o):
    for q in o.hc.children_recursive:
        if q.name.startswith('hat'):q.hide_render=True
    return o
def sugar(p,s=.030):return box((s,s,s),p,pbr('sugar','#ffffff',.6,Subsurface_Weight=.4,Emission_Color='#ffffff',Emission_Strength=.15),None,bev=.004)
