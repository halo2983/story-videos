"""HD people: smooth lofted bodies, hands with fingers, strands of hair, fuzzy wool, soft skin. Same poses as Person."""
from kit7 import *
import kit4,block
SHOTS.clear()
HQ=dict(hair=1.0,fuzz=1.0)
def curves(P_,rad,m,par=None,name='hair'):
    """P_: (n strands, k points, 3); rad: (k,) or (n,k)"""
    n,k=P_.shape[:2];c=bpy.data.hair_curves.new(name);c.add_curves([k]*n);c.attributes['position'].data.foreach_set('vector',np.asarray(P_,np.float32).ravel()) if 'position' in c.attributes else c.position_data.foreach_set('vector',np.asarray(P_,np.float32).ravel())
    r=np.broadcast_to(np.asarray(rad,np.float32),(n,k)).ravel()
    a=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',np.ascontiguousarray(r));c.materials.append(m);o=bpy.data.objects.new(name,c);COL.objects.link(o)
    if par:o.parent=par
    return o
def setc(o,P_):
    c=o.data;(c.attributes['position'].data if 'position' in c.attributes else c.position_data).foreach_set('vector',np.asarray(P_,np.float32).ravel());c.update_tag()
def pbr(key,c,r=.5,**k):
    """one principled material; k = any input by name"""
    kk=('PBR',key,str(c),r,str(sorted(k.items())))
    if kk in MATS:return MATS[kk]
    m=bpy.data.materials.new(key);m.use_nodes=True;I=m.node_tree.nodes['Principled BSDF'].inputs;I['Base Color'].default_value=(*lin(c),1);I['Roughness'].default_value=r
    for a,b in k.items():I[a.replace('_',' ')].default_value=b if not isinstance(b,str) else (*lin(b),1)
    m.cycles.emission_sampling='NONE';MATS[kk]=m;return m
