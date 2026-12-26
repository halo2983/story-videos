from rig import *
from scipy.interpolate import LinearNDInterpolator,NearestNDInterpolator
FACE=dict(
 calm=dict(ms=.35,mo=0,mw=0.055,mr=0,mk=0,bl=0,br=0,ba=0,bc=0,up=.86,lo=.05,lt=0,ps=1),
 smile=dict(ms=.9,mo=0,mw=0.071,mr=0,mk=0,bl=.25,br=.25,ba=-.1,bc=0,up=.84,lo=.3,lt=-.1,ps=1.05),
 grin=dict(ms=1.0,mo=.55,mw=0.081,mr=0,mk=0,bl=.45,br=.45,ba=-.15,bc=0,up=.75,lo=.42,lt=-.1,ps=1.05),
 laugh=dict(ms=1.0,mo=1.0,mw=0.085,mr=0,mk=0,bl=.55,br=.55,ba=-.2,bc=0,up=.03,lo=.62,lt=-.05,ps=1),
 scream=dict(ms=.05,mo=2.0,mw=.066,mr=.15,mk=0,bl=.95,br=.95,ba=-.45,bc=.3,up=1.08,lo=-.15,lt=-.1,ps=.55),
 shock=dict(ms=-.1,mo=.55,mw=0.037,mr=.8,mk=0,bl=1,br=1,ba=-.3,bc=.2,up=1.08,lo=-.12,lt=0,ps=.62),
 fear=dict(ms=-.75,mo=.25,mw=0.071,mr=0,mk=0,bl=.7,br=.7,ba=-.85,bc=.2,up=.98,lo=.1,lt=-.25,ps=.7),
 sad=dict(ms=-.8,mo=0,mw=0.055,mr=0,mk=0,bl=.3,br=.3,ba=-1.0,bc=0,up=.74,lo=.12,lt=-.30,ps=1.15),
 angry=dict(ms=-.6,mo=0,mw=0.061,mr=0,mk=0,bl=-.55,br=-.55,ba=1.0,bc=0,up=.62,lo=.25,lt=.42,ps=.85),
 smug=dict(ms=.8,mo=0,mw=0.061,mr=0,mk=.7,bl=-.1,br=.75,ba=.1,bc=0,up=.45,lo=.25,lt=.05,ps=1),
 flat=dict(ms=-.15,mo=0,mw=0.049,mr=0,mk=.1,bl=-.1,br=-.1,ba=.05,bc=0,up=.42,lo=.12,lt=0,ps=1),
 brave=dict(ms=-.15,mo=0,mw=0.061,mr=0,mk=.25,bl=-.3,br=-.3,ba=.75,bc=0,up=.80,lo=.2,lt=.3,ps=.95),
 awe=dict(ms=.35,mo=.35,mw=0.049,mr=.4,mk=0,bl=.9,br=.9,ba=-.35,bc=.1,up=1.0,lo=0,lt=0,ps=1.25),
 tender=dict(ms=.6,mo=0,mw=0.059,mr=0,mk=0,bl=.35,br=.35,ba=-.65,bc=0,up=.6,lo=.28,lt=-.22,ps=1.25))
BASE=dict(x=0,y=0,z=0,yaw=0,hx=0,hz=0,sq=1,lean=.02,side=0,twist=0,hp=0,hy=0,hr=0,
 Lx=.42,Ly=.12,Lz=-.86,Lr=.15,Lb=.1,Rx=.42,Ry=.12,Rz=-.86,Rr=.15,Rb=.1,Lh='relax',Rh='relax',gx=0,gy=0,run=0,ph=0,flx=0,fly=0,flz=0,frx=0,fry=0,frz=0,fp=0,fq=0,face='calm',talk=0,vis=1,**FACE['calm'])
