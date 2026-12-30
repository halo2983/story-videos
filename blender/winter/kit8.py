"""Episode 6 cast and props in HD: dog, townspeople, the thing above the clouds, hooks, rod, water"""
from env8 import *
SHOTS.clear()
BASE['Lf']=.30;BASE['Rf']=.30
def hh(t,k=1.0,s=0):return V((math.sin(t*1.7+s)*.012+math.sin(t*3.9+s*2)*.005,0,math.cos(t*1.3+s)*.010+math.sin(t*4.7+s)*.004))*k
def back(u,k=1.9):u=min(1,max(0,u))-1;return u*u*((k+1)*u+k)+1
def seg(t,a,b):return min(1,max(0,(t-a)/(b-a+1e-9)))
def L3(a,b,u):return V(a)+(V(b)-V(a))*u
# ---------------------------------------------------------------- hair styles as strand guides
def capguides(W,D_,H,style='short',seed=1):
    w,d,h=W/2,D_/2,H/2;r=random.Random(seed);G=[]
    def L(P_,rr):G.append((P_,rr,0))
    n=9
    if style in('short','bun','long'):
        for k,y in enumerate(np.linspace(-d*.86,d*.9,6)):
            for i in range(n):
                u=(i/(n-1))*2-1;x=u*w*.95;s=1 if u>=-.25 else -1;z=h*(1.10-.10*u*u);L([(x,y,z-.02),(x+s*.05,y-.03,z+.055),(x+s*.12,y-.02,z+.035),(x+s*.17,y,z-.05-.10*abs(u))],.046)
        for q in(-1,1):
            for j in range(6):y=-d*.72+j*d*.34;dn=.05 if style!='long' else -h*1.9;L([(q*w*.94,y,h*1.05),(q*w*1.12,y,h*.65),(q*w*1.13,y+.02,h*.25),(q*w*1.07,y+.03,dn)],.040)
        for i in range(9):x=-w*.92+i*w*.23;L([(x,d*.9,h*1.05),(x,d*1.17,h*.6),(x,d*1.20,h*.0),(x*1.0,d*1.13,-h*(.45 if style!='long' else 1.9))],.045)
        if style!='bun':
            for i in range(9):x=-w*.90+i*w*.225;L([(x+.05,-d*.6,h*1.16),(x+.02,-d*1.05,h*1.12),(x-.01,-d*1.14,h*.86),(x-.04,-d*1.10,h*.62)],.036)
        if style=='bun':
            for i in range(26):a=i*2.4;b=r.uniform(-1,1);c=V((math.cos(a)*.10,d*.55+math.sin(a)*.10*b,h*1.36+b*.08));L([tuple(c),tuple(c+V((math.sin(a)*.09,.02,.05))),tuple(c+V((-math.cos(a)*.07,.03,.07))),tuple(c+V((-math.sin(a)*.08,.0,.0)))],.030)
    if style=='ring':                                        # a bald old man's side hair
        for q in(-1,1):
            for j in range(6):y=-d*.55+j*d*.32;L([(q*w*.98,y,h*.42),(q*w*1.12,y+.01,h*.30),(q*w*1.16,y+.04,h*.05),(q*w*1.13,y+.07,-h*.18)],.034)
        for i in range(8):x=-w*.9+i*w*.26;L([(x,d*1.0,h*.42),(x,d*1.14,h*.25),(x,d*1.17,h*0),(x,d*1.12,-h*.25)],.036)
    return G
def beard(W,D_,H,l=.20):
    w,d,h=W/2,D_/2,H/2;G=[]
    for k,(z,f) in enumerate(((-.38,.6),(-.62,.85),(-.86,1.0))):
        for i in range(8):u=i/7*2-1;x=u*w*(.88-.1*k);G.append(([(x,-d*(1.0 if abs(u)<.9 else .8),h*z+.03*abs(u)),(x,-d*1.13,h*z-.02),(x*.92,-d*1.16-.02,h*z-l*.5*f),(x*.80,-d*1.08-.02,h*z-l*f*(1.15-.5*u*u))],.034,0))
    for q in(-1,1):
        for i in range(3):G.append(([(q*.02,-d*1.02,-h*.14),(q*.07,-d*1.14,-h*.13),(q*.12,-d*1.12,-h*.20),(q*(.17+.02*i),-d*1.05,-h*.30)],.020,0))
    return G
def _ex(p):
    def ex(p_,P_,t):
        for h_,n in zip(p.hands,'LR'):h_(P_.get(n+'f',.30))
        p.blow(t)
    p.extra=ex;return p
def cap8(p,c):uvloft(np.array([np.stack([np.sign(np.cos(t))*abs(np.cos(t))**.45*p.W/2*1.04*q,np.sign(np.sin(t))*abs(np.sin(t))**.45*p.D/2*1.03*q+.01,np.full(48,z)],1) for t in[np.linspace(0,2*np.pi,48,endpoint=False)] for z,q in((p.H*.27,1),(p.H*.42,1.02),(p.H*.52,.95),(p.H*.57,.6),(p.H*.575,.2))]),pbr('scalp',c,.7),p.hc,name='scalp')
def nose8(p,c,r=.026):ball(r,(0,-p.D/2-.004,-.05),skin8(c),p.hc,seg=20,scale=(1.1,.8,.95))
def baker8():
    p=HD('baker',skin='#a8683e',top='#f6f1e6',cuff='#e8dcc4',topk='cotton',pants='#8a94a8',pantk='cotton',shoe='#3a2a24',wid=1.28,s=.88,brow='#2a1812',fz=0,build=1.02);cap8(p,'#23140e');nose8(p,'#96582f',.034);w=cloth8('#ffffff','cotton');g=empty(p.hc,(0,.0,p.H*.50))
    uvloft(rings([0,.02,.10,.13],[p.W*.50,p.W*.52,p.W*.51,p.W*.47],[p.D*.52,p.D*.54,p.D*.53,p.D*.48],56,3.0),w,g,name='band');z,a=smoothz([(.10,.20),(.14,.30),(.24,.345),(.34,.30),(.39,.16),(.40,.02)],18);uvloft(rings(z,a,a*.92,64,2.1,fold=lambda t,z:.05*np.sin(9*t)*np.exp(-((z-.22)/.10)**2)),w,g,name='puff')
    ap=cloth8('#d8584a','cotton');n=14;U=np.linspace(-1,1,n);Z=np.linspace(-.26,p.tor*.66,16);v=[(u*p.tw*.40,-(p.td/2*(1.10-.16*abs(u)**2.4))-.012-.05*max(0,-z)*.6,z) for z in Z for u in U];meshobj(v,gridfaces(16,n,closed=False,cap=False),ap,p.bod);p.groom([(q[0],q[1]*1.1,0) for q in beard(p.W,p.D,p.H)[24:]],'#2a1812',n=260);return _ex(p)