def skin8(c):
    m=pbr('skin',c,.48,Subsurface_Weight=.22,Subsurface_Scale=.045,Specular_IOR_Level=.35,Coat_Weight=.10,Coat_Roughness=.35)
    if 'done' not in m:
        m['done']=1;I=m.node_tree.nodes['Principled BSDF'].inputs;I['Subsurface Radius'].default_value=(1,.36,.18);N=m.node_tree.nodes;L=m.node_tree.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=95;n.inputs['Detail'].default_value=2;L.new(tc.outputs['Object'],n.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.10;b.inputs['Distance'].default_value=.004;L.new(n.outputs['Fac'],b.inputs['Height']);L.new(b.outputs[0],I['Normal'])
    return m
def hairmat(c):return pbr('hairs',c,.36,Specular_IOR_Level=.55,Coat_Weight=.25,Coat_Roughness=.22)
def cloth8(c,kind='knit',f=1.0):
    """knit (cables), denim (twill), cotton, leather. Uses UV: u and v in metres"""
    k=('CL8',kind,c,f)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new('cloth');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;I['Roughness'].default_value=.9 if kind!='leather' else .42;I['Specular IOR Level'].default_value=.25 if kind!='leather' else .5;I['Sheen Weight'].default_value={'knit':.55,'denim':.15,'cotton':.25,'leather':0}[kind];I['Sheen Roughness'].default_value=.45;I['Sheen Tint'].default_value=(*[min(1,x*1.4+.12) for x in lin(c)],1)
    def M(op,a,b=None,cc=None):
        n=N.new('ShaderNodeMath');n.operation=op
        for i,x in enumerate((a,b,cc)):
            if x is None:continue
            if isinstance(x,(int,float)):n.inputs[i].default_value=x
            else:L.new(x,n.inputs[i])
        return n.outputs[0]
    uv=N.new('ShaderNodeUVMap');s=N.new('ShaderNodeSeparateXYZ');L.new(uv.outputs[0],s.inputs[0]);u,v=s.outputs[0],s.outputs[1];tc=N.new('ShaderNodeTexCoord');ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=9;ns.inputs['Detail'].default_value=5;L.new(tc.outputs['Object'],ns.inputs['Vector']);big=ns.outputs['Fac']
    if kind=='knit':
        p=.021*f;a=M('DIVIDE',M('PINGPONG',u,p),p);col=M('SINE',M('MULTIPLY',a,pi));st=M('ABSOLUTE',M('SINE',M('MULTIPLY',M('ADD',v,M('MULTIPLY',a,.024*f)),pi/(.0165*f))));h=M('MULTIPLY',M('POWER',col,.55),M('ADD',M('MULTIPLY',M('POWER',st,.6),.62),.38));d,lo,hi=.0125*f,.30,1.10
    elif kind=='denim':h=M('ADD',M('MULTIPLY',M('SINE',M('MULTIPLY',M('ADD',u,v),2*pi/.0055)),.5),.5);d,lo,hi=.0016,.72,1.06
    elif kind=='cotton':h=M('MULTIPLY',M('ADD',M('SINE',M('MULTIPLY',u,2*pi/.006)),1),M('ADD',M('SINE',M('MULTIPLY',v,2*pi/.006)),1));h=M('MULTIPLY',h,.25);d,lo,hi=.0014,.84,1.05
    else:
        vo=N.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=70;L.new(tc.outputs['Object'],vo.inputs['Vector']);h=vo.outputs['Distance'];d,lo,hi=.003,.8,1.1
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=1.0;b.inputs['Distance'].default_value=d;L.new(h,b.inputs['Height']);b2=N.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.5;b2.inputs['Distance'].default_value=.02;L.new(big,b2.inputs['Height']);L.new(b2.outputs[0],b.inputs['Normal']);L.new(b.outputs[0],I['Normal'])
    mr=N.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=lo;mr.inputs['To Max'].default_value=hi;L.new(h,mr.inputs[0]);k2=M('MULTIPLY',mr.outputs[0],M('ADD',M('MULTIPLY',big,.5),.75));hs=N.new('ShaderNodeHueSaturation');hs.inputs['Color'].default_value=(*lin(c),1);L.new(k2,hs.inputs['Value']);L.new(hs.outputs[0],I['Base Color']);m.cycles.emission_sampling='NONE';MATS[k]=m;return m
def uvloft(rings,m,par,cap=True,name='loft',du=1.0):
    """rings: (n,k,3) closed loops; UV u = arc length, v = length along"""
    n,k=rings.shape[:2];o=meshobj(rings.reshape(-1,3),gridfaces(n,k,cap=cap),m,par,name=name);per=np.linalg.norm(np.diff(np.concatenate([rings,rings[:,:1]],1),axis=1),axis=2).sum(1).mean();U=np.round(per/.042)*.042*np.arange(k+1)/k;cen=rings.mean(1);Vv=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(cen,axis=0),axis=1))]);me=o.data;uv=me.uv_layers.new(name='UVMap');vi=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',vi);a,b=vi//k,vi%k;st=np.empty(len(me.polygons),np.int32);me.polygons.foreach_get('loop_start',st);nl=np.empty(len(me.polygons),np.int32);me.polygons.foreach_get('loop_total',nl)
    fb=np.minimum.reduceat(b,st);fm=np.maximum.reduceat(b,st);wrap=np.repeat((fb==0)&(fm==k-1)&(nl<=4),nl);b=np.where(wrap&(b==0),k,b);uv.data.foreach_set('uv',np.stack([U[b],Vv[a]],1).astype(np.float32).ravel());return o
def rings(z,a,b,k=48,e=2.6,cx=0,cy=0,fold=None):
    """super-ellipse rings along z; fold(angle,z) = extra radius"""
    t=np.linspace(0,2*np.pi,k,endpoint=False);z,a,b,e,cx,cy=[np.broadcast_to(np.asarray(x,float),np.shape(z)) for x in(z,a,b,e,cx,cy)];C,S=np.cos(t),np.sin(t);o=[]
    for i in range(len(z)):
        f=1+(fold(t,z[i]) if fold else 0);x=np.sign(C)*abs(C)**(2/e[i])*a[i]*f+cx[i];y=np.sign(S)*abs(S)**(2/e[i])*b[i]*f+cy[i];o.append(np.stack([x,y,np.full(k,z[i])],1))
    return np.array(o)
