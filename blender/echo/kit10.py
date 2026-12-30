"""Episode 8: a snowy hill town, a warm room, a scarf nine years long, and Winter himself"""
from kit9 import *
from kit9 import _ex
SHOTS.clear()
def spr(t,f=2.2,z=3.0):return math.exp(-z*max(0,t))*math.cos(2*pi*f*max(0,t))*(t>0)
def unit(v):v=np.asarray(v,float);return v/(np.linalg.norm(v)+1e-9)
def pulse(t,a,b):return math.sin(pi*seg(t,a,b))
# ---------------------------------------------------------------- snow, ice, wood
def snowmat(c='#e6eefc',sp=1,em=0,key=''):
    k=('SNOW',c,sp,em,key)
    if k in MATS:return MATS[k]
    m=pbr('snow'+c+key,c,.75,Specular_IOR_Level=.35,Sheen_Weight=.0,Emission_Color=c,Emission_Strength=em);m=m.copy() if key else m;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;g=N.new('ShaderNodeNewGeometry');b0=None
    for sc_,d_,dt in((.9,.35,4),(7,.05,4),(70,.008,1)):
        n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc_;n.inputs['Detail'].default_value=dt;L.new(g.outputs['Position'],n.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.6;b.inputs['Distance'].default_value=d_;L.new(n.outputs['Fac'],b.inputs['Height'])
        if b0:L.new(b0.outputs[0],b.inputs['Normal'])
        b0=b
    L.new(b0.outputs[0],I['Normal'])
    if sp:                                                  # little sparks of light
        v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=22;L.new(g.outputs['Position'],v.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.075;r.inputs['From Max'].default_value=.02;r.inputs['To Min'].default_value=em;r.inputs['To Max'].default_value=em+1.1;L.new(v.outputs['Distance'],r.inputs[0]);I['Emission Color'].default_value=(.75,.88,1,1);L.new(r.outputs[0],I['Emission Strength'])
    m.cycles.emission_sampling='NONE';MATS[k]=m;return m
def icemat(c1='#7fb8e0',c2='#dff2ff',sc_=1.0,em=.05,r=.16,ck=.5,key=''):
    """blue ice: cloudy inside, glossy outside, thin bright cracks"""
    k=('ICE',c1,c2,sc_,em,r,ck,key)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new('ice');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc_,)*3;L.new(tc.outputs['Object'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.62;n.inputs['Distortion'].default_value=.8;L.new(mp.outputs[0],n.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.32;e[0].color=(*lin(c1),1);e[1].position=.68;e[1].color=(*lin(c2),1);L.new(cr.outputs[0],I['Base Color']);I['Roughness'].default_value=r;I['IOR'].default_value=1.31;I['Specular IOR Level'].default_value=.8;I['Coat Weight'].default_value=.7;I['Coat Roughness'].default_value=.06;I['Subsurface Weight'].default_value=.0;I['Subsurface Radius'].default_value=(.3,.7,1);I['Subsurface Scale'].default_value=.25
    v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=1.7;L.new(mp.outputs[0],v.inputs['Vector']);q=N.new('ShaderNodeMapRange');q.inputs['From Min'].default_value=.0;q.inputs['From Max'].default_value=.05;q.inputs['To Min'].default_value=em+ck;q.inputs['To Max'].default_value=em;L.new(v.outputs['Distance'],q.inputs[0]);L.new(q.outputs[0],I['Emission Strength']);I['Emission Color'].default_value=(*lin('#8ad8ff'),1);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.5;b.inputs['Distance'].default_value=.12/sc_;L.new(n.outputs['Fac'],b.inputs['Height']);L.new(b.outputs[0],I['Normal']);m.cycles.emission_sampling='NONE';MATS[k]=m;return m
def snowtop(m0,c='#e6eefc',lo=.35,hi=.62):
    """a material that carries snow wherever it looks up"""
    k=('STOP',m0.name,c,lo)
    if k in MATS:return MATS[k]
    m=m0.copy();N=m.node_tree.nodes;L=m.node_tree.links;P=N['Principled BSDF'];out=N['Material Output'];s=N.new('ShaderNodeBsdfPrincipled');s.inputs['Base Color'].default_value=(*lin(c),1);s.inputs['Roughness'].default_value=.8;g=N.new('ShaderNodeNewGeometry');x=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],x.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.5;n.inputs['Detail'].default_value=6;L.new(g.outputs['Position'],n.inputs['Vector']);a=N.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.5;L.new(n.outputs['Fac'],a.inputs[0]);L.new(x.outputs[2],a.inputs[2]);q=N.new('ShaderNodeMapRange');q.inputs['From Min'].default_value=lo+.25;q.inputs['From Max'].default_value=hi+.25;L.new(a.outputs[0],q.inputs[0]);mx=N.new('ShaderNodeMixShader');L.new(q.outputs[0],mx.inputs[0]);L.new(P.outputs[0],mx.inputs[1]);L.new(s.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],out.inputs[0]);m.cycles.emission_sampling='NONE';MATS[k]=m;return m
def plankmat(c='#7a4c2c',c2='#3e2414',key='',w=.22,axis=0,gl=0):
    k=('PLK',c,c2,w,axis)
    if k in MATS:return MATS[k]
    m=pbr('plank'+c+str(axis),c,.55-.25*gl,Coat_Weight=.35*gl);N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeNewGeometry');sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Position'],sx.inputs[0]);M=NM(N,L);u=M('DIVIDE',sx.outputs[axis],w);fl=M('FLOOR',u);fr=M('FRACT',u);ed=M('MINIMUM',fr,M('SUBTRACT',1.0,fr));wn=N.new('ShaderNodeTexWhiteNoise');wn.noise_dimensions='1D';L.new(fl,wn.inputs['W']);mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=[(9,.8,.8),(.8,9,.8),(.8,.8,9)][axis];L.new(tc.outputs['Position'],mp.inputs[0]);cm=N.new('ShaderNodeCombineXYZ');L.new(M('MULTIPLY',wn.outputs['Value'],20.0),cm.inputs[(axis+1)%3]);L.new(cm.outputs[0],mp.inputs['Location']);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=7;n.inputs['Distortion'].default_value=.6;L.new(mp.outputs[0],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],r.inputs[0]);e=r.color_ramp.elements;e[0].position=.3;e[0].color=(*lin(c2),1);e[1].position=.68;e[1].color=(*lin(c),1);gp=N.new('ShaderNodeMapRange');gp.inputs['From Min'].default_value=.01;gp.inputs['From Max'].default_value=.05;gp.inputs['To Min'].default_value=.12;L.new(ed,gp.inputs[0]);hs=N.new('ShaderNodeHueSaturation');L.new(r.outputs[0],hs.inputs['Color']);L.new(M('MULTIPLY',gp.outputs[0],M('ADD',.65,M('MULTIPLY',wn.outputs['Value'],.6))),hs.inputs['Value']);L.new(hs.outputs[0],I['Base Color']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.7;b.inputs['Distance'].default_value=.02;L.new(M('ADD',gp.outputs[0],M('MULTIPLY',n.outputs['Fac'],.4)),b.inputs['Height']);L.new(b.outputs[0],I['Normal']);MATS[k]=m;return m
def knit10(c='#c81e2c',c2='#f2b23a',f=6,st=2.6,sw=.34):
    """giant knitting with stripes every st metres"""
    k=('KN10',c,c2,f,st)
    if k in MATS:return MATS[k]
    m=cloth8(c,'knit',f).copy();N=m.node_tree.nodes;L=m.node_tree.links;h=next(n for n in N if n.type=='HUE_SAT');uv=next(n for n in N if n.type=='SEPXYZ');M=NM(N,L);s=M('ABSOLUTE',M('SUBTRACT',M('FLOORED_MODULO',uv.outputs[1],st),st/2));s=M('MAXIMUM',M('LESS_THAN',s,sw*.5),M('MULTIPLY',M('GREATER_THAN',s,sw*.85),M('LESS_THAN',s,sw*1.1)));mx=N.new('ShaderNodeMixRGB');L.new(s,mx.inputs[0]);mx.inputs[1].default_value=(*lin(c),1);mx.inputs[2].default_value=(*lin(c2),1);L.new(mx.outputs[0],h.inputs['Color']);I=N['Principled BSDF'].inputs;I['Emission Color'].default_value=(*lin(c),1);I['Emission Strength'].default_value=.05;m.cycles.emission_sampling='NONE';MATS[k]=m;return m
class Scarf:
    """a long knitted ribbon: call(points n x 3, width directions n x 3)"""
    def __init__(s,n=200,w=1.5,th=.20,L=60,f=6,fr=1,c='#c81e2c',c2='#f2b23a',st=2.6,sw=.34):
        s.n=n;s.w=w;s.th=th;s.k=16;t=np.linspace(0,2*np.pi,s.k,endpoint=False);s.a=np.sign(np.cos(t))*abs(np.cos(t))**.55*.5;s.b=np.sign(np.sin(t))*abs(np.sin(t))**.75*.5;R_=np.stack([np.stack([s.a*w,s.b*th,np.full(s.k,z)],1) for z in np.linspace(0,L,n)]);s.o=uvloft(R_,knit10(c,c2,f,st,sw),None,name='scarf');s.fr=[]
        if fr:
            g=np.random.default_rng(3);s.m=26;s.j=np.linspace(-.47,.47,s.m);s.fl=g.uniform(.8,1.15,s.m)
            for e in(0,1):s.fr.append(curves(np.zeros((s.m,4,3)),w*.022*np.array([1,1.1,1,.8]),pbr('fring',c2 if 0 else '#e8a834',.9,Sheen_Weight=.5),None,'fringe'))
    def __call__(s,P,Wd,w=None,sag=(0,0,-.5)):
        P=np.asarray(P,float);T_=np.gradient(P,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None]+1e-9;W=np.broadcast_to(np.asarray(Wd,float),P.shape).copy();W-=T_*(W*T_).sum(1,keepdims=True);W/=np.linalg.norm(W,axis=1)[:,None]+1e-9;N_=np.cross(T_,W);ww=s.w if w is None else w;ww=np.broadcast_to(ww,(s.n,))[:,None,None];setv(s.o,(P[:,None]+W[:,None]*(s.a[None,:,None]*ww)+N_[:,None]*(s.b[None,:,None]*s.th)).reshape(-1,3));s.P,s.W,s.N=P,W,N_
        for e,o in enumerate(s.fr):
            i=0 if e==0 else -1;d=-T_[0] if e==0 else T_[-1];b=P[i][None]+W[i][None]*(s.j[:,None]*float(ww[i,0,0]));l=(float(ww[i,0,0])*.34*s.fl)[:,None];sg=np.array(sag,float);setc(o,np.stack([b-d*.05,b+d*l*.35,b+d*l*.7+sg*l*.12,b+d*l+sg*l*.35],1))
    def hide(s,h=True):
        for o in [s.o]+s.fr:o.hide_render=bool(h)
def sampled(path,n):
    """points at equal distances along a poly line"""
    P=np.asarray(path,float);d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)+1e-6)]);u=np.linspace(0,d[-1],n);return np.stack([np.interp(u,d,P[:,i]) for i in range(3)],1)
