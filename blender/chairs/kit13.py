"""Too Many Chairs: chairs, a giant moth with two moons on its wings, gold dust, two beds, June"""
from kit12 import *
from kit12 import _ex
SHOTS.clear()
# ---------------------------------------------------------------- chairs
_C={}
def boxes(parts,name,bev=.008):
    """parts: (size, loc, rot or None, material) -> one joined mesh"""
    O=[box(s_,l,m,None,bev=min(bev,min(s_)*.4),rot=r,seg=2) for s_,l,r,m in parts];j=join(O,name);j.hide_render=True;return j
CC=[('#a8683a','#5e3418'),('#c8503c','#7a2418'),('#3f7fa8','#1e4462'),('#e0b050','#8a5a1c'),('#6a9a5a','#33552c'),('#e8dcc8','#a89878'),('#8a5a9a','#48285a'),('#d88a5a','#84451f')]
def chairmesh(i=0):
    if i in _C:return _C[i]
    a,b=CC[i%8];m=plankmat(a,b,key='ch%d'%i,w=.09,axis=0,gl=1);st=i%4;h=.46;P_=[((.46,.44,.045),(0,0,h),None,m)]
    for x in(-1,1):P_+=[((.045,.045,h),(x*.19,-.18,h/2),None,m),((.045,.045,1.02 if st!=3 else h),(x*.19,.19,(1.02 if st!=3 else h)/2),(-.05,0,0),m),((.03,.36,.03),(x*.19,0,.17),None,m)]
    P_.append(((.36,.03,.03),(0,-.18,.22),None,m))
    if st==0:P_+=[((.38,.028,.075),(0,.215,z),(-.05,0,0),m) for z in(.66,.80,.95)]
    if st==1:P_+=[((.38,.03,.09),(0,.22,.97),(-.05,0,0),m)]+[((.028,.022,.46),(x,.205,.71),(-.05,0,0),m) for x in(-.12,-.04,.04,.12)]
    if st==2:P_+=[((.40,.03,.36),(0,.215,.80),(-.05,0,0),m)]
    _C[i]=boxes(P_,'chair%d'%i);return _C[i]
def chair(i,pos,yaw=0,s=1.0,tilt=(0,0)):
    o=dup(chairmesh(i),pos,yaw,s);o.rotation_euler=(tilt[0],tilt[1],yaw);return o
def deskmesh():
    if 'desk' in _C:return _C['desk']
    m=plankmat('#b07a44','#6a4220',key='dsk',w=.16,axis=1,gl=1);k=pbr('dmet','#4a5a6a',.35,Metallic=.7);P_=[((.72,.46,.045),(0,0,.66),None,m),((.66,.40,.09),(0,.01,.585),None,m)]+[((.035,.035,.62),(x*.32,y*.18,.31),None,k) for x in(-1,1) for y in(-1,1)]+[((.03,.34,.03),(x*.32,0,.10),None,k) for x in(-1,1)];_C['desk']=boxes(P_,'desk');return _C['desk']
def sitz(p,seat=.47):return seat+.075-p.leg*p.c['s']+.02
SIT=dict(Ll=1.5,Rl=1.5,Lk=1.5,Rk=1.5)
# ---------------------------------------------------------------- gold dust
def goldm(e=5,c='#ffc23a'):return glow(c,e,'gdust')
def Dust(n=1400,box_=((-6,6),(-4,14),(0,9)),seed=1,big=1.0,e=5):
    s=Snow(n,box_,seed,big,.55);s.o.data.materials.clear();s.o.data.materials.append(goldm(e));s.o.visible_shadow=False;s.o.name='nomask_dust';return s
class Glit:
    """free points of gold: call(points n x 3, sizes n)"""
    def __init__(s,n,e=5,c='#ffc23a'):
        v=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1.3),(0,0,-1.3)],float);f=np.array([(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]);s.v=v;s.n=n;s.o=meshobj(np.zeros((n*6,3)),[tuple(x) for x in (f[None]+np.arange(n)[:,None,None]*6).reshape(-1,3)],goldm(e,c),None,smooth=False,name='nomask_glit');s.o.visible_shadow=False
    def __call__(s,P_,k):setv(s.o,(np.asarray(P_)[:,None]+s.v[None]*np.broadcast_to(np.asarray(k,float),(s.n,))[:,None,None]).reshape(-1,3))
def surf(p,n,seed=1):
    """n points on the surface of a person, where he stands now"""
    bpy.context.view_layer.update();V_=[];A_=[]
    for o in p.root.children_recursive:
        if o.type!='MESH' or o.hide_render or len(o.data.polygons)<4:continue
        me=o.data;v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);M=np.array(o.matrix_world);v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3];me.calc_loop_triangles();T_=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',T_);t=v[T_.reshape(-1,3)];V_.append(t);A_.append(np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1))
    T_=np.concatenate(V_);a=np.concatenate(A_);g=np.random.default_rng(seed);i=g.choice(len(T_),n,p=a/a.sum());r=g.random((n,2));r=np.where(r.sum(1,keepdims=True)>1,1-r,r);t=T_[i];return t[:,0]+(t[:,1]-t[:,0])*r[:,:1]+(t[:,2]-t[:,0])*r[:,1:]
