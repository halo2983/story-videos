"""Episode 11: a giant snow owl (vane feathers, golden eyes, beams of light), people who turn to stone, rooftops, a square, a sea of clouds, a very big onion"""
from kit12 import *
from kit12 import _ex
SHOTS.clear()
rng=lambda s=0:np.random.default_rng(abs(int(s)))
def nrm(v):v=np.asarray(v,float);return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
# ---------------------------------------------------------------- feathers
def feathermat(key,c1,c2,bar='#5a5a8a',bars=0,tip=None,em=.02,back=.5):
    """every feather gets its own tone (island); UV v runs from the quill (0) to the tip (1)"""
    k=('FTH',key)
    if k in MATS:return MATS[k]
    m=pbr('fth'+key,c1,.72,Sheen_Weight=.35,Specular_IOR_Level=.25).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;M=NM(N,L);g=N.new('ShaderNodeNewGeometry');uv=N.new('ShaderNodeUVMap');s=N.new('ShaderNodeSeparateXYZ');L.new(uv.outputs[0],s.inputs[0]);u,v=s.outputs[0],s.outputs[1];r=g.outputs['Random Per Island']
    a=N.new('ShaderNodeMixRGB');L.new(r,a.inputs[0]);a.inputs[1].default_value=(*lin(c1),1);a.inputs[2].default_value=(*lin(c2),1);col=a.outputs[0]
    ax=M('ABSOLUTE',M('SUBTRACT',u,.5));barb=M('MULTIPLY',M('ADD',M('SINE',M('MULTIPLY',M('ADD',M('MULTIPLY',v,1.0),M('MULTIPLY',ax,-1.1)),150.0)),1.0),.5)
    if bars:
        q=M('SINE',M('ADD',M('MULTIPLY',M('ADD',v,M('MULTIPLY',ax,.35)),2*pi*bars),M('MULTIPLY',r,2.0)));w=N.new('ShaderNodeMapRange');w.interpolation_type='SMOOTHSTEP';w.inputs['From Min'].default_value=.35;w.inputs['From Max'].default_value=.75;L.new(q,w.inputs[0]);b=N.new('ShaderNodeMixRGB');L.new(M('MULTIPLY',w.outputs[0],M('ADD',.45,M('MULTIPLY',r,.5))),b.inputs[0]);L.new(col,b.inputs[1]);b.inputs[2].default_value=(*lin(bar),1);col=b.outputs[0]
    if tip:
        w=N.new('ShaderNodeMapRange');w.interpolation_type='SMOOTHSTEP';w.inputs['From Min'].default_value=.62;w.inputs['From Max'].default_value=.95;L.new(M('SUBTRACT',v,M('MULTIPLY',ax,.25)),w.inputs[0]);b=N.new('ShaderNodeMixRGB');L.new(w.outputs[0],b.inputs[0]);L.new(col,b.inputs[1]);b.inputs[2].default_value=(*lin(tip),1);col=b.outputs[0]
    sh=N.new('ShaderNodeMapRange');sh.inputs['To Min'].default_value=.42;sh.inputs['To Max'].default_value=1.08;sh.inputs['From Max'].default_value=.75;L.new(v,sh.inputs[0]);f=M('MULTIPLY',sh.outputs[0],M('ADD',.86,M('MULTIPLY',barb,.18)));rc=N.new('ShaderNodeMapRange');rc.inputs['From Max'].default_value=.045;rc.inputs['To Min'].default_value=1.35;rc.inputs['To Max'].default_value=1.0;L.new(ax,rc.inputs[0]);f=M('MULTIPLY',f,rc.outputs[0]);h=N.new('ShaderNodeHueSaturation');L.new(col,h.inputs['Color']);L.new(f,h.inputs['Value']);L.new(h.outputs[0],I['Base Color']);L.new(h.outputs[0],I['Emission Color']);I['Emission Strength'].default_value=em
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=.02;L.new(M('ADD',barb,M('MULTIPLY',ax,2.0)),b.inputs['Height']);L.new(b.outputs[0],I['Normal'])
    t=N.new('ShaderNodeBsdfTranslucent');L.new(h.outputs[0],t.inputs[0]);mx=N.new('ShaderNodeMixShader');mx.inputs[0].default_value=.14;out=N['Material Output'];L.new(N['Principled BSDF'].outputs[0],mx.inputs[1]);L.new(t.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],out.inputs[0]);MATS[k]=m;return m
NF,MF=8,5
_u=np.linspace(0,1,NF);_v=np.linspace(-1,1,MF)
def fprof(kind='body'):
    if kind=='long':return np.interp(_u,[0,.12,.45,.80,.93,1],[.25,.62,.95,1.0,.72,.10])
    return np.interp(_u,[0,.15,.45,.70,.90,1],[.35,.80,1.0,.95,.60,.08])
def featherv(P0,D_,N_,L_,W_,kind='body',lift=.10,curl=.18,cup=.22):
    """n feathers: root, direction, normal (n,3); length, width (n,) -> vertices (n,NF*MF,3)"""
    P0,D_,N_=[np.asarray(x,float) for x in(P0,D_,N_)];D_=nrm(D_);N_=nrm(N_-D_*(N_*D_).sum(-1,keepdims=True));S_=np.cross(D_,N_);L_=np.broadcast_to(np.asarray(L_,float),(len(P0),));W_=np.broadcast_to(np.asarray(W_,float),(len(P0),));p=fprof(kind);lf=lift*np.sin(np.pi*_u*.9)-curl*_u**2.2
    along=L_[:,None]*_u[None];up=L_[:,None]*lf[None];half=W_[:,None]*p[None]/2;sw=-(np.abs(_v)**1.6)*.10          # tips of the barbs lie a little further back
    P_=P0[:,None,None]+D_[:,None,None]*(along[:,:,None]+L_[:,None,None]*sw[None,None]*(_u[None,:,None]>0))[...,None]*1.0+N_[:,None,None]*(up[:,:,None]-cup*half[:,:,None]*(_v[None,None]**2))[...,None]+S_[:,None,None]*(half[:,:,None]*_v[None,None])[...,None]
    return P_.reshape(len(P0),-1,3)
def feathers(P0,D_,N_,L_,W_,m,par=None,kind='body',name='feathers',**k):
    V_=featherv(P0,D_,N_,L_,W_,kind,**k);n=len(V_);q=NF*MF;i=np.arange(NF-1)[:,None]*MF+np.arange(MF-1)[None];f=np.stack([i,i+1,i+MF+1,i+MF],-1).reshape(-1,4);F_=(f[None]+(np.arange(n)*q)[:,None,None]).reshape(-1,4)
    me=bpy.data.meshes.new(name);me.vertices.add(n*q);me.loops.add(len(F_)*4);me.polygons.add(len(F_));me.vertices.foreach_set('co',V_.astype(np.float32).ravel());me.loops.foreach_set('vertex_index',F_.astype(np.int32).ravel());me.polygons.foreach_set('loop_start',np.arange(0,len(F_)*4,4,dtype=np.int32));me.polygons.foreach_set('loop_total',np.full(len(F_),4,np.int32));me.polygons.foreach_set('use_smooth',[True]*len(F_));uv=me.uv_layers.new(name='UVMap');U=np.tile(np.stack([np.tile((_v+1)/2,NF),np.repeat(_u,MF)],1),(n,1));uv.data.foreach_set('uv',U[F_.ravel()].astype(np.float32).ravel());me.update();me.materials.append(m);return link(bpy.data.objects.new(name,me),par)
IV,IV2,DU='#f4f0fa','#c9c6e6','#4c4a86'
def FM(k):
    return dict(body=lambda:feathermat('body',IV,IV2,DU,1.6),belly=lambda:feathermat('belly','#fffaf4','#e4def0','#8a86b8',2.2),head=lambda:feathermat('head','#faf6ff','#d4d0ec',DU,.9),wing=lambda:feathermat('wing','#ddd9f2','#a9a6d2','#343268',3.2),cov=lambda:feathermat('cov','#eeeafa','#bcb8de',DU,1.3),dark=lambda:feathermat('dark','#5a568e','#34305e',None,0),fluff=lambda:feathermat('fluff','#ffffff','#e8e4f4','#a8a4d0',.8))[k]()