class Snow:
    """n flakes round a point. d = how far the wind has carried them (x,y,z); vel = streaks along it"""
    def __init__(s,n=1500,box_=((-5,5),(-3,14),(0,8)),seed=1,big=1.0,em=.55):
        g=np.random.default_rng(seed);n=int(n*(1 if HQ['hair']>.9 else .6));s.b=np.array(box_,float);s.p=g.random((n,3));s.sz=g.uniform(.5,1.5,n)*big*.014;s.sp=g.uniform(.75,1.25,n);s.ph=g.uniform(0,6.28,(n,3));bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1);v=np.array([x.co[:] for x in bm.verts]);f=np.array([[a.index for a in q.verts] for q in bm.faces]);bm.free();s.v=v;s.n=n;F_=(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,3);m=pbr('flake%.2f'%em,'#ffffff',.9,Emission_Color='#dcecff',Emission_Strength=em);me=bpy.data.meshes.new('snow');me.vertices.add(n*len(v));me.loops.add(len(F_)*3);me.polygons.add(len(F_));me.loops.foreach_set('vertex_index',F_.ravel().astype(np.int32));me.polygons.foreach_set('loop_start',np.arange(0,len(F_)*3,3,dtype=np.int32));me.polygons.foreach_set('loop_total',np.full(len(F_),3,np.int32));me.polygons.foreach_set('use_smooth',[True]*len(F_));me.update();me.materials.append(m);s.o=link(bpy.data.objects.new('nomask_snow',me));s.o.visible_shadow=False;s.o.visible_diffuse=False
    def __call__(s,t,d=None,vel=(0,0,-.9),push=None,near=.8,cen=(0,0,0)):
        vel=np.array(vel,float);d=vel*t if d is None else np.array(d,float);lo,hi=s.b[:,0],s.b[:,1];P_=lo+((s.p*(hi-lo)+d[None]*s.sp[:,None]+.10*np.sin(t*1.7+s.ph))%(hi-lo))+np.array(cen)
        if push:
            c,r,a=push;q=P_-np.array(c);l=np.linalg.norm(q,axis=1)+1e-6;P_+=q/l[:,None]*np.where(l<r,(r-l)*a,0)[:,None]
        cm=np.array(sc.camera.location) if sc.camera else np.zeros(3);dc=np.linalg.norm(P_-cm,axis=1);z=s.sz*np.clip((dc-near*.6)/near,0,1)*np.clip(dc/7,.55,3.0);sp=np.linalg.norm(vel);u=vel/(sp+1e-9);st=1+sp*.020/np.maximum(z,1e-4)*.5 if sp>2.5 else np.ones(s.n);V_=s.v[None]*z[:,None,None];a=(V_@u)[...,None];V_=V_+a*u[None,None]*(np.minimum(st,28)-1)[:,None,None]
        if sp>2.5:V_=V_-(V_-((V_@u)[...,None]*u[None,None]))*.45
        setv(s.o,(P_[:,None]+V_).reshape(-1,3))
class Splash:
    """snow thrown up: many small clumps, no balls"""
    def __init__(s,n=160,seed=1,sz=(.02,.09),c='#ffffff'):
        n=int(n*(9 if HQ['hair']>.9 else 5));g=np.random.default_rng(seed);s.S=Snow(1,((0,1),)*3,seed);s.n=n;bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1);v=np.array([x.co[:] for x in bm.verts]);f=np.array([[a.index for a in q.verts] for q in bm.faces]);bm.free();s.v=v;F_=(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,3);s.S.o.hide_render=True;s.j=1+.45*(g.random((n,len(v),1))-.5);s.k=(sz[0]+(sz[1]-sz[0])*g.random(n)**3.2)*.34;s.a=g.uniform(0,2*np.pi,n);s.q=g.random(n)**.6;s.u=g.uniform(.15,1,n);s.dt=g.uniform(-.1,.1,n);m=pbr('clump'+c,c,.85,Subsurface_Weight=.2,Emission_Color='#cfe4ff',Emission_Strength=.12);s.o=meshobj(np.zeros((n*len(v),3)),[tuple(x) for x in F_],m,name='nomask_burst');s.o.visible_shadow=False
    def __call__(s,e,pos,v=6,up=8,g=11,R0=.3,dir_=(0,0,0)):
        x=e-s.dt*.5;ok=(x>0)&(e<2.2);x=np.maximum(x,0);dr=1/(1+.5*x);z=.05+up*s.u*x-.5*g*x*x;ok&=(z>-9);r=R0*s.q+v*s.q*x*dr;P_=np.array(pos,float)+np.stack([np.cos(s.a)*r,np.sin(s.a)*r,z],1)+np.array(dir_,float)*(x*(.5+.5*s.u))[:,None];cm=np.array(sc.camera.location);dc=np.linalg.norm(P_-cm,axis=1);k=s.k*ok*np.clip((dc-1)/2,0,1)*np.clip(dc/8,.7,2.2)*np.clip(1.6-x*.6,.3,1);setv(s.o,(P_[:,None]+s.v[None]*s.j*k[:,None,None]).reshape(-1,3))
class Gust:
    """a cone of driven snow and ice from a mouth"""
    def __init__(s,n=900,seed=5,big=1.0,em=.8):s.S=Snow(n,((0,1),(0,1),(0,1)),seed,big,em);g=np.random.default_rng(seed);s.n=s.S.n;s.a=g.uniform(0,2*np.pi,s.n);s.r=np.sqrt(g.random(s.n));s.u=g.random(s.n);s.v=g.uniform(.8,1.2,s.n)
    def __call__(s,t,o,d,on=0,off=9,L_=20,sp=26,w0=.5,w1=5):
        o,d=np.array(o,float),unit(d);x=unit(np.cross(d,(0,0,1)));y=np.cross(x,d);T_=L_/sp;age=((t*s.v/T_+s.u)%1)*T_;born=t-age;ok=(born>on)&(born<off)&(age>0);q=age/T_;R0=(w0+(w1-w0)*q)*s.r;a=s.a+q*2.5;P_=o+d*(q*L_)[:,None]+x*(np.cos(a)*R0)[:,None]+y*(np.sin(a)*R0)[:,None];S=s.S;cm=np.array(sc.camera.location);dc=np.linalg.norm(P_-cm,axis=1);z=S.sz*np.where(ok,1,0)*np.clip((dc-2.0)/4,0,1)*(.8+1.5*q)*np.clip(dc/9,.4,3);V_=S.v[None]*z[:,None,None];ax=(V_@d)[...,None];V_=V_+ax*d[None,None]*14;setv(S.o,(P_[:,None]+V_).reshape(-1,3))
def frost(c1,c2,k=.55):
    kk=('FROST',c1,c2,k)
    if kk in MATS:return MATS[kk]
    m=leafmat(c1,c2,'fur',.06).copy()
    for n in m.node_tree.nodes:
        if n.type=='VALTORGB' and abs(n.color_ramp.elements[0].color[0]-.22)<.01 and abs(n.color_ramp.elements[1].color[0]-1.15)<.01:n.color_ramp.elements[0].color=(k,k,k*1.08,1)
    MATS[kk]=m;return m
def ffur(o,c1,c2,*a,**q):
    f=furball(o,c1,c2,*a,**q);f.data.materials[0]=frost(c1,c2);return f
def pile(n,cx,cy,rx,ry,h,turns=14,seed=1,z0=.05):
    """a long ribbon dropped in loops: a soft mound. returns points and width directions (it lies flat)"""
    g=np.random.default_rng(seed);p=g.uniform(0,6.28,6);u=np.linspace(0,1,n);a=u*turns*2*np.pi;k=np.sqrt(np.clip(1-u*.80,0,1));w1=.62+.38*np.sin(a*.381+p[0]);x=cx+rx*k*(np.cos(a)*w1+.30*np.sin(a*.27+p[1]));y=cy+ry*k*(np.sin(a)*(1.25-w1*.5)+.30*np.cos(a*.31+p[2]));r2=((x-cx)/rx)**2+((y-cy)/ry)**2;z=z0+h*u**.85*np.clip(1.05-.75*r2/np.maximum(k*k,.2)*.8,0.0,1)+.045*np.sin(a*3.1+p[3])+.04;P_=np.stack([x,y,np.maximum(z,z0+.03)],1);T_=np.gradient(P_,axis=0);W=np.cross(T_,(0,0,1.0));W[:,2]+=.35*np.linalg.norm(W,axis=1)*np.sin(a*.83+p[4]);return P_,W