class Gone:
    """a person turns to gold dust and is blown away"""
    def __init__(s,p,n=9000,seed=1):s.p=p;s.G=Glit(n,6);s.n=n;g=np.random.default_rng(seed);s.r=g.random((n,3));s.q=g.normal(size=(n,3));s.P=None
    def __call__(s,e,wind=(3.5,1.0,1.6),k=.011):
        """e = seconds since he turned; before that he is himself. The edge of change runs from right to left and top to bottom"""
        for o in s.p.root.children_recursive:o.hide_viewport=False
        if e<0:s.G(np.zeros((s.n,3))-99,0);return
        if s.P is None:s.P=surf(s.p,s.n);z=s.P[:,2];s.d=(1-(z-z.min())/(np.ptp(z)))*.45+.16*s.r[:,0]
        for o in s.p.root.children_recursive:o.hide_render=True
        x=np.maximum(0,e-s.d);w_=np.array(wind,float);q=x**1.7;P_=s.P+w_[None]*(q*(.5+.9*s.r[:,1]))[:,None]+s.q*(.16*x+.35*x*x)[:,None]+np.stack([.25*np.sin(x*5+s.r[:,2]*6),.2*np.cos(x*4+s.r[:,1]*6),.30*np.sin(x*3.4+s.r[:,0]*6)],1)*np.minimum(1,x)[:,None];s.G(P_,k*(.6+.8*s.r[:,2])*np.clip(1.25-x*.55,0,1))
# ---------------------------------------------------------------- the moth
MOX,MOZ,MOR=.60,.235,.150                                       # where the moon sits on the wing
def mothtex():
    p='/home/claude/r13/moth_c.png';q='/home/claude/r13/moth_m.png'
    if os.path.exists(q):return p,q
    import cv2
    W,H=1150,2100;x,z=np.meshgrid(np.arange(W)/1000.,1.05-np.arange(H)/1000.);d=np.hypot(x-.03,z-.03);a=np.arctan2(z-.03,x-.03);g=np.random.default_rng(3)
    def nz(sx,sy,s=3):return cv2.resize(g.random((sy,sx)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    n1=nz(24,40);n2=nz(90,160);hexc=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],float)/255;K=[(0,'#2a1740'),(.18,'#4a2c6e'),(.38,'#23607c'),(.55,'#2b8c93'),(.70,'#5a4a9c'),(.82,'#8a3f86'),(.90,'#e0a04a'),(.95,'#3a1c4a'),(1.2,'#2a1438')]
    ra=OUTL(a);u=d/np.maximum(ra,.05)+(n1-.5)*.10;im=np.stack([np.interp(u,[k for k,_ in K],[hexc(c)[i] for _,c in K]) for i in range(3)],2)
    st=np.sin(a*150+n1*9)*.5+.5;im*=(.62+.55*(st*.45+n2*.55))[...,None]                       # rows of scales
    for w_ in(.30,.62,.80):b=np.exp(-((u-w_-.035*np.sin(a*22))/.013)**2);im=im*(1-b[...,None]*.75)+hexc('#ffd890')*b[...,None]*.75
    for v_ in np.linspace(-1.45,1.05,17):b=np.exp(-((a-v_-.02*np.sin(d*14))*d/.0045)**2)*(d<ra);im=im*(1-b[...,None]*.6)+hexc('#140a24')*b[...,None]*.6
    m=np.zeros((H,W),np.float32)
    r=np.hypot(x-MOX,z-MOZ)/MOR
    for r0,r1,c in((1.62,1.44,'#0c0618'),(1.44,1.34,'#e8a83a'),(1.34,1.0,'#0a0514')):k=((r<r0)&(r>=r1))[...,None];im=np.where(k,hexc(c)*(.85+.3*n2[...,None]),im)
    moon=hexc('#fff4d0')[None,None]*(.86+.20*n1[...,None]);cr=np.random.default_rng(8)
    for _ in range(16):
        t=cr.uniform(0,6.28);q_=.82*cr.random()**.6;cx,cz=MOX+math.cos(t)*q_*MOR,MOZ+math.sin(t)*q_*MOR;rr=MOR*cr.uniform(.05,.21);e=np.hypot(x-cx,z-cz)/rr;moon=moon*(1-.26*np.clip(1.15-e,0,1)[...,None]**.5);moon=moon+.10*np.exp(-((e-1.08)/.12)**2)[...,None]
    im=np.where((r<1.0)[...,None],moon,im);m=np.clip((1.0-r)*40,0,1).astype(np.float32)
    r=np.hypot(x-.40,z+.40)/.075;im=np.where((r<1.3)[...,None],hexc('#0c0618'),im);im=np.where((r<1.0)[...,None],hexc('#f0b040')*(.7+.5*n2[...,None]),im);im=np.where((r<.55)[...,None],hexc('#1a0c2c'),im)
    cv2.imwrite(p,np.uint8(np.clip(im[...,::-1],0,1)*255));cv2.imwrite(q,np.uint8(m*255));return p,q