POSE=dict(
 rest={},
 both_up=dict(Lx=.62,Ly=.25,Lz=.80,Rx=.62,Ry=.25,Rz=.80,Lh='open',Rh='open',Lr=1.4,Rr=1.4,lean=-.08),
 cheeks=dict(Lx=.30,Ly=.30,Lz=.38,Rx=.30,Ry=.30,Rz=.38,Lh='flat',Rh='flat',Lr=.2,Rr=.2,Lb=.0,Rb=.0),
 shrug=dict(Lx=.92,Ly=.42,Lz=-.22,Rx=.92,Ry=.42,Rz=-.22,Lh='open',Rh='open',Lr=-1.4,Rr=-1.4),
 hips=dict(Lx=.36,Ly=.06,Lz=-.62,Rx=.36,Ry=.06,Rz=-.62,Lh='fist',Rh='fist'),
 pointR=dict(Rx=.40,Ry=.92,Rz=.0,Rh='point',Rr=1.4),
 pointL=dict(Lx=.40,Ly=.92,Lz=.0,Lh='point',Lr=1.4),
 cheese=dict(Lx=.22,Ly=.18,Lz=.96,Rx=.22,Ry=.18,Rz=.96,Lh='flat',Rh='flat',Lr=0,Rr=0,Lb=.35,Rb=.35),
 cradle=dict(Lx=.10,Ly=.46,Lz=-.44,Rx=.16,Ry=.44,Rz=-.52,Lh='relax',Rh='relax',Lr=-.9,Rr=-.9),
 shield=dict(Lx=.55,Ly=.75,Lz=.10,Rx=.55,Ry=.75,Rz=.10,Lh='open',Rh='open',Lr=1.5,Rr=1.5),
 straps=dict(Lx=.20,Ly=.24,Lz=-.18,Rx=.20,Ry=.24,Rz=-.18,Lh='grip',Rh='grip',Lr=.2,Rr=.2),
)
def nrm(a):return a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-9)
class Head:
    N,M=54,72
    def __init__(s,parent,c):
        s.c=c;s.S=S=c.get('head',1.0);s.g=empty(parent);s.g.scale=(S,S,S);sk=s.skin=mat(c['skin'],.42,.28,bump=.05,bs=55)
        s.ax,s.ay,s.az=c.get('hs',(.200,.192,.215));s.jawd=c.get('jaw',.18);s.chk=c.get('cheek',.020);s.nose=c.get('nose',(.040,.17,.0))
        th=np.linspace(0,pi,s.N+1);a=np.linspace(0,2*pi,s.M,endpoint=False)
        s.D=np.stack([np.outer(np.sin(th),np.cos(a)),np.outer(np.sin(th),np.sin(a)),np.outer(np.cos(th),np.ones(s.M))],-1).reshape(-1,3)
        s.jw=0;s.o=meshobj(s.H(s.D),gridfaces(s.N+1,s.M,cap=False),sk,s.g,name='head')
        dk=[x*.55 for x in lin(c['skin'])];s.lip=mat(tuple([dk[0]*1.0,dk[1]*.55,dk[2]*.5]),.5)
        # ears
        e=[]
        for q in(-1,1):
            o=ball(.052,(q*s.ax*.985,.022,-.012),sk,s.g,scale=(.36,.72,1.05),seg=24);o.rotation_euler=(.12,0,-q*.35);o2=ball(.032,(q*(s.ax*.985+.010),.008,-.010),mat(tuple([lin(c['skin'])[0]*.8,lin(c['skin'])[1]*.55,lin(c['skin'])[2]*.5]),.5,.2),s.g,scale=(.35,.62,1.0),seg=18);o2.rotation_euler=(.12,0,-q*.35)
        # eyes
        s.er=c.get('eye_r',.070);s.ex=c.get('eye_x',.077);s.ez=c.get('eye_z',.018);s.E=[];s.em=eyemat(c.get('iris','#4a7a3a'))
        for q in(-1,1):
            y=s.surf(np.array([q*s.ex]),np.array([s.ez]))[0]+s.er*.66
            b=ball(s.er,(q*s.ex,y,s.ez),s.em,s.g,seg=40,name='eye');gl=ball(.0125,(q*s.ex+.019,y-s.er*1.0+.006,s.ez+.026),mat('#ffffff',.2,em=2.2),s.g,scale=(1,.35,1.15),seg=14);gl2=ball(.006,(q*s.ex-.020,y-s.er*.96+.005,s.ez-.024),mat('#ffffff',.2,em=1.2),s.g,scale=(1,.35,1),seg=10)
            up=meshobj(s.lid(1,.7,0,q),gridfaces(9,25,False,False),sk,s.g,name='lid');lo=meshobj(s.lid(-1,0,0,q),gridfaces(9,25,False,False),sk,s.g,name='lid')
            for l in(up,lo):l.location=b.location
            ls=meshobj(tube_v(np.stack([np.linspace(0,1,17)]*3,1),.004,8),gridfaces(17,8),mat(c.get('lash','#1c1210'),.6),s.g,name='lash');ls.location=b.location
            s.E.append((q,b,up,lo,ls,gl,gl2))
        hc=c.get('brow',c['hair']);s.B=[meshobj(tube_v(np.stack([np.linspace(0,1,13)]*3,1),.01,12),gridfaces(13,12),mat(hc,.7,bump=.4,bs=90),s.g,name='brow') for _ in(0,1)]
        s.cav=meshobj(np.zeros((9*27,3)),gridfaces(9,27,False,False),mat('#4a0f16',.5),s.g,name='cav');s.teeth=meshobj(np.zeros((5*27,3)),gridfaces(5,27,False,False),mat('#fffdf6',.25,.1),s.g,name='teeth')
        s.tng=meshobj(np.zeros((7*19,3)),gridfaces(7,19,False,False),mat('#e8606a',.4,.2),s.g,name='tongue')
        s.lp=meshobj(np.zeros((56*8,3)),[(i*8+j,i*8+(j+1)%8,((i+1)%56)*8+(j+1)%8,((i+1)%56)*8+j) for i in range(56) for j in range(8)],s.lip,s.g,name='lip')
        if c.get('blush',1):
            for q in(-1,1):
                g=[];
                for i in range(7):
                    for j in range(20):
                        rr=i/6*.030;a=2*pi*j/20;g.append((q*.118+rr*1.15*math.cos(a),-.052+rr*.8*math.sin(a)))
                g=np.array(g);P=s.surf(g[:,0],g[:,1]);v=np.stack([g[:,0],P-.0030,g[:,1]],1);m=mat(tuple([lin(c['skin'])[0]*1.0,lin(c['skin'])[1]*.52,lin(c['skin'])[2]*.48]),.55,.2,alpha=.38);o=meshobj(v,gridfaces(7,20,True,False),m,s.g);o.visible_shadow=False
    def H(s,d):
        d=nrm(np.asarray(d,float));x,y,z=d.T;sx=s.ax*np.ones(len(d));dn=np.clip(-z,0,1);sx=sx*(1-s.jawd*dn**1.6)
        p=np.stack([x*sx,y*s.ay*(1-.05*dn),z*s.az],1)
        for q in(-1,1):
            g=np.exp(-((x-q*.52)**2+(z+.30)**2+(y+.78)**2*.6)/.075);p+=d*(g*s.chk)[:,None]
            g=np.exp(-((x-q*.40)**2+(z-.09)**2)/.05)*(y<0);p[:,1]+=g*.012
        n=s.nose;g=np.exp(-((x)**2/(n[1]**2*.62)+(z+.135+n[2])**2/(n[1]**2*.55)))*(y<0);p[:,1]-=g*n[0];p[:,2]-=g*.002
        g=np.exp(-((x)**2/.05+(z+.86)**2/.03))*(y<0);p[:,1]-=g*.012
        if s.jw:
            k=np.clip((-.02-p[:,2])/.13,0,1);k=k*k*(3-2*k)*np.clip((-p[:,1]+.10)/.12,0,1);p[:,2]-=k*s.jw;p[:,0]*=1-.10*k*s.jw/.06
        return p
    def surf(s,x,z):
        """front surface of the face, y for each x,z, with the jaw where it is now"""
        k=round(s.jw,4);C=s.__dict__.setdefault('_c',{})
        if k not in C:
            if len(C)>400:C.clear()
            a=np.linspace(-1.35,1.35,41);e=np.linspace(-1.22,1.15,49);A,E=np.meshgrid(a,e);d=np.stack([np.sin(A)*np.cos(E),-np.cos(A)*np.cos(E),np.sin(E)],-1).reshape(-1,3);jw=s.jw;s.jw=k;p=s.H(d);s.jw=jw
            C[k]=(LinearNDInterpolator(p[:,[0,2]],p[:,1]),NearestNDInterpolator(p[:,[0,2]],p[:,1]))
        q=np.stack([np.asarray(x,float),np.asarray(z,float)],-1);y=C[k][0](q);b=np.isnan(y)
        if b.any():y[b]=C[k][1](q[b])
        return y
    def lid(s,sg,el,tilt,q):
        r=s.er*1.075;az=np.linspace(-1.85,1.85,25)
        if sg>0:e0=np.clip(el+tilt*np.sin(az)*q*-1,-1.4,1.45);E=np.linspace(0,1,9)[:,None]*(1.55-e0)+e0
        else:e0=np.clip(el+tilt*np.sin(az)*q*-1,-1.5,1.3);E=e0+np.linspace(0,1,9)[:,None]*(-1.55-e0)
        rr=r-(np.linspace(0,1,9)[:,None]<.05)*.0006
        return np.stack([np.sin(az)*np.cos(E)*rr,-np.cos(az)*np.cos(E)*rr,np.sin(E)*rr],-1).reshape(-1,3)
    def apply(s,p,bl=0):
        op=max(0,p['mo']);s.jw=min(.115,.064*op);setv(s.o,s.H(s.D))
        # lids
        U=(p['up']*(1-bl));ue=-.62+U*1.62;le=-.98+p['lo']*.72+bl*.30
        if ue<le+.02:ue=le+.02
        for i,(q,b,up,lo,ls,gl,gl2) in enumerate(s.E):
            b.rotation_euler=(p['gy']*-.5,0,p['gx']*.55);setv(up,s.lid(1,ue,-p['lt'],q));setv(lo,s.lid(-1,le,p['lt']*.3,q))
            az=np.linspace(-1.35,1.35,17);e0=np.clip(ue+p['lt']*np.sin(az)*q,-1.4,1.45);r=s.er*1.085;P=np.stack([np.sin(az)*np.cos(e0)*r,-np.cos(az)*np.cos(e0)*r,np.sin(e0)*r],1);w=np.sin(np.linspace(.12,pi-.12,17))**.6*s.c.get('lashw',.0062);setv(ls,tube_v(P,w,8,up=(0,0,1)))
            h=ue<.22;gl.hide_render=gl2.hide_render=h
        s.em.node_tree.nodes['size'].inputs[1].default_value=p['ps']
        # brows
        for q,o,r in((-1,s.B[0],p['bl']),(1,s.B[1],p['br'])):
            u=np.linspace(0,.93,13);x=q*(.026+u*.088);z=s.ez+.092+r*.026+.018*np.sin(u*pi*.9)*(1+p['bc'])-(1-u)*p['ba']*.026+u*p['ba']*.008-u**3*.012;y=s.surf(x,np.minimum(z,s.az*.72))-.009
            w=s.c.get('browr',.0115)*(np.sin(np.clip(u*1.15+.16,0,1.0)*pi)**.45+.12);w[-1]*=.6;setv(o,tube_v(np.stack([x,y,z],1),w,12,.62,up=(0,-1,0)))
        # mouth
        mz=s.c.get('mz',-.108);w=p['mw']*s.c.get('mwk',1)*(1-.45*p['mr']);u=np.linspace(-1,1,27);k=np.clip(1-abs(u)**2.3,0,1)**(1/2.1)
        ln=mz-op*.010+p['ms']*.022*s.c.get('smk',1)*(u*u-.45)+p['mk']*u*.012*abs(u);x=u*w+p['mk']*.007;hU=op*(.013+.010*p['mr']);hD=op*(.054+.004*p['mr']);zu=ln+hU*k;zd=ln-hD*k
        def patch(o,za,zb,n,off,x=x):
            Z=za+(zb-za)*np.linspace(0,1,n)[:,None];X=np.tile(x,(n,1));Y=s.surf(X.ravel(),Z.ravel())-off;setv(o,np.stack([X.ravel(),Y,Z.ravel()],1))
        sh=op>.06;s.cav.hide_render=not sh;s.teeth.hide_render=not(op>.16);s.tng.hide_render=not(op>.3)
        if sh:
            patch(s.cav,zd,zu,9,.0042)
            th=np.minimum((zu-zd)*.42,.0135)*(1-.0*u);patch(s.teeth,zu-th,zu-.0005,5,.0062)
            v=np.linspace(-1,1,19)*.66;kk=np.interp(v,u,zd);kt=np.clip(1-abs(np.linspace(-1,1,19))**2.4,0,1)**.5;patch(s.tng,kk+.001,kk+.001+op*.021*kt,7,.0056,x=v*w+p['mk']*.007)
        n=28;U1=-np.cos(np.linspace(0,pi,n+1))[:-1];U2=np.cos(np.linspace(0,pi,n+1))[:-1];uu=np.concatenate([U1,U2]);zz=np.concatenate([np.interp(U1,u,zu),np.interp(U2,u,zd)]);xx=uu*w+p['mk']*.007;yy=s.surf(xx,zz)-.0050
        P=np.stack([xx,yy,zz],1);T=nrm(np.roll(P,-1,0)-np.roll(P,1,0)+1e-7);A=np.tile([0.,-1,0],(56,1));A=nrm(A-T*(A*T).sum(1)[:,None]);B=np.cross(T,A);r=.0042+.0012*np.clip(1-abs(uu)**4,0,1);setv(s.lp,loft_v(P,A,B,r,r*1.0,8))