def smoothz(keys,n):
    """keys: rows of (z, values...) -> smooth interpolation with n rings"""
    K=np.array(keys,float);u=np.linspace(0,1,len(K));from_=np.linspace(0,1,n);from scipy.interpolate import PchipInterpolator as Pc;return [Pc(u,K[:,j])(from_) for j in range(K.shape[1])]
def fuzz(o,c,n=5000,l=.016,r=.00055,seed=0,par=None,lay=.75):
    """short fibres standing off a mesh: this is what makes wool glow in back light"""
    n=int(n*HQ['fuzz'])
    if n<10:return
    me=o.data;v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);nn=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('normal',nn);nn=nn.reshape(-1,3);me.calc_loop_triangles();T_=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',T_);T_=T_.reshape(-1,3);A,B_,C=v[T_[:,0]],v[T_[:,1]],v[T_[:,2]];ar=np.linalg.norm(np.cross(B_-A,C-A),axis=1);g=np.random.default_rng(seed);i=g.choice(len(T_),n,p=ar/ar.sum());a=g.random((n,2));a=np.where(a.sum(1,keepdims=True)>1,1-a,a);p=A[i]+(B_-A)[i]*a[:,:1]+(C-A)[i]*a[:,1:];no=nn[T_[i,0]];d=g.normal(size=(n,3));d-=no*(d*no).sum(1,keepdims=True);d/=np.linalg.norm(d,axis=1,keepdims=True);L_=l*g.uniform(.4,1.3,(n,1));p1=p+no*L_*.5+d*L_*lay*.35;p2=p+no*L_*.72+d*L_*lay;return curves(np.stack([p-no*.002,p1,p2],1),np.array([r,r*.8,r*.25]),pbr('fuzz',c,.8,Sheen_Weight=.6),o.parent if par is None else par,'fuzz')
class Hand:
    """palm, four fingers and a thumb. curl 0 = flat, 1 = fist"""
    def __init__(s,par,q,m,k=1.0,loc=(0,0,-.225)):
        s.g=empty(par,loc);s.g.scale=(k,)*3;s.q=q;z,a,b=smoothz([(.030,.026,.030),(.005,.029,.036),(-.030,.031,.047),(-.060,.030,.050),(-.088,.026,.047),(-.100,.012,.036)],14);uvloft(rings(z,a,b,24,2.5),m,s.g,name='palm');s.f=[]
        for j in range(4):
            y=-.036+.0240*j;L_=[.036,.041,.039,.031][j];r=.0128-(j==3)*.0012;f=empty(s.g,(0,y,-.090));s._seg(f,r,L_,m);f2=empty(f,(0,0,-L_));s._seg(f2,r*.96,L_*.80,m);f3=empty(f2,(0,0,-L_*.80));s._seg(f3,r*.90,L_*.62,m,1);s.f.append((f,f2,f3,(j-1.5)*.07))
        t=empty(s.g,(-q*.012,-.040,-.022));s._seg(t,.0150,.042,m);t2=empty(t,(0,0,-.042));s._seg(t2,.0140,.034,m,1);s.t=(t,t2);s(.3)
    def _seg(s,par,r,L_,m,tip=0):
        z,a=smoothz([(r*.9,r*.35),(r*.45,r*.90),(0,r),(-L_*.5,r*.95),(-L_,r*.97),(-L_-r*.55,r*.80),(-L_-r*.95,r*.25)],12);uvloft(rings(z,a,a,14,2.1),m,par,name='finger')
    def __call__(s,c,spread=0):
        q=s.q
        for j,(f,f2,f3,sp) in enumerate(s.f):k=c*(1+.05*j);f.rotation_euler=(sp*(1-c)*(1+2*spread),q*k*1.35,0);f2.rotation_euler=(0,q*k*1.55,0);f3.rotation_euler=(0,q*k*1.0,0)
        s.t[0].rotation_euler=(-.75+.35*c-.4*spread,q*(.25+.75*c),0);s.t[1].rotation_euler=(.35*c,q*.55*c,0)