def aurora(y=150,w=300,z0=26,h=62,c=('#38ffb0','#4a8aff','#b85aff'),e=1.0,seed=1,n=140):
    m=bpy.data.materials.new('aur');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;M=NM(N,L);uv=N.new('ShaderNodeUVMap');s=N.new('ShaderNodeSeparateXYZ');L.new(uv.outputs[0],s.inputs[0]);n1=N.new('ShaderNodeTexNoise');n1.noise_dimensions='2D';mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(70,.6,1);L.new(uv.outputs[0],mp.inputs[0]);L.new(mp.outputs[0],n1.inputs['Vector']);n1.inputs['Detail'].default_value=4;n1.inputs['Scale'].default_value=1;n2=N.new('ShaderNodeTexNoise');n2.noise_dimensions='2D';mq=N.new('ShaderNodeMapping');mq.inputs['Scale'].default_value=(5,.2,1);L.new(uv.outputs[0],mq.inputs[0]);L.new(mq.outputs[0],n2.inputs['Vector']);n2.inputs['Scale'].default_value=1;v=s.outputs[1];a=M('MULTIPLY',M('POWER',M('SUBTRACT',1.0,v),1.7),M('MULTIPLY',v,14.0,cl=1));a=M('MULTIPLY',a,M('MULTIPLY',M('SUBTRACT',n1.outputs['Fac'],.22),1.9,cl=1));a=M('MULTIPLY',a,M('MULTIPLY',M('SUBTRACT',n2.outputs['Fac'],.30),3.4,cl=1));k=N.new('ShaderNodeValue');k.outputs[0].default_value=e;a=M('MULTIPLY',a,k.outputs[0]);cr=N.new('ShaderNodeValToRGB');L.new(v,cr.inputs[0]);q=cr.color_ramp.elements;q[0].color=(*lin(c[0]),1);q[1].color=(*lin(c[2]),1);x=q.new(.42);x.color=(*lin(c[1]),1);em=N.new('ShaderNodeEmission');L.new(cr.outputs[0],em.inputs[0]);L.new(M('MULTIPLY',a,1.5),em.inputs[1]);tr=N.new('ShaderNodeBsdfTransparent');ad=N.new('ShaderNodeAddShader');L.new(em.outputs[0],ad.inputs[0]);L.new(tr.outputs[0],ad.inputs[1]);L.new(ad.outputs[0],N['Material Output'].inputs[0]);m.cycles.emission_sampling='NONE'
    g=np.random.default_rng(seed);f=g.uniform(0,6.28,4);u=np.linspace(-1,1,n);sh=lambda t:np.stack([u*w/2,y+22*np.sin(u*3.1+f[0]+t*.35)+9*np.sin(u*8+f[1]-t*.6),z0+10*np.sin(u*2.2+f[2]+t*.2)+3*np.sin(u*11+f[3]+t*.7)],1)
    def vs(t):b=sh(t);return np.concatenate([np.stack([b+np.array((0,0,h*k_)) for k_ in(0,.25,.6,1.0)])],0).reshape(-1,3)
    o=nov(meshobj(vs(0),gridfaces(4,n,closed=False,cap=False),m,None));o.visible_shadow=False;me=o.data;ul=me.uv_layers.new(name='UVMap');vi=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',vi);ul.data.foreach_set('uv',np.stack([(vi%n)/n+seed*.37,np.array([0,.25,.6,1.0])[vi//n]],1).astype(np.float32).ravel())
    def f_(t,e_=None):
        setv(o,vs(t))
        if e_ is not None:k.outputs[0].default_value=e_
    f_.o=o;return f_
# ---------------------------------------------------------------- the town
WC=['#8a5a3a','#c8a070','#9a4438','#5a7a8a','#b88a4a','#7a6a8a'];DC=['#c8202c','#2a6a4a','#3a5aa8','#e0a030','#6a3a7a','#c8602a']
def snowslab(w,d,th,seed=0,over=.12):
    """thick soft snow, flat below, round above"""
    n=30;q=fbm(n,4,seed+20,0,3);X,Y=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n));e=(1-np.abs(X)**7)*(1-np.abs(Y)**7);Z=th*(e**.45)*(.72+.6*q);return np.stack([X*(w/2+over*(.6+.8*q)),Y*(d/2+over*(.6+.8*q.T)),Z],2).reshape(-1,3),n
_C={}
def cottage(i=0,lit=1,snow=1,big=0):
    """front at y=0 looking towards -y, ground z=0. returns joined mesh"""
    k_=(i,lit,snow,big)
    if k_ in _C:return _C[k_]
    r=random.Random(i*5+2);w=[5.4,4.6,5.0,4.4,5.8,4.8][i%6];d=5.0;h=[2.7,2.5,2.8,2.6,2.7,2.5][i%6];ap=[2.9,2.6,3.2,2.7,2.6,3.0][i%6];O=[];wl=plankmat(WC[i%6],['#5a3622','#8a6a44','#5c2620','#33505e','#7a5a2c','#4a3e5a'][i%6],w=.26,axis=2);tr=snowtop(pbr('trimc','#4a2e1e',.6),lo=.6,hi=.85) if snow else pbr('trimc','#4a2e1e',.6);wn=glow('#ffc262',3.0,'winc') if lit else pbr('glass9','#0c1420',.05,Coat_Weight=1.0);O.append(box((w,d,h),(0,d/2,h/2),wl,None,bev=.04))
    O.append(meshobj([(-w/2,0,h),(w/2,0,h),(0,0,h+ap),(-w/2,d,h),(w/2,d,h),(0,d,h+ap)],[(0,1,2),(5,4,3)],wl,None,smooth=False));L_=math.hypot(w/2,ap);a=math.atan2(ap,w/2);rf=pbr('roofc','#3a2a2a',.7)
    for q in(-1,1):
        c=((q*(w/4+.10)),d/2,h+ap/2-.02);O.append(box((L_+.55,d+.9,.14),c,rf,None,bev=.03,rot=(0,q*a,0)))
        if snow:
            v,n=snowslab(L_+.50,d+1.0,.46,i*3+q);R3=MX.Rotation(q*a,3,'Y');v=np.array([tuple(R3@V(x)) for x in v])+np.array(c)+np.array(tuple(R3@V((0,0,.05))));O.append(meshobj(v,gridfaces(n,n,closed=False,cap=False),snowmat(),None))
    for x in(-w/2+.06,w/2-.06):O.append(box((.20,.20,h),(x,-.02,h/2),tr,None,bev=.03))
    for q in(-1,1):O.append(box((L_+.5,.16,.24),(q*(w/4+.08),-.38,h+ap/2-.10),tr,None,bev=.03,rot=(0,q*a,0)))
    dx=0;O.append(box((1.42,.16,2.42),(dx,-.02,1.21),tr,None,bev=.03));
    if not big:O.append(box((1.12,.10,2.12),(dx,-.10,1.08),pbr('doorc%d'%i,DC[i%6],.35,Coat_Weight=.5),None,bev=.03));O.append(ball(.055,(dx+.40,-.18,1.05),GD(),None,seg=14))
    for x in((-1.72,1.72) if w>5 else (-1.5,1.5)):
        O.append(box((1.0,.12,1.12),(x,-.02,1.55),tr,None,bev=.02));O.append(box((.80,.08,.92),(x,-.07,1.55),wn,None,bev=0));O.append(box((.05,.05,.92),(x,-.12,1.55),tr,None,bev=.01));O.append(box((.80,.05,.05),(x,-.12,1.60),tr,None,bev=.01))
        if snow:v,n=snowslab(1.05,.26,.16,i+7,.04);O.append(meshobj(v+np.array((x,-.14,.98)),gridfaces(n,n,closed=False,cap=False),snowmat(),None))
    O.append(cyl(.36,.36,.10,(0,-.10,h+ap*.42),tr,None,seg=30,rot=(pi/2,0,0)));O.append(cyl(.28,.28,.06,(0,-.18,h+ap*.42),wn,None,seg=30,rot=(pi/2,0,0),bev=0));O.append(box((.80,.80,2.0),(w*.27,d*.62,h+ap*.75),stonemat('#7a7078',0),None,bev=.05))
    if snow:v,n=snowslab(.85,.85,.30,i+9);O.append(meshobj(v+np.array((w*.27,d*.62,h+ap*.75+1.0)),gridfaces(n,n,closed=False,cap=False),snowmat(),None));g=np.random.default_rng(i)
    if snow:
        for x in np.linspace(-w/2-.1,w/2+.1,26):zz=h+ap*(1-abs(x)/(w/2+.1))-.18;l=g.uniform(.10,.42);O.append(tube([(x,-.46,zz),(x,-.46,zz-l*.6),(x,-.46,zz-l)],[.034,.020,.003],7,icemat(),None))
    if lit:
        for m_ in (wn,):m_['lamp']=1
    j=join(O,'cot');j.hide_render=True;_C[k_]=j;return j
def lampsnow(x,y,z=0,e=90,rot=0):
    o=dup(lamp9(0),(x,y,z),rot,.62);f=V((math.sin(rot),-math.cos(rot),0));b=nov(ball(.12,(x+f.x*.55,y+f.y*.55,z+2.72),glow('#ffcc7a',14),None,seg=14));l=light('POINT',(x+f.x*.60,y+f.y*.60,z+2.50),e,'#ffb45a',.12);return o,l,b
def townhf(x,y):
    """height of the ground: flat round the house, down into the valley in front, up behind"""
    x,y=np.asarray(x,float),np.asarray(y,float);f=np.clip((-y-24)/46,0,1);b=np.clip((y-7)/40,0,1);return -15*f*f*(3-2*f)+16*b*b*(3-2*b)+.55*np.sin(x*.21+1)*np.cos(y*.17)*np.clip(np.hypot(x,y+6)/22,0,1)
def ground10(mat_=None,seed=1,x0=-95,x1=95,y0=-150,y1=70,n=190,near=1):
    q=fbm(n,6,seed,0,8);X,Y=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n));X=np.sign(X)*np.abs(X)**1.6*(x1-x0)/2;Y=np.where(Y<0,np.abs(Y)**1.7*y0,np.abs(Y)**1.5*y1);Z=townhf(X,Y)+(q-.5)*np.where(np.hypot(X,Y+2)>30,3.0,.30);return meshobj(np.stack([X,Y,Z],2).reshape(-1,3),gridfaces(n,n,closed=False,cap=False),mat_ or snowmat())
def sky10(mood='night'):
    if mood=='night':dusk(k=.62,fill=0,front=0,stars=.9,sun=(0,1,-1),c=('#050c2a','#143a74','#4f8fb4'),cl=('#5a86a8','#142a5c'),warm='#000000');light('SUN',(0,0,0),2.3,'#a8ccff',.05,look=(.45,.55,-.62));light('SUN',(0,0,0),1.0,'#8a9cff',.5,look=(-.6,-.5,-.6));grade(hd=120,hs=14,hmax=.62,haze=(.16,.30,.48),bloom=.15,ev=.95,sat=1.02)
    elif mood=='storm':dusk(k=.70,fill=0,front=0,stars=0,sun=(0,1,-1),c=('#0c1838','#24507e','#6aa4c4'),cl=('#7aa4c0','#1c3a68'),warm='#000000');light('SUN',(0,0,0),2.0,'#b8d8ff',.10,look=(.45,.55,-.62));light('SUN',(0,0,0),1.1,'#8aa4ff',.5,look=(-.6,-.5,-.6));grade(hd=42,hs=9,hmax=.80,haze=(.24,.42,.62),bloom=.14,ev=.95,sat=.98)
    elif mood=='spring':dusk(k=1.55,fill=0,front=0,stars=0,sun=(0,1,-1),c=('#3f84e4','#a8d4f4','#fff0c8'),cl=('#fffaf0','#e8e4f4'),warm='#000000');light('SUN',(0,0,0),6.2,'#ffe0a8',.03,look=(.50,-.62,-.60));light('SUN',(0,0,0),1.3,'#b8d4ff',.5,look=(-.5,.7,-.6));grade(hd=210,hs=30,hmax=.45,haze=(.95,.95,.88),bloom=.11,ev=.55,sat=1.10)