def teacher8():
    p=HD('teach',skin='#f2c6a4',top='#7a4aa8',cuff='#5a3288',pants='#4a3a5c',pantk='cotton',shoe='#2a2030',s=.86,brow='#7a3a1c',lash=1,wid=.92);cap8(p,'#5c2a14');nose8(p,'#e8b08a',.022);p.groom(capguides(p.W,p.D,p.H,'bun',2),'#8a3e1c',n=200);gm=pbr('frame','#e8b84a',.25,Metallic=.9)
    for q in(-1,1):torus(.075,.0075,(q*p.face.x,-p.D/2-.030,p.face.z),gm,p.hc,rot=(pi/2,0,0),n=36,k=8)
    cyl(.0065,.0065,.075,(-.037,-p.D/2-.034,p.face.z+.01),gm,p.hc,seg=8,rot=(0,pi/2,0));return _ex(p)
def oldman8():
    p=HD('old',skin='#e8b48e',top='#f2c22a',cuff='#d8a41a',topk='leather',pants='#3c5648',pantk='denim',shoe='#4a5c3a',s=.86,brow='#f2f0ea',bw=.016,wid=1.08,fz=0);nose8(p,'#e08a6a',.040);p.groom(capguides(p.W,p.D,p.H,'ring',3)+beard(p.W,p.D,p.H,.26),'#f0eee8',n=230);m=cloth8('#f2c22a','leather');g=empty(p.hc,(0,.02,p.H*.40));g.rotation_euler=(-.10,0,0);z,a=smoothz([(-.055,.440),(-.050,.455),(-.01,.345),(.02,.285),(.10,.27),(.20,.215),(.235,.12),(.24,.01)],22);uvloft(rings(z,a,a*.95,56,2.3),m,g,name='hat');return _ex(p)
FK=[dict(skin='#f0c09a',hair='#3a2418',top='#3a8a8c',cuff='#2a6a6c',pants='#4a4038',st='short'),dict(skin='#8a5634',hair='#17110f',top='#d8604a',cuff='#b04434',pants='#3a4468',st='short'),dict(skin='#f4cfae',hair='#d8a04a',top='#e88aa8',cuff='#c8688a',pants='#4a5a7c',st='long',lash=1),dict(skin='#c88a5c',hair='#2a1a14',top='#6a8a3c',cuff='#4e6a2a',pants='#5a4632',st='long',lash=1),dict(skin='#f0c6a0',hair='#c04a24',top='#4a62b0',cuff='#36498a',pants='#4a4a52',st='short')]
def folk8(i=0,s=None,fz=.6):
    c=dict(FK[i%5]);st=c.pop('st');h=c.pop('hair');p=HD('folk%d'%i,s=s or [.90,.92,.84,.86,.74][i%5],brow=h,fz=fz,wid=[1,1.08,.92,.95,.98][i%5],**c);cap8(p,h);nose8(p,c['skin'],.024);p.groom(capguides(p.W,p.D,p.H,st,i+3),h,n=170);return _ex(p)
def furball(o,c1,c2,n,l,r=.0011,seed=0,droop=.6,par=None,flow=(0,1,-.25)):
    """long soft fur that lies along flow"""
    me=o.data;n=int(n*max(.12,HQ['fuzz']));v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);nn=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('normal',nn);nn=nn.reshape(-1,3);me.calc_loop_triangles();T_=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',T_);T_=T_.reshape(-1,3);A,B_,C=v[T_[:,0]],v[T_[:,1]],v[T_[:,2]];ar=np.linalg.norm(np.cross(B_-A,C-A),axis=1);g=np.random.default_rng(seed);i=g.choice(len(T_),n,p=ar/ar.sum());a=g.random((n,2));a=np.where(a.sum(1,keepdims=True)>1,1-a,a);p=A[i]+(B_-A)[i]*a[:,:1]+(C-A)[i]*a[:,1:];no=nn[T_[i,0]];f=np.array(flow,float)+g.normal(size=(n,3))*.30;f-=no*(f*no).sum(1,keepdims=True);f/=np.linalg.norm(f,axis=1,keepdims=True)+1e-9;L_=l*g.uniform(.6,1.25,(n,1));u=np.linspace(0,1,5);P_=np.stack([p+no*L_*(q*(1-droop*q*.8))+f*L_*droop*q**1.3 for q in u],1);return curves(P_,r*max(1,.5/max(.12,HQ['fuzz'])**.5)*np.array([1,1,.9,.65,.15]),leafmat(c1,c2,'fur',.06),o.parent if par is None else par,'fur')