class HD(Person):
    def __init__(self,name='p',**c):
        s=self;d=dict(skin='#e6a878',top='#f0ae1c',cuff='#b9730c',pants='#2c4a7c',shoe='#c8402e',s=.8,head=1.08,leg=.62,tor=.56,wid=1.0,topk='knit',pantk='denim',sleeve=1,fz=1.0,build=1.0,ez=0.0,mz=-.10,hair='#17161f',seg=48);d.update(c);s.c=c=d;s.name=name;s.seed=sum(map(ord,name));w=c['wid'];bd=c['build']
        s.root=empty(name=name);s.root.scale=(c['s'],)*3;sk=s.sk=skin8(c['skin']);tp=s.tp=cloth8(c['top'],c['topk']);cf=cloth8(c['cuff'],c['topk'],.8);pn=cloth8(c['pants'],c['pantk']);s.leg=c['leg'];s.tor=T=c['tor'];s.w=w;s.pel=empty(s.root,(0,0,s.leg));s.bod=empty(s.pel);s.tw,s.td=.50*w,.30*w
        g=np.random.default_rng(s.seed);ph=g.uniform(0,6.28,6)
        fold=lambda t,z:.010*np.sin(5*t+ph[0]+z*17)*np.exp(-((z-.10)/.10)**2)+.008*np.sin(3*t+ph[1]-z*24)*np.exp(-((z-.17)/.12)**2)+.006*np.sin(7*t+ph[2]+z*30)
        A=s.tw/2;B=s.td/2;z,a,b,e=smoothz([(-.035,A*.93,B*.95,2.5),(.0,A*1.00,B*1.04,2.6),(.05,A*1.00,B*1.05,2.6),(T*.28,A*.955,B*.99,2.6),(T*.55,A*1.02*bd,B*1.05*bd,2.7),(T*.76,A*1.06*bd,B*1.04*bd,2.7),(T*.90,A*.98*bd,B*.92,2.6),(T*.98,A*.66,B*.70,2.3),(T*1.02,A*.42,B*.56,2.1)],54);s.torso=uvloft(rings(z,a,b,c['seg']*2,e,fold=fold),tp,s.bod,name='torso')
        z,a,b=smoothz([(-.045,A*.97,B*1.00),(-.040,A*1.035,B*1.09),(-.005,A*1.05,B*1.11),(.035,A*1.035,B*1.09),(.040,A*.98,B*1.02)],12);hem=uvloft(rings(z,a,b,96,2.6),cf,s.bod,name='hem')
        z,a=smoothz([(T-.02,.105),(T+.02,.115),(T+.06,.112),(T+.085,.100),(T+.080,.085)],12);s.collar=uvloft(rings(z,a*1.12,a*.98,48,2.2),cf,s.bod,name='collar') if c['topk']=='knit' else None
        z,a=smoothz([(T-.05,.085),(T+.05,.078),(T+.10,.085)],8);uvloft(rings(z,a,a*.95,28,2.1),sk,s.bod,name='neck')
        s.arms=[];s.legs=[];s.hands=[];fo=lambda k:(lambda t,z:.030*np.sin(z*95+k+1.2*np.sin(t+k))*(.35+.65*np.exp(-((z+.20)/.07)**2)))
        for i,q in enumerate((-1,1)):
            a_=empty(s.bod,(q*(A*bd-.004),0,T-.112));u=empty(a_);r=.092*w**.5*bd
            z,a,b=smoothz([(.062,.018,.020),(.054,r*.62,r*.66),(.030,r*.92,r*.98),(-.02,r*1.03,r*1.08),(-.10,r*1.0,r*1.02),(-.19,r*.93,r*.93),(-.235,r*.88,r*.86),(-.275,r*.50,r*.50)],30);up=uvloft(rings(z,a,b,c['seg'],2.2,fold=fo(i)),tp if c['sleeve'] else tp,u,name='sleeve')
            e=empty(u,(0,0,-.225));x=[]
            if c['sleeve']:
                z,a,b=smoothz([(.052,r*.45,r*.45),(.030,r*.86,r*.86),(-.02,r*.95,r*.97),(-.08,r*.97,r*.99),(-.14,r*.86,r*.86),(-.178,r*.74,r*.74)],26);x.append(uvloft(rings(z,a,b,c['seg'],2.2,fold=fo(i+2)),tp,e,name='sleeve'));z,a=smoothz([(-.158,r*.70),(-.162,r*.83),(-.182,r*.86),(-.202,r*.82),(-.206,r*.62)],10);uvloft(rings(z,a,a,40,2.1),cf,e,name='cuff')
            else:z,a=smoothz([(.045,r*.40),(.028,r*.74),(-.05,r*.78),(-.12,r*.70),(-.20,r*.52)],18);uvloft(rings(z,a,a,28,2.1),sk,e,name='forearm')
            h=Hand(e,q,sk,1.0+.08*(bd-1),(0,0,-.225));s.hands.append(h);s.arms.append((q,a_,u,e))
            if c['fz'] and c['topk']=='knit':[fuzz(o,c['top'],int(2300*c['fz']),seed=i+7*j) for j,o in enumerate([up]+x)]
            l=empty(s.pel,(q*s.tw*.245,0,-.01));L_=s.leg;r=.118*w**.5;kz=-L_*.47;fl=lambda t,z,k=i:.022*np.sin(z*60+k*2+1.3*np.sin(t))*(.3+.7*np.exp(-((z-kz)/.08)**2))
            z,a,b=smoothz([(.055,r*.70,r*.80),(.02,r*1.02,r*1.12),(-.06,r*1.04,r*1.14),(kz*.6,r*.96,r*1.02),(kz,r*.88,r*.90),(kz-.05,r*.45,r*.45)],30);uvloft(rings(z,a,b,c['seg'],2.4,fold=fl),pn,l,name='thigh');k=empty(l,(0,0,kz));L2=L_*.53-.02
            z,a,b=smoothz([(.055,r*.42,r*.45),(.03,r*.82,r*.84),(-.02,r*.90,r*.92),(-L2*.5,r*.86,r*.90),(-L2+.10,r*.84,r*.88),(-L2+.065,r*.93,r*.97),(-L2+.06,r*.70,r*.74)],30);uvloft(rings(z,a,b,c['seg'],2.4,fold=lambda t,z:.016*np.sin(z*70+1.4*np.sin(t+1))),pn,k,name='shin');s._shoe(k,L2,c);s.legs.append((q,l,k))
        if c['fz'] and c['topk']=='knit':fuzz(s.torso,c['top'],int(8500*c['fz']),seed=3);fuzz(hem,c['cuff'],int(1500*c['fz']),seed=4);s.collar and fuzz(s.collar,c['cuff'],int(900*c['fz']),seed=5)
        k=c['head'];s.W,s.D,s.H=.50*k,.44*k,.445*k;s.hd=empty(s.bod,(0,0,T+.045));s.hc=empty(s.hd,(0,0,s.H/2));s._head(k);s.hair=None;s.face=Face(s.hc,s.W,s.D,s.H,{**c,'fk':c.get('fk',1.0)*k});s.K=BKeys(BASE);s.vis=None;s.bat=None;s.extra=None;s.hs=[];s.wind=(0,0,0)
    def _shoe(s,k,L2,c):
        m=cloth8(c['shoe'],'leather');so=pbr('sole',c.get('sole','#f2ead8'),.7);t=np.linspace(0,2*np.pi,40,endpoint=False);z0=-L2
        def sh(sc,z):x=np.cos(t)*.082*sc;y=np.sin(t);y=np.where(y<0,y*.150,y*.098)*sc-.028;x=x*(1+.10*(np.sin(t)<0)*np.sin(t)**2);return np.stack([x,y,np.full(40,z)],1)
        uvloft(np.array([sh(q,z0-.0+z) for z,q in((-.052,.95),(-.050,1.05),(-.030,1.075),(-.020,1.06),(-.016,.98))]),so,k,name='sole')
        R_=[];Z=np.linspace(0,1,14)
        for u in Z:
            sc=(1-u**2.6*.42);r=sh(sc,z0-.020+.095*u);f=np.clip(-(r[:,1]+.02)/.15,0,1);r[:,2]-=f**1.5*u*.055;r[:,1]+=u**2*.030*(r[:,1]<0)*f;R_.append(r)
        uvloft(np.array(R_),m,k,name='shoe');la=pbr('lace','#fff6e4',.8)
        for j in range(3):y=-.062-.024*j;tube(crom([(-.036,y+.006,z0+.052-.012*j),(0,y-.004,z0+.062-.012*j),(.036,y+.006,z0+.052-.012*j)],8),.0055,6,la,k)
    def _head(s,k):
        """a soft cube with gentle cheeks"""
        n,m=40,64;ph=np.linspace(-np.pi/2,np.pi/2,n);th=np.linspace(0,2*np.pi,m,endpoint=False);e=.40;sg=lambda x,p:np.sign(x)*abs(x)**p;R_=[]
        for p in ph:
            cp=max(1e-4,np.cos(p))**e;z=sg(np.sin(p),e)*s.H/2;x=sg(np.cos(th),e)*cp*s.W/2;y=sg(np.sin(th),e)*cp*s.D/2;ck=1+.035*np.exp(-((z/s.H+.22)/.16)**2);R_.append(np.stack([x*ck,y,np.full(m,z)],1))
        s.skull=uvloft(np.array(R_),s.sk,s.hc,name='head')
    def groom(s,guides,c,n=220,r=.00125,c2=None,wt=None,fr=.010):
        """guides: list of (points, radius, white?)  -> thousands of strands that follow them"""
        g=np.random.default_rng(s.seed+5);K=12
        for col,sel in((c,0),(c2,1),(wt,2)):
            G_=[x for x in guides if x[2]==sel]
            if not G_ or not col:continue
            P_=[]
            for pts,rr,_ in G_:
                nn=int(n*HQ['hair']);q=np.array(crom([V(a) for a in pts],K));T_=np.gradient(q,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None]+1e-9;up=np.array((0,-1,0.));S_=np.cross(T_,up);S_/=np.linalg.norm(S_,axis=1)[:,None]+1e-9;U_=np.cross(S_,T_);a=g.uniform(0,2*np.pi,nn);d=np.sqrt(g.random(nn))*rr;u=np.linspace(0,1,K);sh=(np.sin(np.pi*np.clip(u*.74+.26,0,1))**.75+.05);ox=np.cos(a)*d;oy=np.sin(a)*d*.75;le=g.uniform(.80,1.06,nn);w1=g.normal(size=(nn,3))*fr;pp=q[None]+(ox[:,None]*sh)[...,None]*S_[None]+(oy[:,None]*sh)[...,None]*U_[None]+w1[:,None,:]*(u**2)[None,:,None];root=pp[:,:1];P_.append(root+(pp-root)*(1-(1-le)[:,None,None]*u[None,:,None]))
            P_=np.concatenate(P_);o=curves(P_,r*(1-np.linspace(0,1,K)**3*.8),hairmat(col),s.hc,'strands');s.hs.append((o,P_,np.linspace(0,1,K)[None,:,None]**1.8,g.uniform(0,6.28,(len(P_),1,1))))
    def blow(s,t,w=None,amp=1.0):
        """hair trails behind: w = push in head space"""
        w=np.array(w if w is not None else s.wind,float)
        for o,P_,u,ph in s.hs:setc(o,P_+u*(w[None,None,:]+amp*.007*np.concatenate([np.sin(t*3.1+ph),np.cos(t*2.3+ph*1.3),.4*np.sin(t*4+ph)],2)))