def hornmat():return pbr('beak13','#e8932a',.22,Coat_Weight=.8,Subsurface_Weight=.15,Emission_Color='#ff9a30',Emission_Strength=.05)
def irismat(em=1.0):
    """a golden eye: fibres that run to the middle, a dark ring outside"""
    k=('IRIS13',em)
    if k in MATS:return MATS[k]
    m=pbr('iris13','#ffb820',.12,Coat_Weight=.35,Coat_Roughness=.02,Specular_IOR_Level=.3).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;M=NM(N,L);tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],s.inputs[0]);vs={}
    for nm in('gx','gz','pu'):vv=N.new('ShaderNodeValue');vv.name=nm;vv.outputs[0].default_value=.15 if nm=='pu' else 0;vs[nm]=vv.outputs[0]
    x,z=M('SUBTRACT',s.outputs[0],vs['gx']),M('SUBTRACT',s.outputs[2],vs['gz']);r=M('SQRT',M('ADD',M('MULTIPLY',x,x),M('MULTIPLY',z,z)));a=M('ARCTAN2',z,x);nz=N.new('ShaderNodeTexNoise');c=N.new('ShaderNodeCombineXYZ');L.new(M('MULTIPLY',M('SINE',a),6.0),c.inputs[0]);L.new(M('MULTIPLY',M('COSINE',a),6.0),c.inputs[1]);L.new(M('MULTIPLY',r,2.2),c.inputs[2]);nz.inputs['Scale'].default_value=2.6;nz.inputs['Detail'].default_value=6;L.new(c.outputs[0],nz.inputs['Vector'])
    u=M('ADD',M('DIVIDE',r,.30),M('MULTIPLY',M('SUBTRACT',nz.outputs['Fac'],.5),.34));cr=N.new('ShaderNodeValToRGB');L.new(u,cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.30;e[0].color=(*lin('#7a2a04'),1);e[1].position=1.0;e[1].color=(*lin('#5a1c02'),1)
    for p_,c_ in((.42,'#e86a08'),(.58,'#ffb41c'),(.74,'#ffe25a'),(.88,'#f08a10')):q=e.new(p_);q.color=(*lin(c_),1)
    w=N.new('ShaderNodeMapRange');w.interpolation_type='SMOOTHSTEP';L.new(r,w.inputs[0]);L.new(M('MULTIPLY',vs['pu'],.93),w.inputs['From Min']);L.new(M('MULTIPLY',vs['pu'],1.05),w.inputs['From Max']);mx=N.new('ShaderNodeMixRGB');L.new(w.outputs[0],mx.inputs[0]);mx.inputs[1].default_value=(.0015,.001,.004,1);L.new(cr.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],I['Base Color']);L.new(mx.outputs[0],I['Emission Color']);I['Emission Strength'].default_value=em;MATS[k]=m;return m
def ellp(r,c=(0,0,0),e=2.0):return np.array(r,float),np.array(c,float)
def scat(n,seed,lo=-1,hi=1):
    """n points spread evenly on a sphere (golden spiral, a little shaken)"""
    i=np.arange(n)+.5;z=1-(1-lo if 0 else 2)*i/n;z=hi-(hi-lo)*i/n;a=i*2.399963+rng(seed).normal(size=n)*.10;s=np.sqrt(np.clip(1-z*z,0,1));return np.stack([s*np.cos(a),s*np.sin(a),z],1)
def glassdrop():
    k=('GDROP',)
    if k in MATS:return MATS[k]
    m=pbr('gdrop','#3a90d0',.02,Coat_Weight=1.0,Emission_Color='#8ad4ff',Emission_Strength=.10,Specular_IOR_Level=1.0).copy();N=m.node_tree.nodes;L=m.node_tree.links;lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.45;mr=N.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.10;mr.inputs['To Max'].default_value=1.0;L.new(lw.outputs['Facing'],mr.inputs[0]);L.new(mr.outputs[0],N['Principled BSDF'].inputs['Alpha']);MATS[k]=m;return m