def lock(p0,p1,p2,w,m,flat=.5,n=12,up=None):
    P=bez([p0,p1,p2],n);u=np.linspace(0,1,n);r=w*(np.clip(1-u**2.2,0,1)**.75*.92+.08)*(.72+.28*np.minimum(1,u*5));return tube(P,r,10,m,flat=flat,up=tuple(up if up is not None else (np.asarray(p0,float)+1e-3)))
def hair(h,style,col,seed=3):
    """sculpted hair: a cap plus locks, fused and softened"""
    rnd=random.Random(seed);m=mat(col,.50,bump=.16,bs=60,coat=.08,sheen=.25);o=[];ax,ay,az=h.ax,h.ay,h.az
    def sp(a,e,k=1.0):   # a: angle round the head, 0 = back, pi = front ; e: elevation
        d=np.array([[math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)]]);return h.H(d)[0]*k
    def cap(front=.52,back=-.42,k=1.05):
        v=[];n,M=22,48
        for i in range(n):
            for j in range(M):
                a=2*pi*j/M;fr=(1-math.cos(a))/2;lo=back+(front-back)*fr**1.5;e=pi/2-(pi/2-lo)*i/(n-1);v.append(sp(a,e,k if i<n-1 else 1.0))
        f=gridfaces(n,M,True,False)
        vi=[x*.90 for x in v];N=len(v);f2=[tuple(N+q for q in reversed(t)) for t in f];b=[((n-1)*M+j,N+(n-1)*M+j,N+(n-1)*M+(j+1)%M,(n-1)*M+(j+1)%M) for j in range(M)];return meshobj(v+vi,f+f2+b,m)
    if style=='messy':
        o.append(cap(.62,-.5,1.07))
        for i in range(17):   # back and sides, falling down
            a=-2.15+i*4.3/16;p=sp(a,.55,1.04);q=sp(a+rnd.uniform(-.1,.1),.02+.2*(abs(a)/2.15)**2,1.17);t=sp(a+rnd.uniform(-.1,.1),-.52+.62*(abs(a)/2.15)**2,1.15);o.append(lock(p,q,t,.040,m))
        for i in range(15):   # crown, swept up and to the side
            a=i*2.4;e=1.0+.35*((i*7)%15)/15;p=sp(a,e,1.0);q=p*1.16+np.array([.035,-.012,.055]);t=p*1.06+np.array([.095,-.06,.050+rnd.uniform(0,.035)]);o.append(lock(p,q,t,.043,m,.6))
        for i in range(9):    # fringe, swept to one side
            u=i/8;a=pi+.95-u*1.75;p=sp(a+.25,1.30,1.05);q=sp(a+.05,.92,1.17);t=sp(a-.34-.12*u,.53+.10*math.sin(i*2.3)+.06*abs(u-.45),1.085);o.append(lock(p,q,t,.047,m,.5,up=(0,-1,.4)))
    elif style=='bob':
        o.append(cap(.60,-.5,1.07))
        for i in range(24):
            a=-2.35+i*4.7/23;p=sp(a,.9,1.05);q=sp(a,.05,1.25);t=sp(a,-.70,1.13)+np.array([0,0,-.035]);t[0]*=1.05;o.append(lock(p,q,t,.043,m,.55))
        for i in range(8):
            u=i/7;p=np.array([-.045,-.06,az*1.02]);q=np.array([-.10+u*.23,-ay*1.12,az*.96]);t=np.array([-.165+u*.34,-ay*(.98-.35*abs(u-.4)),az*(.42+.12*math.sin(u*pi))]);o.append(lock(p,q,t,.036,m,.5,up=(0,-1,.4)))
    elif style=='bun':
        o.append(cap(.66,-.45,1.06))
        for i in range(22):
            a=-pi+i*2*pi/22;p=sp(a,.5-.15*math.cos(a)+(.18 if abs(a)>2.2 else -.35),1.03);q=sp(a,.95,1.10);t=np.array([0,.02,az*1.12]);o.append(lock(p,q,t,.033,m,.55))
        o.append(ball(.082,(0,.03,az*1.30),m,scale=(1,1,.86),seg=28))
        for i in range(7):
            a=i*2*pi/7;o.append(lock((math.cos(a)*.05,.03+math.sin(a)*.05,az*1.12),(math.cos(a+.8)*.115,.03+math.sin(a+.8)*.115,az*1.30),(math.cos(a+1.7)*.03,.03+math.sin(a+1.7)*.03,az*1.66),.026,m,.7))
        for q in(-1,1):o.append(lock(sp(q*2.0,.35,1.03),sp(q*2.0,.0,1.12),sp(q*1.95,-.28,1.08),.018,m))
    elif style=='side':
        o.append(cap(.70,-.42,1.045))
        for i in range(11):
            u=i/10;p=np.array([-.10+.01*u,-.10+u*.20,az*.90]);q=np.array([.02,-.14+u*.24,az*1.22]);t=np.array([.185,-.09+u*.20,az*.55]);o.append(lock(p,q,t,.036,m,.55,up=(0,0,1)))
        for i in range(12):
            a=-1.9+i*3.8/11;o.append(lock(sp(a,.45,1.03),sp(a,0,1.09),sp(a,-.38,1.04),.034,m,.5))
        for i in range(4):
            u=i/3;o.append(lock((-.09,-.09-u*.02,az*.88),(-.14-.01*u,-.10+.06*u,az*.72),(-.19,-.03+.05*u,az*.30),.026,m,.5))
    elif style=='short':
        o.append(cap(.62,-.5,1.05))
        for i in range(60):
            a=rnd.uniform(-pi,pi);e=rnd.uniform(.05 if abs(a)<2.0 else .72,1.5);p=sp(a,e,1.0);t=p*1.13+np.array([rnd.uniform(-.02,.02),-.012,.012]);o.append(lock(p,(p+t)/2*1.03,t,.027,m,.9))
    elif style=='afro':
        for i in range(150):
            a=i*2.39996;e=math.asin(min(1,(i+.5)/150*1.35-.35));
            if e<.62 and abs(((a+pi)%(2*pi))-pi)>1.95:continue
            p=sp(a,e,1.10);o.append(ball(.050+.012*rnd.random(),tuple(p),m,seg=14))
        o.append(cap(.62,-.35,1.06))
    elif style=='curl':
        P=[];
        for i in range(26):
            u=i/25;a=u*9;r=.045*(1-u*.75);P.append((math.cos(a)*r-.0+.01,-.05+math.sin(a)*r*.6,az*1.0+u*.085))
        o.append(tube(P,np.linspace(.018,.007,26),10,m))
    elif style=='bald':
        for i in range(14):
            a=-1.75+i*3.5/13;o.append(lock(sp(a,.22,1.02),sp(a,-.05,1.10),sp(a,-.38,1.04),.036,m,.6))
    if not o:return None
    f=fuse(o,m,.0085,3 if style!='afro' else 2,parent=h.g,name='hair');return f