def miloguides(W,D_,H):
    """the same wild head of hair as always, now as guides for strands"""
    w,d,h=W/2,D_/2,H/2;r=random.Random(11);G_=[]
    def L(P_,rr,k=None):G_.append((P_,rr,2 if k else(0 if r.random()<.7 else 1)))
    for i in range(12):x=-w*1.0+i*w*.182;z=[.50,.34,.56,.38,.22,.48,.36,.30,.54,.40,.28,.54][i];L([(x+.05,-d*.45,h*1.30),(x+.015,-d*1.04,h*1.20),(x+.02,-d*1.17,h*.88),(x+.060,-d*1.13,h*z)],.040,i==7)
    for k,(y,z0,n,l0) in enumerate([(-d*.72,1.04,8,.17),(-d*.30,1.14,9,.21),(d*.20,1.14,9,.22),(d*.70,.98,9,.20)]):
        for i in range(n):
            u=(i+.5*(k%2))/(n-1)*2-1;x=u*w*.90;l=l0*(1-.35*abs(u))*(.85+.4*r.random());zz=h*z0-abs(u)**2*.07;dx=.55*u+.42+r.uniform(-.12,.12);dy=[-.35,-.05,.25,.7][k]+r.uniform(-.1,.1);q=V((x,y,zz));D__=V((dx,dy,1.0-.35*abs(u))).normalized();L([tuple(a) for a in(q-V((dx*.02,0,.10)),q+D__*l*.40,q+D__*l*.80+V((.02,0,0)),q+D__*l*1.12+V((.075,.02,-.045)))],.048,k==1 and i==6)
    for q in(-1,1):
        for j in range(6):y=-d*.78+j*d*.34;L([(q*w*.86,y,h*1.12),(q*w*1.12,y+.01,h*.74),(q*w*1.14,y+.03,h*.26),(q*w*(1.06+.08*(q>0)),y+.05,-h*(.14+.16*(j%2)))],.040)
    for i in range(10):x=-w*.92+i*w*.205;L([(x,d*.7,h*1.12),(x+.02,d*1.17,h*.75),(x+.05,d*1.26,h*.1),(x+.09,d*1.20,-h*(.42+.25*(i%2)))],.046)
    return G_