class Owl:
    """units: head radius 1. pos = the ground between her feet (perched) or the middle of the body (fly=1). Looks towards -y"""
    K=4.0;HZ=5.35                                                   # height of the head above the feet
    def __init__(s,wings='fold',legs=1,body=1,talk=1,long=0):
        s.long=long
        s.root=empty();s.root.scale=(s.K,)*3;s.b=empty(s.root);s.h=empty(s.b,(0,-.12,s.HZ));H=s.h;hq=.55 if HQ['hair']<.9 else 1.0;g=rng(3);sk=pbr('owlsk','#8f8ab8',.9);dk=pbr('owldk','#1a1428',.5,Coat_Weight=.4);s.fold=[]
        # --- head
        s.HR=np.array((1.06,.90,.92));ball(.97,(0,0,0),sk,H,seg=48,scale=tuple(s.HR));p=scat(int(1700*hq),1,-.92,1);P0=p*s.HR*.97;ok=(p[:,1]>-.30)|(np.hypot(np.abs(P0[:,0])-.43,P0[:,2]-.06)>.60);p=p[ok];P0=P0[ok];nn=nrm(p/s.HR);d=np.array((0,.75,-.72))+np.stack([p[:,0]*.5,0*p[:,0],0*p[:,0]],1);feathers(P0,d,nn,g.uniform(.24,.36,len(p)),g.uniform(.13,.19,len(p)),FM('head'),H,lift=.16,curl=.24)
        # --- two round discs of fine feathers, one round each eye
        s.EX,s.EY,s.EZ=.43,-.66,.06
        for q in(-1,1):
            c=np.array((q*s.EX,s.EY,s.EZ))
            for ri,(r0,l,n,mk,y) in enumerate(((.60,.30,int(120),'cov',.10),(.46,.30,110,'fluff',.02),(.33,.30,90,'belly',-.055),(.27,.17,70,'head',-.095))):
                a=np.linspace(0,2*np.pi,n,endpoint=False)+g.normal(size=n)*.02;dr=np.stack([np.cos(a),0*a,np.sin(a)*1.10],1);inner=(np.cos(a)*q<-.55);L_=l*g.uniform(.85,1.12,n)*np.where(inner,.45,1.0);R0=r0*np.where(inner,.72,1);P0=c+dr*R0[:,None]+np.array((0,y,0));back_=np.clip(R0/.6,0,1)[:,None]*np.array((0,.42,0));feathers(P0,dr+back_,np.tile((0,-1.0,0),(n,1))+dr*.25,L_,.105+0*a,FM(mk),H,lift=.10,curl=.10)
            tp=np.linspace(0,2*np.pi,150,endpoint=False);dr=np.stack([np.cos(tp),0*tp,np.sin(tp)*1.08],1);keep=np.cos(tp)*q>-.42;dr=dr[keep];n=len(dr);feathers(c+dr*.84+np.array((0,.34,0)),dr+np.array((0,.9,0)),np.tile((0,-1.0,0),(n,1))+dr*.6,g.uniform(.17,.25,n),.085+0*dr[:,0],FM('dark'),H,lift=.05,curl=.1)
        s.eye=[];im=s.im=irismat()
        for q in(-1,1):
            E=empty(H,(q*s.EX,s.EY-.02,s.EZ));E.rotation_euler=(-.03,0,q*.16);ball(.325,(0,.05,0),dk,E,seg=40,scale=(1.0,.62,1.0));ir=nov(ball(.300,(0,0,0),im,E,seg=56,scale=(1,.62,1)));pu=None;hl=[nov(ball(r_,p_,glow('#ffffff',6),E,seg=16,scale=(1,.35,1))) for r_,p_ in((.046,(-.085,-.196,.095)),(.020,(.075,-.200,-.075)))]
            R0=.348;dom=np.array([[(math.cos(b_)*math.cos(a)*R0,math.cos(b_)*math.sin(a)*R0*.70,math.sin(b_)*R0) for a in np.linspace(0,2*pi,56,endpoint=False)] for b_ in np.linspace(-.02,pi/2-.03,18)]);lm=pbr('olid','#b8b0dc',.55,Sheen_Weight=.5,Coat_Weight=.1);L2=[]
            for up in(1,0):
                e0=empty(E);e0.rotation_euler=(0,0,0) if up else (pi,0,0);e1=empty(e0);uvloft(dom,lm,e1,name='lid');a=np.linspace(pi*1.03,pi*1.97,34);cc=np.stack([np.cos(a)*R0*1.01,np.sin(a)*R0*.72,0*a-.01],1);feathers(cc,np.stack([np.cos(a)*.6,np.sin(a),0*a-.35],1),np.tile((0,0,1.0),(34,1))+cc*1.0,.085 if up else .05,.028,FM('dark'),e1,lift=.02,curl=-.3);L2.append(e1)
                for rr,z_,n_ in((.96,.10,26),(.86,.20,22),(.70,.27,18)):a=np.linspace(pi*1.0,pi*2.0,n_);cc=np.stack([np.cos(a)*R0*rr,np.sin(a)*R0*.70*rr,0*a+R0*math.sqrt(max(0,1-rr*rr))+.012],1);feathers(cc,np.stack([np.cos(a)*.2,np.sin(a)*.35,0*a-1],1),nrm(cc*np.array((1,2,1))),.125,.075,FM('belly' if rr>.8 else 'head'),e1,lift=.06,curl=.10)
            s.eye.append((q,E,ir,pu,hl,L2[0],L2[1]))
        # --- brows: a dark V that runs from the beak to the horns
        s.brow=[]
        for q in(-1,1):
            B=empty(H,(q*.12,-.90,.24));n=15;u=np.linspace(0,1,n);C_=np.stack([q*(.02+.74*u),.02+.30*u**1.8,.05+.50*u**1.25],1)
            for j,(mk,dz,l) in enumerate((('dark',.035,.32),('head',.0,.30),('cov',-.03,.24))):feathers(C_+np.array((0,-.012*(2-j),dz)),np.stack([q*(.72+.1*u),.35+.35*u,.62+.35*u],1),np.tile((0,-1.0,.35),(n,1)),l*(.75+.75*u),.115,FM(mk),B,lift=.12,curl=.05)
            tu=np.linspace(0,1,9);feathers(np.stack([q*(.40+.22*tu),.52+.10*tu+.03*np.cos(tu*9),.42-.08*tu],1),np.stack([q*(.38+.45*tu),.22+0*tu,1.0+0*tu],1),np.tile((0,-1.0,.1),(9,1)),.78-.30*np.abs(tu-.4),.17,FM('dark'),B,'long',lift=.10,curl=.18);feathers(np.stack([q*(.40+.20*tu),.46+.10*tu,.40-.08*tu],1),np.stack([q*(.36+.45*tu),.20+0*tu,1.0+0*tu],1),np.tile((0,-1.0,.1),(9,1)),.52-.2*np.abs(tu-.4),.14,FM('head'),B,lift=.10,curl=.15);s.brow.append((q,B))
        n=190;x=g.uniform(-.30,.30,n);z=np.concatenate([g.uniform(-.12,.66,n//2),g.uniform(-.75,-.18,n-n//2)]);y=-s.HR[1]*.97*np.sqrt(np.clip(1-(x/1.03)**2-(z/.90)**2,0,1))-.015;up=z>-.15;x=x*np.where(up,np.clip(.35+z*1.1,.35,1),1);feathers(np.stack([x,y,z],1),np.stack([x*1.6,.25+0*x,np.where(up,1.0,-1.0)],1),np.tile((0,-1.0,0),(n,1)),g.uniform(.17,.26,n),g.uniform(.075,.11,n),FM('fluff'),H,lift=.10,curl=.16)
        n=110;q_=np.where(np.arange(n)%2,1,-1);x=g.uniform(.09,.27,n);z=g.uniform(-.36,.16,n);y=-s.HR[1]*.97*np.sqrt(np.clip(1-(x/1.03)**2-(z/.90)**2,0,1))-.02;feathers(np.stack([q_*x,y,z],1),np.stack([q_*(.6+0*x),.35+0*x,np.where(z>-.05,.75,-.75)],1),np.tile((0,-1.0,0),(n,1)),g.uniform(.14,.20,n),g.uniform(.055,.085,n),FM('fluff'),H,lift=.10,curl=.18)
        # --- beak
        bk=hornmat();u=np.linspace(0,1,16);P_=np.stack([0*u,-.86-.30*np.sin(u*2.3)+.02,.02-.20*u-.30*u**2.0],1);r_=np.interp(u,[0,.25,.6,.85,1],[.135,.150,.115,.060,.012]);tube(P_,r_,20,bk,H,flat=1.0);s.jaw=empty(H,(0,-.84,-.16));u=np.linspace(0,1,10);tube(np.stack([0*u,-.02-.20*np.sin(u*1.7),-.02-.20*u],1),np.interp(u,[0,.5,1],[.105,.085,.014]),16,pbr('beak13b','#c8701c',.3,Coat_Weight=.6),s.jaw);s.maw=ball(.10,(0,-.92,-.26),pbr('omaw','#7a1428',.4,Coat_Weight=.5,Emission_Color='#a81830',Emission_Strength=.15),H,seg=20,scale=(.9,.8,1.2));n=40;a=np.linspace(-.2,pi+.2,n);feathers(np.stack([np.cos(a)*.15,-.90+0*a,-.06+np.sin(a)*.13],1),np.stack([np.cos(a),-.15+0*a,-.35+np.sin(a)*.5],1),np.tile((0,-1.0,.2),(n,1)),.20,.05,FM('fluff'),H,lift=.10,curl=.15)
        s.tr=nov(ball(.085,(0,0,-9),glassdrop(),H,seg=28,scale=(.85,.7,1.3)))
        s.trh=nov(ball(.018,(-.030,-.055,.035),glow('#ffffff',5),s.tr,seg=12,scale=(1,.4,1.5)))
        # --- body
        s.B0=np.array((0,.10,2.95));s.BR=np.array((1.62,1.42,2.45))
        if body:
            ball(.97,tuple(s.B0),sk,s.b,seg=48,scale=tuple(s.BR));p=scat(int(3300*hq),2,-.985,.99);P0=s.B0+p*s.BR*.975;nn=nrm(p/s.BR);fr=(p[:,1]<-.15)&(np.abs(p[:,0])<.80);d=np.tile((0,.0,-1.0),(len(p),1))+np.stack([p[:,0]*.10,np.where(p[:,1]>0,.25,0),0*p[:,0]],1);l=g.uniform(.44,.62,len(p));w_=g.uniform(.23,.32,len(p));f=fr;feathers(P0[f],d[f],nn[f],l[f],w_[f],FM('belly'),s.b,lift=.14,curl=.18);f=~fr;feathers(P0[f],d[f],nn[f],l[f]*1.1,w_[f]*1.1,FM('body'),s.b,lift=.12,curl=.18)
            n=230;a=g.uniform(0,2*np.pi,n);z=g.uniform(-.55,.12,n);feathers(np.stack([np.cos(a)*(1.02-.25*z),-.05+np.sin(a)*(.90-.25*z),s.HZ-.62+z*.8],1),np.stack([np.cos(a)*.6,np.sin(a)*.6,-1+0*a],1),np.stack([np.cos(a),np.sin(a),.5+0*a],1),g.uniform(.50,.72,n),g.uniform(.24,.32,n),FM('fluff'),s.b,lift=.20,curl=.24)
            u=np.linspace(-1,1,11);s.tail=empty(s.b,(0,1.15,1.05));[feathers(np.stack([u*.34,.05*j+0*u,-.03*j+0*u],1),np.stack([u*.55,.62+0*u,-.72+0*u],1),np.tile((0,.72,.62),(11,1)),(2.2,1.3)[j],(.42,.40)[j],FM(('wing','cov')[j]),s.tail,'long',lift=.06,curl=-.05) for j in(0,1)]
        # --- folded wings: rows of feathers like roof tiles down her sides
        s.fw=[]
        if wings in('fold','both'):
            for q in(-1,1):
                W=empty(s.b)
                for ro,(z0,n,l,w0,mk) in enumerate(((3.05,8,1.75,.50,'wing'),(2.40,8,1.65,.48,'wing'),(1.75,8,1.35,.46,'wing'),(1.20,8,1.05,.44,'cov'),(.75,8,.85,.42,'cov'),(.36,7,.72,.40,'body'),(.02,6,.62,.38,'body'))):
                    u=np.linspace(-1,1,n);zr=1.62-z0-.16*np.abs(u)+.10;k_=np.sqrt(np.clip(1-(zr/s.BR[2])**2,.30,1));ph=u*(.88 if ro<4 else .78 if ro<6 else .60)+.26+.07*ro*0+.05*z0;off=1.045+.016*(6-ro);nn=np.stack([q*np.cos(ph),np.sin(ph),.10+0*u],1);P0=np.stack([q*np.cos(ph)*s.BR[0]*k_*off,s.B0[1]+np.sin(ph)*s.BR[1]*k_*off,s.B0[2]+zr],1);feathers(P0,np.stack([-q*(.10+.10*z0*np.cos(ph)*.6),.16+.10*z0/3+0*u,-1+0*u],1),nn,l*(1-.12*np.abs(u)),w0,FM(mk),W,'long' if ro<3 else 'body',lift=.07,curl=.05)
                s.fw.append(W)
        # --- spread wings
        s.sw=[]
        if wings in('spread','both'):
            for q in(-1,1):
                A0=empty(s.b,(q*1.15,.25,s.B0[2]+1.55));A1=empty(A0);A2=empty(A1,(q*1.7,0,0));A3=empty(A2,(q*2.1,0,0))
                up=lambda u:np.stack([0*u,.12+0*u,1+0*u],1)
                def row(par,x0,x1,n,l,w0,mk,yy,zz,sw_=0,kind='body',under=0):
                    u=np.linspace(0,1,n);feathers(np.stack([q*(x0+(x1-x0)*u),yy+0*u,zz+0*u],1),np.stack([q*(sw_*u+.08),1+0*u,-.05+0*u],1),up(u)*(-1 if under else 1),l if np.isscalar(l) else l[0]+(l[1]-l[0])*u,w0,FM(mk),par,kind,lift=.05,curl=-.03 if under else .06)
                for par,LN,n in((A1,1.7,6),(A2,2.1,8)):
                    tube(np.array([(0,0,0),(q*LN*.5,-.06,.03),(q*LN,0,0)]),(.34,.30,.22) if par is A1 else (.24,.20,.15),14,sk,par);row(par,0,LN,n,2.5,.52,'wing',.25,-.02,.10,'long');row(par,0,LN,n+1,1.55,.44,'cov',.12,.10,.08);row(par,0,LN,n+2,1.0,.38,'cov',-.02,.18,.08);row(par,0,LN,n+3,.62,.32,'body',-.18,.22,.05);row(par,0,LN,n+3,.50,.30,'body',-.32,.12,.05);row(par,0,LN,n+1,1.5,.46,'belly',.05,-.14,.08,'body',1);row(par,0,LN,n+2,.85,.38,'fluff',-.15,-.20,.08,'body',1)
                hd_=empty(A3);tube(np.array([(0,0,0),(q*.35,-.02,.02),(q*.75,.06,0)]),(.15,.12,.05),12,sk,hd_);pr=[]
                for j in range(10):v_=j/9;e=empty(hd_,(q*(.06+.62*v_),.02+.04*(1-v_),-.012*j));feathers(np.array([(0,0,0)]),np.array([(0,1.0,0)]),np.array([(0,0,1.0)]),2.55+.75*math.sin(v_*2.1),.50-.06*v_,FM('wing'),e,'long',lift=.04,curl=.10);feathers(np.array([(0,0,.05)]),np.array([(0,1.0,0)]),np.array([(0,0,1.0)]),1.20,.40,FM('cov'),e,lift=.05,curl=.08);feathers(np.array([(0,0,-.05)]),np.array([(0,1.0,0)]),np.array([(0,0,-1.0)]),1.15,.40,FM('belly'),e,lift=.05,curl=-.04);pr.append((v_,e))
                s.sw.append((q,A0,A1,A2,A3,hd_,pr))
        # --- legs
        s.leg=[]
        if legs:
            for q in(-1,1):s.leg.append((q,)+s._foot(empty(s.root),q))
    def _foot(s,g,q):
        """one foot: ankle at the origin, sole 0.42 below. returns (g, toes)"""
        tm=pbr('otoe','#d8cfe8',.55,Coat_Weight=.15,Subsurface_Weight=.1);cl=pbr('oclaw','#191420',.16,Coat_Weight=1.0);T=[];n=130+150*s.long;gg=rng(5);a=gg.uniform(0,2*np.pi,n);z=gg.uniform(-.05,.95+1.6*s.long,n);rz=np.minimum(.24+.26*z,.62);feathers(np.stack([np.cos(a)*rz,np.sin(a)*rz,z],1),np.stack([np.cos(a)*.18,np.sin(a)*.18,-1+0*a],1),np.stack([np.cos(a),np.sin(a),.2+0*a],1),.42,.22,FM('fluff'),g,lift=.14,curl=.2);tube(np.array([(0,0,1.0+1.6*s.long),(0,0,1.0),(0,0,.4),(0,0,-.12)]),(.52,.44,.30,.20),14,pbr('owlsk','#8f8ab8',.9),g);ball(.20,(0,0,-.16),tm,g,seg=20,scale=(1.1,1.1,.8))
        for j,an in enumerate((-.42,0,.42,pi)):
            e0=empty(g,(0,0,-.16));e0.rotation_euler=(0,0,an);l=(.36,.42,.36,.28)[j];a1=empty(e0,(0,-.10,0));tube(np.array([(0,0,0),(0,-l*.5,.03),(0,-l,0)]),(.125,.120,.110),12,tm,a1);[ball(.075,(0,-l*(.2+.22*k),.085),pbr('oscute','#b8a8d8',.5),a1,seg=10,scale=(1.25,.9,.5)) for k in range(4)];a2=empty(a1,(0,-l,0));tube(np.array([(0,0,0),(0,-l*.42,.015),(0,-l*.80,-.02)]),(.112,.105,.085),12,tm,a2);u=np.linspace(0,1,10);tube(np.stack([0*u,-l*.72-.34*np.sin(u*1.5),.03+.05*np.sin(u*3)-.34*u**1.9],1),np.interp(u,[0,.4,1],[.082,.060,.004]),12,cl,a2);T.append((a1,a2))
        return g,T
    def grip(s,T,c):
        """c: 0 flat on the ground, 1 closed fist, -0.4 toes spread up"""
        for j,(a1,a2) in enumerate(T):a1.rotation_euler=(.28+1.0*c,0,0);a2.rotation_euler=(-.10+1.15*max(0,c)+.3*min(0,c),0,0)
    def cage(s,i,P_,op=0,k=None,yaw=pi/2):
        """one foot over the piece of ground at P_ (its top): the toes go round it like the bars of a cage. op 0..1 = lets go"""
        q,g,T=s.leg[i];k=k or s.K;g.parent=None;g.location=V(P_)+V((0,0,.95*k+.5*op*k));g.rotation_euler=(0,0,yaw);g.scale=(k,)*3
        for a1,a2 in T:a1.rotation_euler=(.32-.85*op,0,0);a2.rotation_euler=(1.18-.95*op,0,0)
    def foot(s,i,pos,yaw=0,pitch=0,roll=0,c=0.0,k=None,world=1):
        q,g,T=s.leg[i];s.grip(T,c);g.parent=None if world else s.root
        g.location=pos;g.rotation_euler=(pitch,roll,yaw);g.scale=((k or s.K) if world else 1,)*3
    def __call__(s,pos=(0,0,0),yaw=0,t=0,pitch=0,roll=0,hp=0,hy=0,hr=0,lid=0,slid=0,look=(0,0),pu=.8,mo=0,ba=.6,bh=0,ear=0,tear=0,em=None,flap=None,feet=1,wp=0,sq=1,hz=0,hd=(0,0,0),br_=1):
        """hp>0 = head down; lid 0 wide open, 1 shut; ba 1 = angry, -1 = sad. flap=(raise, bend, hand, sweep, spread) or one per wing"""
        br=.012*math.sin(t*2.1)*br_;s.root.location=pos;s.root.rotation_euler=(pitch,roll,yaw);s.b.scale=(1+br,1+br,(1-br*.6)*sq);s.h.location=(hd[0],-.12+hd[1],s.HZ+hz+hd[2]+.03*math.sin(t*2.1)*br_);s.h.rotation_euler=(-hp*-1,hr,hy);s.jaw.rotation_euler=(.80*mo,0,0);s.maw.hide_render=bool(mo<.08)
        s.h.rotation_euler=(hp,hr,hy)
        if em is not None:s.im.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=em
        Q_=s.im.node_tree.nodes;Q_['gx'].outputs[0].default_value=look[0]*.10;Q_['gz'].outputs[0].default_value=look[1]*.09;Q_['pu'].outputs[0].default_value=.165*pu
        for q,E,ir,p,hl,u_,d_ in s.eye:
            gx,gz=look[0]*.07,look[1]*.06;[setattr(x,'hide_render',lid>.70) for x in hl];hl[0].location=(-.085+gx*.3,-.205,.100+gz*.3);hl[1].location=(.080+gx*.3,-.205,-.080+gz*.3);u_.rotation_euler=(-1.18*(1-lid)+.30*lid,-q*ba*.26*(1-.6*lid),0);d_.rotation_euler=(1.42*(1-slid)-.10*slid,0,0)
        for q,B in s.brow:B.rotation_euler=(-.10*ba+ear*.5,-q*(.34*ba),q*.10*ba);B.location=(q*.12,-.90,.24+.10*bh-.07*max(0,ba))
        if tear>0:k=min(1,tear/.4);f_=max(0,tear-.55)/.45;s.tr.location=(-s.EX*1.02,s.EY-.26-.05*f_,s.EZ-.27-.9*f_**1.6);s.tr.scale=(.85*k,.6*k,(1.3+.5*f_)*k)
        s.tr.hide_render=tear<=0;s.trh.hide_render=tear<=.1
        if flap is not None:
            FL=flap if isinstance(flap[0],(tuple,list)) else (flap,flap)
            for (q,A0,A1,A2,A3,hd_,pr),(r1,r2,r3,sw,sp,*up_) in zip(s.sw,FL):
                up_=up_[0] if up_ else 0
                A0.rotation_euler=(wp,0,0);A1.rotation_euler=(0,-q*r1,q*sw-q*up_);A2.rotation_euler=(0,-q*r2,-q*sw*1.3+q*up_*.25);A3.rotation_euler=(0,-q*r3,q*sw*.5)
                for v_,e in pr:e.rotation_euler=(0,0,-q*(.10+(v_**.85)*1.42*sp))
        if feet and s.leg:
            for i in(0,1):q=s.leg[i][0];s.foot(i,(q*.62,-.25,.42),yaw=q*.12,c=0,world=0)
        return s
    def P(s,x):bpy.context.view_layer.update();return s.h.matrix_world@V(x)
    def ep(s,i):return s.P((( -1,1)[i]*s.EX,s.EY-.22,s.EZ))
FLY=lambda t,f=1.3,ph=0,a=.55:(a*math.sin(2*pi*f*t+ph)+.12,.55*a*math.sin(2*pi*f*t+ph-.75),.75*a*math.sin(2*pi*f*t+ph-1.3),.06*math.cos(2*pi*f*t+ph),.92)
# ---------------------------------------------------------------- light from her eyes
def beammat(c='#ffd070',e=.5):
    k=('BEAM',c,e)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new('beam');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;N.remove(N['Principled BSDF']);M=NM(N,L);t=N.new('ShaderNodeBsdfTransparent');em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(*lin(c),1);lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;f=M('POWER',M('SUBTRACT',1.0,lw.outputs['Facing']),2.6);uv=N.new('ShaderNodeUVMap');s=N.new('ShaderNodeSeparateXYZ');L.new(uv.outputs[0],s.inputs[0]);v=N.new('ShaderNodeValue');v.name='k';v.outputs[0].default_value=e;fall=M('POWER',M('SUBTRACT',1.0,M('MULTIPLY',s.outputs[1],.80)),1.6);L.new(M('MULTIPLY',M('MULTIPLY',f,fall),v.outputs[0]),em.inputs[1]);a=N.new('ShaderNodeAddShader');L.new(t.outputs[0],a.inputs[0]);L.new(em.outputs[0],a.inputs[1]);L.new(a.outputs[0],N['Material Output'].inputs[0]);m.cycles.emission_sampling='NONE';MATS[k]=m;return m
class Beam:
    """two soft cones that end in one pool of light, and the lamp that makes the pool"""
    def __init__(s,e=.5,lamp=3000,c='#ffd070',n=2):
        s.m=beammat(c,e);s.e=e;s.o=[];s.lamp=lamp
        for i in range(n):o=nov(meshobj(np.zeros((24*48,3)),gridfaces(24,48,cap=False),s.m,None,name='nomask_beam'));uv=o.data.uv_layers.new(name='UVMap');vi=np.empty(len(o.data.loops),np.int32);o.data.loops.foreach_get('vertex_index',vi);uv.data.foreach_set('uv',np.stack([vi%48/48,vi//48/23],1).astype(np.float32).ravel());s.o.append(o)
        s.l=light('SPOT',(0,0,0),lamp,c,.5,spot=.2);s.l.data.spot_blend=.25
    def __call__(s,A,b,r=2.0,k=1.0,r0=.9):
        """A = list of eye points, b = where it falls, r = radius of the pool"""
        b=np.array(b,float);s.m.node_tree.nodes['k'].outputs[0].default_value=s.e*k
        for o,a in zip(s.o,A):
            a=np.array(a,float);u=np.linspace(0,1,24);C_=a+(b-a)*u[:,None];rr=r0+(r-r0)*u;X,Y=frames(C_,(0,.01,1) if abs(nrm(b-a)[2])<.9 else (0,1,0));setv(o,loft_v(C_,X,Y,rr,rr,48));o.hide_render=k<.01
        a=np.mean(np.array([tuple(x) for x in A]),0);d=b-a;s.l.location=a+nrm(d)*.8;s.l.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler();ln=np.linalg.norm(d);s.l.data.spot_size=2*math.atan(r*1.10/ln);s.l.data.energy=s.lamp*k*(ln/20)**2
# ---------------------------------------------------------------- stone
def stoneskin():return dict(a=lin('#6f6c78'),b=lin('#b4aeb4'))
def stonify(p,extra=()):
    """gives every material of a person a second, stone side. p.st(z) = stone up to this height (world)"""
    vals=[];seen={}
    def conv(m,dark=0):
        if m is None:return m
        if m.name in seen:return seen[m.name]
        q=m.copy();q.name='st_'+m.name;seen[m.name]=q;seen[q.name]=q;N=q.node_tree.nodes;L=q.node_tree.links;M=NM(N,L);out=N.get('Material Output') or next(n for n in N if n.type=='OUTPUT_MATERIAL');src=out.inputs[0].links[0].from_socket;g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],s.inputs[0]);n1=N.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=7;n1.inputs['Detail'].default_value=9;n1.inputs['Roughness'].default_value=.66;tc=N.new('ShaderNodeTexCoord');L.new(g.outputs['Position'],n1.inputs['Vector']);v=N.new('ShaderNodeValue');v.outputs[0].default_value=-99;vals.append(v)
        st=N.new('ShaderNodeBsdfPrincipled');st.inputs['Roughness'].default_value=.92;st.inputs['Specular IOR Level'].default_value=.2;cr=N.new('ShaderNodeValToRGB');L.new(n1.outputs['Fac'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.33;e[0].color=(*lin('#5e5a68'),1);e[1].position=.64;e[1].color=(*lin('#b9b2b6'),1);pt=N.new('ShaderNodeMapRange');pt.inputs['From Min'].default_value=.44;pt.inputs['From Max'].default_value=.56;pt.inputs['To Min'].default_value=.62;pt.inputs['To Max'].default_value=1.12;L.new(g.outputs['Pointiness'],pt.inputs[0]);hs=N.new('ShaderNodeHueSaturation');L.new(cr.outputs[0],hs.inputs['Color']);L.new(pt.outputs[0],hs.inputs['Value']);hs.inputs['Saturation'].default_value=.9;L.new(hs.outputs[0],st.inputs['Base Color'])
        if dark:st.inputs['Base Color'].default_value=(*lin('#3a3440'),1);[L.remove(k) for k in list(st.inputs['Base Color'].links)]
        b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=.015;L.new(n1.outputs['Fac'],b.inputs['Height']);L.new(b.outputs[0],st.inputs['Normal'])
        d=M('SUBTRACT',v.outputs[0],M('ADD',s.outputs[2],M('MULTIPLY',M('SUBTRACT',n1.outputs['Fac'],.5),.35)));f=M('GREATER_THAN',d,0.0);ed=N.new('ShaderNodeMapRange');ed.inputs['From Min'].default_value=0;ed.inputs['From Max'].default_value=.09;ed.inputs['To Min'].default_value=2.2;ed.inputs['To Max'].default_value=0;L.new(M('ABSOLUTE',d),ed.inputs[0]);st.inputs['Emission Color'].default_value=(*lin('#ffc860'),1);L.new(ed.outputs[0],st.inputs['Emission Strength']);mx=N.new('ShaderNodeMixShader');L.new(f,mx.inputs[0]);L.new(src,mx.inputs[1]);L.new(st.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],out.inputs[0]);q.cycles.emission_sampling='NONE';return q
    for o in list(p.root.children_recursive)+list(extra):
        if o.type in('MESH','CURVES','CURVE') and getattr(o.data,'materials',None):
            for i,m in enumerate(o.data.materials):o.data.materials[i]=conv(m,o.name.startswith('face'))
    p.st=lambda z:[setattr(v.outputs[0],'default_value',z) for v in vals];return p
class Crumbs:
    """stone skin that bursts off: flat chips from the surface of a person"""
    def __init__(s,n=90,seed=1,h=1.5,r=.30):
        g=rng(seed);s.n=n;a=g.uniform(0,2*np.pi,n);s.p=np.stack([np.cos(a)*r,np.sin(a)*r*.7,g.uniform(.05,h,n)],1);s.v=np.stack([np.cos(a)*g.uniform(.8,3.4,n),np.sin(a)*g.uniform(.8,3.4,n),g.uniform(.5,4.2,n)],1);s.w=g.normal(size=(n,3))*9;s.k=g.uniform(.025,.085,n);v=np.array([(-1,-1,-.25),(1,-.8,-.25),(.8,1,-.25),(-.9,.8,-.25),(-.7,-.8,.25),(.8,-.6,.25),(.6,.8,.25),(-.8,.6,.25)]);f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)];s.V=v[None]*(1+.5*(g.random((n,8,3))-.5));s.o=meshobj(np.zeros((n*8,3)),[tuple(x+8*i for x in q) for i in range(n) for q in f],pbr('chip','#a29ca4',.95),None,smooth=False,name='nomask_chip')
    def __call__(s,e,pos=(0,0,0),k=1.0):
        s.o.hide_render=e<=0
        if e<=0:return
        P_=s.p+s.v*e;P_[:,2]-=4.9*e*e;fl=P_[:,2]<.03;P_[:,2]=np.where(fl,.03,P_[:,2]);a=s.w*np.minimum(e,.7);cx,sx,cz,sz=np.cos(a[:,0]),np.sin(a[:,0]),np.cos(a[:,2]),np.sin(a[:,2]);v=s.V;y=v[...,1]*cx[:,None]-v[...,2]*sx[:,None];z=v[...,1]*sx[:,None]+v[...,2]*cx[:,None];x=v[...,0]*cz[:,None]-y*sz[:,None];y=v[...,0]*sz[:,None]+y*cz[:,None];setv(s.o,(np.array(pos)+P_[:,None]*k+np.stack([x,y,z],-1)*s.k[:,None,None]).reshape(-1,3))
# ---------------------------------------------------------------- skies
def sky13(mood='night',moon=1):
    if mood=='night':dusk(k=.66,fill=0,front=0,stars=1.2,sun=(0,1,-1),c=('#041029','#17407a','#5f86b8'),cl=('#7f9ac8','#17305e'),warm='#000000');light('SUN',(0,0,0),2.9,'#b4ceff',.05,look=(.48,.46,-.60));light('SUN',(0,0,0),1.0,'#a890ff',.5,look=(-.6,-.5,-.6));grade(hd=130,hs=18,hmax=.58,haze=(.17,.24,.44),bloom=.15,ev=.98,sat=1.10)
    elif mood=='storm':dusk(k=.62,fill=0,front=0,stars=.2,sun=(0,1,-1),c=('#070c22','#22305e','#5a6a94'),cl=('#5a6890','#101a3a'),warm='#000000');light('SUN',(0,0,0),2.2,'#b4c8ff',.08,look=(.48,.46,-.60));light('SUN',(0,0,0),1.1,'#8a90ff',.5,look=(-.6,-.5,-.6));grade(hd=95,hs=14,hmax=.64,haze=(.16,.21,.36),bloom=.16,ev=1.0,sat=1.06)
    elif mood=='high':dusk(k=.80,fill=0,front=0,stars=2.2,sun=(0,1,-1),c=('#03061c','#141a58','#6a5ac0'),cl=('#3a3a90','#0a0e34'),warm='#000000');light('SUN',(0,0,0),4.0,'#c0d4ff',.04,look=(.50,.42,-.55));light('SUN',(0,0,0),1.4,'#b080ff',.5,look=(-.6,-.5,-.4));grade(hd=260,hs=40,hmax=.45,haze=(.22,.20,.52),bloom=.16,ev=1.02,sat=1.12)
    else:dusk(k=1.35,fill=0,front=0,stars=0,sun=(0,1,-1),c=('#4f8ae0','#ffbfa4','#ffe0a0'),cl=('#fff2de','#f0b4b8'),warm='#000000');light('SUN',(0,0,0),5.8,'#ffcc90',.03,look=(.60,.45,-.42));light('SUN',(0,0,0),1.7,'#a8c4ff',.5,look=(-.4,-.8,-.6));grade(hd=190,hs=26,hmax=.50,haze=(1.0,.74,.60),bloom=.11,ev=.46,sat=1.12)
    if moon and mood!='dawn':
        m=pbr('moon13','#fff4dc',1,Emission_Color='#fff2d8',Emission_Strength=2.6).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.045;n.inputs['Detail'].default_value=5;tc=N.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],n.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.40;e[0].color=(*lin('#b8b4d0'),1);e[1].position=.56;e[1].color=(*lin('#fff6e0'),1);L.new(cr.outputs[0],I['Emission Color']);p=moon if isinstance(moon,tuple) else (-70,330,120,26);nov(ball(p[3],p[:3],m,None,seg=48))
# ---------------------------------------------------------------- roofs
def tilemat(c='#8a3f38',c2='#4a2028'):
    k=('TILE13',c)
    if k in MATS:return MATS[k]
    m=pbr('tile13'+c,c,.55,Coat_Weight=.15).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;g=N.new('ShaderNodeNewGeometry');r=N.new('ShaderNodeMixRGB');L.new(g.outputs['Random Per Island'],r.inputs[0]);r.inputs[1].default_value=(*lin(c2),1);r.inputs[2].default_value=(*lin(c),1);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=5;n.inputs['Detail'].default_value=8;tc=N.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],n.inputs['Vector']);x=N.new('ShaderNodeMixRGB');x.blend_type='MULTIPLY';x.inputs[0].default_value=.55;L.new(r.outputs[0],x.inputs[1]);L.new(n.outputs['Color'],x.inputs[2]);h=N.new('ShaderNodeHueSaturation');h.inputs['Value'].default_value=1.7;h.inputs['Saturation'].default_value=.95;L.new(x.outputs[0],h.inputs['Color']);L.new(h.outputs[0],I['Base Color']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.4;b.inputs['Distance'].default_value=.02;L.new(n.outputs['Fac'],b.inputs['Height']);L.new(b.outputs[0],I['Normal']);MATS[k]=m;return m
def tiles(L_,W_,m,par=None,s=.42,seed=0,jit=.02):
    """a slope covered with round tiles: x along the ridge, y down the slope, z = normal"""
    g=rng(seed);nx=int(L_/s);ny=int(W_/(s*.78));k=6;a=np.linspace(-1,1,k);V_=[];F_=[];c=0
    for j in range(ny):
        for i in range(nx+1):
            x=(i+.5*(j%2)-nx/2)*s;y=j*s*.78;dz=g.normal()*jit;ry=g.normal()*.03
            if abs(x)>L_/2:continue
            top=[(x+q*s*.49,y,.02+.07*(1-q*q)) for q in a];bot=[(x+q*s*.49+ry,y+s*(1.10-.34*abs(q)**2.5),.075+.07*(1-q*q)+dz) for q in a];low=[(p[0],p[1],p[2]-.05) for p in bot];V_+=top+bot+low
            F_+=[(c+q,c+q+1,c+k+q+1,c+k+q) for q in range(k-1)]+[(c+k+q,c+k+q+1,c+2*k+q+1,c+2*k+q) for q in range(k-1)];c+=3*k
    o=meshobj(V_,F_,m,par,name='tiles');bm=None;return o
def roof13(x=0,y=0,z=0,L_=13,W_=7,ang=.72,yaw=0,c='#8a3f38',ch=((3.6,1.0),),seed=0):
    """a steep tiled roof; its ridge runs along x at height z"""
    g=empty(None,(x,y,z));g.rotation_euler=(0,0,yaw);m=tilemat(c)
    for q in(-1,1):e=empty(g);e.rotation_euler=((-ang if q>0 else ang),0,0 if q>0 else 0);o=tiles(L_,W_,m,e,seed=seed+q);o.scale=(1,q,1);box((L_,W_,.10),(0,q*W_/2,-.06),pbr('roofb','#2a1a20',.9),e,bev=0)
    [cyl(.15,.15,.46,(-L_/2+.42*i+.2,0,.03),m,g,seg=14,rot=(0,pi/2,0)) for i in range(int(L_/.42))]
    for cx,s_ in ch:box((.9*s_,.9*s_,2.6*s_),(cx,.0,.75*s_),wallstone('#9a8a90'),g,bev=.05);box((1.1*s_,1.1*s_,.22),(cx,0,2.05*s_),wallstone('#8a7a80'),g,bev=.05);[cyl(.16*s_,.13*s_,.5*s_,(cx+q*.24*s_,0,2.15*s_),pbr('pot13','#b8603c',.7),g,seg=16) for q in(-1,1)]
    return g
def roofs(mood='night',town=1,moon=1,own=1):
    """on top of the town: Milo's ridge at z=0, the roofs of the town below and all around"""
    S=type('S',(),{})();sky13(mood,moon);S.r=roof13() if own else None
    if town:
        lowtown9(z=-11,n=130,seed=7,y0=-34,R0=13,R1=105,skip=lambda x,y:abs(x)<8.5 and -16<y<9);r=random.Random(4)
        for i,(x,y,z,w) in enumerate(((-11,-9,-3.4,.5),(11.5,-12,-4.2,-.4),(-15,-24,-3.6,-.2),(14,-27,-3.0,.35))):roof13(x,y,z,10,6,.75,pi/2*0+w,['#7a4a6a','#8a5a3a','#4a5a7a','#8a3f38'][i],((2.6*(-1)**i,.9),),i);box((9.6,6.4,9),(x,y,z-7.6),plaster('#c8b090'),None,bev=.05,rot=(0,0,w))
    mountains(y=-330,w=560,h=80,seed=3,snow=.95,dip=.25);mountains(y=215,w=480,h=74,seed=5,snow=.95);return S
# ---------------------------------------------------------------- the square
_H={}
def hall13(mood='night',z=0):
    """the town hall: wide steps, columns, a stone ledge at z=9 where she likes to sit"""
    g=empty(None,(0,0,z));st=wallstone('#b0a4a8');st2=wallstone('#958a94');li=mood!='dawn';wn=glow('#ffc262',2.6,'hw') if li else pbr('glass9','#24344c',.05,Coat_Weight=1.0);[box((13-.9*i,1.0,.22),(0,-1.9+.42*i,.11+.22*i),st2,g,bev=.03) for i in range(4)];box((13,8,8.4),(0,4.2,4.2),st,g,bev=.08);box((14,9,.55),(0,4.0,8.5),st2,g,bev=.10);box((13.4,8.6,.35),(0,4.0,8.95),st,g,bev=.08);box((1.9,.2,3.4),(0,.12,2.6),pbr('hdoor','#7a2e28',.4,Coat_Weight=.4),g,bev=.05);cyl(.95,.95,.2,(0,.22,4.28),pbr('hdoor','#7a2e28',.4,Coat_Weight=.4),g,seg=40,rot=(pi/2,0,0));torus(1.06,.15,(0,.06,4.28),st2,g,rot=(pi/2,0,0),n=48);[box((.28,.3,3.5),(q*1.08,.06,2.55),st2,g,bev=.05) for q in(-1,1)];[ball(.07,(q*.14,-.02,2.5),GD(),g,seg=12) for q in(-1,1)]
    for x in(-5.2,-2.4,2.4,5.2):cyl(.42,.36,6.6,(x,-.55,.9),st2,g,seg=28);box((1.1,1.1,.35),(x,-.55,1.0),st,g,bev=.05);box((1.1,1.1,.45),(x,-.55,7.6),st,g,bev=.06)
    for x in(-3.8,3.8):
        for zz in(2.9,6.0):box((1.35,.2,1.9),(x,.13,zz),st2,g,bev=.04);box((1.1,.2,1.65),(x,.08,zz),wn,g,bev=0);box((.07,.1,1.65),(x,-.04,zz),st2,g,bev=.01);box((1.1,.1,.07),(x,-.04,zz+.2),st2,g,bev=.01)
    return g
def square13(mood='night',hall=1,lamps=1,town=1,moon=1,hy=13.0,fount=0):
    """a cobbled square, houses round it, the hall at the back (y=hy). lamps glow"""
    S=type('S',(),{})();sky13(mood,moon);meshobj([(-70,-70,0),(70,-70,0),(70,130,0),(-70,130,0)],[(0,1,2,3)],cobble(),None,smooth=False);S.hy=hy
    if hall:S.h=hall13(mood);S.h.location.y=hy
    li=mood!='dawn'
    if town:
        r=random.Random(3)
        for i,(x,y,ry) in enumerate(((-12.5,2,pi/2),(-12.5,9,pi/2),(-13.5,16,pi/2-.2),(12.5,1,-pi/2),(12.5,8,-pi/2),(13.5,15.5,-pi/2+.2),(-12.5,-5.5,pi/2),(12.5,-6.5,-pi/2),(-7.5,-17,pi*.94),(0,-18.5,pi),(7.5,-17,pi*1.06),(-14,-13,pi*.75),(14,-13.5,-pi*.75))):dup(cottage(1+i%5,1 if li else 0,0),(x,y,0),ry,1.25)
        for i in range(34):
            a=r.uniform(0,6.283);d=r.uniform(27,60);x,y=math.cos(a)*d,math.sin(a)*d;dup(cottage(1+i%5,1 if li else 0,0),(x,y,0),r.uniform(0,6.28),r.uniform(1.2,1.6))
    S.L=[]
    if lamps:
        for x,y in((-7.6,-2.5),(7.6,-2.5),(-7.8,8.5),(7.8,8.5),(-7,-10.5),(7,-10.5)):
            dup(lamp9(0 if li else 1),(x,y,0),pi/2 if x<0 else -pi/2);S.L.append(light('POINT',(x*.88,y,4.0),120 if li else 0,'#ffb45a',.18))
    mountains(y=190,w=480,h=88,seed=5,snow=.95);mountains(y=-290,w=480,h=80,seed=8,snow=.95);return S
# ---------------------------------------------------------------- high up
def cloudsea(z=0,seed=1,w=170,n=330,c='#aab4ea',k=1.0,em=.05,c2='#5a5ab0',hole=None):
    """a floor of round clouds seen from above"""
    g=rng(seed);x=np.linspace(-w,w,n);X,Y=np.meshgrid(x,x);Z=np.full((n,n),-9.0)
    for i in range(420):
        R0=g.uniform(6,20)*k;cx,cy=g.uniform(-w,w,2);cz=g.uniform(-.75,-.25)*R0
        if hole and math.hypot(cx-hole[0],cy-hole[1])<hole[2]+R0*.8:continue
        i0,i1=np.searchsorted(x,(cx-R0,cx+R0));j0,j1=np.searchsorted(x,(cy-R0,cy+R0));d=R0*R0-(X[j0:j1,i0:i1]-cx)**2-(Y[j0:j1,i0:i1]-cy)**2;Z[j0:j1,i0:i1]=np.maximum(Z[j0:j1,i0:i1],np.sqrt(np.maximum(d,0))+cz-(d<=0)*99)
    Z=np.maximum(Z,-9);q=fbm(n,6,seed+3,0,16)-.5;q2=1-np.abs(2*fbm(n,5,seed+4,0,28)-1);Z=gaussian_filter(Z,.8)+q*3.2+q2*1.6;m=pbr('csea'+c,c,1.0,Emission_Strength=em,Subsurface_Weight=.0).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],s.inputs[0]);r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=-6;r.inputs['From Max'].default_value=9;L.new(s.outputs[2],r.inputs[0]);cr=N.new('ShaderNodeValToRGB');L.new(r.outputs[0],cr.inputs[0]);cr.color_ramp.elements[0].color=(*lin(c2),1);cr.color_ramp.elements[1].color=(*lin('#f0f2ff'),1);cr.color_ramp.elements.new(.45).color=(*lin(c),1);L.new(cr.outputs[0],I['Base Color']);L.new(cr.outputs[0],I['Emission Color']);nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.35;nz.inputs['Detail'].default_value=9;nz.inputs['Roughness'].default_value=.62;L.new(tc.outputs['Object'],nz.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.6;b.inputs['Distance'].default_value=1.6;L.new(nz.outputs['Fac'],b.inputs['Height']);L.new(b.outputs[0],I['Normal']);o=meshobj(np.stack([X,Y,Z],2).reshape(-1,3),gridfaces(n,n,closed=False,cap=False),m,None);o.location=(0,0,z);return o
def puffmat(c='#b8c4f0',a=.55):
    k=('PUFF',c,a)
    if k in MATS:return MATS[k]
    m=pbr('puff'+c,c,1.0,Emission_Color=c,Emission_Strength=.10).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;M=NM(N,L);lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.4;n.inputs['Detail'].default_value=6;tc=N.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],n.inputs['Vector']);f=M('POWER',M('SUBTRACT',1.0,lw.outputs['Facing']),1.5);L.new(M('MULTIPLY',M('MULTIPLY',f,a*1.5),n.outputs['Fac']),I['Alpha']);MATS[k]=m;return m