def yard(mood='night',town=1,house=1,pines=1,peaks_=1,au=0,moon=1,trees=1,lamps=1,big=0,seed=1,snow=1,nb=1):
    """Milo's house at the origin looks down (-y) over the town"""
    S=type('S',(),{})();sky10(mood);ground10();r=random.Random(seed);S.h=None
    if house:S.h=dup(cottage(0,1,snow,big),(0,0,0));light('POINT',(-1.72,-.9,1.5),26,'#ffb45a',.4);light('POINT',(1.72,-.9,1.5),26,'#ffb45a',.4)
    S.T=[]
    if town:
        for i in range(44):
            a=r.uniform(-1,1);y=-30-62*r.random()**.8;x=a*(12+abs(y)*.62)
            if abs(x)<3.5 and y>-44:x+=8*(1 if x>0 else -1)
            S.T.append(dup(cottage(1+i%5),(x,y,float(townhf(x,y))-.2),r.uniform(-.5,.5)+(0 if i%2 else pi)))
        for i in range(16):y=-32-4.6*i;x=(4+2.2*math.sin(i*1.3));z=float(townhf(x,y));nov(ball(.22,(x,y,z+2.7),glow('#ffc060',9),None,seg=10))
    for q,y in((-1,5.5),(1,4.0)):
        if house and nb:dup(cottage(2 if q<0 else 3),(q*10.5,y,float(townhf(q*10.5,y))-.05),q*-.22)
    if pines:
        for i in range(34):
            x=r.uniform(-46,46);y=r.uniform(12,44) if i%3 else r.uniform(-26,8)
            if abs(x)<15 and y<13:x=(15+r.random()*18)*(1 if x>0 else -1)
            pinesnow(x,y,float(townhf(x,y))-.2,r.uniform(.8,1.7),i)
    if peaks_:mountains(y=-330,w=420,h=74,seed=3,snow=.95,dip=.25);mountains(y=95,w=330,h=66,seed=5,snow=.95)
    S.mn=nov(ball(10,(-46,250,118),glow('#eaf2ff',4.2))) if moon else None;S.au=[aurora(y=-240,w=420,z0=34,h=80,e=au,seed=2),aurora(y=170,w=360,z0=44,h=78,e=au,seed=5)] if au is not None else []
    if lamps and house:S.lp=[lampsnow(-3.6,-2.6,0,70,.5),lampsnow(3.9,-3.4,0,70,-.5)]
    def tick(t,au_=None):
        for f in S.au:f(t,au_)
    S.t=tick;return S
_PS={}
def pinesnow(x,y,z=0,s=1.0,seed=0):
    """a pine that carries snow"""
    k=seed%3
    if k not in _PS:
        g=np.random.default_rng(k+40);O=[];h=6.0
        for j in range(8):
            u=j/7.6;zz=h*(.13+.84*u);R0=h*.23*(1-u)**.9+.10;n,m=5,30;a=np.linspace(0,2*np.pi,m,endpoint=False);f=1+.16*np.sin(a*7+j*2)+.10*g.normal(size=m);ro=np.array([.05,.45,.80,1.0,.93]);dz=np.array([.62,.36,.10,-.16,-.22])*R0;v=np.stack([np.stack([np.cos(a)*R0*q*(1+(f-1)*q),np.sin(a)*R0*q*(1+(f-1)*q),np.full(m,zz+d)-.10*R0*q*np.abs(np.sin(a*3.5+j))],1) for q,d in zip(ro,dz)]);O.append(meshobj(v.reshape(-1,3),gridfaces(n,m,cap=False),snowtop(pbr('pineg','#1c4038',.8),lo=.30,hi=.60),None))
        O.append(cyl(.14,.06,h*.9,(0,0,0),pbr('bark','#4a3328',.95),None,seg=8,bev=.005));_PS[k]=join(O,'pinesnow');_PS[k].hide_render=True
    return dup(_PS[k],(x,y,z),x*7+y,s)
class Smoke:
    def __init__(s,x,y,z,n=9,c='#9ab0d0',seed=1):s.p=(x,y,z);r=random.Random(seed);m=mat(c,1,em=.12,alpha=.16);s.L=[(nov(ball(1,(0,0,0),m,None,seg=16)),i/n,r.uniform(-.2,.2)) for i in range(n)]
    def __call__(s,t,w=.6):
        for o,p,a in s.L:u=(t*.16+p)%1;o.location=(s.p[0]+w*u*u*5+a*u,s.p[1]+a*u*3,s.p[2]+u*4.2);k=.22+.95*u;o.scale=(k,k,k*.8);o.hide_render=u>.94
# ---------------------------------------------------------------- Winter
def hrot(f,palm,q):
    """rotation of a Hand whose fingers point along f and whose palm looks along palm"""
    Z=-V(f).normalized();X=(-q*V(palm)).normalized();X=(X-Z*X.dot(Z)).normalized();Y=Z.cross(X);M=MX((X,Y,Z)).transposed();return M.to_euler()
def fcurl(h,cu):
    """curl, or (curl of all, curl of the first finger)"""
    if not isinstance(cu,tuple):h(cu);return
    h(cu[0]);q=h.q;k=cu[1];f,f2,f3,sp=h.f[0];f.rotation_euler=(sp*(1-k),q*k*1.35,0);f2.rotation_euler=(0,q*k*1.55,0);f3.rotation_euler=(0,q*k,0)