FO=np.array([(-20,.44),(-12,.56),(0,.76),(8,.86),(16,.97),(24,1.04),(30,1.09),(34,1.06),(38,.93),(43,.66),(50,.42),(64,.18),(90,.06)],float);HI=np.array([(-92,.16),(-84,.40),(-76,.66),(-70,.92),(-66,1.0),(-62,.92),(-55,.72),(-46,.74),(-38,.70),(-30,.72),(-20,.66),(-8,.60),(6,.52)],float)
def OUTL(a):
    d=np.degrees(a);f=np.interp(d,FO[:,0],FO[:,1]);h=np.interp(d,HI[:,0],HI[:,1]);return np.where(d>-14,f,h)
def wingmat():
    k=('MOTHW',)
    if k in MATS:return MATS[k]
    c,q=mothtex();m=pbr('mothw','#ffffff',.62,Sheen_Weight=.5,Sheen_Roughness=.35,Specular_IOR_Level=.3).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;M=NM(N,L);uv=N.new('ShaderNodeUVMap');t1=N.new('ShaderNodeTexImage');t1.image=bpy.data.images.load(c);t2=N.new('ShaderNodeTexImage');t2.image=bpy.data.images.load(q);t2.image.colorspace_settings.name='Non-Color'
    for t in(t1,t2):L.new(uv.outputs[0],t.inputs[0])
    s=N.new('ShaderNodeSeparateXYZ');L.new(uv.outputs[0],s.inputs[0]);v0=(MOZ+1.05)/2.1;op=N.new('ShaderNodeValue');op.name='open';op.outputs[0].default_value=1;rv=N.new('ShaderNodeValue');rv.name='rev';rv.outputs[0].default_value=.2;me=N.new('ShaderNodeValue');me.name='moon';me.outputs[0].default_value=3
    lid=M('MULTIPLY',M('SUBTRACT',op.outputs[0],M('DIVIDE',M('ABSOLUTE',M('SUBTRACT',s.outputs[1],v0)),MOR/2.1)),24.0,cl=1);mo=M('MULTIPLY',t2.outputs[0],lid);mix=N.new('ShaderNodeMixRGB');L.new(M('MULTIPLY',t2.outputs[0],M('SUBTRACT',1.0,lid)),mix.inputs[0]);L.new(t1.outputs[0],mix.inputs[1]);mix.inputs[2].default_value=(*lin('#1a0f30'),1);lt=N.new('ShaderNodeValue');lt.name='lit';lt.outputs[0].default_value=1;hs=N.new('ShaderNodeHueSaturation');L.new(mix.outputs[0],hs.inputs['Color']);L.new(M('MAXIMUM',lt.outputs[0],mo),hs.inputs['Value']);L.new(hs.outputs[0],I['Base Color']);L.new(M('MULTIPLY',lt.outputs[0],.5),I['Sheen Weight']);L.new(M('MULTIPLY',lt.outputs[0],.3),I['Specular IOR Level']);L.new(mix.outputs[0],I['Emission Color']);L.new(M('ADD',M('MULTIPLY',mo,me.outputs[0]),M('MULTIPLY',M('SUBTRACT',1.0,t2.outputs[0]),rv.outputs[0])),I['Emission Strength']);MATS[k]=m;return m