def milo8(pw=AUR,**k):
    c={**dict(freck=1,brow='#17161f',bw=.0085),**k};p=HD('milo',**c);g=p.hc;w,d,h=p.W/2,p.D/2,p.H/2;cap=pbr('scalp','#121119',.6);uvloft(np.array([np.stack([np.sign(np.cos(t))*abs(np.cos(t))**.45*w*1.05*q,np.sign(np.sin(t))*abs(np.sin(t))**.45*d*1.04*q+d*.03,np.full(64,z)],1) for t in[np.linspace(0,2*np.pi,64,endpoint=False)] for z,q in((h*.52,1.0),(h*.75,1.02),(h*.95,1.0),(h*1.08,.90),(h*1.14,.70),(h*1.16,.3))]),cap,g,name='scalp');box((p.W*1.04,p.D*.55,p.H*.66),(0,d*.50,h*.22),cap,g,bev=.07,seg=4)
    p.groom(miloguides(p.W,p.D,p.H),'#15131b',n=230,c2='#2a2536',wt='#f4f2f0')
    x=clothespin(p.hc,(-p.W*.38,-p.D/2-.062,p.H*.44),.66);x.rotation_euler=(0,-.95,.10)
    ball(.024*c.get('head',1.08),(0,-p.D/2-.004,-.050),skin8('#dd9a68'),g,seg=24,scale=(1.05,.7,.9))
    # knitted diamonds
    for z0 in(.200,.375):
        ang=np.linspace(0,2*np.pi,64,endpoint=False)
    p.pw=0;ey=glow(pw[0],5.0);hz=mat(pw[1],1,em=2.2,alpha=.34);E=[]
    for q in(-1,1):E.append((q,nov(ball(1,(0,0,0),ey,g,seg=20)),nov(ball(1,(0,0,0),hz,g,seg=20))))
    def ex(p_,P_,t):
        u=p.pw;K=c.get('head',1.08)
        for q,a,b in E:
            x=q*p.face.x+P_['gx']*.018*K;z=p.face.z*K+P_['gy']*.014*K;y=-p.D/2-.006
            for o in(a,b):o.hide_render=u<.02
            a.location=(x,y,z);a.scale=(.025*K,.004,.036*K*max(.05,P_.get('eo',1))*(.3+.7*u));b.location=(x,y-.004,z);b.scale=(.036*K*u+.001,.004,.048*K*u+.001)
        for h_,n in zip(p.hands,'LR'):h_(P_.get(n+'f',.32))
        p.blow(t)
    p.extra=ex;return p
