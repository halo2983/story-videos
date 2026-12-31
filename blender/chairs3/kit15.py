"""Too Many Chairs, part 3: names, a net of light, a moth that comes undone like a sweater, one chair left"""
import p2
from p2 import *
P2=dict(SHOTS);SHOTS.clear()
def standing(p,g=1,**k):
    A=Act(p,x=0,y=0).K(-1,k.pop('pose','rest'),k.pop('face','worry'),**k).go();A(0);bpy.context.view_layer.update();return Baked(ghost(p) if g else p)
def crowdS(mood='worry',n=6,g=1):
    if mood=='shout':
        U=dict(Rp=2.5,Re=.5,Ro=.45,Rf=1.0,hp=-.12);S_=[dict(face='yell',ba=0,**U),dict(face='joy',Lp=2.5,Le=.5,Lo=.45,Lf=1.0,hp=-.1),dict(face='yell',ba=0,Lp=2.6,Rp=2.6,Lo=.4,Ro=.4,Le=.3,Re=.3,hp=-.15),dict(face='laugh',**U),dict(face='yell',ba=0,Lp=1.9,Rp=1.9,Le=1.8,Re=1.8,Lo=.1,Ro=.1),dict(face='joy',**U)]
    elif mood=='joy':U=dict(Rp=2.5,Re=.5,Ro=.45,Rf=.05);S_=[dict(face='joy',**U),dict(face='laugh'),dict(face='joy',Lp=2.5,Rp=2.5,Lo=.4,Ro=.4,Le=.3,Re=.3),dict(face='smile'),dict(face='laugh',**U),dict(face='joy')]
    else:S_=[dict(face='worry',hy=.2),dict(face='shock',hp=.2,gy=-1),dict(face='sad'),dict(face='worry',hy=-.3),dict(face='shock',Lp=1.0,Rp=1.0,Le=1.0,Re=1.0,hp=.25,gy=-1),dict(face='worry',Lp=1.7,Le=1.9,Lo=.1)]
    return [standing(folk8(i%5),g,**k) for i,k in enumerate(S_[:n])]
def crowdJ(n=6):
    """everybody back at the table: no gold rim any more"""
    U=dict(Lp=.95,Rp=.95,Le=.85,Re=.85,Lo=-.1,Ro=-.1);L_=[];S_=[dict(face='joy',**U),dict(face='laugh',hy=.3,Rp=2.3,Re=.7,Ro=.45,Rf=.05),dict(face='smile',hy=-.3,**U),dict(face='joy',hr=.12,**U),dict(face='laugh',**U),dict(face='smile',hy=.35,**U)]
    for i,k in enumerate(S_[:n]):
        p=folk8(i%5);A=Act(p,x=0,y=-.02,z=sitz(p)).K(-1,'rest',k.pop('face'),**{**SIT,**k}).go();A(0);bpy.context.view_layer.update();L_.append(Baked(p))
    return L_
class Web:
    """lines of light between people: E = [(a,b,t0)]"""
    def __init__(s,E,k=14,r=.012,e=3.2):s.A=np.array([e_[0] for e_ in E],float);s.B=np.array([e_[1] for e_ in E],float);s.T=np.array([e_[2] for e_ in E],float);s.n=len(E);s.k=k;s.o=curves(np.zeros((s.n,k,3)),np.full(k,r),yarnG(e),None,'nomask_web');s.o.visible_shadow=False
    def __call__(s,t,sag=.35,dur_=.28,A=None,B=None):
        a=s.A if A is None else np.asarray(A,float);b=s.B if B is None else np.asarray(B,float);g=np.clip((t-s.T)/dur_,0,1)[:,None];u=np.linspace(0,1,s.k)[None]*g;P_=a[:,None]+(b-a)[:,None]*u[...,None];P_[...,2]-=sag*4*u*(1-u)*np.linalg.norm(b-a,axis=1)[:,None]*.30;P_[...,2]+=.02*np.sin(u*20+t*14);setc(s.o,P_)
def links(P_,near=2.6,maxn=2.2,seed=1,t0=.1,sp=.09,c=(0,0)):
    r=random.Random(seed);P_=[tuple(p) for p in P_];E=[]
    for i,p in enumerate(P_):
        D_=sorted((math.dist(p,q),j) for j,q in enumerate(P_) if j!=i)
        for d,j in D_[:3]:
            if d<near and (j>i or r.random()<.35):E.append((p,P_[j],t0+sp*math.hypot(p[0]-c[0],p[1]-c[1])+r.uniform(0,.12)))
        if r.random()<.35 and len(D_)>9:j=D_[r.randrange(5,min(16,len(D_)))][1];E.append((p,P_[j],t0+.35+sp*math.hypot(p[0]-c[0],p[1]-c[1])))
    return E