class Moth:
    """wings spread in x and z, face towards -y. K = metres of one wing"""
    def __init__(s,K=24,body=1,legs=1):
        s.K=K;s.root=empty();s.h=empty(s.root);s.h.scale=(K,)*3;s.wm=wingmat();s.w=[];nr,na=26,34
        for part,(a0,a1) in(('fore',(-19,64)),('hind',(-91,5))):
            T_=FO if part=='fore' else HI;A=np.radians(np.linspace(a0,a1,na));R=np.interp(np.degrees(A),T_[:,0],T_[:,1]);R=R*(1+.012*np.sin(np.degrees(A)*1.4));u=np.linspace(.02,1,nr)[:,None];X=(.03+u*R[None]*np.cos(A)[None]);Z=(.03+u*R[None]*np.sin(A)[None])
            for q in(-1,1):
                o=meshobj(np.zeros((nr*na,3)),gridfaces(nr,na,closed=False,cap=False),s.wm,s.h,name='wing');me=o.data;ul=me.uv_layers.new(name='UVMap');vi=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',vi);U=np.stack([X.ravel()/1.15,(Z.ravel()+1.05)/2.1],1);ul.data.foreach_set('uv',U[vi].astype(np.float32).ravel());s.w.append((q,part,o,X,Z,u*np.ones_like(X)))
        fr=pbr('mfur','#d8c4a8',.9)
        if body:
            z,a,b=smoothz([(.20,.010,.010),(.17,.050,.050),(.10,.080,.080),(.02,.084,.084),(-.06,.066,.066),(-.12,.058,.060),(-.24,.066,.066),(-.36,.050,.050),(-.46,.026,.026),(-.50,.004,.004)],60);o=uvloft(rings(z,a,b,40,2.1,fold=lambda t,z:.05*np.sin(z*95)*(z<-.08)),fr,s.h,name='mbody');s.bd=o
            f=furball(o,'#6a4a7a','#f0dcb8',26000,.050,r=.0011,seed=3,par=s.h,flow=(0,-.2,-1),droop=.45)
        s.hd=empty(s.h,(0,-.03,.205));h=ball(.062,(0,0,0),fr,s.hd,seg=36,scale=(1.15,.95,.85));f=furball(h,'#8a6a8a','#fff0d4',11000,.030,r=.0009,seed=5,par=s.hd,flow=(0,-.1,-1),droop=.4)
        s.ey=[]
        for q in(-1,1):
            e=ball(.038,(q*.044,-.040,.006),pbr('meye','#05040c',.03,Coat_Weight=1,Specular_IOR_Level=1.0),s.hd,seg=40,scale=(1,.92,1.12));ring_=ball(.0405,(q*.0435,-.036,.006),pbr('meyr','#c88a3a',.4),s.hd,seg=36,scale=(1.02,.86,1.13));gl=nov(ball(.0062,(q*.044-.010,-.0765,.018),glow('#ffffff',6),s.hd,seg=12));gl2=nov(ball(.0032,(q*.044+.010,-.0755,-.006),glow('#ffd890',4),s.hd,seg=10));s.ey.append((e,gl,gl2))
        s.an=[]
        for q in(-1,1):                                         # feathered horns
            g=empty(s.hd,(q*.022,-.02,.045));P_=crom([(0,0,0),(q*.045,-.010,.075),(q*.120,-.004,.135),(q*.215,.010,.150)],40);tube(P_,np.linspace(.0050,.0012,40),8,pbr('mant','#e8c47a',.6),g);T_=np.gradient(P_,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None];S_=[]
            for i in range(3,40):
                for sd in(-1,1):
                    n_=np.cross(T_[i],(0,1,0))*sd;l=.040*math.sin(pi*min(1,.16+i/42.))+.004;S_.append(np.stack([P_[i]+n_*l*v+T_[i]*l*.55*v*v for v in np.linspace(0,1,6)]))
            curves(np.array(S_),np.linspace(.0013,.0005,6),pbr('mant','#e8c47a',.6),g,'antn');s.an.append((q,g))
        if legs:
            s.lg=[]
            for i in range(6):q=(-1,1)[i%2];k=i//2;g=empty(s.h,(q*.045,-.055,.07-.055*k));tube(crom([(0,0,0),(q*.07,-.055,.015),(q*.115,-.075,-.075),(q*.085,-.085,-.155)],20),np.linspace(.0085,.0030,20),8,pbr('mleg','#3a2440',.5),g);s.lg.append((q,k,g))
    def __call__(s,pos=(0,40,28),t=0,flap=0.0,yaw=0,pitch=0,roll=0,bend=.35,rev=.25,open_=1.0,moon=3.0,ripple=1.0,hy=0,hp=0,tuck=0,lit=1):
        """flap: >0 wings forward (towards the camera), <0 back. rev = how far the wings can be seen. open_ = the moons' eyelids"""
        s.root.location=pos;s.root.rotation_euler=(pitch,roll,yaw);N=s.wm.node_tree.nodes;N['open'].outputs[0].default_value=open_;N['rev'].outputs[0].default_value=rev;N['moon'].outputs[0].default_value=moon;N['lit'].outputs[0].default_value=lit
        for q,part,o,X,Z,u in s.w:
            lag=.0 if part=='fore' else .22;f=flap(t-.0-lag*.4) if callable(flap) else flap;L_=1.1;n=40;x=np.linspace(0,1.2,n);f2=(flap(t-.10-lag*.4)-f) if callable(flap) else 0;ph=f+bend*f2*2.2*x/L_-.10*x*x+.02*ripple*np.sin(t*3.1+x*7);dx=np.cos(ph);dy=-np.sin(ph);cx=np.concatenate([[0],np.cumsum((dx[1:]+dx[:-1])/2*np.diff(x))]);cy=np.concatenate([[0],np.cumsum((dy[1:]+dy[:-1])/2*np.diff(x))]);xx=np.interp(X,x,cx);yy=np.interp(X,x,cy);zz=Z*(1-.0*tuck)+.03*ripple*np.sin(t*2.2+X*4)*X*.5;yy=yy+(.018 if part=='hind' else 0)+.006*np.sin(X*24+Z*30)*ripple
            setv(o,np.stack([q*xx,yy,zz],2).reshape(-1,3))
        s.hd.rotation_euler=(hp,0,hy)
        for q,g in s.an:g.rotation_euler=(.10*math.sin(t*2.6+q),q*.10*math.sin(t*2.1),0)
        for q,k,g in getattr(s,'lg',[]):g.rotation_euler=(.12*math.sin(t*3+k*1.3),q*.10*math.sin(t*2.6+k),0)
        return s
    def P(s,x):bpy.context.view_layer.update();return s.h.matrix_world@V(x)
    def moonp(s,q=1):
        i=0
        for q_,part,o,X,Z,u in s.w:
            if q_==q and part=='fore':j=int(np.argmin((X-MOX)**2+(Z-MOZ)**2));bpy.context.view_layer.update();return o.matrix_world@o.data.vertices[j].co