class Winter:
    """an old giant of ice and snow, 20 m high. Looks towards -y"""
    HS=5.0
    def __init__(s,fur=1.0,crown=1,body=1,arms=(1,1),beard_=1,pines=1,hq=1):
        s.seed=77;s.hs=[];s.root=empty();s.b=empty(s.root);g=np.random.default_rng(4);ic=s.ice=icemat('#6aa6d6','#dcefff',.55,.04,.22,.35);sk=s.skin=icemat('#3f7fbc','#a9d0ee',1.3,.03,.28,.22,'f');lm=sk.copy();LI=lm.node_tree.nodes['Principled BSDF'].inputs;LI['Coat Weight'].default_value=0;LI['Roughness'].default_value=.62;LI['Specular IOR Level'].default_value=.25;sn=snowmat('#e4ecfa',1,.02,'w');s.sn=sn
        if body:
            z,a,b,cy=smoothz([(-1,7.2,5.2,1.2),(2,6.4,4.9,1.0),(6,5.4,4.3,.6),(9.6,5.2,3.9,-.1),(11.6,5.3,3.5,-.7),(12.8,4.0,2.8,-1.2),(13.5,2.4,2.0,-1.5),(13.7,.6,.6,-1.6)],52);q=fbm(96,5,8,0,4);R_=rings(z,a,b,96,2.2,cy=cy);nr=len(z);cen=R_.mean(1,keepdims=True);R_=cen+(R_-cen)*(1+.20*(q[np.linspace(0,95,nr).astype(int)]-.5))[...,None];o=uvloft(R_,sn,s.b,name='wbody');s.body=o
            f=ffur(o,'#7f9fc8','#f2f7ff',int(20000*fur),2.3,r=.030,seed=1,par=s.b,flow=(0,.12,-1),droop=.93);s.fur=f;q_=np.empty(len(f.data.points)*3,np.float32);(f.data.attributes['position'].data if 'position' in f.data.attributes else f.data.position_data).foreach_get('vector',q_);q_=q_.reshape(-1,5,3);i_=(np.abs(q_[...,0])<2.9)&(q_[...,1]<-.6)&(q_[...,2]>10.9);q_[i_.any(1)]=(0,0,2.0);setc(f,q_)
            if pines:
                for i,(x,y,zz,k) in enumerate(((-4.3,-.3,11.7,.62),(-3.2,1.3,12.3,.50),(4.4,.1,11.7,.56),(3.4,1.6,12.2,.44),(-5.2,.9,10.4,.42),(5.3,1.2,10.4,.46))):p=pinesnow(0,0,0,k,i);p.parent=s.b;p.location=(x,y,zz)
        s.nk=empty(s.b,(0,-1.9,12.7));s.hd=empty(s.nk);H=s.H=empty(s.hd,(0,-.7,1.9));H.scale=(s.HS,)*3;s.hc=H
        n,m=52,80;ph=np.linspace(-np.pi/2,np.pi/2,n);th=np.linspace(0,2*np.pi,m,endpoint=False);sg=lambda x,p:np.sign(x)*abs(x)**p;R_=[];e=.62
        for p in ph:
            cp=max(1e-4,np.cos(p))**e;zz=sg(np.sin(p),e)*.60;x=sg(np.cos(th),e)*cp*.50;y=sg(np.sin(th),e)*cp*.46;u=zz/.60;ck=1+.10*np.exp(-((u+.20)/.22)**2)-.16*np.clip(-u-.45,0,1);fr=np.clip(-y/.46,0,1)
            y=y+fr*(.085*np.exp(-((zz-.13)/.085)**2)*np.exp(-((np.abs(x)-.215)/.13)**2)-.05*np.exp(-((zz-.27)/.05)**2)-.045*np.exp(-((zz+.06)/.09)**2)*np.exp(-((np.abs(x)-.27)/.10)**2));R_.append(np.stack([x*ck,y,np.full(m,zz)],1))
        s.sk=uvloft(np.array(R_),sk,H,name='wface')
        no=tube(crom([(0,-.40,.13),(0,-.50,.05),(0,-.64,-.035),(0,-.70,-.10),(0,-.68,-.20)],22),np.concatenate([np.linspace(.050,.088,12),np.linspace(.086,.004,10)]),18,icemat('#5f9ed8','#cfe8ff',3,.08,.10,.3,'n'),H,name='nose')
        for q in(-1,1):ball(.055,(q*.062,-.545,-.055),sk,H,seg=20,scale=(1,1.1,.8))
        dk=pbr('sock','#16305a',.6);s.eye=[]
        for q in(-1,1):
            E=empty(H,(q*.215,-.355,.125));ball(.115,(0,.025,0),dk,E,seg=26,scale=(1.18,.6,1.05));ew=pbr('wball','#eaf6ff',.05,Coat_Weight=1,Emission_Color='#bfe8ff',Emission_Strength=.55);w=nov(ball(.088,(0,-.005,0),ew,E,seg=34));gl=nov(ball(.0885,(0,-.005,0),glow('#7fe4ff',7.5,'wr'),E,seg=34));ir=nov(ball(.056,(0,-.052,0),pbr('wiris','#2a8ad8',.08,Coat_Weight=1,Emission_Color='#4ab8ff',Emission_Strength=.7),E,seg=28,scale=(1,.75,1)));pu=nov(ball(.036,(0,-.075,0),pbr('eyep','#0a0812',.05,Coat_Weight=1),E,seg=26,scale=(1,.62,1)));hl=nov(ball(.013,(-.020,-.108,.028),glow('#ffffff',6),E,seg=12));dom=np.array([[(math.cos(b)*math.cos(a)*.098,math.cos(b)*math.sin(a)*.098,math.sin(b)*.098) for a in np.linspace(0,2*pi,40,endpoint=False)] for b in np.linspace(-.02,pi/2-.04,14)]);up=empty(E,(0,-.004,0));uvloft(dom,lm,up,name='lid');dn=empty(E,(0,-.004,0));dn.rotation_euler=(pi,0,0);d2=empty(dn);uvloft(dom,lm,d2,name='lid')
            br=empty(H,(q*.215,-.455,.285));o=ball(.10,(0,0,0),sn,br,seg=26,scale=(1.55,.62,.55));v=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);v*=1+.22*np.sin(v*63+q)[:,[1,2,0]]*.5;setv(o,v);fb=ffur(o,'#c4d6f0','#ffffff',int(2600*fur),.13,r=.0032,seed=5+q,par=br,flow=(q*.9,-.35,-.25),droop=.7);s.eye.append((q,E,w,gl,ir,pu,hl,up,d2,br))
        s.maw=ball(1,(0,-.395,-.265),pbr('wmaw','#081a3a',.5,Emission_Color='#1a5aa8',Emission_Strength=.10),H,seg=30);s.jaw=empty(H,(0,-.05,-.18));ch=ball(.24,(0,-.27,-.30),sk,s.jaw,seg=34,scale=(1.35,.72,.62));tm=icemat('#9ad0f4','#ffffff',4,.12,.08,.2,'t')
        for i in range(9):x=(i-4)*.040;tube([(x,-.445+.6*x*x,-.205),(x,-.450+.6*x*x,-.24),(x,-.445+.6*x*x,-.205-(.085 if i%2 else .055))],[.027,.019,.001],8,tm,H)
        if beard_:
            G_=[];r=random.Random(6)
            for q in(-1,1):
                for i in range(9):G_.append(([(q*(.02+.012*i),-.50+.006*i,-.165-.004*i),(q*(.12+.016*i),-.60,-.175),(q*(.27+.018*i),-.56,-.27-.02*i),(q*(.37+.020*i),-.47,-.50-.035*i-.05*r.random())],.034,0))
            s.groom(G_,'#eef4ff',n=int(200*fur),r=.0036,fr=.022);s.trim(lambda p:(np.abs(p[...,0])<.185)&(p[...,2]<-.215));G_=[];h0=s.hc;s.hc=s.jaw
            for k,(y0,z0,l) in enumerate(((-.475,-.135,1.0),(-.43,-.215,1.18),(-.30,-.28,1.28))):
                for i in range(11):u=i/5-1;x=u*.36;ll=l*(1-.42*u*u)*(.9+.2*r.random());G_.append(([(x,y0+.13*u*u,z0+.10*u*u),(x*1.12,y0-.13+.12*u*u,z0-.18*ll),(x*1.0,y0-.17+.12*u*u,z0-.55*ll),(x*.62+.03*r.uniform(-1,1),y0-.10+.06*u*u,z0-ll)],.050,0 if r.random()<.72 else 1))
            for q in(-1,1):
                for i in range(5):G_.append(([(q*.47,-.24+.09*i,.20),(q*.55,-.30+.09*i,-.02),(q*.52,-.32+.08*i,-.40),(q*.40,-.30+.07*i,-.85-.1*r.random())],.050,0))
            n0=len(s.hs);s.groom(G_,'#eaf2ff',n=int(210*fur),r=.0042,c2='#a9c6ea',fr=.030);s.trim(lambda p:(np.abs(p[...,0])<.27)&(p[...,2]>-.085),n0);s.hc=h0
            G_=[]
            for q in(-1,1):
                for i in range(9):y=-.16+.075*i;G_.append(([(q*.30,y,.52),(q*.53,y,.36),(q*.60,y+.03,-.02),(q*(.60+.05*(i%2)),y+.06,-.55-.15*(i%3)*.5)],.050,0 if i%3 else 1))
            for i in range(11):x=-.45+.09*i;G_.append(([(x,.22,.56),(x,.50,.36),(x*1.06,.56,-.05),(x*1.1,.56,-.75-.12*(i%2))],.055,0 if i%3 else 1))
            s.groom(G_,'#e6eefc',n=int(190*fur),r=.0042,c2='#9fbfe6',fr=.030)
        if crown:
            cm=icemat('#5a9ee0','#e8f6ff',2.2,.16,.06,.5,'c')
            for i in range(17):
                a=2*pi*i/17+.18;hh_=(.62 if i%2 else .36)*(1.0+.35*max(0,-math.sin(a)))*(.85+.3*g.random());x,y=math.cos(a)*.40,math.sin(a)*.37;tube(crom([(x,y,.42),(x*1.12,y*1.12,.42+hh_*.45),(x*1.30,y*1.30,.44+hh_)],10),np.linspace(.060,.004,10),7,cm,H,flat=.8)
            v,n_=snowslab(.80,.74,.15,12,.01);meshobj(v+np.array((0,.01,.50)),gridfaces(n_,n_,closed=False,cap=False),sn,H)
        s.arm=[]
        for i,q in enumerate((-1,1)):
            if not arms[i]:s.arm.append(None);continue
            n=40;o=meshobj(np.zeros((n*22,3)),gridfaces(n,22),ic,None);nz=1+.16*(fbm(40,5,20+i,0,5)[:,:22]-.5)*2;g_=empty();h=Hand(g_,q,ic,1.0,(0,0,-.03));h.g.scale=(23.0,)*3;cf=ffur(ball(1.25,(0,0,.25),sn,g_,seg=26,scale=(1.05,1.05,.62)),'#b8cdec','#ffffff',int(2600*fur),1.0,r=.03,seed=30+i,par=g_,flow=(0,0,-1),droop=.35);K=int(1500*max(.3,HQ['hair'])*fur);rg=np.random.default_rng(50+i);st=curves(np.zeros((K,5,3)),.034*(1.5 if HQ['hair']<.9 else 1)*np.array([1,1,.9,.7,.15]),frost('#86a8d0','#f2f8ff'),None,'sleeve');s.arm.append((q,o,nz,g_,h,st,rg.uniform(.02,.86,K),rg.uniform(0,2*np.pi,K),rg.uniform(.6,1.0,K),rg.uniform(0,6.28,K)))
        s.mood(1)
    groom=HD.groom;blow=HD.blow
    def trim(s,bad,n0=0):
        """hairs that would stand in his mouth are folded into their root"""
        for o,P_,*_ in s.hs[n0:]:
            i=bad(P_).any(1);P_[i]=P_[i][:,:1]*np.array((.5,0,1.0))+np.array((0,.05,.05));setc(o,P_)
    def mood(s,rage,pu=1.0,gw=1.0):
        """1 = burning ice-blue eyes; 0 = big soft eyes"""
        for q,E,w,gl,ir,p,hl,up,dn,br in s.eye:gl.hide_render=not rage;ir.hide_render=bool(rage);w.hide_render=bool(rage);hl.hide_render=bool(rage);p.scale=(.55,.62,1.2) if rage else (pu,.62,pu);ir.scale=(1.0,.6,1.0) if rage else (1.25,.84,1.25)
        s.rage=rage
    def __call__(s,pos=(0,-14,0),yaw=pi,t=0,lean=.1,hx=0,hy=0,hr=0,jaw=0,lid=.15,ba=.35,bh=0,look=(0,0),L=None,R_=None,wind=(0,0,0),sway=1.0,nx=0,wob=0,slid=.0,fz=0):
        """L, R_: (wrist position in the world, finger direction, palm direction, curl)"""
        br_=.012*math.sin(t*1.7)*sway;s.root.location=pos;s.root.rotation_euler=(0,0,yaw);s.b.rotation_euler=(lean+br_,.010*math.sin(t*1.1)*sway,0);s.nk.rotation_euler=(-lean*.75+hx+nx-br_,hr,hy);s.jaw.rotation_euler=(jaw*.60,0,0);k=.012+.135*jaw;s.maw.scale=(.21+.04*jaw,.11,k);s.maw.location=(0,-.405,-.245-.095*jaw)
        for q,E,w,gl,ir,p,hl,up,dn,b in s.eye:
            gx,gz=[a*(.5 if s.rage else 1) for a in (look[0]*.030,look[1]*.028)];p.location=(gx*1.25,-.086+.012*(abs(look[0])+abs(look[1])),gz*1.25);ir.location=(gx,-.052+.008*abs(look[0]),gz);hl.location=(gx-.020,-.112,gz+.028);up.rotation_euler=(-1.15*(1-lid)+.50*lid,0,0);dn.rotation_euler=(1.35*(1-slid)-.35*slid,0,0);b.rotation_euler=(0,-q*ba*.75,0);b.location=(q*(.215-.02*ba),-.455,.285+.075*bh-.03*max(0,ba))
        s.blow(t,np.array(wind)*.16+np.array((.012*math.sin(t*1.3),.0,0)),3.0);bpy.context.view_layer.update();BM=s.b.matrix_world
        sw_=math.cos(yaw)<0;TT=[L,R_][::-1] if sw_ else [L,R_]
        for i,T_ in enumerate(TT):
            if not s.arm[i]:continue
            q,o,nz,g_,h,st,uu,aa,ll,ph=s.arm[i]
            if T_ is None:T_=(BM@V((q*6.2,-3.0,2.2)),(0,0,-1),(-q,0,0),.35)
            W_,f,pl,cu=T_;W_=V(W_);S_=BM@V((q*4.3,-.5,11.4));fd=V(f).normalized();d=W_-S_;L_=d.length;l1=l2=max(6.4,L_/2*1.02);a=L_/2;hh_=math.sqrt(max(0,l1*l1-a*a));pole=(BM.to_3x3()@V((q*1.0,.55,-.55)));dn_=d.normalized();pole=(pole-dn_*pole.dot(dn_)).normalized();E_=S_+dn_*a+pole*hh_;wr=W_-fd*1.0;P_=bez([S_,S_+(E_-S_)*1.18,E_+(E_-(S_+wr)/2)*.33,W_-fd*3.2],30);P_=np.concatenate([P_,bez([P_[-1],W_-fd*2.0,W_+fd*.35],11)[1:]]);A,B_=frames(P_,(0,-1,.01));u=np.linspace(0,1,40);r_=np.interp(u,[0,.25,.52,.8,1],[2.1,1.55,1.30,1.02,.86]);c=np.linspace(0,2*np.pi,22,endpoint=False);rr=r_[:,None]*nz;setv(o,(P_[:,None]+A[:,None]*(rr*np.cos(c))[...,None]+B_[:,None]*(rr*np.sin(c))[...,None]).reshape(-1,3));g_.location=W_;g_.rotation_euler=hrot(f,pl,q);fcurl(h,cu)
            ii=uu*39;j=ii.astype(int);w_=(ii-j)[:,None];C_=P_[j]*(1-w_)+P_[np.minimum(j+1,39)]*w_;ra=np.interp(uu,u,r_)*.96;sd=A[j]*np.cos(aa)[:,None]+B_[j]*np.sin(aa)[:,None];rt=C_+sd*ra[:,None];ln=(ll*np.interp(uu,[0,.3,.86],[2.6,2.4,1.3]))[:,None];sw=np.stack([.10*np.sin(t*1.9+ph)+wind[0]*.9,.10*np.cos(t*1.6+ph)+wind[1]*.9,0*ph],1);K=[rt-sd*.08]
            for v in(.25,.5,.78,1.0):K.append(rt+sd*.42*math.sin(v*2.2)*ln*.35+np.array((0,0,-1.0))*ln*v**1.25*.92+sw*ln*v*v)
            setc(st,np.stack(K,1));s.arm[i][3]['P']=0;setattr(s,'AP%d'%((1-i) if sw_ else i),P_)
        s.t_=t;return s
    def P(s,x,on='H'):bpy.context.view_layer.update();return dict(H=s.H,b=s.b,nk=s.nk,jaw=s.jaw)[on].matrix_world@V(x)
    def hideall(s,h=1):
        for o in list(s.root.children_recursive):o.hide_render=bool(h)
        for a in s.arm:
            if a:
                a[1].hide_render=a[5].hide_render=bool(h)
                for o in a[3].children_recursive:o.hide_render=bool(h)