class UnMoth(Moth):
    """the wings come undone from the outside in; loose wool flies off the edge"""
    def __init__(s,K=20,n=150,seed=2):
        super().__init__(K);s.X0=[(w[3].copy(),w[4].copy()) for w in s.w];g=np.random.default_rng(seed);s.n=n;s.r=g.random((n,5));s.cu=curves(np.zeros((n,26,3)),.0030*K*np.linspace(1,.6,26),yarnG(2.2),None,'nomask_un');s.cu.visible_shadow=False
    def undo(s,e,t,*a,**k):
        """e 0..1"""
        W_=[]
        for i,((X0,Z0),w) in enumerate(zip(s.X0,s.w)):
            q,part,o,_,_,u=w;R_=np.hypot(X0,Z0)+1e-6;an=np.arctan2(Z0,X0);rho=1.20*(1-e)**.85+.05*np.sin(an*9+e*40)*(e>0)*(1-e)+.03;f=np.minimum(1,rho/R_);W_.append((q,part,o,X0*f,Z0*f,u))
        s.w=W_;s(*a,**k);bpy.context.view_layer.update();P_=[]
        for (q,part,o,X,Z,u) in s.w:
            na=X.shape[1];M=np.array(o.matrix_world);v=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3)[-na:];P_.append(v@M[:3,:3].T+M[:3,3])
        P_=np.concatenate(P_);c=np.array(s.P((0,0,0)));r=s.r;i=(r[:,0]*len(P_)).astype(int);p=P_[i];d=p-c;d/=np.linalg.norm(d,axis=1)[:,None]+1e-6;x=np.linspace(0,1,26)[None];L_=(s.K*(.10+.45*r[:,1])*min(1,e*7)*(1-.5*e))[:,None];ph=(r[:,2]*6.28)[:,None]+t*5;w_=.10*s.K*r[:,3][:,None]*x
        Q_=p[:,None]+d[:,None]*(L_*x)[...,None];Q_[...,0]+=w_*np.cos(ph+x*11);Q_[...,2]+=w_*np.sin(ph+x*11)-.10*s.K*x*x*r[:,4][:,None];Q_[...,1]+=w_*.6*np.sin(ph*1.3+x*9);setc(s.cu,Q_);s.edge=P_;return s
class Coils:
    """loose wool in the air"""
    def __init__(s,n=90,k=30,r=.03,seed=3,e=2.0):g=np.random.default_rng(seed);s.n=n;s.k=k;s.r=g.random((n,6));s.d=g.normal(size=(n,3));s.d/=np.linalg.norm(s.d,axis=1)[:,None];s.o=curves(np.zeros((n,k,3)),r*np.linspace(1,.7,k),yarnG(e),None,'nomask_coil');s.o.visible_shadow=False
    def __call__(s,P_,size,t=0,op=1.0):
        """P_ n x 3 centres"""
        r=s.r;x=np.linspace(0,1,s.k)[None];a=x*(9+8*r[:,:1])+r[:,1:2]*6.28+t*(1+2*r[:,2:3]);R_=size*(.4+.8*r[:,3:4])*(.35+.65*x)*op;y=np.stack([R_*np.cos(a),R_*np.sin(a)*(.4+.5*r[:,4:5]),size*1.8*(x-.5)*(.5+r[:,5:6])*op+R_*.4*np.sin(a*.5)],2);setc(s.o,np.asarray(P_)[:,None]+y)
def newsleeve(p,c='#2f8f8a'):
    q,a_,u,e=p.arms[1];m=cloth8(c,'knit')
    for g in(u,e):
        for o in g.children_recursive:
            if o.type=='CURVES':o.hide_render=True
            elif o.type=='MESH':
                for i,x in enumerate(o.data.materials):
                    if x and x.name.startswith('cloth'):o.data=o.data.copy();o.data.materials[i]=m
    return p
def steam(pos,t,S_=None):pass
def longtable(y0,n,w=1.0):
    for i in range(n):table9(0,y0+1.55*i,w,1.55,.72)