# ---------------------------------------------------------------- beds and other rooms
def bed(x,y,c='#3f62b8',c2='#f0ece4',neat=0,quilt=1,dz=0):
    """head end at y (against the wall); sleeper looks towards -y"""
    fr=plankmat('#9a6238','#54301a',w=.4,axis=2,gl=1);box((1.16,.10,1.02),(x,y-.06,.60+dz),fr,None,bev=.05,seg=4);box((1.10,2.06,.24),(x,y-1.10,.40+dz),fr,None,bev=.04);[box((.09,.09,.32+dz),(x+q*.48,y-1.10+w_*.95,.16+dz/2),fr,None,bev=.02) for q in(-1,1) for w_ in(-1,1)];box((1.02,1.98,.20),(x,y-1.10,.58+dz),cloth8(c2,'cotton'),None,bev=.08,seg=5)
    P_=Pillow(1.05,'#f4f2fb');P_((x,y-.36,.755+dz),(1,0,0),(0,-.35,1))
    if quilt:
        nx,ny=44,44;u=np.linspace(-1,1,nx);w_=np.linspace(0,1,ny);X,Y=np.meshgrid(u,w_);q=fbm(44,5,7 if neat else 9,0,5)-.5;ax=np.abs(X);px=np.sign(X)*np.minimum(ax*.70,.545)+np.sign(X)*np.clip((ax-.80)/.2,0,1)*.02;z=np.where(ax>.78,.70-(ax-.78)/.22*.32,.70)+q*(.02 if neat else .10)*(ax<.80);z=np.where(Y>.96,.44,z);yy=y-.62-1.50*Y;meshobj(np.stack([x+px,yy,z+dz],2).reshape(-1,3),gridfaces(ny,nx,closed=False,cap=False),cloth8(c,'knit',2.2),None);box((1.14,.26,.05),(x,y-.70,.725+dz),cloth8('#ffffff','cotton'),None,bev=.02)
def bedroom2(moon=1,lampk=1,dz=0):
    """two beds: his (blue) on the left, the other one (red, never slept in) on the right"""
    S=type('S',(),{})();wall9('#46608a',y=1.4,w=8,wains='#7a4c2e',fl='#8a5834');world('#1c2650','#2a2f5a',.55);grade(hd=0,bloom=.13,ev=1.12,sat=1.05,warm=.8);bed(-1.18,1.33,'#3f62b8');bed(1.18,1.33,'#b8403c',neat=1,dz=dz);dk=plankmat('#7a4c2e','#3e2414',w=.30,axis=2)
    box((.92,.10,1.12),(0,1.32,2.05),dk,None,bev=.03);S.win=box((.76,.06,.96),(0,1.27,2.05),pbr('win13','#1a2a5a',.08,Coat_Weight=1,Emission_Color='#5a86d8',Emission_Strength=.75),None,bev=0);box((.05,.07,.96),(0,1.24,2.05),dk,None,bev=.01);box((.76,.07,.05),(0,1.24,2.05),dk,None,bev=.01)
    box((.50,.42,.56),(0,1.10,.28),dk,None,bev=.03);cyl(.07,.09,.06,(0,1.08,.56),pbr('lmpb','#c88a4a',.4),None,seg=20);cyl(.018,.018,.20,(0,1.08,.62),GD(),None,seg=10);S.sh=nov(cyl(.17,.11,.20,(0,1.08,.78),pbr('shade13','#ffdca0',.8,Emission_Color='#ffb850',Emission_Strength=2.4*lampk).copy(),None,seg=28,bev=.01));S.l=light('POINT',(0,.92,.98),34*lampk,'#ffb45a',.12);S.l2=light('AREA',(-1.8,-2.2,2.8),80*lampk,'#ffcf98',1.4,look=(.2,.6,.8));S.mn=light('AREA',(.8,-3.2,3.4),44*moon,'#90b0ff',1.6,look=(0,.8,.6))
    rug=uvloft(rings([.0,.02,.03],[1.25,1.25,1.2],[.72,.72,.68],60,2.4),cloth8('#8a5a4a','knit',2),None);rug.location=(0,-.75,0);return S