def coil(cen,t0,t1,r0,r1,z0,z1,n=120,e=1.0,ph=0,lump=.0,sq=.95):
    """turns t0..t1 (in rounds) round an upright axis"""
    u=np.linspace(0,1,n);a=2*pi*(t0+(t1-t0)*u)+ph;r=r0+(r1-r0)*u;return np.stack([cen[0]+np.cos(a)*r,cen[1]+np.sin(a)*r*sq,cen[2]+z0+(z1-z0)*u+lump*np.sin(a*2.3)],1)
class Worn:
    """the scarf as Winter wears it: three turns round the neck, a knot in front, two tails. In the space of his chest"""
    def __init__(s,W,k=1.0,w=1.35,turns=3.1,tail=6.0,r=3.75):
        s.W=W;s.g=empty(W.b,(0,-2.35,12.2));cen=(0,0,0);a0=-.25;C=coil(cen,a0,a0+turns,r+.40,r+.05,-2.55,-.10,150,lump=.10,sq=1.02);s.a=Scarf(150,w,.42,2*pi*r*turns,f=7);s.a.o.parent=s.g;[setattr(o,'parent',s.g) for o in s.a.fr];C[:,2]+=1.0*(1+np.clip(C[:,1]/r,-1,1));nn=np.zeros_like(C);nn[:,2]=1;nn[:,0]=.10*np.cos(np.arange(150)*.3);s.a(C,nn);[setattr(o,'hide_render',True) for o in s.a.fr];kn=empty(s.g,(0,-r-.90,-1.75));o=ball(1.0,(0,0,0),knit10('#c81e2c','#f2b23a',7),kn,seg=40,scale=(1.05,.70,.92));me=o.data;uv=me.uv_layers.new(name='UVMap');vi=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',vi);uv.data.foreach_set('uv',np.stack([(vi%40)*.19,(vi//40)*.16],1).astype(np.float32).ravel());s.kn=kn;s.t=[Scarf(60,w*1.05,.30,tail*(1 if i else .8),f=7) for i in(0,1)];s.tail=tail;s.r=r
        for q in s.t:q.o.parent=s.g;[setattr(o,'parent',s.g) for o in q.fr];q.fr[0].hide_render=True
    def __call__(s,t=0,wind=(0,0),k=1.0,sq=1.0):
        s.kn.scale=(sq,sq,2-sq)
        for i,(q,T_) in enumerate(zip((-1,1),s.t)):
            L_=s.tail*(1 if i else .8)*k;u=np.linspace(0,1,60);x=q*(.35+1.0*u)+wind[0]*u**1.5*L_*.6+.35*np.sin(t*2.2-u*3+i)*u;y=-s.r-1.20-.35*np.sin(u*pi)+wind[1]*u**1.5*L_*.6+.25*np.sin(t*1.8-u*4+i*2)*u;z=-2.2-L_*u*(1-.35*min(1,abs(wind[0])+abs(wind[1]))*u);T_(np.stack([x,y,z],1),np.stack([np.ones(60),q*.35*np.sin(u*2+t),0*u],1))
    def hide(s,h=1):
        for o in s.g.children_recursive:
            if not(o in s.a.fr or o is s.t[0].fr[0] or o is s.t[1].fr[0]):o.hide_render=bool(h)
# ---------------------------------------------------------------- the warm room
def room10(door=1,fire=1,k=1.0,warm=1,back_=4.6):
    """x -3.2..3.2, back wall at y=back_, door at x=1.15; the camera looks along +y"""
    S=type('S',(),{})();world('#5a4a48','#6a4a38',.55);grade(hd=0,bloom=.13,ev=1.05,sat=1.04,warm=1.1);B=back_;fl=plankmat('#9a6238','#54301a',w=.24,axis=0,gl=1);wl=plankmat('#a87246','#6a4024',w=.30,axis=2);wl2=plankmat('#a87246','#6a4024',w=.30,axis=2);dk=pbr('beam','#3e2416',.6);box((8,12,.1),(0,1,-.05),fl,None,bev=0)
    dx=S.dx=1.15;dw,dh=1.16,2.16
    if door:box((dx-dw/2+3.4,.16,3.6),((dx-dw/2-3.4)/2,B+.08,1.8),wl,None,bev=0);box((3.4-dx-dw/2,.16,3.6),((3.4+dx+dw/2)/2,B+.08,1.8),wl,None,bev=0);box((dw,.16,3.6-dh),(dx,B+.08,dh+(3.6-dh)/2),wl,None,bev=0)
    else:box((6.8,.16,3.6),(0,B+.08,1.8),wl,None,bev=0)
    for q in(-1,1):box((.16,12,3.6),(q*3.3,1,1.8),wl2,None,bev=0)
    box((6.8,12,.12),(0,1,3.5),dk,None,bev=0);[box((6.8,.22,.26),(0,y,3.32),dk,None,bev=.04) for y in(.4,2.0,3.6)];[box((.16,.14,2.35),(dx+q*(dw/2+.08),B-.04,1.17),dk,None,bev=.03) for q in(-1,1)];box((dw+.5,.18,.20),(dx,B-.05,2.30),dk,None,bev=.04)
    S.door=empty(None,(dx-dw/2,B+.02,0));d=S.door;box((dw,.09,dh),(dw/2,0,dh/2),plankmat('#c02a30','#7a1418',w=.24,axis=0),d,bev=.02);[box((dw*.92,.05,.14),(dw/2,-.06,z),dk,d,bev=.02) for z in(.35,1.75)];ball(.05,(dw-.12,-.10,1.02),GD(),d,seg=16)
    # window to the snow
    wx=-.95;box((1.2,.14,1.25),(wx,B-.04,1.75),dk,None,bev=.03);S.win=box((.98,.06,1.03),(wx,B-.12,1.75),pbr('win10','#1a3a6a',.08,Coat_Weight=1,Emission_Color='#4a86c8',Emission_Strength=.55),None,bev=0);box((.05,.07,1.03),(wx,B-.15,1.75),dk,None,bev=.01);box((.98,.07,.05),(wx,B-.15,1.78),dk,None,bev=.01)
    for q in(-1,1):
        n=14;u=np.linspace(-1,1,n);v=[(wx+q*.62+.17*a,B-.22-.05*math.sin(a*9),z) for z in np.linspace(1.0,2.5,8) for a in u];meshobj(v,gridfaces(8,n,closed=False,cap=False),cloth8('#d8b04a','cotton'),None)
    if fire:                                                 # fireplace on the left
        st=stonemat('#8a7a78',0);y=2.55;box((.8,2.1,1.55),(-3.0,y,.78),st,None,bev=.05);box((.7,1.5,2.2),(-3.05,y,2.5),st,None,bev=.05);box((.95,2.3,.16),(-2.92,y,1.60),dk,None,bev=.03);box((.10,1.2,.95),(-2.57,y,.56),pbr('hole','#0a0604',1),None,bev=.0);S.fl=[]
        for i in range(9):o=nov(ball(.12,(-2.50,y-.42+.105*i,.30),glow(['#ff7a1a','#ffb03a','#ffe07a'][i%3],6),None,seg=14,scale=(.5,.7,2.0)));S.fl.append((o,i))
        for i in range(3):cyl(.07,.07,.95,(-2.48+.03*i,y-.48,.12+.05*(i%2)),pbr('bark','#4a3328',.95),None,seg=12,rot=(-pi/2,0,0))
        S.f1=light('POINT',(-2.25,y,.55),95*k,'#ff8a3a',.25);S.f2=light('AREA',(-2.3,y-.1,.8),60*k,'#ff9a4a',1.0,look=(0,y-.4,1.0))
        for i,(c_,y_) in enumerate((('#c84a3a',y-.8),('#e8d8b0',y-.45),('#4a7a9a',y+.7))):cyl(.07,.055,.16,(-2.85,y_,1.68),pbr('jar'+c_,c_,.3,Coat_Weight=.6),None,seg=18)
    # lamp over the chair, shelf, clock, picture
    S.l=light('POINT',(.1,.9,2.7),110*k,'#ffcf90',.3);light('AREA',(.6,-2.2,3.0),95*k,'#ffd8a8',1.6,look=(0,2.6,.9));box((1.5,.24,.06),(2.35,B-.14,2.75) if 0 else (-2.35,B-.14,2.45),dk,None,bev=.02);[box((.07+.02*(i%3),.18,.28+.05*(i%2)),(-2.85+.12*i,B-.14,2.62),pbr('bk%d'%(i%5),['#a83a3a','#3a5a8a','#c8a03a','#4a7a4a','#7a4a7a'][i%5],.7),None,bev=.008) for i in range(8)]
    S.ck=empty(None,(2.45,B-.08,1.9));cyl(.24,.24,.08,(0,0,0),dk,S.ck,seg=36,rot=(pi/2,0,0));cyl(.20,.20,.02,(0,-.075,0),pbr('cface','#f8f0dc',.5),S.ck,seg=36,rot=(pi/2,0,0));S.h1=empty(S.ck,(0,-.105,0));box((.018,.01,.15),(0,0,.06),dk,S.h1,bev=0);S.h2=empty(S.ck,(0,-.105,0));box((.026,.01,.10),(0,0,.04),dk,S.h2,bev=0);S.h2.rotation_euler=(0,2.0,0);S.h1.rotation_euler=(0,.6,0)
    rug=uvloft(rings([.0,.02,.03],[1.7,1.7,1.6],[1.05,1.05,1.0],60,2.6),cloth8('#3a5a7a','knit',2),None);rug.location=(-.35,1.35,0)
    def tick(t,shk=0):
        if fire:
            for o,i in S.fl:z=.26+.09*math.sin(t*13+i*2.1)+.05*math.sin(t*23+i);o.scale=(.5+.1*math.sin(t*17+i),.7,1.6+4*z*.5);o.location.z=.20+z*.35
            f=.86+.14*math.sin(t*11)*math.sin(t*7.3)+.06*math.sin(t*29);S.f1.data.energy=95*k*f;S.f2.data.energy=60*k*f
    S.t=tick;return S