def dog8(s=1.0,collar=1):
    """Biscuit: a small round dog with real fur"""
    g=empty();g.scale=(s,)*3;b=pbr('dogs','#a8642c',.9);wt=pbr('dogw','#fff0d8',.9);k=pbr('dogk','#17100e',.18,Coat_Weight=1.0);F1,F2=('#a85c22','#e8a452');W1,W2=('#f0dcc0','#fffaf0')
    def lof(K,m,par,e=2.1,n=18,k_=28,ax='y'):
        z,a,c,cy=smoothz(K,n);R_=rings(z,a,c,k_,e);R_[...,1]+=cy[:,None];
        if ax=='y':R_=np.stack([R_[...,0],R_[...,2],R_[...,1]],2)[::-1]
        return uvloft(R_,m,par)
    bd=empty(g,(0,0,.40));o=lof([(-.33,.03,.03,.02),(-.30,.12,.13,.02),(-.16,.175,.185,.0),(.05,.17,.17,.0),(.24,.165,.17,.01),(.33,.11,.12,.02),(.37,.02,.03,.03)],b,bd);furball(o,F1,F2,15000,.075,seed=1,par=bd);L=[]
    for q in(-1,1):
        for y in(-.19,.22):
            l=empty(bd,(q*.095,y,-.06));o=lof([(.03,.07,.08,0),(-.10,.062,.07,0),(-.24,.045,.05,0),(-.30,.050,.066,-.015),(-.335,.03,.05,-.015)],b,l,ax='z');furball(o,F1,F2,2600,.040,seed=2,par=l,flow=(0,.1,-1));L.append((q,y,l))
    h=empty(bd,(0,-.34,.24));o=uvloft(rings(*smoothz([(-.19,.03,.03),(-.16,.13,.13),(-.04,.205,.19),(.08,.20,.185),(.17,.12,.11),(.20,.02,.02)],20),40,2.3),b,h);furball(o,F1,F2,13000,.042,seed=3,par=h,flow=(0,1.2,.5));sn=lof([(-.30,.03,.025,-.07),(-.28,.075,.055,-.07),(-.19,.10,.075,-.07),(-.08,.115,.09,-.07)],wt,h);furball(sn,W1,W2,5200,.030,seed=4,par=h,flow=(0,1,-.4));ball(.036,(0,-.305,-.035),k,h,seg=20,scale=(1.25,.8,.95));j=empty(h,(0,-.10,-.115));jw=lof([(-.16,.02,.015,-.01),(-.13,.055,.025,-.01),(.0,.075,.03,-.01)],wt,j);furball(jw,W1,W2,1200,.02,seed=5,par=j);tg=box((.055,.15,.014),(0,-.085,.022),pbr('tongue','#ff6a80',.35,Subsurface_Weight=.2),j,bev=.006);E=[]
    for q in(-1,1):
        ball(.042,(q*.090,-.205,.045),k,h,seg=22,scale=(1,.62,1.15));nov(ball(.0115,(q*.090+.012,-.229,.062),glow('#ffffff',2),h,seg=8));r_=empty(h,(q*.165,.015,.13));o=uvloft(rings(*smoothz([(.02,.03,.05),(-.04,.035,.085),(-.14,.030,.085),(-.22,.020,.05),(-.245,.006,.01)],14),24,2.1),pbr('dogear','#7a3e18',.9),r_);furball(o,'#6a3010','#a85a24',3000,.045,seed=6,par=r_,flow=(0,.1,-1));E.append((q,r_))
    t_=empty(bd,(0,.32,.08));P_=np.array(crom([(0,0,0),(0,.10,.09),(0,.13,.22),(0,.06,.32)],14));o=meshobj(tube_v(P_,np.linspace(.042,.016,14),12),gridfaces(14,12),b,t_);furball(o,F2,'#ffe0b0',3600,.085,seed=7,par=t_,flow=(0,.4,1))
    if collar:torus(.140,.020,(0,-.27,.10),pbr('collar','#e8303a',.45),bd,rot=(.62,0,0),n=40,k=10);ball(.035,(0,-.405,.0),GD(),bd,seg=16,scale=(1,.35,1))
    def f(pos=(0,0,0),yaw=0,t=0,hx=0,hy=0,hr=0,jaw=0,wag=1,run=0,pitch=0,roll=0,ear=0,sit=0):
        g.location=pos;g.rotation_euler=(pitch,roll,yaw);bd.rotation_euler=(sit*.55,0,0);h.rotation_euler=(hx-sit*.45,hr,hy);j.rotation_euler=(jaw,0,0);t_.rotation_euler=(0,0,wag*.7*math.sin(t*17))
        for q,e in E:e.rotation_euler=(ear*.4,q*(-.18-ear*1.2),0)
        for i,(q,y,l) in enumerate(L):l.rotation_euler=(run*.9*math.sin(t*19+(0 if (q>0)==(y>0) else pi))-(sit*1.1 if y>0 else sit*.5),0,0)
    f.g=g;f.h=h;f.bd=bd;return f