def loafmesh(i=0):
    k=('LOAF',i)
    if k in _C:return _C[k]
    m=pbr('crust%d'%i,['#c8843c','#b06a2a','#d89a50'][i%3],.62,Coat_Weight=.12).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],s.inputs[0]);M=NM(N,L);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=22;n.inputs['Detail'].default_value=5;L.new(tc.outputs['Object'],n.inputs['Vector']);cut=M('MULTIPLY',M('SUBTRACT',M('SINE',M('MULTIPLY',M('ADD',s.outputs[0],M('MULTIPLY',s.outputs[1],.6)),46.0)),.70),3.0,cl=1);mix=N.new('ShaderNodeMixRGB');L.new(M('MULTIPLY',cut,M('MULTIPLY',s.outputs[2],12.0,cl=1)),mix.inputs[0]);mix.inputs[1].default_value=(*lin(['#b8742e','#9c5a22','#c8883e'][i%3]),1);mix.inputs[2].default_value=(*lin('#f6dcae'),1);hs=N.new('ShaderNodeHueSaturation');L.new(mix.outputs[0],hs.inputs['Color']);L.new(M('ADD',M('MULTIPLY',n.outputs['Fac'],.8),.6),hs.inputs['Value']);L.new(hs.outputs[0],I['Base Color']);o=ball(.15,(0,0,0),m,None,seg=26,scale=(1.55,.85,.72));o.hide_render=True;_C[k]=o;return o
def loaf(i,p,rot=0,s=1.0):o=dup(loafmesh(i%3),p,rot,s);return o
def kitchen(morning=0,chairs3=1):
    """room10 with a round table: Milo left, grandpa behind, the third chair on the right"""
    S=room10(door=0,fire=1,k=.9 if not morning else .35);S.T=(-.05,1.15);table9(S.T[0],S.T[1],1.7,.92,.72)
    if chairs3:S.c1=chair(0,(-1.22,1.10,0),pi/2,1.0);S.c2=chair(5,(-.05,2.02,0),pi,1.0);S.c3=chair(1,(1.12,1.10,0),-pi/2,1.0)
    if morning:
        world('#c8dcff','#fff0dc',.85);grade(hd=0,bloom=.13,ev=.86,sat=1.05,warm=1.0);S.win.data.materials.clear();S.win.data.materials.append(glow('#fff2d0',3.2,'mwin'));light('AREA',(-2.0,-2.4,3.2),160,'#fff0d8',2.2,look=(0,1.4,.8));light('AREA',(2.6,.2,2.8),120,'#ffd9a0',.9,look=(-.2,1.4,.8))
    else:S.win.data.materials.clear();S.win.data.materials.append(pbr('win10n','#1a3a6a',.08,Coat_Weight=1,Emission_Color='#4a76c8',Emission_Strength=.6))
    return S
def classroom(rows=8,cols=5):
    S=type('S',(),{})();wall9('#7a9a86',y=9.6,w=9,wains='#9a6238',fl='#a87246');world('#ffe8cc','#fff4e0',.62);grade(hd=0,bloom=.12,ev=.95,sat=1.06,warm=.9);box((9,.1,4.6),(0,-6.9,2.2),plaster('#7a9a86'),None,bev=0)
    box((8.2,9,.08),(0,-3.6,-.041),plankmat('#a87246','#54301a',w=.24,axis=0,gl=1),None,bev=0)
    for q in(-1,1):box((.1,17,4.6),(q*4.0,1.5,2.2),plaster('#8aa892'),None,bev=0)
    for j in range(5):
        y=-3.5+3.0*j;box((.10,1.7,1.7),(-3.94,y,2.1),pbr('wfr','#f4ecdc',.5),None,bev=.03);box((.06,1.46,1.46),(-3.88,y,2.1),glow('#fff0c8',2.4,'cwin'),None,bev=0);box((.08,.06,1.46),(-3.85,y,2.1),pbr('wfr','#f4ecdc',.5),None,bev=.01);light('AREA',(-3.5,y,2.4),120,'#fff0cc',1.3,look=(1.5,y+.4,.5))
    box((9,18,.1),(0,1.5,4.3),plaster('#d8d0bc'),None,bev=0)
    S.seat={}
    for r in range(rows):
        for c in range(cols):x=(c-(cols-1)/2)*1.36;y=-2.6+1.30*r;dup(deskmesh(),(x,y,0));chair([0,3][(r+c)%2]*1,(x,y+.52,0),0,1.0);S.seat[(r,c)]=(x,y+.50)
    return S