def armchair(x,y,yaw=0,c='#4a7a5a'):
    g=empty(None,(x,y,0));g.rotation_euler=(0,0,yaw);m=cloth8(c,'cotton');w=pbr('leg','#4a2c18',.5);box((1.02,.86,.34),(0,.02,.34),m,g,bev=.10,seg=5);box((1.02,.26,1.02),(0,.44,.86),m,g,bev=.12,seg=5,rot=(-.12,0,0));[box((.24,.92,.62),(q*.55,.0,.46),m,g,bev=.11,seg=5) for q in(-1,1)];box((.80,.70,.16),(0,-.04,.54),cloth8('#6a9a74','cotton'),g,bev=.07,seg=4);[cyl(.04,.03,.16,(q*.42,yy,0),w,g,seg=10) for q in(-1,1) for yy in(-.32,.36)];return g
def heap(n,x0,x1,y0,y1,z0,layers,seed=1,amp=.05):
    """a long ribbon folded back and forth: points"""
    r=np.random.default_rng(seed);P_=[]
    for l in range(layers):
        ys=y0+(y1-y0)*((l*.37)%1)
        a,b=(x0,x1) if l%2 else (x1,x0);a+=r.uniform(-.25,.25);b+=r.uniform(-.25,.25);z=z0+l*.115
        P_+= [(a,ys,z),(a+(b-a)*.5,ys+r.uniform(-.2,.2),z+.05*r.random()),(b,ys+.1,z),(b+(.16 if b>a else -.16),ys+.15,z+.075)]
    return sampled(crom(P_,n*2),n)
class Needles:
    """two long needles and the edge of the scarf in her lap"""
    def __init__(s,p,w=.62):
        s.p=p;m=pbr('ndl','#e8c89a',.3,Coat_Weight=.5);s.n=[]
        for i in(0,1):g=empty();cyl(.012,.007,.62,(0,0,-.10),m,g,seg=10,bev=.002);ball(.026,(0,0,-.10),pbr('ndk','#e8b84a',.2,Metallic=1),g,seg=14);s.n.append(g)
        s.sc=Scarf(90,w,.05,3.2,f=1.8,fr=0,st=.9)
    def __call__(s,t,rate=5.2,go=1,end=None,mid=None):
        a=s.p.hands[0].g.matrix_world@V((0,-.02,-.07));b=s.p.hands[1].g.matrix_world@V((0,-.02,-.07));f=V(s.p.root.matrix_world.to_3x3()@V((0,-1,0))).normalized();x=V((-f.y,f.x,0));x=(b-a).normalized();k=math.sin(t*rate*2*pi/2)*go
        for g,h,q in((s.n[0],a,1),(s.n[1],b,-1)):d=(x*q*(.9+.10*k*q)+V((0,0,.62+.14*k*q))+f*.25).normalized();g.location=h;g.rotation_euler=d.to_track_quat('Z','Y').to_euler()
        c=(a+b)/2+V((0,0,.05))+f*.06;e=V(end) if end is not None else c+f*1.0-V((0,0,1.0));m=V(mid) if mid is not None else c+f*.42-V((0,0,.18));s.sc(sampled(crom([tuple(c),tuple(c+f*.16-V((0,0,.05))),tuple(m),tuple((m+e)/2+f*.05-V((0,0,.22))),tuple(e)],180),90),np.array(x)[None])
class Mug:
    def __init__(s,k=1.0,par=None):
        s.g=empty(par);s.g.scale=(k,)*3;c=pbr('mugc','#e8e0d0',.25,Coat_Weight=.8);uvloft(rings(*smoothz([(0,.060,.060),(.01,.075,.075),(.08,.078,.078),(.165,.080,.080),(.172,.076,.076),(.165,.070,.070),(.10,.068,.068)],26),40,2),c,s.g);torus(.050,.012,(.095,0,.085),c,s.g,rot=(pi/2,0,0),n=30,k=10);cyl(.0705,.0705,.012,(0,0,.132),pbr('coco','#4a2412',.25,Coat_Weight=.5),s.g,seg=30,bev=.002);s.ms=[box((.036,.036,.030),(x,y,.152),pbr('marsh','#fff6f0',.7,Subsurface_Weight=.3),s.g,bev=.010) for x,y in((-.022,.012),(.026,-.014),(.004,.034))]
        for q in range(3):text('✦' if 0 else '•',.09,(0,0,0),pbr('mugd','#c8202c',.4),s.g).location=(0,0,-9)
        for a in np.linspace(0,2*pi,9)[:-1]:ball(.013,(math.cos(a)*.079,math.sin(a)*.079,.085),pbr('mugd','#c8202c',.4),s.g,seg=10)
        m=mat('#ffffff',1,em=.10,alpha=.035);s.st=[nov(ball(1,(0,0,0),m,s.g,seg=12)) for _ in range(6)]
    def __call__(s,pos,t=0,rot=(0,0,0),jig=0,steam=0):
        steam=0
        s.g.location=pos;s.g.rotation_euler=rot
        for i,o in enumerate(s.ms):o.location.z=.152+abs(jig)*.05*abs(math.sin(t*30+i*2))
        for i,o in enumerate(s.st):u=(t*.45+i/6)%1;o.location=(.03*math.sin(u*7+i),.02*math.cos(u*6+i),.19+u*.34);k=.014+.034*u;o.scale=(k,k,k*1.8);o.hide_render=not steam or u>.92
# ---------------------------------------------------------------- people of this episode
def rex8():
    p=HD('rex',skin='#f2be96',top='#f4f2f8',cuff='#e8304a',topk='cotton',pants='#7a1a34',pantk='cotton',shoe='#2a1a2a',s=1.02,head=1.02,leg=.70,tor=.64,wid=1.14,build=1.06,brow='#b8801a',bw=.012,fz=0);cap8(p,'#c8901a');nose8(p,'#e8a880',.028);w,d,h=p.W/2,p.D/2,p.H/2;G_=[];r=random.Random(3)
    for i in range(9):x=-w*.92+i*w*.23;G_.append(([(x,-d*.8,h*.95),(x*1.04,-d*1.12,h*1.30),(x*1.1+.03,-d*.7,h*(1.80+.12*(i%2))),(x*1.15+.07,d*.2,h*1.9)],.052,i%2))
    for i in range(8):x=-w*.9+i*w*.26;G_.append(([(x,-d*.1,h*1.1),(x*1.05,d*.3,h*1.65),(x*1.1,d*1.0,h*1.55),(x*1.1,d*1.35,h*.7)],.055,0))
    for q in(-1,1):
        for j in range(6):y=-d*.72+j*d*.34;G_.append(([(q*w*.94,y,h*1.05),(q*w*1.12,y,h*.65),(q*w*1.13,y+.02,h*.25),(q*w*1.07,y+.03,.02)],.042,0))
    p.groom(G_,'#ffcf3a',n=210,c2='#f0a820');rd=cloth8('#e8304a','cotton');gd=GD();y=-p.td/2-.02;box((.20,.03,p.tor*.86),(0,y,p.tor*.46),rd,p.bod,bev=.01);[ball(.020,(q*.07,y-.02,.12+.13*i),gd,p.bod,seg=10) for i in range(4) for q in(-1,1)];return _ex(p)