# ---------------------------------------------------------------- the thing above the clouds
def deepskin():
    k='deepskin'
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new(k);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],s.inputs[0]);r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=-1.6;r.inputs['From Max'].default_value=.4;L.new(s.outputs[2],r.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=7;L.new(tc.outputs['Object'],n.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');L.new(r.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;e[0].color=(*lin('#8a86b8'),1);e[1].color=(*lin('#1a2258'),1);x=e.new(.5);x.color=(*lin('#34408c'),1);mx=N.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.75;L.new(cr.outputs[0],mx.inputs[1]);c2=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],c2.inputs[0]);c2.color_ramp.elements[0].position=.32;c2.color_ramp.elements[0].color=(.35,.35,.45,1);c2.color_ramp.elements[1].position=.7;L.new(c2.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],I['Base Color']);I['Roughness'].default_value=.38;I['Coat Weight'].default_value=.8;I['Coat Roughness'].default_value=.12
    v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=7.5;L.new(tc.outputs['Object'],v.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=.05;L.new(v.outputs['Distance'],b.inputs['Height']);b2=N.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.6;b2.inputs['Distance'].default_value=.25;L.new(n.outputs['Fac'],b2.inputs['Height']);L.new(b2.outputs[0],b.inputs['Normal']);L.new(b.outputs[0],I['Normal'])
    st=N.new('ShaderNodeTexVoronoi');st.inputs['Scale'].default_value=2.6;L.new(tc.outputs['Object'],st.inputs['Vector']);q=N.new('ShaderNodeMapRange');q.inputs['From Min'].default_value=.085;q.inputs['From Max'].default_value=.03;L.new(st.outputs['Distance'],q.inputs[0]);w_=N.new('ShaderNodeMath');w_.operation='MULTIPLY';w_.inputs[1].default_value=3.5;L.new(q.outputs[0],w_.inputs[0]);I['Emission Color'].default_value=(*lin('#9ae8ff'),1);L.new(w_.outputs[0],I['Emission Strength']);m.cycles.emission_sampling='NONE';MATS[k]=m;return m
def hook8(par=None,r=.10,R0=.8,k=1.0):
    """a golden fish hook, eye at the top (0,0,0), hanging down"""
    g=empty(par);g.scale=(k,)*3;a=np.linspace(0,pi*1.12,18);P_=[(0,0,0),(0,0,-.6),(0,0,-1.4),(0,0,-2.0)]+[(R0*(1-math.cos(x)),0,-2.0-R0*math.sin(x)) for x in a[1:]];q=np.array(crom(P_,60));rr=np.full(60,r);rr[-14:]=r*np.linspace(1,.12,14);m=pbr('hookg','#ffc452',.16,Metallic=1.0,Emission_Color='#ff9a20',Emission_Strength=.10);meshobj(tube_v(q,rr,16),gridfaces(60,16),m,g);torus(r*1.5,r*.55,(0,0,r*1.4),m,g,rot=(pi/2,0,0),n=28,k=10);e=V(tuple(q[-1]));ba=meshobj(tube_v(np.array([e+V((0,0,-r*.6)),e+V((-r*1.2,0,-r*2.4)),e+V((-r*2.6,0,-r*4.4))]),np.array([r*.55,r*.45,.004]),8),gridfaces(3,8),m,g);return g
def rope8(n=2,r=.03,c='#fff0c8',em=.5):
    o=curves(np.zeros((1,24,3)),np.full(24,r),pbr('line',c,.5,Emission_Color=c,Emission_Strength=em),None,'line');return o
def setline(o,a,b,sag=0,wob=0,t=0):u=np.linspace(0,1,24)[:,None];P_=np.array(a)[None]*(1-u)+np.array(b)[None]*u;P_[:,2]-=(sag*4*u*(1-u))[:,0];P_[:,0]+=(wob*np.sin(u[:,0]*22+t*60)*np.sin(pi*u[:,0]));setc(o,P_[None])
class Deep:
    """an old angler as long as a street. Mouth towards -y"""
    def __init__(s,k=3.2,hooks=1):
        s.k=k;s.root=empty();s.root.scale=(k,)*3;s.rot=empty(s.root);m=deepskin();n=64
        y,rx,rt,rb=smoothz([(.35,1.55,1.38,1.50),(1.2,1.62,1.45,1.55),(2.6,1.35,1.25,1.25),(4.4,.85,.85,.80),(6.2,.42,.48,.42),(7.6,.14,.24,.22)],60);t=np.linspace(0,2*np.pi,n,endpoint=False);R_=[]
        for a,b,c,d in zip(y,rx,rt,rb):R_.append(np.stack([np.cos(t)*b,np.full(n,a),np.where(np.sin(t)>0,np.sin(t)*c,np.sin(t)*d)],1))
        s.B0=np.array(R_)[::-1];s.body=uvloft(s.B0,m,s.rot,name='deep');s.v0=s.B0.reshape(-1,3).copy()
        def jawrings(K,up):
            y,rx,rz=smoothz(K,34);o=[]
            for a,b,c in zip(y,rx,rz):
                th=np.linspace(0,np.pi,40);x=np.cos(th)*b;z=np.sin(th)**.8*c;x2=np.linspace(-b*.93,b*.93,24)[1:-1];z2=.16*c*np.cos(x2/b*pi/2);o.append(np.concatenate([np.stack([x,np.full(40,a),z*(1 if up else -1)],1),np.stack([x2,np.full(22,a),z2*(1 if up else -1)],1)]))
            return np.array(o)
        KU=[(.55,1.60,1.40),(-.3,1.66,1.42),(-1.2,1.52,1.20),(-2.0,1.16,.82),(-2.5,.70,.42),(-2.68,.20,.12)];KL=[(.55,1.62,1.46),(-.3,1.72,1.34),(-1.2,1.64,1.02),(-2.1,1.32,.66),(-2.7,.84,.36),(-2.92,.24,.12)]
        s.up=empty(s.rot,(0,.35,.02));o=uvloft(jawrings([(a-.35,b,c) for a,b,c in KU],1),m,s.up,name='upper');s.lo=empty(s.rot,(0,.35,-.02));o=uvloft(jawrings([(a-.35,b,c) for a,b,c in KL],0),m,s.lo,name='lower')
        mo=pbr('maw','#5a1238',.35,Coat_Weight=.6,Emission_Color='#ff3a5a',Emission_Strength=.10);ball(1.42,(0,.15,-.05),mo,s.rot,seg=28,scale=(1,.55,.85));tn=ball(.70,(0,-.95,-.10),pbr('dtongue','#b83a62',.3,Coat_Weight=.8,Subsurface_Weight=.1),s.lo,seg=28,scale=(1,1.7,.26))
        iv=pbr('ivory','#fff2d4',.25,Coat_Weight=.6,Subsurface_Weight=.15);r=random.Random(4)
        for par,K,up in((s.up,KU,1),(s.lo,KL,0)):
            yy,rx=smoothz([(a-.35,b) for a,b,c in K],50)
            for i in range(27):
                u=i/26;j=int(abs(2*u-1)*0+min(49,(1-abs(2*u-1))*58));q=-1 if u<.5 else 1;j=min(48,j+8);x,yv=q*rx[j]*.90,yy[j];L_=r.uniform(.22,.62)*(1.25 if i%3==0 else .8);d=-1 if up else 1;tube([V((x,yv,0)),V((x*1.02,yv-.05,d*L_*.55)),V((x*.93,yv+.02,d*L_))],np.array([.085,.060,.004])*(1.1 if i%3==0 else .8),8,iv,par)
        s.eye=[]
        for q in(-1,1):
            e=empty(s.up,(q*1.12,-1.02,.92));e.rotation_euler=(0,0,q*.55);ball(.50,(0,.06,0),m,e,seg=28,scale=(1.1,.9,1.1));nov(ball(.37,(0,-.22,0),pbr('eyeb','#fff2b8',.08,Coat_Weight=1,Emission_Color='#ffe08a',Emission_Strength=1.6),e,seg=32));p_=nov(ball(.17,(0,-.525,0),pbr('eyep','#0a0812',.05,Coat_Weight=1),e,seg=24,scale=(1,.35,1.35)));nov(ball(.045,(.08,-.60,.10),glow('#ffffff',4),e,seg=10));lid=empty(e,(0,-.20,0));l1=uvloft(np.array([[(math.cos(b)*math.cos(a)*.425,math.cos(b)*math.sin(a)*.425,math.sin(b)*.425) for a in np.linspace(0,2*pi,40,endpoint=False)] for b in np.linspace(-.02,pi/2-.03,12)]),m,lid,name='lid');s.eye.append((q,e,p_,lid,l1))
        s.st0=np.array(crom([(0,-.55,1.25),(0,-.75,2.5),(0,-2.0,3.5),(0,-3.6,3.3),(0,-4.3,2.5)],40));s.stalk=meshobj(tube_v(s.st0,np.linspace(.17,.05,40),12),gridfaces(40,12),m,s.rot);s.lan=empty(s.rot,tuple(s.st0[-1]));gl=nov(ball(.42,(0,0,-.42),glow('#ffdc7a',9),s.lan,seg=28));hz=nov(ball(.62,(0,0,-.42),mat('#ffb84a',1,em=1.4,alpha=.25),s.lan,seg=28));fr=pbr('iron','#3a2a1c',.4,Metallic=.8)
        for a in(0,pi/2):torus(.50,.030,(0,0,-.42),fr,s.lan,rot=(pi/2,0,a),n=36,k=8)
        cyl(.30,.10,.16,(0,0,.02),fr,s.lan,seg=20);s.lt=light('POINT',(0,0,0),0,'#ffc66a',.5*k)
        fm=mat('#3a4aa8',.45,em=.10,alpha=.80,var=.2,bump=.3,bs=6);rb_=pbr('ribs','#8fd8ff',.4,Emission_Color='#7fe0ff',Emission_Strength=.45);s.fin=[]
        def fan(par,pts,w0,wind):
            A_=np.array(pts,float);n_=len(A_);g_=empty(par);F_=[];v=[];m_=14
            for i in range(n_):
                for j in range(m_):u=j/(m_-1);v.append(A_[i]*u*(1-.10*(i%2)*(u>.8))+np.array(w0)*(i/(n_-1)-.5)*(1-u))
            meshobj(np.array(v),gridfaces(n_,m_,closed=False,cap=False),fm,g_)
            for i in range(0,n_,2):tube([V(tuple(A_[i]*u+np.array(w0)*(i/(n_-1)-.5)*(1-u))) for u in np.linspace(0,1,8)],np.linspace(.034,.005,8),6,rb_,g_)
            return g_
        for q in(-1,1):
            a_=[(q*(1.6+.9*math.sin(x)),.5+2.6*math.sin(x*.9),-1.2+2.6*math.cos(x)) for x in np.linspace(.3,2.3,11)];f=fan(s.rot,a_,(0,1.2,0),1);f.location=(q*1.45,1.1,-.35);s.fin.append((q,f))
        s.dor=fan(s.rot,[(0,-1.2+x*4.6,2.1*math.sin(.35+x*2.4)+.2) for x in np.linspace(0,1,13)],(0,2.6,0),1);s.dor.location=(0,1.3,1.30);s.tail=fan(s.rot,[(0,1.2+1.5*math.cos(x),2.7*math.sin(x)) for x in np.linspace(-1.25,1.25,13)],(0,0,.4),1);s.tail.location=(0,7.4,0)
        s.hk=[]
        if hooks:
            r=random.Random(2)
            for i in range(7):
                a=(i-3)/3;P0=(a*1.25,-1.6-.7*(1-a*a),-.55-.15*(1-abs(a)));L_=r.uniform(1.1,2.3);g_=empty(s.lo,P0);tube([V((0,0,0)),V((.05,0,-L_*.5)),V((0,0,-L_))],.016,6,pbr('line','#fff0c8',.5,Emission_Color='#fff0c8',Emission_Strength=.5),g_);h=hook8(g_,.05,.17,.55);h.location=(0,0,-L_);s.hk.append((g_,r.uniform(0,6)))
    def __call__(s,pos,t=0,yaw=0,pitch=0,roll=0,jaw=.2,eye=1,lid=.15,look=(0,0),sway=.35,w=5.0,flap=.35,light_=1.0,lure=0,squash=1):
        s.root.location=pos;s.root.rotation_euler=(pitch,roll,yaw);s.up.rotation_euler=(-jaw*.42,0,0);s.lo.rotation_euler=(jaw*.72,0,0);v=s.v0.copy();y=np.clip(v[:,1],0,None);f=lambda y:sway*np.sin(w*t-y*.62)*(y/7.6)**1.6*1.5;v[:,0]+=f(y);setv(s.body,v)
        for q,e,p_,ld,l1 in s.eye:p_.location=(look[0]*.14,-.525+.05*abs(look[0]),look[1]*.12);p_.scale=(eye,1,eye);ld.rotation_euler=(-1.25*(1-lid)+.55*lid,0,0)
        for q,g in s.fin:g.rotation_euler=(.2*math.sin(t*w*.6),q*flap*math.sin(t*w*.6+.6),q*.15*math.sin(t*w*.6))
        s.dor.rotation_euler=(0,.12*math.sin(t*w*.7),0);s.tail.location=(f(7.4),7.4,0);s.tail.rotation_euler=(0,0,-.6*sway*math.cos(w*t-4.6))
        sw=.25*math.sin(t*2.6)+lure;P_=s.st0.copy();u=np.linspace(0,1,40);P_[:,0]+=.9*sw*u**2;P_[:,2]+=.35*lure*u;setv(s.stalk,tube_v(P_,np.linspace(.17,.05,40),12));s.lan.location=tuple(P_[-1]);s.lan.rotation_euler=(.2*math.sin(t*3),-.5*sw,0)
        for g,p in s.hk:g.rotation_euler=(.25*math.sin(t*3+p)-jaw*.72-pitch*.8,.2*math.sin(t*2.3+p),0)
        bpy.context.view_layer.update();s.lp=s.lan.matrix_world@V((0,0,-.42));s.lt.location=s.lp+V((0,-1.2,-.3));s.lt.data.energy=2600*light_*s.k**2/10;return s
    def P(s,x):return s.rot.matrix_world@V(x)
# ---------------------------------------------------------------- the rod, water, wood
class Rod:
    def __init__(s,p,L=1.75,i=1):
        s.p=p;s.i=i;s.L=L;s.o=curves(np.zeros((1,20,3)),np.linspace(.016,.0045,20),pbr('rod','#6a3a1c',.35,Coat_Weight=.6),None,'rod');s.gr=curves(np.zeros((1,6,3)),np.full(6,.021),pbr('cork','#d8a868',.8),None,'grip');s.l=curves(np.zeros((1,40,3)),np.full(40,.0045),pbr('line','#fff0c8',.5,Emission_Color='#fff0c8',Emission_Strength=.5),None,'line');s.re=empty();m=pbr('reel','#e8b84a',.2,Metallic=1.0);cyl(.050,.050,.045,(0,0,-.022),m,s.re,seg=28);s.kn=empty(s.re,(0,0,.03));box((.085,.014,.012),(.03,0,.004),m,s.kn,bev=.004);ball(.014,(.070,0,.02),pbr('knob','#c03a2a',.4),s.kn,seg=12)
    def __call__(s,d,target=None,bend=0.,sag=.0,spin=0,wob=0,t=0,slack=None,r=1.0):
        h=V(s.p.hands[s.i].g.matrix_world@V((0,0,-.065)));d=V(d).normalized();u=np.linspace(0,1,20)[:,None];to=(V(target)-h).normalized() if target is not None else V((0,0,-1));P_=np.array(h)[None]+np.array(d)[None]*(s.L*(u*(1-.20*abs(bend)*u)))+np.array(to)[None]*(bend*s.L*.62*u**2.2);setc(s.o,P_[None]);g=np.array(h)[None]+np.array(d)[None]*np.linspace(-.20,.14,6)[:,None];setc(s.gr,g[None]);s.tip=V(tuple(P_[-1]));sd=d.cross(V((0,0,1)));sd=sd.normalized() if sd.length>.01 else V((1,0,0));s.re.location=h+d*.02-V((0,0,.055));s.re.rotation_euler=sd.to_track_quat('Z','Y').to_euler();s.kn.rotation_euler=(0,0,spin)
        if target is not None:
            v=np.linspace(0,1,40)[:,None];Q=np.array(s.tip)[None]*(1-v)+np.array(target)[None]*v;Q[:,2]-=(sag*4*v*(1-v))[:,0];Q[:,0]+=wob*np.sin(v[:,0]*40+t*70)*np.sin(pi*v[:,0]);setc(s.l,Q[None])
        return s.tip
class Splash:
    """drops thrown up from the water, with a tail of light through the shutter"""
    def __init__(s,n=160,seed=1,sz=(.02,.09),c='#e4f6ff'):
        n=int(n*(2.6 if HQ['hair']>.9 else 1.6));sz=(sz[0]*.28,sz[1]*.30);r=random.Random(seed);m=pbr('drop','#8fc8ea',.05,Coat_Weight=1.0,Emission_Color='#bfe8ff',Emission_Strength=.12);b=ball(1,(0,0,-99),m,None,seg=10);s.L=[]
        for i in range(n):o=bpy.data.objects.new('drop',b.data);COL.objects.link(o);s.L.append((o,r.uniform(*sz)*(1 if i%9 else 2.0),r.uniform(0,2*pi),r.random()**.6,r.uniform(.25,1),r.uniform(-.1,.12)))
    def __call__(s,e,pos,v=6,up=8,g=11,R0=.3,dir_=(0,0,0)):
        for o,k,a,q,u,dt in s.L:
            x=e-dt*.5
            if x<=0:o.location=(0,0,-99);o.scale=(k,)*3;continue
            z=.05+up*u*x-.5*g*x*x;f=1 if z>0 else 0;d=V(dir_);p=V(pos)+V((math.cos(a)*(R0+v*q*x),math.sin(a)*(R0+v*q*x),0))+d*x*(.5+.5*u);o.location=(p.x,p.y,pos[2]+max(-9,z) if f else -99);n_=1 if (p-sc.camera.location).length>2.6 else .22;o.scale=(k*n_,k*n_,k*1.5*n_) if f else (.001,)*3
def foam(k='foam',sc_=(2.2,2.2,.55),lo=.40,hi=.62,a=.85,top=0):
    if k in MATS:return MATS[k]
    m=pbr(k,'#d8f0ff',.25,Coat_Weight=.6,Emission_Color='#bfe6ff',Emission_Strength=.10);N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sc_;L.new(tc.outputs['Object'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.68;n.inputs['Scale'].default_value=1;L.new(mp.outputs[0],n.inputs['Vector']);q=N.new('ShaderNodeMapRange');q.inputs['From Min'].default_value=lo;q.inputs['From Max'].default_value=hi;q.inputs['To Max'].default_value=a;
    if top:sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sx.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY_ADD';mu.inputs[1].default_value=-top;L.new(sx.outputs[2],mu.inputs[0]);L.new(n.outputs['Fac'],mu.inputs[2]);L.new(mu.outputs[0],q.inputs[0])
    else:L.new(n.outputs['Fac'],q.inputs[0])
    L.new(q.outputs[0],I['Alpha']);MATS[k]=m;return m
class Crown:
    """a ragged sheet of water that stands up and falls"""
    def __init__(s,seed=1):
        g=np.random.default_rng(seed);s.n,s.k=12,96;s.k=150;q=[np.interp(np.linspace(0,1,s.k,endpoint=False),np.linspace(0,1,m_+1),np.append(x:=g.uniform(-1,1,m_),x[0])) for m_ in(7,24,75)];s.j=np.clip(.78+.22*q[0]+.20*q[1]+.16*q[2],.25,1.35);m=foam('crownf',(1.1,1.1,.26),.40,.56,.92,top=.016);s.o=meshobj(np.zeros((s.n*s.k,3)),gridfaces(s.n,s.k,cap=False),m)
    def __call__(s,e,pos,R0=1,H=3,out=2,life=1.2):
        s.o.hide_render=not 0<e<life
        if s.o.hide_render:return
        q=e/life;h=H*4*q*(1-q)*(1 if q<.5 else 1);u=np.linspace(0,1,s.n)[:,None];a=np.linspace(0,2*np.pi,s.k,endpoint=False)[None];r=R0+out*q*1.6+ (out*q*.9+.35*h)*u**1.7;z=h*u*s.j[None]*(1-.18*u);setv(s.o,np.stack([pos[0]+np.cos(a)*r*(1+.03*np.sin(a*9+u*3)),pos[1]+np.sin(a)*r,pos[2]+z],2).reshape(-1,3))
def woodmat():
    k='wood8'
    if k in MATS:return MATS[k]
    m=pbr('wood8','#8a5a34',.65);N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(3,22,22);L.new(tc.outputs['Object'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Detail'].default_value=6;n.inputs['Scale'].default_value=2;L.new(mp.outputs[0],n.inputs['Vector']);oi=N.new('ShaderNodeObjectInfo');r=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],r.inputs[0]);r.color_ramp.elements[0].position=.3;r.color_ramp.elements[0].color=(*lin('#4a2c1a'),1);r.color_ramp.elements[1].position=.72;r.color_ramp.elements[1].color=(*lin('#b07a48'),1);h=N.new('ShaderNodeHueSaturation');L.new(r.outputs[0],h.inputs['Color']);q=N.new('ShaderNodeMapRange');q.inputs['To Min'].default_value=.65;q.inputs['To Max'].default_value=1.15;L.new(oi.outputs['Random'],q.inputs[0]);L.new(q.outputs[0],h.inputs['Value']);L.new(h.outputs[0],I['Base Color']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.6;b.inputs['Distance'].default_value=.01;L.new(n.outputs['Fac'],b.inputs['Height']);L.new(b.outputs[0],I['Normal']);MATS[k]=m;return m
def pier(x=0,y0=-1.4,y1=5.2,z=.42,w=1.5,lamp=1):
    m=woodmat();r=random.Random(3)
    for i in range(int((y1-y0)/.20)):box((w+r.uniform(-.06,.06),.178,.05),(x+r.uniform(-.02,.02),y0+i*.20,z-.025+r.uniform(-.006,.006)),m,None,bev=.010,rot=(0,0,r.uniform(-.012,.012)))
    for q in(-1,1):
        box((.09,y1-y0,.10),(x+q*w*.38,(y0+y1)/2-.1,z-.10),m,None,bev=.012)
        for y in np.arange(y0+.7,y1+.1,1.55):cyl(.062,.070,z+1.55+(.34 if y>y1-1.6 or i%2 else 0),(x+q*(w/2+.02),y,-1.3),m,None,seg=16,bev=.015)
    if lamp:
        for y in(y1-.75,):
            g=empty(None,(x-w/2-.02,y,z+.62));fr=pbr('iron','#3a2a1c',.4,Metallic=.8);cyl(.075,.075,.02,(0,0,0),fr,g,seg=18);nov(ball(.058,(0,0,.085),glow('#ffcf70',7),g,seg=18,scale=(1,1,1.2)));cyl(.085,.02,.07,(0,0,.165),fr,g,seg=18);[cyl(.006,.006,.15,(math.cos(a)*.066,math.sin(a)*.066,.01),fr,g,seg=6) for a in np.arange(0,6.2,pi/2)];light('POINT',(x-w/2+.10,y-.15,z+.72),16,'#ffb45a',.06)
class Ceil:
    """a ceiling of heavy cloud; hole(x,y,r,depth) tears it open or lets it bulge"""
    def __init__(s,z=24,c='#8f8ac0',em=.05,seed=2,w=150,n=230,amp=5.5,cy=70):
        q=1-np.abs(2*fbm(n,6,seed,0,6)-1);q2=fbm(n,3,seed+3,0,3);s.z=z;x=np.linspace(-w,w,n);y=np.linspace(-w*.7,w*1.3,n);s.X,s.Y=np.meshgrid(x,y);f=np.array(q)**1.6;f=(f-f.min())/(f.max()-f.min());s.Z=z-amp*(f*.75+q2*.8)+.0;m=pbr('ceil'+c,c,1.0,Emission_Color=c,Emission_Strength=em*2.2);N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sx.inputs[0]);cr=N.new('ShaderNodeValToRGB');mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=z-amp*1.35;mr.inputs['From Max'].default_value=z-amp*.35;L.new(sx.outputs[2],mr.inputs[0]);L.new(mr.outputs[0],cr.inputs[0]);e_=cr.color_ramp.elements;e_[0].color=(*lin(c),1);e_[1].color=tuple(q*.10 for q in lin(c))+(1,);nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.22;nz.inputs['Detail'].default_value=8;nz.inputs['Roughness'].default_value=.62;L.new(tc.outputs['Object'],nz.inputs['Vector']);mm=N.new('ShaderNodeMixRGB');mm.blend_type='MULTIPLY';mm.inputs[0].default_value=.85;L.new(cr.outputs[0],mm.inputs[1]);c2=N.new('ShaderNodeValToRGB');c2.color_ramp.elements[0].position=.36;c2.color_ramp.elements[0].color=(.2,.2,.25,1);c2.color_ramp.elements[1].position=.64;c2.color_ramp.elements[1].color=(1.6,1.6,1.6,1);L.new(nz.outputs['Fac'],c2.inputs[0]);L.new(c2.outputs[0],mm.inputs[2]);L.new(mm.outputs[0],I['Emission Color']);L.new(mm.outputs[0],I['Base Color']);F_=np.array(gridfaces(n,n,closed=False,cap=False));P_=np.stack([s.X,s.Y,s.Z],2).reshape(-1,3);s.o=meshobj(P_,F_,m);s.o.visible_shadow=False;s.mk=lambda F:meshobj(P_,F,m);s.F_=F_;s.P_=P_;s.o2=None
    def __call__(s,hole=None,bulge=None):
        Z=s.Z.copy();X,Y=s.X.copy(),s.Y.copy();h_=bool(hole and hole[2]>.05)
        if s.o2 is None and hole:s.nr,s.na=90,260;s.o2=meshobj(np.zeros((s.nr*s.na,3)),gridfaces(s.nr,s.na,cap=False),s.o.data.materials[0]);s.o2.visible_shadow=False;g=np.random.default_rng(5);s.wn=[np.interp(np.linspace(0,1,s.na,endpoint=False),np.linspace(0,1,m+1),np.append(q:=g.uniform(-1,1,m),q[0])) for m in(9,31,90)]
        s.o.hide_render=h_
        if s.o2:s.o2.hide_render=not h_
        if bulge:x,y,r,d=bulge;Z-=d*np.exp(-(((X-x)**2+(Y-y)**2)/r**2))
        if h_:
            from scipy.ndimage import map_coordinates as mc
            x,y,r,up=hole;a=np.linspace(0,2*np.pi,s.na,endpoint=False)[None];u=np.linspace(0,1,s.nr)[:,None];e=1+.16*s.wn[0]+.07*s.wn[1]+.035*s.wn[2];R_=r*e[None]*(1+0*u)+ (u**2.2)*(130-r);X=x+np.cos(a)*R_;Y=y+np.sin(a)*R_;n=Z.shape[0];gx=(X-s.X[0,0])/(s.X[0,-1]-s.X[0,0])*(n-1);gy=(Y-s.Y[0,0])/(s.Y[-1,0]-s.Y[0,0])*(n-1);Z=mc(Z,[gy,gx],order=1,mode='nearest');q=np.exp(-(R_-r*e[None])/(r*.30+.5));Z=Z+q*(up*.8+1.2*s.wn[1][None]+.8*s.wn[2][None])
        setv(s.o2 if h_ else s.o,np.stack([X,Y,Z],2).reshape(-1,3))
def shore(h=.42,back=1,n=52000,near=(-7,7,-6,.1),wind=1.0,c=('#4a6a2c','#a8a048')):
    hf=lambda x,y:np.clip((-y-.1)*.22,-.5,h)+.03*np.sin(x*1.3)*np.cos(y*1.1);k=70;X,Y=np.meshgrid(np.linspace(-40,40,k),np.linspace(-34,1.4,k));meshobj(np.stack([X,Y,hf(X,Y)],2).reshape(-1,3),gridfaces(k,k,closed=False,cap=False),mat('#3c3a22',1,bump=.8,bs=9));g=Grass(n,*near,h=(.12,.34),c=c,hf=hf,skip=lambda x,y:(abs(x)<.85)&(y>-1.9),wind=wind);g.hf=hf;return g
def scene8(mood='dusk',lake=1,sh=1,pr=1,cl=1,far=1,wave=.16,grassn=52000,moon=0):
    S=type('S',(),{})()
    if mood=='sunset':sunset(k=1.0,e=4.2,sun=(-.30,.88,-.14));grade(hd=170,hs=25,hmax=.62,haze=(1.05,.62,.42),bloom=.16,ev=.70)
    elif mood=='dusk':dusk(k=.85,fill=0,front=0,stars=.6,sun=(0,1,-1),c=('#1c2c80','#7a4ab8','#ffa07a'),cl=('#ff9aa8','#5a48b0'),warm='#000000');light('SUN',(0,0,0),3.4,'#ff9a78',.05,look=(.42,-.88,-.20));light('SUN',(0,0,0),1.5,'#b8b0ff',.4,look=(-.6,.6,-.5));grade(hd=190,hs=25,hmax=.60,haze=(.72,.40,.62),bloom=.14,ev=1.0)
    elif mood=='storm':dusk(k=.60,fill=0,front=0,stars=0,sun=(0,1,-1),c=('#0c1c60','#2f68c0','#8ae4f0'),cl=('#9ad0f0','#3a5cb0'),warm='#000000');light('SUN',(0,0,0),4.2,'#bfe4ff',.05,look=(-.42,-.80,-.42));light('SUN',(0,0,0),1.5,'#c8d4ff',.35,look=(.75,.55,-.45));grade(hd=210,hs=25,hmax=.55,haze=(.22,.44,.72),bloom=.13,ev=1.05)
    elif mood=='pink':dusk(k=.95,fill=0,front=0,stars=.2,sun=(0,1,-1),c=('#4a62c0','#e08ab0','#ffd0a0'),cl=('#fff0e0','#e8a0b8'),warm='#000000');light('SUN',(0,0,0),3.6,'#ffc09a',.04,look=(.35,-.90,-.24));light('SUN',(0,0,0),1.0,'#a8b8ff',.5,look=(-.4,.7,-.6));grade(hd=190,hs=25,hmax=.60,haze=(1.0,.66,.58),bloom=.14,ev=.60)
    if lake:S.lake=Lake(0,c={'storm':'#0e4464','dusk':'#2a2c60'}.get(mood,'#123444'),wave=wave)
    if far:
        mountains(y=170,w=330,h=62,seed=3,dip=.55);mountains(y=120,h=20,seed=4,snow=.0,w=330,d=55);r=random.Random(1);[pine8(r.uniform(-75,75),r.uniform(66,96),-.2,r.uniform(.9,1.9),i) for i in range(70)]
    if sh:S.g=shore(n=grassn)
    if pr:pier()
    S.c=lambda *a,**q:None
    if cl and(cl==2 or mood=='sunset'):S.c=Ceil(26,{'storm':'#5a84c8','dusk':'#c878b0','sunset':'#d8a0a0','pink':'#ffd0c8'}[mood],{'storm':.16,'dusk':.26}.get(mood,.5))
    if moon:nov(ball(9,(30,300,70),glow('#fff2d0',5)))
    def tick(t,ring=None,push=None,wave=None,w=None):
        if lake:S.lake(t,ring,wave)
        if sh:S.g(t,push,w)
    S.t=tick;return S

# ---------------------------------------------------------------- baits
def donut8(par,k=1):
    g=empty(par);g.scale=(k,)*3;torus(.30,.150,(0,0,0),pbr('dough','#d8954a',.7,Subsurface_Weight=.1),g,rot=(pi/2,0,0),n=56,k=24);torus(.30,.156,(0,-.022,0),pbr('icing','#ff7ab0',.22,Coat_Weight=.8,Subsurface_Weight=.15),g,rot=(pi/2,0,0),n=56,k=24,scale=(1.0,1.0,.86));r=random.Random(2)
    for i in range(46):a=r.uniform(0,6.28);d=.30+r.uniform(-.09,.09);cyl(.010,.010,.05,(math.cos(a)*d,-.165+abs(d-.30)*.5,math.sin(a)*d),pbr('sp%d'%(i%4),['#ffe14a','#4ad8ff','#ffffff','#8a5af0'][i%4],.4),g,seg=8,rot=(0,r.uniform(0,3),0))
    return g
def cake8(par,k=1):
    g=empty(par);g.scale=(k,)*3;cr=pbr('cream','#fff4e6',.35,Subsurface_Weight=.25,Coat_Weight=.3);sp=pbr('sponge','#e8a85a',.9);ch=pbr('cherry','#d8142a',.12,Coat_Weight=1);pk=pbr('pinkc','#ff9ac0',.3,Subsurface_Weight=.2,Coat_Weight=.4)
    for z,r,h in((0,.95,.55),(.58,.68,.48),(1.08,.42,.40)):
        uvloft(rings([z,z+.02,z+h-.05,z+h-.01,z+h],[r*.97,r,r,r*.985,r*.90],[r*.97,r,r,r*.985,r*.90],72,2),cr if z!=.58 else pk,g);n=int(r*22)
        for i in range(n):a=2*pi*i/n;ball(.062,(math.cos(a)*r*.93,math.sin(a)*r*.93,z+h+.02),pk if z!=.58 else cr,g,seg=14,scale=(1,1,.85))
        for i in range(n//2):a=2*pi*i/(n//2);ball(.055,(math.cos(a)*(r+.005),math.sin(a)*(r+.005),z+h*.45-.10*(i%2)),pk if z!=.58 else cr,g,seg=12,scale=(.8,.8,1.7))
    for i in range(6):a=i*1.05;ball(.075,(math.cos(a)*.26,math.sin(a)*.26,1.56),ch,g,seg=18)
    ball(.12,(0,0,1.60),ch,g,seg=20);return g
def crown8(par,k=1):
    g=empty(par);g.scale=(k,)*3;m=pbr('hookg','#ffc452',.16,Metallic=1.0);n=60;t=np.linspace(0,2*np.pi,n,endpoint=False);z=[-.12,.04,.18];v=[]
    for j,zz in enumerate(z):h=zz+(j==2)*.16*np.abs(np.sin(t*2.5));v.append(np.stack([np.cos(t)*.34*(1+.06*j),np.sin(t)*.34*(1+.06*j),h],1))
    meshobj(np.concatenate(v),gridfaces(3,n,cap=False),m,g);torus(.345,.03,(0,0,-.11),m,g,n=48);[ball(.05,(math.cos(a)*.345*(1.12),math.sin(a)*.345*1.12,.36),pbr('ivory','#fff2d4',.25),g,seg=12) for a in np.arange(pi/5,6.2,2*pi/5)];[ball(.045,(math.cos(a)*.36,math.sin(a)*.36,0),pbr('ruby','#ff2a4a',.05,Coat_Weight=1,Emission_Color='#ff2a4a',Emission_Strength=.3),g,seg=14) for a in np.arange(0,6.2,2*pi/6)];return g
def sausage8(par,n=5,k=1):
    g=empty(par);g.scale=(k,)*3;m=pbr('saus','#b8452a',.22,Coat_Weight=.9,Subsurface_Weight=.12)
    for i in range(n):o=ball(.075,(.035*(-1)**i,0,-.12-i*.225),m,g,seg=22,scale=(1,1,1.62));o.rotation_euler=(0,.30*(-1)**i,0);ball(.018,(0,0,-.005-i*.225),m,g,seg=8)
    return g
def sign8(txt,par,w=1.7,h=.8,k=1,sz=.24):
    g=empty(par);g.scale=(k,)*3;L_=txt.split(chr(10));m=woodmat();[box((w,.07,h/3-.02),(0,0,h/3*(i-1)),m,g,bev=.015) for i in range(3)];[text(x,sz,(0,-.040,((len(L_)-1)/2-i)*sz*1.15-.0),pbr('paint','#fff6e0',.6),g,ext=.004) for i,x in enumerate(L_)];return g
class Bait:
    """a hook on its rope with something nice on it. call(point, swing)"""
    def __init__(s,make=None,k=1.0,r=.085,off=(1.0,0,-2.55)):
        s.g=empty();s.h=hook8(s.g,r,.62,k);s.l=rope8(r=.022*k,em=.7);s.b=make(s.h) if make else None
        if s.b:s.b.location=off
    def __call__(s,p,sw=0,sy=0,yaw=0,top=30,t=0):s.g.location=p;s.g.rotation_euler=(sy,sw,yaw);setline(s.l,(p[0]+0,p[1],p[2]),(p[0]-math.sin(sw)*2,p[1],p[2]+top));return s