class Puffs:
    """soft balls of cloud that rush past; call(t, speed vector)"""
    def __init__(s,n=26,box_=((-14,14),(-14,14),(-30,30)),seed=1,r=(2,5),c='#b8c4f0',a=.55,free=4.0):
        g=rng(seed);s.b=np.array(box_,float);s.p=g.random((n,3));s.r=g.uniform(*r,n);m=puffmat(c,a);s.O=[nov(ball(1,(0,0,0),m,None,seg=28,name='nomask_puff')) for _ in range(n)];s.free=free
        for o,k in zip(s.O,s.r):o.scale=(k,k*.9,k*.75)
    def __call__(s,t,vel,cen=(0,0,0),clear=None):
        lo,hi=s.b[:,0],s.b[:,1];P_=lo+(s.p*(hi-lo)+np.array(vel)*t)%(hi-lo)+np.array(cen);cm=np.array(sc.camera.location)
        for o,p,r in zip(s.O,P_,s.r):d=np.linalg.norm(p-cm);hd_=d<r+s.free or (clear is not None and np.linalg.norm(p-np.array(clear[0]))<r+clear[1]);o.location=p;o.hide_render=bool(hd_)
def chunk13(R0=1.5,par=None,seed=2):
    """a round piece of the square with earth hanging under it, top at z=0"""
    g=empty(par);n=64;t=np.linspace(0,2*np.pi,n,endpoint=False);q=rng(seed);ph=q.uniform(0,6.28,5);ir=1+.05*np.sin(3*t+ph[0])+.04*np.sin(7*t+ph[1])+.025*np.sin(13*t+ph[2]);R_=[]
    for z,k in((0,.0),(0,.55),(0,.97),(-.05,1.0),(-.22,1.0),(-.26,.94)):R_.append(np.stack([np.cos(t)*R0*k*ir,np.sin(t)*R0*k*ir,np.full(n,z)],1))
    m=cobble().copy();N=m.node_tree.nodes;L=m.node_tree.links;tc=N.new('ShaderNodeTexCoord')
    for v in [x for x in N if x.type=='TEX_VORONOI']:L.new(tc.outputs['Object'],v.inputs['Vector'])
    uvloft(np.array(R_),m,g,cap=False,name='chtop');R_=[]
    for i,(z,k) in enumerate(((-.24,.95),(-.45,.93),(-.75,.80),(-1.05,.60),(-1.35,.36),(-1.6,.10))):f=ir*(1+.10*np.sin(5*t+i*1.3+ph[3])+.08*np.sin(11*t-i*2+ph[4]));R_.append(np.stack([np.cos(t)*R0*k*f,np.sin(t)*R0*k*f,z+.08*np.sin(6*t+i)],1))
    uvloft(np.array(R_),pbr('earth13','#5a4034',.95),g,cap=True,name='chearth');r=random.Random(seed)
    for i in range(16):a=r.uniform(0,6.28);d=r.uniform(.3,.85)*R0;ball(r.uniform(.06,.16),(math.cos(a)*d,math.sin(a)*d,-.40-.9*(1-d/R0)),pbr('stn13','#8a8494',.8),g,seg=10,scale=(1.2,.9,.8))
    return g