def granny():
    """grandma in her chair: rounder, a shawl"""
    p=HD('gran',skin='#f0c8a8',top='#6a4a8a',cuff='#4a3068',pants='#5a4a6c',pantk='cotton',shoe='#8a3a3a',s=.80,brow='#c8c4c0',lash=1,wid=1.06);cap8(p,'#b8b4b0');nose8(p,'#e8b090',.030);p.groom(capguides(p.W,p.D,p.H,'bun',2),'#e8e6e2',n=200);gm=pbr('frame','#e8b84a',.25,Metallic=.9)
    for q in(-1,1):torus(.082,.0075,(q*p.face.x,-p.D/2-.030,p.face.z),gm,p.hc,rot=(pi/2,0,0),n=36,k=8)
    cyl(.0065,.0065,.075,(-.037,-p.D/2-.034,p.face.z+.01),gm,p.hc,seg=8,rot=(0,pi/2,0));T_=p.tor;z,a,b=smoothz([(T_*.45,.335,.255),(T_*.60,.330,.245),(T_*.82,.285,.205),(T_*.98,.175,.150),(T_*1.04,.13,.125)],20);sh=uvloft(rings(z,a,b,70,2.4,fold=lambda t,z:.05*np.sin(t*9)*np.clip((T_*.62-z)*8,0,1)),cloth8('#c8a24a','knit',1.2),p.bod,cap=False,name='shawl');fuzz(sh,'#c8a24a',2500,seed=6);return _ex(p)
SITP=dict(Ll=1.5,Rl=1.5,Lk=1.5,Rk=1.5)
def iceblock(p,h=2.6,w=1.7,d=1.45,seed=2):
    """somebody inside a block of ice"""
    q=fbm(24,4,seed,0,3);n=24;R_=[];t=np.linspace(0,2*np.pi,48,endpoint=False);z=np.linspace(0,h,14)
    for i,zz in enumerate(z):k=1-.10*(zz/h)**3;e=.35;x=np.sign(np.cos(t))*abs(np.cos(t))**e*w/2*k;y=np.sign(np.sin(t))*abs(np.sin(t))**e*d/2*k;f=1+.10*(q[i,np.arange(48)//2]-.5);R_.append(np.stack([x*f,y*f,np.full(48,zz)],1))
    m=pbr('blk','#bfe4ff',.04,Coat_Weight=1.0,Alpha=.22,Emission_Color='#7ac8ff',Emission_Strength=.10,Specular_IOR_Level=1.0);N=m.node_tree.nodes;LK=m.node_tree.links;lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;mr=N.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.05;mr.inputs['To Max'].default_value=.62;LK.new(lw.outputs['Facing'],mr.inputs[0]);LK.new(mr.outputs[0],N['Principled BSDF'].inputs['Alpha']);o=uvloft(np.array(R_),m,None,name='nomask_blk');o.visible_shadow=False;v,k=snowslab(w*.80,d*.80,.20,3,.02);tp=meshobj(v+np.array((0,0,h-.03)),gridfaces(k,k,closed=False,cap=False),snowmat(),None);return o,tp
class Spikes:
    """ice that shoots out of the ground: list of (x,y,z,height,tilt x,tilt y,when)"""
    def __init__(s,L,seed=1):
        g=np.random.default_rng(seed);m=icemat('#5a9ee0','#e8f6ff',1.2,.10,.07,.35,'s');s.L=[]
        for x,y,z,h,tx,ty,t0 in L:
            e=empty(None,(x,y,z));e.rotation_euler=(tx,ty,g.uniform(0,6))
            for j in range(4):a=g.uniform(0,6.28);k=(1 if j==0 else g.uniform(.35,.7));b=empty(e,(math.cos(a)*.16*h*(j>0),math.sin(a)*.16*h*(j>0),-.1));b.rotation_euler=(.45*math.sin(a)*(j>0)*-1,.45*math.cos(a)*(j>0),0);tube([(0,0,0),(.02*h,0,h*k*.55),(0,0,h*k)],[h*k*.13,h*k*.085,.004],6,m,b)
            s.L.append((e,t0))
    def __call__(s,t):
        for e,t0 in s.L:u=(t-t0)/.22;k=back(u,2.2) if u>0 else 0;e.scale=(max(.001,min(1,k*1.1)),)*2+(max(.001,k),)
def bench(x,y,yaw=0):
    g=empty(None,(x,y,0));g.rotation_euler=(0,0,yaw);m=woodmat();[box((1.9,.14,.05),(0,-.16+.17*i,.46),m,g,bev=.012) for i in range(3)];[box((1.9,.045,.13),(0,.30,.66+.18*i),m,g,bev=.012,rot=(-.12,0,0)) for i in range(2)];[box((.09,.42,.46),(q*.78,0,.23),m,g,bev=.012) for q in(-1,1)];[box((.09,.05,.5),(q*.78,.30,.68),m,g,bev=.012) for q in(-1,1)];return g
_FL={}
def flowers(P_,seed=1,s=1.0):
    """P_: list of (x,y,z). instances of five small flowers"""
    r=random.Random(seed)
    if not _FL:
        for i,c in enumerate(('#ff5a7a','#ffd23a','#ffffff','#b88aff','#ff8a3a')):
            O=[cyl(.008,.006,.26,(0,0,0),pbr('stem','#4a8a34',.7),None,seg=6,bev=.001)]
            for a in np.linspace(0,2*pi,7)[:-1]:O.append(ball(.036,(math.cos(a)*.040,math.sin(a)*.040,.27),pbr('pet'+c,c,.5,Subsurface_Weight=.2),None,seg=10,scale=(1,1,.35)))
            O.append(ball(.024,(0,0,.278),pbr('petc','#f8b820',.6),None,seg=10,scale=(1,1,.7)));j=join(O,'flower');j.hide_render=True;_FL[i]=j
    L=[]
    for x,y,z in P_:o=dup(_FL[r.randrange(5)],(x,y,z),r.uniform(0,6),s*r.uniform(.8,1.5));o.rotation_euler=(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,6));L.append(o)
    return L

class DoorOut:
    """Milo's door seen from outside: the warm light behind it and the red leaf"""
    def __init__(s,k=1.0):
        s.p=meshobj([(-.60,-.115,0),(.60,-.115,0),(.60,-.115,2.2),(-.60,-.115,2.2)],[(0,1,2,3)],glow('#ffa550',.62*k,'inn'),None,smooth=False);s.g=empty(None,(-.56,-.17,0));box((1.12,.09,2.12),(.56,0,1.08),pbr('doorc0',DC[0],.35,Coat_Weight=.5),s.g,bev=.03);[box((1.02,.03,.13),(.56,-.055,z),pbr('trimc','#4a2e1e',.6),s.g,bev=.01) for z in(.35,1.75)];ball(.055,(.98,-.10,1.05),GD(),s.g,seg=14);s.l=light('AREA',(0,-.35,1.35),44*k,'#ffb060',1.0,look=(0,-4,.6));s.e=44*k
    def __call__(s,o=1):s.g.rotation_euler=(0,0,-1.95*o);s.p.hide_render=o<.02;s.l.data.energy=s.e*min(1,o*1.5)
class Frozen:
    """the porch after the blizzard: ice everywhere, a clean gap round Milo"""
    def __init__(s,k=1,t0=-9,seed=3,front=1,keep=None):
        r=random.Random(seed);L=[]
        for i in range(44):
            q=-1 if i%2 else 1;y=-.3-9.5*r.random();x=q*(1.35+r.random()*3.4+max(0,-y-4)*.25);h=r.uniform(.5,1.7)*(1.25 if abs(x)>2.4 else .7);h*=1.25;(keep is None or keep(x,y)) and L.append((x,y,-.05,h,r.uniform(-.25,.25),q*r.uniform(.05,.40),t0+.10*(9.8+y)+r.uniform(0,.12)))
        s.S=Spikes([l for l in L if front or l[1]>-4.5],seed);O=[];m=icemat('#5a9ee0','#e8f6ff',1.2,.10,.07,.35,'s')
        for i in range(46):x=-2.9+5.8*i/45;zz=5.6-2.9*abs(x)/2.8-.15;l=r.uniform(.35,1.5)*(1 if abs(x)>.7 else .5);O.append(tube([(x,-.48,zz),(x+.02,-.50,zz-l*.55),(x,-.48,zz-l)],[.075,.045,.004],7,m,None))
        s.ic=join(O,'icicles');s.ic.location=(0,0,0)
    def __call__(s,t=9):s.S(t)
def meadow(house=1,snowleft=0):
    """the same hill in spring"""
    S=type('S',(),{})();sky10('spring');ground10(mat('#5a8a34',1,var=.25,bump=.4,bs=3));r=random.Random(1)
    if house:S.h=dup(cottage(0,0,0),(0,0,0))
    for i in range(46):
        a=r.uniform(-1,1);y=-32-60*r.random()**.8;x=a*(12+abs(y)*.62)
        if abs(x-3)<9 and y<-30:x+=16*(1 if x>3 else -1)
        dup(cottage(1+i%5,0,0),(x,y,float(townhf(x,y))-.2),r.uniform(-.5,.5)+(0 if i%2 else pi))
    for i in range(46):
        x=r.uniform(-60,60);y=r.uniform(-90,-26) if i%3 else r.uniform(8,40)
        if abs(x-3)<11:x+=22*(1 if x>3 else -1)
        o=blossom(i);o=dup(o,(x,y,float(townhf(x,y))-.1),i,r.uniform(.8,1.5))
    mountains(y=-330,w=420,h=74,seed=3,snow=.45,dip=.25);mountains(y=95,w=330,h=60,seed=5,snow=.40);return S
_BL={}
def blossom(i=0):
    k=i%4
    if k not in _BL:
        g=np.random.default_rng(k+3);O=[tube(crom([(0,0,0),(.05,0,.9),(-.05,.05,1.8)],8),np.linspace(.17,.08,8),8,pbr('bark','#4a3328',.95),None)];c=[('#ff9ac0','#ffe0ec'),('#ffffff','#fff0f4'),('#6aa83a','#b8e060'),('#ffb0cc','#fff0f4')][k]
        for j in range(8):
            a=g.uniform(0,6.28);d=g.uniform(0,.85);C_=np.array((math.cos(a)*d,math.sin(a)*d,2.3+g.uniform(-.3,.9)));R0=g.uniform(.5,.75);O.append(ball(R0*.9,tuple(C_),pbr('bls0'+c[0],c[0],.85),None,seg=12))
            for q in range(46):v=unit(g.normal(size=3));O.append(ball(g.uniform(.09,.17),tuple(C_+v*R0),pbr('bls%d'%(q%2)+c[q%2],c[q%2],.85,Subsurface_Weight=.15),None,seg=8))
        _BL[k]=join(O,'blossom');_BL[k].hide_render=True
    return _BL[k]