def carving():
    """the underside of a bed board, with scratched words"""
    S=type('S',(),{})();world('#2a2434','#3a2c30',.40);grade(hd=0,bloom=.13,ev=1.10,sat=1.04,warm=1.0);m=plankmat('#8a5630','#3e2210',w=.42,axis=2,gl=0);S.bk=box((3.6,.12,2.2),(0,.06,0),m,None,bev=.01);[box((3.6,.02,.012),(0,-.004,z),pbr('gapd','#120a06',.9),None,bev=0) for z in(-.42,-.09,.215,.52)];r=random.Random(4);raw=pbr('raww','#f0c890',.7,Emission_Color='#ffca80',Emission_Strength=.10).copy();S.raw=raw;dk=pbr('scrd','#2a140a',.9);S.L=[]
    def wr(tx,size,x0,z0,dz=.0):
        from PIL import ImageFont;f=ImageFont.truetype('/home/claude/kit/fredoka.ttf',200);x=x0
        for ch in tx:
            w_=f.getlength(ch)/200*size*1.06
            if ch!=' ':
                zz=z0+r.uniform(-.018,.018);ro=r.uniform(-.10,.10);a=text(ch,size,(x+w_/2+.008,-.004,zz-.010),dk,None,ext=.002);b=text(ch,size,(x+w_/2,-.006,zz),raw,None,ext=.003)
                for o in(a,b):o.rotation_euler=(pi/2,ro,0)
                S.L.append((x+w_/2,[a,b]))
            x+=w_
    wr('MILO',.22,-.33,.32);wr('SNORES',.205,-.40,.07);wr('love, June',.145,-.33,-.24);return S
# ---------------------------------------------------------------- people
def june8():
    p=HD('june',skin='#e6a878',top='#2f8f8a',cuff='#1f6a68',pants='#4a3a5c',pantk='cotton',shoe='#f2ead8',s=.84,brow='#17161f',lash=1,freck=1,wid=.92);cap8(p,'#121119');nose8(p,'#dd9a68',.024);w,d,h=p.W/2,p.D/2,p.H/2;r=random.Random(4);g=[]
    for k,y in enumerate(np.linspace(-d*.80,d*.92,7)):          # from the parting to both sides
        for q in(-1,1):
            for i in range(5):x0=-w*.30+q*.012;x1=q*w*(1.02+.02*i);u=(i+1)/5;g.append(([(x0,y,h*1.19),(x0+(x1-x0)*.55*u,y+.01,h*1.25-.03*u),(x0+(x1-x0)*(.45+.55*u),y+.02,h*(1.16-.22*u*u)),(x1 if u>.7 else x0+(x1-x0)*(.62+.38*u),y+.03,h*(1.06-.55*u*u))],.044,1 if r.random()<.3 else 0))
    for q in(-1,1):                                             # the long sides, behind the cheeks
        for j in range(11):y=-d*.62+j*d*.165;l=-h*(1.75+.25*math.sin(j*1.9));o_=1.10+.05*(j%2);g.append(([(q*w*.90,y,h*1.10),(q*w*o_,y+.01,h*.55),(q*w*(o_+.05),y+.03,-h*.35),(q*w*(o_-.02+.05*math.sin(j)),y+.05,l)],.046,1 if j%4==1 else 0))
    for i in range(13):x=-w*1.0+i*w*.167;g.append(([(x*.9,d*.80,h*1.12),(x,d*1.17,h*.55),(x*1.02,d*1.24,-h*.45),(x*1.0,d*1.18,-h*(1.85+.2*math.sin(i*2.3)))],.052,1 if i%4==2 else 0))
    for q,n_ in((-1,4),(1,7)):                                  # fringe swept from the parting
        for i in range(n_):u=(i+1)/n_;x1=-w*.30+q*u*(w*.62 if q<0 else w*1.22);g.append(([(-w*.30,-d*.62,h*1.20),(-w*.30+(x1+w*.30)*.35,-d*1.08,h*1.14),(-w*.30+(x1+w*.30)*.75,-d*1.16,h*(.98-.10*u)),(x1,-d*1.10,h*(.74-.34*u))],.036,2 if (q>0 and i==1) else 0))
    x=clothespin(p.hc,(p.W*.36,-p.D/2-.062,p.H*.40),.62);x.rotation_euler=(0,.95+pi,-.10)
    p.groom(g,'#15131b',n=230,c2='#2a2536',wt='#f4f2f0');return _ex(p)