# ---------------------------------------------------------------- the onion
def onionmat(cut=0):
    k=('ONION',cut)
    if k in MATS:return MATS[k]
    m=pbr('onion%d'%cut,'#a8407a' if not cut else '#f6f0e4',.32,Coat_Weight=.5,Subsurface_Weight=.12 if cut else 0,Subsurface_Scale=.2).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;M=NM(N,L);tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],s.inputs[0]);x,y,z=s.outputs;n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.3;n.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],n.inputs['Vector'])
    if cut:u=M('ADD',M('SQRT',M('ADD',M('MULTIPLY',M('MULTIPLY',z,z),.62),M('MULTIPLY',y,y))),M('MULTIPLY',M('SUBTRACT',n.outputs['Fac'],.5),.22));h=M('ABSOLUTE',M('SINE',M('MULTIPLY',u,11.0)));cr=N.new('ShaderNodeValToRGB');L.new(h,cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.04;e[0].color=(*lin('#a83a80'),1);e[1].position=.50;e[1].color=(*lin('#fff6f4'),1);L.new(cr.outputs[0],I['Base Color'])
    else:a=M('ARCTAN2',y,x);h=M('ADD',M('SINE',M('ADD',M('MULTIPLY',a,38.0),M('MULTIPLY',n.outputs['Fac'],6.0))),M('MULTIPLY',M('SINE',M('MULTIPLY',a,71.0)),.4));cr=N.new('ShaderNodeValToRGB');r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=-1.4;r.inputs['From Max'].default_value=1.4;L.new(h,r.inputs[0]);L.new(r.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;e[0].color=(*lin('#4a1038'),1);e[1].color=(*lin('#d87ab4'),1);e.new(.5).color=(*lin('#96306e'),1);L.new(cr.outputs[0],I['Base Color'])
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.5;b.inputs['Distance'].default_value=.04;L.new(h,b.inputs['Height']);L.new(b.outputs[0],I['Normal']);MATS[k]=m;return m
class Onion:
    """as big as a house, in two halves (cut plane x=0). call(open 0..1)"""
    def __init__(s,R0=3.0):
        s.g=empty();s.R=R0;z,a=smoothz([(-1.0,.06),(-.94,.34),(-.68,.86),(-.18,1.12),(.26,1.02),(.56,.62),(.76,.26),(.95,.12),(1.18,.08),(1.32,.10),(1.38,.02)],44);s.h=[]
        for q in(-1,1):
            e=empty(s.g);n=60;t=np.linspace(-pi/2,pi/2,n);v=np.stack([np.stack([q*np.cos(t)*r,np.sin(t)*r,np.full(n,zz)],1) for zz,r in zip(z*R0,a*R0)]).reshape(-1,3);meshobj(v,gridfaces(len(z),n,closed=False,cap=False),onionmat(0),e,name='onion');c=np.array([(0,-r,zz) for zz,r in zip(z*R0,a*R0)]+[(0,r,zz) for zz,r in zip(z*R0,a*R0)][::-1]);meshobj(np.concatenate([[(0,0,0)],c]),[(0,i+1,(i+1)%len(c)+1) for i in range(len(c))],onionmat(1),e,smooth=False,name='onioncut');s.h.append((q,e))
            for i in range(9):an=q*(.2+.32*i)-pi/2 if 0 else random.Random(i).uniform(-1.2,1.2);tube(crom([(q*.04*R0*math.cos(an),.10*R0*math.sin(an),-.97*R0),(q*.09*R0*math.cos(an),.17*R0*math.sin(an),-1.08*R0),(q*.14*R0*math.cos(an),.3*R0*math.sin(an),-1.10*R0)],8),np.linspace(.03,.005,8)*R0*.6,6,pbr('oroot','#e8d8b0',.8),e)
    def __call__(s,pos,op=0,rot=0,k=1.0):
        s.g.location=pos;s.g.rotation_euler=(0,0,rot);s.g.scale=(k,)*3
        for q,e in s.h:e.rotation_euler=(0,q*.55*op,q*1.10*op);e.location=(q*(.10*min(1,op*6)+1.02*op)*s.R,-.25*s.R*op,-.10*s.R*op)
# ---------------------------------------------------------------- small things
class Bubble:
    """what comes out of a sleeping nose"""
    def __init__(s,p):
        m=pbr('bub','#c8ecff',.02,Coat_Weight=1.0,Alpha=.30,Emission_Color='#bfe6ff',Emission_Strength=.10,Specular_IOR_Level=1.0).copy();N=m.node_tree.nodes;L=m.node_tree.links;lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.4;mr=N.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.10;mr.inputs['To Max'].default_value=.80;L.new(lw.outputs['Facing'],mr.inputs[0]);L.new(mr.outputs[0],N['Principled BSDF'].inputs['Alpha']);s.p=p;s.g=empty(p.hc,(.030,-p.D/2-.020,-.062));s.o=ball(1,(0,0,0),m,s.g,seg=36,name='nomask_bub');s.o.visible_shadow=False;s.h=nov(ball(.12,(-.42,-.80,.46),glow('#ffffff',4),s.g,seg=12,scale=(1.4,.4,.9)))
    def __call__(s,r):r=max(1e-4,r);s.g.scale=(r,r,r);s.o.location=(.55,-.80,-.20);s.h.location=(.18,-1.60,.26);s.g.hide_render=r<.002;[setattr(o,'hide_render',r<.002) for o in(s.o,s.h)]
def snore(t,f=.62,a=.10,b=.030):u=(t*f)%1;return b+(a-b)*(ss(u/.62) if u<.62 else 1-ss((u-.62)/.38))
class Pigeon:
    def __init__(s,k=1.0,c='#7a86a8',seed=0):
        g=s.g=empty();g.scale=(k,)*3;m=pbr('pig'+c,c,.6,Sheen_Weight=.4);d=pbr('pigd','#3a4062',.6);w=pbr('pigw','#e8e4ee',.7);ball(.13,(0,.02,.17),m,g,seg=24,scale=(.80,1.25,.85));e=s.t=empty(g,(0,.14,.19));box((.10,.20,.02),(0,.10,-.01),d,e,bev=.008)
        for q in(-1,1):o=ball(.11,(q*.075,.05,.185),w if seed%2 else d,g,seg=18,scale=(.38,1.35,.62));o.rotation_euler=(.12,0,0);tube([(q*.04,0,.08),(q*.045,-.01,.0)],.010,6,pbr('pigl','#d8604a',.5),g)
        h=s.h=empty(g,(0,-.10,.25));tube([(0,.04,-.06),(0,.0,.0),(0,-.01,.05)],[.075,.055,.050],14,pbr('pign','#3a8a7a',.25,Coat_Weight=.6,Metallic=.3),h);ball(.058,(0,-.02,.085),m,h,seg=20);tube([(0,-.07,.08),(0,-.115,.068)],[.018,.003],8,pbr('pigb','#3a3436',.4),h);[(ball(.017,(q*.046,-.045,.095),pbr('pige','#ff9030',.1,Emission_Color='#ff8020',Emission_Strength=.4),h,seg=12),ball(.009,(q*.056,-.055,.097),pbr('eyep','#0a0812',.04),h,seg=10)) for q in(-1,1)]
    def __call__(s,pos,yaw=0,t=0,ph=0,peck=0):u=(t*2.1+ph)%1;b=ss(u/.2)-ss((u-.5)/.2);s.g.location=pos;s.g.rotation_euler=(0,0,yaw);s.h.location=(0,-.10-.035*b,.25-.02*peck);s.h.rotation_euler=(1.0*peck,.0,.5*math.sin(t*1.7+ph*6));s.t.rotation_euler=(.25*pulse(u,.5,.8),0,0)
def shades(p,par=None):
    """black sunglasses. returns the frame, parented to his head"""
    g=empty(p.hc if par is None else par);m=pbr('shad','#07070c',.04,Coat_Weight=1.0,Specular_IOR_Level=.9);fr=pbr('shadf','#e8b030',.2,Metallic=.9);x=p.face.x;z=p.face.z;y=-p.D/2-.045
    for q in(-1,1):o=ball(.092,(q*(x+.012),y,z),m,g,seg=30,scale=(1.12,.20,.88));torus(.094,.010,(q*(x+.012),y+.004,z),fr,g,rot=(pi/2,0,0),n=40,k=8,scale=(1.12,.88,1));tube([(q*(x+.11),y+.01,z+.03),(q*(p.W/2+.015),y+.10,z+.03),(q*(p.W/2+.02),.05,z+.02)],.010,8,fr,g)
    tube([(-.03,y,z+.03),(0,y-.008,z+.045),(.03,y,z+.03)],.010,8,fr,g);return g
def tape13(p):
    """strips of tape that hold the eyes open"""
    m=pbr('tape13','#f6efcf',.35,Coat_Weight=.4,Emission_Color='#f6efcf',Emission_Strength=.05);O=[];x=p.face.x;z=p.face.z;y=-p.D/2-.012
    for q in(-1,1):
        for k,(dz,r) in enumerate(((.105,.10),(-.095,-.12))):e=empty(p.hc,(q*x,y,z+dz));o=box((.050,.006,.150),(0,0,0),m,e,bev=.001);e.rotation_euler=(-.10*(1 if k else -1),q*r,0);O.append((q,k,e))
    return O
def quiltp(p=.235,key='',world=0):
    k=('QLTP',p,key)
    if k in MATS:return MATS[k]
    m=quiltmat().copy();N=m.node_tree.nodes;L=m.node_tree.links;uv=N.new('ShaderNodeUVMap');sep=next(n for n in N if n.type=='SEPXYZ');L.new(uv.outputs[0],sep.inputs[0])
    for n in N:
        if n.type=='MATH' and n.operation=='DIVIDE':n.inputs[1].default_value=p
        if n.type=='BUMP':n.inputs['Distance'].default_value=p*.13
    MATS[k]=m;return m
def bundle(par=None):
    """a folded blanket, carried over two arms"""
    g=empty(par);n,m=30,18;u=np.linspace(-1,1,n);v=np.linspace(0,1,m)
    for j in range(3):
        U,V_=np.meshgrid(u,v);a=(V_-.5)*pi*1.0;y=np.sin(a)*.135*(1+.05*j)+0*U;z=.02+.052*(2-j)+np.cos(a)*.02-np.clip(np.abs(V_-.5)-.32,0,1)*(.55-.10*j)+.008*np.sin(U*7+j*2);o=meshobj(np.stack([U*.27*(1-.02*j),y,z],2).reshape(-1,3),gridfaces(m,n,closed=False,cap=False),quiltp(.085,'b'),g,name='bundle');uv=o.data.uv_layers.new(name='UVMap');vi=np.empty(len(o.data.loops),np.int32);o.data.loops.foreach_get('vertex_index',vi);uv.data.foreach_set('uv',np.stack([(U*.27).ravel()[vi]+j,(V_*.5).ravel()[vi]],1).astype(np.float32).ravel());md=o.modifiers.new('s','SOLIDIFY');md.thickness=.025
    return g
def cape(p,k=1.0):
    """the blanket round his shoulders"""
    T_=p.tor;z,a,b=smoothz([(-.42,.52,.42),(-.10,.44,.36),(T_*.45,.40,.30),(T_*.75,.34,.25),(T_*.95,.24,.19),(T_*1.06,.175,.165),(T_*1.10,.19,.18)],30);R_=rings(z,a*k,b*k,90,2.3,fold=lambda t,z:.055*np.sin(t*9+1)*np.clip((T_*.80-z)*2.2,0,1));o=uvloft(R_,quiltp(.115,'c'),p.bod,cap=False,name='cape');md=o.modifiers.new('s','SOLIDIFY');md.thickness=.018;return o
def bigquilt(O,top=4.55,yaw=0):
    """the blankets of the whole town, sewn together, over the owl"""
    n,m=70,150;u=np.linspace(0,1,n);t=np.linspace(0,2*np.pi,m,endpoint=False);R_=[]
    for q in u:
        z=top-(top-.05)*min(1,q/.78);r=np.interp(q,[0,.10,.35,.62,.78,.90,1],[.98,1.45,1.92,2.16,2.42,3.0,3.55]);am=.02+.10*q**1.5;f=1+am*(.55*np.sin(9*t+q*2)+.35*np.sin(17*t+1-q*3)+.25*np.sin(5*t+2));zz=z+(.05+.05*np.sin(13*t+q*30)+.04*np.sin(7*t-q*21))*np.clip((q-.72)*6,0,1)-.45*np.clip(-np.sin(t),0,1)**4*np.exp(-(q/.10)**2);R_.append(np.stack([np.cos(t)*r*f*1.03,.12+np.sin(t)*r*f*.95,zz],1))
    o=uvloft(np.array(R_),quiltp(.46,'big'),O.root,cap=False,name='bigquilt');md=o.modifiers.new('s','SOLIDIFY');md.thickness=.05;return o