class Person:
    def __init__(s,name,parent=None,**c):
        d=dict(skin='#e8a27c',hair='#2a1a16',top='#f0a020',pants='#2f4a7a',shoe='#d83a34',leg=.40,tor=.40,arm=.40,girth=1.0,sh=.125,style='messy',hood=True,belly=0,head=1.0);d.update(c);s.c=c=d;s.name=name
        s.root=empty(parent,name=name);s.hd=Head(empty(s.root),c);s.hg=s.hd.g.parent;s.hair=hair(s.hd,c['style'],c['hair'],c.get('seed',3)) if c['style'] else None
        tm=s.tm=mat(c['top'],.85,sheen=.45,bump=.22,bs=160,var=.06);pm=mat(c['pants'],.85,bump=.25,bs=140,var=.06);s.tr=mat(c.get('trim',c['top']),.85,bump=.2,bs=160,sheen=.3);sk=s.hd.skin
        s.T=meshobj(np.zeros((26*32,3)),gridfaces(26,32),tm,s.root,name='torso');s.hem=meshobj(np.zeros((8*32,3)),gridfaces(8,32),s.tr,s.root,name='hem');s.nk=meshobj(np.zeros((6*16,3)),gridfaces(6,16),sk,s.root,name='neck')
        if c.get('skirt'):s.skm=meshobj(np.zeros((12*40,3)),gridfaces(12,40),mat(c['pants'],.85,sheen=.3,bump=.2,bs=140),s.root,name='skirt')
        s.col=meshobj(np.zeros((30*12,3)),[(i*12+j,((i+1)%30)*12+j,((i+1)%30)*12+(j+1)%12,i*12+(j+1)%12) for i in range(30) for j in range(12)],s.tr,s.root,name='collar')
        s.ov=[]
        for (col,u0,u1,w0,w1,wm,of) in c.get('over',[]):
            s.ov.append((meshobj(np.zeros((16*9,3)),gridfaces(16,9,False,False),mat(col,.7,bump=.15,bs=150),s.root,name='over'),u0,u1,w0,w1,wm,of))
        s.legs=[];s.arms=[];s.hands=[]
        for q in(-1,1):
            l=meshobj(np.zeros((18*20,3)),gridfaces(18,20),pm if not c.get('skirt') else mat(c.get('sock','#f4ead8'),.8),s.root,name='leg');cu=meshobj(np.zeros((6*20,3)),gridfaces(6,20),pm,s.root,name='cuff');f=empty(s.root);s.shoe(f,c['shoe'],q);s.legs.append((q,l,cu,f))
            a=meshobj(np.zeros((22*18,3)),gridfaces(22,18),tm,s.root,name='arm');cf=meshobj(np.zeros((6*18,3)),gridfaces(6,18),s.tr,s.root,name='wrist');s.arms.append((q,a,cf))
            H={}
            for h in('open','relax','fist','point','grip','flat'):
                o=bpy.data.objects.new('hand',hand_mesh(h));link(o,s.root);o.material_slots[0].link='OBJECT';o.material_slots[0].material=sk;H[h]=o
            s.hands.append(H)
        s.mat={};s.seed=abs(hash(name))%1000 if False else sum(map(ord,name));s.K=Keys(BASE);s.extra=None;s.bk=empty(s.root,name='back')
    def shoe(s,g,col,q):
        k=s.c.get('shoes',1.12);m=mat(col,.45,coat=.3,bump=.05,bs=80);w=mat('#f6f2ea',.6)
        a=[ball(.058,(0,-.052,.040),m,scale=(1.0,1.25,.80),seg=24),ball(.050,(0,.025,.052),m,scale=(.95,1.05,1.05),seg=24),cyl(.044,.041,.045,(0,.022,.062),m,seg=20)];f=fuse(a,m,.007,6,parent=g,name='shoe');f.scale=(k,k,k)
        P=[];
        for i in range(32):
            t=2*pi*i/32;x=math.cos(t)*.058*(1+.06*math.sin(-t));y=math.sin(t)*.108-.022;P.append((x,y))
        v=[(x*r,(y+.022)*r-.022,z) for z,r in((0,.93),(.006,1.0),(.022,1.0),(.027,.95)) for x,y in P];o=meshobj(v,gridfaces(4,32),w,g);o.scale=(k,k,k)
        for i in range(3):
            o=tube([(-.022,-.040-i*.021,.083-i*.0085),(0,-.043-i*.021,.0885-i*.0085),(.022,-.040-i*.021,.083-i*.0085)],.0042,8,w,g);o.scale=(k,k,k)
    def hide(s,h):
        for o in s.root.children_recursive:o.hide_render=h
    def apply(s,p,t):
        c=s.c;leg,tor,arm,g=c['leg'],c['tor'],c['arm'],c['girth']
        s.root.location=(p['x'],p['y'],p['z']);s.root.rotation_euler=(0,0,p['yaw'])
        run=p['run'];ph=p['ph']*2*pi;br=math.sin(t*2.3+s.seed)*.004
        hz=p['hz'];lean=p['lean'];tw=p['twist'];side=p['side'];A={k:p[k] for k in('Lx','Ly','Lz','Rx','Ry','Rz')};F=[]
        if run>0:
            hz+=run*(.030*abs(math.sin(ph))-.030);lean+=.20*run*c.get('runlean',1);tw+=.26*run*math.sin(ph);side+=.05*run*math.sin(ph)
            if p.get('armrun',1):
                for q,n in((-1,'L'),(1,'R')):
                    sw=math.sin(ph+(0 if q<0 else pi));r=run
                    A[n+'x']+=(.42-A[n+'x'])*r;A[n+'y']+=((.30+.52*sw)-A[n+'y'])*r;A[n+'z']+=((-.55+.22*max(0,sw)+.05*sw)-A[n+'z'])*r
        sq=p['sq'];wid=1/math.sqrt(max(.3,sq));pel=np.array([p['hx'],0,(leg+.045+hz)]);tl=tor*sq
        # spine
        up=np.array([math.sin(side)*math.cos(lean),-math.sin(lean),math.cos(lean)*math.cos(side)]);nk=pel+up*tl;mid=pel+np.array([up[0]*.25,up[1]*.22,1.0])*tl*.5
        n=26;cr=bez([pel,mid,nk],n);u=np.linspace(0,1,n);bw=c.get('prof',[(0,.112,.088),(.12,.120,.094),(.35,.114,.090),(.62,.118,.088),(.80,.112,.082),(.92,.088,.070),(1,.055,.052)])
        U=[q[0] for q in bw];rx=np.interp(u,U,[q[1] for q in bw]);ry=np.interp(u,U,[q[2] for q in bw])
        rx=np.convolve(np.pad(rx,2,'edge'),[.1,.2,.4,.2,.1],'valid')*g*wid;ry=np.convolve(np.pad(ry,2,'edge'),[.1,.2,.4,.2,.1],'valid')*g*wid*(1+br*2)
        be=c['belly'];ry=ry*(1+be*np.exp(-((u-.28)/.26)**2));rx=rx*(1+be*.45*np.exp(-((u-.28)/.28)**2))
        T=nrm(np.gradient(cr,axis=0));ang=tw*u;X=np.stack([np.cos(ang),np.sin(ang),0*u],1);X=nrm(X-T*(X*T).sum(1)[:,None]);Y=np.cross(T,X)
        off=-Y*(be*.045*np.exp(-((u-.28)/.26)**2))[:,None];setv(s.T,loft_v(cr+off,X,Y,rx,ry,32,.92))
        for o,u0,u1,w0,w1,wm,of in s.ov:
            uu=np.linspace(u0,u1,16);w=np.interp(np.linspace(0,1,16),[0,.5,1],[w0,wm,w1]);G=lambda a:np.stack([np.interp(uu,u,a[:,i]) for i in range(3)],1);CC=G(cr+off);XX=nrm(G(X));YY=nrm(G(Y));r1=np.interp(uu,u,rx)+of;r2=np.interp(uu,u,ry)+of
            xs=np.linspace(-1,1,9)[None]*w[:,None];an=np.arcsin(np.clip(xs/r1[:,None],-1,1));cc_=np.sign(np.sin(an))*abs(np.sin(an))**.92;ss_=-np.cos(an)**.92;setv(o,(CC[:,None]+XX[:,None]*(r1[:,None]*cc_)[...,None]+YY[:,None]*(r2[:,None]*ss_)[...,None]).reshape(-1,3))
        hc=cr[0]+T[0]*np.linspace(-.030,.022,8)[:,None];hr=np.array([.98,1.11,1.15,1.16,1.16,1.15,1.10,.98]);setv(s.hem,loft_v(hc+off[0],np.tile(X[0],(8,1)),np.tile(Y[0],(8,1)),rx[0]*hr,ry[0]*hr,32,.92))
        bi=15;ZZ=T[bi];YY_=-Y[bi]*-1;s.bk.matrix_local=MX(((X[bi][0],Y[bi][0],T[bi][0],cr[bi][0]+Y[bi][0]*ry[bi]),(X[bi][1],Y[bi][1],T[bi][1],cr[bi][1]+Y[bi][1]*ry[bi]),(X[bi][2],Y[bi][2],T[bi][2],cr[bi][2]+Y[bi][2]*ry[bi]),(0,0,0,1)))
        # head
        hp=p['hp']+lean*.35;NQ=MX.Rotation(p['hy']+tw*.55,3,'Z')@MX.Rotation(p['hr']+side*.45,3,'Y')@MX.Rotation(hp,3,'X')
        hs=s.hd.S;nl=c.get('neck',.022);nt=nk+up*nl*.6;hc=V(nt)+NQ@V((0,-.012,nl*.5+s.hd.az*hs*.93));s.hg.location=hc;s.hg.rotation_euler=NQ.to_euler();q2=1+(1-sq)*-.55;s.hg.scale=(1/math.sqrt(q2),1/math.sqrt(q2),q2)
        nb=np.linspace(0,1,6)[:,None];np0=nk-up*.03;np1=np.array(hc)-np.array(NQ@V((0,-.02,.10*hs)));setv(s.nk,tube_v(np0+(np1-np0)*nb,c.get('neckr',.050),16))
        # collar or hood
        a=np.linspace(0,2*pi,30,endpoint=False);cx,cy=X[-3],Y[-3];hood=c['hood'];R0=(.074 if hood else .058)*max(g,.9);rr=(.030 if hood else .017)*(1+(.75 if hood else 0)*np.clip(np.sin(a),0,1)**2);cc=cr[-3]+T[-3]*(.020 if hood else .024)+cy*(.018 if hood else .0)
        P=cc+cx*(np.cos(a)*R0*1.05)[:,None]+cy*(np.sin(a)*R0*.95)[:,None]+T[-3]*((np.sin(a)*.022) if hood else np.sin(a)*.006)[:,None];rad=nrm(P-cc);b=np.linspace(0,2*pi,12,endpoint=False);setv(s.col,(P[:,None]+rad[:,None]*(rr[:,None]*np.cos(b))[...,None]+T[-3][None,None]*(rr[:,None]*np.sin(b))[...,None]*.95).reshape(-1,3))
        # arms
        k=20;sc0=cr[k];sx,sy=X[k],Y[k];st=T[k];s.wr={}
        for (q,am,cf),H,nn in zip(s.arms,s.hands,'LR'):
            sh=sc0+sx*q*(c['sh']*g**.6)*wid+st*.004;h=sh+(sx*q*(A[nn+'x']*arm-.10*arm)-sy*A[nn+'y']*arm+np.array([0,0,1.])*A[nn+'z']*arm)
            d=h-sh;L=np.linalg.norm(d);mx=arm*.985
            if L>mx:h=sh+d/L*mx;L=mx;d=h-sh
            up1=arm*.52;fo=arm*.48;dn=d/L;ca=np.clip((up1**2+L*L-fo**2)/(2*up1*L),-1,1);hint=np.array([0,0,-1.])*.9+sx*q*.75+sy*.35;hint=hint-dn*hint.dot(dn);hint/=np.linalg.norm(hint)+1e-9
            el=sh+dn*up1*ca+hint*up1*math.sqrt(max(0,1-ca*ca));ins=sh-sx*q*.080*g**.6+st*.026
            C=crom([ins,sh*.6+(ins)*.4,sh+(el-sh)*.45,el,el+(h-el)*.5,h],44);C=C[::2][:22] if len(C)>=44 else C
            C=np.vstack([C[:21],h]);uu=np.linspace(0,1,22);r=np.interp(uu,[0,.15,.5,.62,.9,1],[.044,.061,.050,.049,.045,.042])*c.get('armr',1)*g**.5;setv(am,tube_v(C,r,18))
            f=nrm(h-el);ce=h+f*np.linspace(-.022,.016,6)[:,None];setv(cf,tube_v(ce,np.array([.040,.047,.049,.049,.047,.038])*c.get('armr',1)*g**.5,18))
            bend=p[nn+'b'];inw=-sx*q;inw=nrm(inw-f*inw.dot(f));ref=np.array([0,-1.,-.6]);w=np.cross(f,inw);w=w*(1 if w.dot(ref)>=0 else -1);ro=p[nn+'r'];pal=inw*math.cos(ro)+w*math.sin(ro);dr=nrm(f*math.cos(bend)+pal*math.sin(bend));pal=nrm(pal-dr*pal.dot(dr));Yl=-pal;Xl=np.cross(Yl,dr)*(1 if q>0 else -1)
            hs2=c.get('hand',1.0);M=MX.Identity(4)
            for i in range(3):M[i][0],M[i][1],M[i][2],M[i][3]=Xl[i]*hs2,Yl[i]*hs2,dr[i]*hs2,(h+f*.030)[i]
            for nm,o in H.items():
                v=nm==p[nn+'h'];o.hide_render=not v or not p['vis']
                if v:o.matrix_local=M
            s.wr[nn]=M
        # legs
        for q,l,cu,f in s.legs:
            n1='fl' if q<0 else 'fr';hip=pel+np.array([q*.052*g,0,-.01]);fx,fy,fz=q*c.get('stance',.075)*g+p[n1+'x'],-p[n1+'y'],p[n1+'z'];pt=p['fp'] if q<0 else p['fq']
            if run>0:
                a=ph+(pi if q<0 else 0);fy+=-run*c.get('stride',.20)*math.sin(a)*-1;li=max(0,math.cos(a));fz+=run*.13*li;pt+=run*(.75*max(0,-math.sin(a+.6)) -.25*max(0,math.sin(a)))
                fy*=1
            an=np.array([fx,fy+.012,fz+.075]);d=an-hip;L=np.linalg.norm(d);tot=leg-.022
            if L>tot:an=hip+d/L*tot;fz=an[2]-.075;fy=an[1]-.012;L=tot;d=an-hip
            up1=tot*.5;dn=d/L;ca=np.clip(L/2/up1,-1,1);hint=np.array([q*.18,-1.,.1]);hint=nrm(hint-dn*hint.dot(dn));kn=hip+dn*up1*ca+hint*up1*math.sqrt(max(0,1-ca*ca));C=crom([hip+np.array([0,0,.03]),hip*.6+kn*.4,kn,kn*.45+an*.55,an],18);uu=np.linspace(0,1,18);r=np.interp(uu,[0,.3,.55,1],[.058,.060,.053,.050])*g**.5*c.get('legr',1);setv(l,tube_v(C,r,20))
            f2=nrm(C[-1]-C[-3]);setv(cu,tube_v(C[-1]+f2*np.linspace(-.026,.008,6)[:,None],np.array([.048,.057,.059,.059,.057,.046])*g**.5*c.get('legr',1),20));cu.hide_render=bool(c.get('skirt'))
            f.location=(an[0],an[1]-.012,an[2]-.075+max(0,math.sin(pt))*.045);f.rotation_euler=(pt,0,q*.16)
        if c.get('skirt'):
            uu=np.linspace(0,1,12);C2=pel+np.array([0,0,.03])+np.array([0,0,-1.])*(uu*c['skirt'])[:,None]+np.array([-side,lean*.3,0])*(uu*.1)[:,None];r=(.108+.085*uu**1.2)*g;v=loft_v(C2,np.tile([1.,0,0],(12,1)),np.tile([0,1.,0],(12,1)),r,r*.86,40);w=np.tile(np.sin(np.arange(40)*2*pi/40*8+t*0),12)*np.repeat(uu,40)*.008;v[:,0]*=1+w*2;v[:,1]*=1+w*2;setv(s.skm,v)
        # face
        e={k:p[k] for k in('ms','mo','mw','mr','mk','bl','br','ba','bc','up','lo','lt','ps','gx','gy')}
        if p['talk']>0:
            o,rn,wd=s.vis(t) if hasattr(s,'vis') and s.vis else (abs(math.sin(t*14))*.6,.2,0);e['mo']=e['mo']*.25+o;e['mr']=e['mr']*.3+rn;e['mw']=e['mw']*(1+wd*.25)
        bt=(t*.37+s.seed*.137)%1.0;b=max(0,1-abs((bt-.5)/.030)) if e['up']>.3 and p.get('blink',1) else 0
        s.hd.apply(e,min(1,b*1.3));
        if s.extra:s.extra(s,p,t)
    def add(s,o,loc=(0,0,0)):
        """fix a prop to the head"""
        o.parent=s.hd.g;o.location=loc;return o
def expr(n):return dict(FACE[n],face=n)
def studio(w=720,h=1280,samples=6):
    R.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=samples;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=6;c.use_adaptive_sampling=False;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=3
    R.use_persistent_data=True;R.resolution_x=w;R.resolution_y=h;R.image_settings.file_format='PNG';R.image_settings.compression=5
    sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Punchy'