def barearm(p,i=1):
    """the sleeve is gone: skin, a frayed edge and one long thread"""
    q,a_,u,e=p.arms[i];r=.092
    for g in(u,e):
        for o in list(g.children):
            if o.type in('MESH','CURVES'):o.hide_render=True;o.name='nomask_off'
    z,a=smoothz([(.050,r*.25),(.035,r*.62),(0,r*.78),(-.10,r*.76),(-.19,r*.68),(-.235,r*.66),(-.262,r*.35)],22);uvloft(rings(z,a,a,30,2.1),p.sk,u,name='bare');z,a=smoothz([(.045,r*.38),(.028,r*.66),(-.05,r*.70),(-.12,r*.62),(-.20,r*.50)],18);uvloft(rings(z,a,a,28,2.1),p.sk,e,name='bare')
    z,a,b=smoothz([(.066,.02,.02),(.056,r*.72,r*.76),(.030,r*.98,r*1.02),(-.005,r*1.02,r*1.06),(-.022,r*.92,r*.94)],14);uvloft(rings(z,a,b,40,2.2,fold=lambda t,z:.05*np.sin(9*t)*(z<.01)),p.tp,u,name='stub');g=np.random.default_rng(3);S_=[]
    for k in range(34):t=6.283*k/34;x,y=math.cos(t)*r*.93,math.sin(t)*r*.95;l=g.uniform(.02,.075);S_.append([(x,y,-.012),(x*1.05,y*1.05,-.02-l*.4),(x*1.02+g.normal()*.01,y*1.02+g.normal()*.01,-.02-l*.8),(x+g.normal()*.014,y+g.normal()*.014,-.02-l)])
    o=curves(np.array(S_),np.array([.0050,.0048,.0045,.0035]),pbr('yarn13','#f0ae1c',.9,Sheen_Weight=.5),u,'fray');u_=np.linspace(0,1,60);P_=np.stack([.05*np.sin(u_*17)*u_+q*r*.9,.045*np.cos(u_*15)*u_-.02,-.02-.42*u_],1);p.thr=tube(P_,.0060,7,pbr('yarn13','#f0ae1c',.9,Sheen_Weight=.5),u,name='thr');return p
class Window:
    """a town wall with an open window and shutters; the person stands behind it at y=.55"""
    def __init__(s,c='#c89a7a'):
        pl=plaster(c);a,b,z0=1.25,1.35,1.05;[box(q,l,pl,None,bev=0) for q,l in(((3,.3,6),(-a/2-1.5,.15,1.6)),((3,.3,6),(a/2+1.5,.15,1.6)),((a,.3,3),(0,.15,z0-1.5)),((a,.3,3),(0,.15,z0+b+1.5)))];t=pbr('trimw','#f4ead4',.5);[box((.12,.12,b+.2),(q*(a/2+.04),-.02,z0+b/2),t,None,bev=.02) for q in(-1,1)];box((a+.4,.14,.14),(0,-.03,z0+b+.06),t,None,bev=.02);box((a+.4,.36,.10),(0,-.10,z0-.03),t,None,bev=.02);s.sh=[]
        for q in(-1,1):g=empty(None,(q*(a/2+.02),-.08,z0));m=pbr('shut13','#2f6a78',.55,Coat_Weight=.3);box((a/2,.05,b),(-q*a/4,0,b/2),m,g,bev=.015);[box((a/2*.78,.06,.05),(-q*a/4,-.015,.14+.115*k),pbr('shut14','#24525e',.55),g,bev=.01) for k in range(10)];s.sh.append((q,g))
        box((3,.1,3),(0,2.6,1.6),plaster('#d8a860'),None,bev=0);s.l=light('POINT',(.5,1.6,2.3),70,'#ffc070',.25);[ball(.10,(x,-.13,z0+.10),pbr('pot','#b85a34',.6),None,seg=14,scale=(1,.8,.9)) for x in(-.42,.42)]
        for x in(-.42,.42):[ball(.055,(x+.07*math.cos(k*1.3),-.15+.05*math.sin(k*2.1),z0+.23+.04*(k%3)),pbr('flw%d'%(k%2),['#e85a6a','#ffd25a'][k%2],.6),None,seg=10) for k in range(7)]
    def __call__(s,u):
        """u: 1 open, 0 shut"""
        for q,g in s.sh:g.rotation_euler=(0,0,-q*2.75*u)
