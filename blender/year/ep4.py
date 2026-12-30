from kit5 import *
from kit3 import flower,bus,addglow
SHOTS.clear()
def M_(t,t0,d=.3):return ss((t-t0)/d)
def key(x=-1.4,y=-2.4,z=2.0,e=75,c='#ffe6c0',s=1.4,look=(0,0,1.0)):return light('AREA',(x,y,z),e,c,s,look=look)
def townsfolk(i):return [lambda:finch(),lambda:folk(1),lambda:folk(0),lambda:mum(1),lambda:folk(2),lambda:folk(5),lambda:ep1.baker(),lambda:folk(3),lambda:teacher(),lambda:folk(4)][i%10]()
def little(**k):return milo4(s=.52,head=1.34,pwc=SIL,**k)
# =============================================================== 0..6 the string
@shot(0)
def _():
    sky5('night');roofset('night');c=camera(33);A=Act(milo5(),y=0,yaw=-.20).K(-1,'rest','dead4',Rp=2.50,Ro=.05,Re=.15,hp=-.05).go(lambda t,q:(lambda k:dict(z=.20*k,Ll=.22*k,Rl=-.10*k,Lk=.35*k,Rk=.15*k))(math.sin(pi*min(1,max(0,(t-.50)/.55)))));m=Moon(7.6);S_=String();key()
    def ex(t,u):m((1.6+.35*math.sin(t*1.2),30,20.9+.25*math.sin(t*1.7)),turn=.10*t);S_(hand(A.p),m.knot(),.015,t,.05)
    return show(c,[A],((.30,-5.0,.22),(.05,0,2.18),(.18,-4.5,.25),(.05,0,2.02)),ex)
@shot(1)
def _():
    sky5('night');roofset('night',rows=5);c=camera(42);A=Act(milo5(),x=-.10,yaw=.16).K(-1,'rest','cool',Rp=1.15,Ro=-.42,Re=1.55).K(.5,hy=-.16,hz=.02).go();S_=String(r=.010);m=Moon(3.4,face=0);key(e=80)
    def ex(t,u):m((-4.6,34,9.6),turn=.3+.1*t);S_(hand(A.p),(.62,.4,6),.0,t,.02)
    return show(c,[A],((.25,-2.55,.95),(0,0,1.02),(.12,-2.15,.95),(0,0,1.04)),ex)
def dstreet(seed=1):
    sky5('gold');street(seed=seed,n=8);clouds5(((-16,74,16,4.2),(18,80,20,5.0)),'#fff0e0')
@shot(2)
def _():
    dstreet();c=camera(30);L=[Act(p,x=x,yaw=pi+dy).K(-1,'rest','smile',run=.55,swing=.6,hp=-.30).K(tt,**kw).go(lambda t,q,y=y,k=k:dict(y=y+1.5*t,ph=t*1.7+k)) for p,x,y,dy,k,tt,kw in((folk(1,s=.80),-.48,.0,-.12,0,.35,dict(Rp=2.45,Ro=.35)),(folk(2,s=.86),.50,.2,.12,.4,.5,dict(hy=.35)))];m=Moon(5.6,em=.60,hc='#fff0c8')
    def ex(t,u):h=t*2.1;m((-1.2+2.2*(t/dur()),44+1.5*t,17.2+.8*abs(math.sin(h*pi/2*1.1))),turn=.2*t)
    return show(c,L,lambda t,u:((.0,-3.9+1.5*t,.62),(.0,4+1.5*t,2.65)),ex)
@shot(3)
def _():
    dstreet();c=camera(30);A=Act(milo5(),x=-.22,yaw=-.06).K(-1,'rest','dead4',Rp=2.35,Ro=.10,Re=.2,run=.55,swing=.0).K(w('just')-.1,'rest','cool',Rp=2.35,Ro=.10,Re=.2,run=.55,swing=0,hy=.35).go(lambda t,q:dict(y=.55-.95*t,ph=t*1.5,Rp=q['Rp']))
    L=[Act(p,x=x,y=y,yaw=yw).K(-1,'point','shock',Rp=2.4,Ro=.2,hp=-.2).K(.35,'rest','shock',hp=0,lean=-.08).K(1.2,'shrug','worry').go() for p,x,y,yw in((folk(1,s=.80),1.62,3.1,-.3),(folk(2,s=.86),.78,1.9,-.30))];m=Moon(5.6,em=.60,hc='#fff0c8');S_=String()
    def ex(t,u):m((4.4,40,23.2),turn=.2*t);S_(hand(A.p),m.knot(),.006,t,.04)
    return show(c,L+[A],lambda t,u:((.12,-3.35-.72*t,.70),(.02,2-.72*t,1.90)),ex)
def park():
    sky5('day');clouds5();hills(0);meshobj([(-90,-30,0),(90,-30,0),(90,90,0),(-90,90,0)],[(0,1,2,3)],mat('#74cc4e',1,var=.14,bump=.5,bs=6));[dup(tree(i%3),(x,y,0),i,s) for i,(x,y,s) in enumerate([(-5.5,7,1.1),(5.8,8,1.2),(-9,14,1.4),(9.5,15,1.3),(-3.5,20,1.2),(4,22,1.3)])];r=random.Random(1);[flower(r.uniform(-3,3),r.uniform(-1,5),['#ff5a7a','#ffffff','#ffd23f'][i%3],.8) for i in range(24)]
@shot(4)
def _():
    park();c=camera(27);A=Act(milo5(),y=.0,yaw=-.05).K(-1,'rest','dead4',Rp=2.5,Ro=.05,Re=.15).K(.6,gx=-.9,hy=-.12).go();S_=String();m=Moon(4.7,em=.75,halo=1,hc='#ffffff');K_=[];L=[A]
    for i,(p,x,y,cc) in enumerate(((folk(0,s=.8),-1.15,1.6,('#ff4d5a','#ffd23f')),(folk(5,s=.85),1.2,1.9,('#8a4af0','#4ae0c0')),(folk(3,s=.8),-.1,3.4,('#ff8a2a','#ffffff')))):
        a=Act(p,x=x,y=y,yaw=-x*.25).K(-1,'point','laugh',Rp=2.5,hp=-.1).go(lambda t,q,i=i:dict(hz=.05*abs(math.sin(t*9+i))));L.append(a);K_.append((a,*kite(*cc,s=.95),String(n=20,r=.006,k=.0010),V(((-1.55,4.4,4.5),(1.75,5,4.0),(.55,8,5.9))[i])))
    def ex(t,u):
        m((-.6,40,25.5),turn=.1*t);S_(hand(A.p),m.knot(),.01,t,.03)
        for i,(a,g,f,s_,p) in enumerate(K_):f(t+i);g.location=p+V((.18*math.sin(t*2+i),0,.12*math.sin(t*3+i)));s_(hand(a.p),g.location,.04,t)
    return show(c,L,((.25,-4.0,.40),(0,1.5,2.25),(.05,-3.6,.40),(0,1.5,2.30)),ex)
@shot(5)
def _():
    park();c=camera(31);A=Act(milo5(),x=-.78,y=.15,yaw=.45).K(-1,'rest','dead4',Rp=1.75,Ro=.0,Re=.25).K(.9,hy=.2,gx=.8).go();F_=Act(finch(),x=.66,y=.55,z=.24,yaw=-.5).K(-1,'point','smile',Rp=2.2,Lp=1.9,Re=.3,Le=.5).K(.7,'joy',hp=-.1).go(lambda t,q:dict(hz=.03*abs(math.sin(t*7))));box((.75,.6,.24),(.66,.55,.12),D('#b8703a'),bev=.03);box((.5,.4,.34),(.12,-.05,.17),mat('#d8a860',.9,bump=.8,bs=14),bev=.08);[box((.16,.12,.10),(.02+.1*i,-.05,.36),knit(SOX[i][0]),bev=.04) for i in range(3)]
    S_=String(r=.013);X=[sock(*SOX[i],s=.80) for i in range(5)]
    def ex(t,u):
        S_(hand(A.p),(.62,-.1,3.7),.012,t)
        for i,g in enumerate(X):
            q=S_.P[int((.13+.165*i)*47)];g.location=q+V((0,-.02,-.01));g.rotation_euler=(.10*math.sin(t*3+i),.22*math.sin(t*3.4+i*.9),.2)
    return show(c,[A,F_],((.10,-4.5,1.35),(-.05,.3,1.50),(.05,-4.05,1.40),(-.05,.3,1.53)),ex)
@shot(6)
def _():
    sky5('day');street(seed=4,n=7);clouds5();c=camera(29);b=bus();b.rotation_euler=(0,0,-1.18);A=Act(milo5(),x=.0,y=0,yaw=.0).K(-1,'rest','dead4',Lp=2.75,Lo=.0,Le=.05,Rp=2.1,Ro=-.15,Re=.55).K(.8,'rest','tired' if 0 else 'dead4',Lp=2.75,Lo=0,Le=.05,Rp=2.1,Ro=-.15,Re=.55,hy=.3,gx=.6).go();S_=String(r=.013);G=Act(folk(3,s=.9),x=-1.05,y=.45,yaw=1.1).K(-1,'straps','worry',lean=1.0,Ll=.7,Rl=.7,Lk=1.0,Rk=1.0,hz=-.18,Lp=1.4,Rp=1.4,hp=-.4).go();k=cat();k['g'].scale=(.7,)*3
    def ex(t,u):b.location=(.12,.35,1.66+.015*math.sin(t*5));S_(hand(A.p),(1.15,-1.2,6),0,t);k['g'].location=(1.05-.28*t,.25,.0);k['g'].rotation_euler=(0,.03*math.sin(t*9),-1.3);k['eyes'](1)
    return show(c,[A,G],((.35,-5.0,.75),(0,0,1.50),(.2,-4.6,.75),(0,0,1.58)),ex)
# =============================================================== 7..13 Baron Snip
class Conf:
    """bits of cut ribbon fluttering down"""
    def __init__(s,n=50,box_=((-2.2,2.2),(-1,4),(0,5)),seed=4):
        r=random.Random(seed);cs=['#ff4d6a','#ffd23f','#3ac0f0','#7ad04a','#ff8a3a','#ffffff'];s.b=box_;s.L=[(box((.05,.012,.22),(0,0,0),D(cs[i%6],.5),bev=0),V([r.uniform(*q) for q in box_]),r.uniform(0,6),r.uniform(.7,1.3)) for i in range(n)]
    def __call__(s,t,v=1.1):
        z0,z1=s.b[2]
        for o,p,h,q in s.L:o.location=(p.x+.15*math.sin(t*3+h),p.y,z0+((p.z-v*q*t)%(z1-z0)));o.rotation_euler=(t*4*q+h,h+t*2,h*2)
@shot(7)
def _():
    plaza('gold');c=camera(27);box((1.9,16,.03),(0,3,.015),D('#d6246e',.9),bev=.01);A=Act(snip(),yaw=0).K(-1,'fists','smug',run=.62,swing=.7).go(lambda t,q:dict(y=1.75-1.05*t,ph=t*1.35));P_=[Act(porter(i),x=x).K(-1,'up','flat',Lp=2.75,Rp=2.75,Lo=.05,Ro=.05,run=.5,swing=0).go(lambda t,q,y=y:dict(y=y-1.05*t,ph=t*1.35)) for i,(x,y) in enumerate(((-.95,2.9),(.95,2.9),(-.95,4.3),(.95,4.3)))];z=Scissors(3.3);cf=Conf(40)
    def ex(t,u):z.g.location=(.72,3.9-1.05*t,3.0+.05*abs(math.sin(t*8.5)));z.g.rotation_euler=(.10,.22+.05*math.sin(t*4),0);z(.24+.12*math.sin(t*5));cf(t)
    return show(c,[A]+P_,lambda t,u:((.42,-3.5-.45*t,.32),(.0,1.0,1.05+.62*ss((t-.35)/.8)),.03),ex)
def handsc(p,i=1,k=.42):z=Scissors(k,.07,p.arms[i][3]);z.g.location=(0,-.03,-.30-.40*k);z.g.rotation_euler=(pi,0,0);return z
class Ribbon:
    def __init__(s,c='#ff3f68',w=.085):s.w=w;s.o=[meshobj(np.zeros((20*8,3)),gridfaces(20,8),mat(c,.5,sheen=.4)) for _ in(0,1)]
    def __call__(s,t,A,B,x0=0,cut=None):
        A,B=V(A),V(B)
        for q,o in zip((-1,1),s.o):
            u=np.linspace(0,1,20);E_=A if q<0 else B;e=0 if cut is None else max(0,t-cut);k=1-math.exp(-e*7);x=E_.x+(x0-E_.x)*u*(1-.35*k);z=E_.z-.10*4*u*.25*(2-u)-k*(.95*u**1.6)+.04*np.sin(u*9+t*7)*k;y=E_.y-.10*k*np.sin(u*7+t*5);setv(o,tube_v(np.stack([x,y+0*u,z],1),s.w,8,.12,(0,-1,.0)))
@shot(8)
def _():
    plaza('gold',bunting=1);c=camera(33);p=snip();A=Act(p,x=.0,y=.5,yaw=.08).K(-1,'point','grin',Rp=1.05,Ro=-.25,Re=.75,Lp=-.25,Lo=.75,Le=1.2).K(.55,'point','brag',Rp=2.4,Ro=.35,Re=.3,Lp=-.25,Lo=.75,Le=1.2,hp=-.12).go();z=handsc(p);rb=Ribbon();gd=mat('#ffc83a',.25,metal=.75,em=.1);[cyl(.05,.05,1.15,(q*1.25,-.15,0),gd) for q in(-1,1)];[ball(.09,(q*1.25,-.15,1.18),gd) for q in(-1,1)];cf=Conf(45);L=[Act(porter(i),x=x,y=2.0).K(-1,'hold','smile').go(lambda t,q,i=i:dict(Lo=-.16+.14*math.sin(t*22+i),Ro=-.16+.14*math.sin(t*22+i))) for i,x in enumerate((-1.25,1.25))]
    def ex(t,u):z(.42 if t<.28 else max(0,.42-(t-.28)*6) if t<.6 else .25);rb(t,(-1.25,-.15,1.08),(1.25,-.15,1.08),.12,.34);cf(t)
    return show(c,[A]+L,((-.3,-4.3,1.0),(0,.4,1.52),(-.05,-3.8,1.0),(0,.4,1.58)),ex)
@shot(9)
def _():
    sky5('gold');clouds5(((-16,74,18,4.2),(18,80,22,5.0)),'#fff0e0');hills(0);g=mat('#74c05a',1,var=.14,bump=.5,bs=6);[box((40,70,2.4),(q*23.3,18,-1.2),g,bev=.3) for q in(-1,1)];meshobj([(-9,-20,-1.6),(9,-20,-1.6),(9,70,-1.6),(-9,70,-1.6)],[(0,1,2,3)],mat('#2f8fd0',.08,em=.10,bump=.6,bs=1.5));st=mat('#cfc4b8',.9,bump=.6,bs=6,var=.10);st2=mat('#a89c98',.9,bump=.6,bs=6);B=[];c=camera(29)
    for q in(-1,1):
        e=empty(None,(q*4.55,2.5,0));B.append((q,e));box((3.75,1.9,.42),(-q*1.95,0,.05),st,e,bev=.03);[box((3.75,.20,.50),(-q*1.95,y,.45),st2,e,bev=.04) for y in(-.85,.85)];[box((.34,.30,.75),(-q*(3.55-1.1*i),-.86,.52),st,e,bev=.05) for i in range(3)];box((.9,1.7,2.2),(-q*.6,0,-1.1),st2,e,bev=.06);[dup(tree(i%3),(q*(5.2+2.6*i),4.5+3*i,0),i,1.0) for i in range(3)]
    pl=empty(B[0][1],(2.95,0,.26));m_=folk(0);a=Act(m_,x=-1.12,y=2.35,z=.26,yaw=.7).K(-1,'up','shock').go(lambda t,q:dict(lean=.16*math.sin(t*13),Lp=2.0+.7*math.sin(t*16),Rp=2.0-.7*math.sin(t*16),Lo=.6,Ro=.6));p=snip();A=Act(p,x=1.42,y=2.35,z=.26,yaw=-.45).K(-1,'point','brag',Rp=2.5,Ro=.3,Lp=-.25,Lo=.75,Le=1.2).go();z=handsc(p,1,.9);k_=cat();k_['g'].scale=(.75,)*3;k_['g'].rotation_euler=(0,0,.9);k_['eyes'](1);cr=[(box((.16+.05*(i%3),.16,.14),(0,0,0),st2,bev=.03),i) for i in range(10)]
    def ex(t,u):
        for q,e in B:e.rotation_euler=(0,-q*(.035+.02*math.sin(t*9)*math.exp(-t*2)),0)
        z(.25+.2*math.sin(t*14));k_['g'].location=(-2.05,2.3,.26)
        for o,i in cr:v=(t*1.1+i*.13)%1.0;o.location=((-1 if i%2 else 1)*(.38+.03*(i%4)),1.7+.17*i,.1-2.2*v*v);o.rotation_euler=(v*6,i,0)
    return show(c,[a,A],((.15,-5.6,1.8),(.1,2.5,.98),(.05,-5.0,1.7),(.1,2.5,1.0)),ex)
@shot(10)
def _():
    plaza('gold');c=camera(41);p=snip();speak(p,'snip');A=Act(p,y=.4,yaw=.10).K(-1,'point','brag',talk=1,Rp=1.35,Ro=.10,Re=1.25,Lp=-.25,Lo=.75,Le=1.2).K(w('cut')-.12,'point','smug',talk=1,Rp=1.25,Ro=-.05,Re=.95,Lp=-.25,Lo=.75,Le=1.2,lean=.16,hp=.02).go();z=handsc(p,1,.46);cf=Conf(26);key(-1.5,-2.0,2.4,45,look=(0,.4,1.8))
    def ex(t,u):z(.10+.34*abs(math.sin(t*9)));cf(t)
    return show(c,[A],((.05,-2.95,1.55),(.02,.4,1.86),(.0,-2.5,1.55),(.02,.4,1.92)),ex)
@shot(11)
def _():
    plaza('gold',lamps=0);c=camera(27);A=Act(milo5(),x=.02,y=1.9,z=.62).K(-1,'rest','dead4',Rp=2.5,Ro=.05,Re=.15).K(.95,gx=.6,gy=1,hp=-.24,hr=-.05).go();box((1.3,1.0,.62),(.02,1.9,.31),mat('#cfc4b8',.9,bump=.6,bs=6),bev=.05);S_=String(r=.013);m=Moon(5.4,em=.55,hc='#fff0c8');L=[A]
    for i,(x,y,s) in enumerate([(-1.12,.2,0),(1.18,.1,1),(-.58,-.75,1),(.68,-.85,0),(-1.75,-.9,1),(1.85,-.8,0),(-1.85,1.3,0),(1.9,1.4,1)]):
        q=.20+.07*((i*5)%8);a=Act(townsfolk(i),x=x,y=y,z=-.12,yaw=pi+(.9 if x<0 else -.9)).K(-1,'rest','calm').K(q,'rest','shock',yaw=pi+(.18 if x<0 else -.18),hp=-.35,**(dict(Rp=2.75,Ro=.10) if s else dict(Lp=2.75,Lo=.10))).go(lambda t,p,q=q:dict(hz=.10*max(0,math.sin(min(pi,max(0,(t-q)*10)))))) ;L.append(a)
    def ex(t,u):m((3.0,42,25.5),turn=.1*t);S_(hand(A.p),m.knot(),.01,t,.03)
    return show(c,L,((.12,-5.6,1.75),(.05,1,2.45),(.05,-5.0,1.75),(.05,1,2.65)),ex)
@shot(12)
def _():
    plaza('gold',bunting=0);c=camera(46,1.2);a=milo5();speak(a,'kid');A=Act(a,x=-.04,y=0,yaw=.10).K(-1,'rest','dead4',talk=1,hp=-.12,gy=.8,Rp=1.15,Ro=-.42,Re=1.55).K(w('holding')-.15,hp=-.16,hy=.10,gx=.3).go();S_=String(r=.009);key(-1.5,-1.9,2.0,42)
    return show(c,[A],((.25,-2.15,.98),(.02,0,1.08),(.10,-1.62,1.00),(.02,0,1.13)),lambda t,u:S_(hand(a),(.55,.5,6),0,t,.015))
@shot(13)
def _():
    plaza('gold',lamps=0);c=camera(23);z=Scissors(4.4,.05);A=Act(snip(),x=-1.30,y=1.0,yaw=.30).K(-1,'hips','laugh',lean=-.18,hp=-.25).K(1.0,'up','brag',Lp=2.4,Rp=2.4,Lo=.5,Ro=.5).go(lambda t,q:dict(hz=.04*abs(math.sin(t*15)) if t<.9 else 0,mo=.8+.4*math.sin(t*15)));B=Act(milo5(),x=1.30,y=1.0,yaw=-.25).K(-1,'rest','dead4',Rp=2.6,Ro=-.10,Re=.05).K(.9,hp=-.3,gy=1).go();S_=String(r=.014);m=Moon(5.6,em=.55,hc='#fff0c8');L=[A,B]
    for i in range(10):
        q=1 if i%2 else -1;j=i//2;L.append(Act(porter(i),x=q*(.62+.30*j),y=4.35+.75*((j*2)%3)-.4,yaw=-q*.35).K(-1,'up','strain',Lp=2.2,Rp=2.2,Lo=.05,Ro=.05).go(lambda t,p,i=i:dict(hz=-.10*(1-M_(t,.3,1.1))+.02*math.sin(t*20+i))))
    def ex(t,u):
        e=ss((t-.10)/1.35);z.g.location=(0,4.5,2.75-.9*(1-e));z.g.rotation_euler=(-1.15*(1-e)+.0,0,.0);z(.16+.30*M_(t,1.1,.5));b_=V((.05,4.5,6.3));h=hand(B.p);q=h+(b_-h)*9;m(q+V((0,0,5.9)));S_(h,m.knot(),0,t,.02)
    return show(c,L,((.15,-4.4,.55),(0,3,3.15),(.0,-4.9,.55),(0,3,3.55)),ex)
# =============================================================== 14..19 snip, silence, the far side
@shot(14)
def _():
    sky5('gold');c=camera(34);z=Scissors(2.3,.05);m=Moon(5.6,em=.50,hc='#fff0c8');tc=.27;up,lo=String(r=.026),String(r=.026);sp=[(nov(box((.05,.012,.012),(0,0,-90),glow('#fff2b0',2.2),bev=0)),i) for i in range(22)]
    def ex(t,u):
        z.g.location=(.98,0,2.75);z.g.rotation_euler=(0,-.80,0);z(max(.0,.42*(1-max(0,(t-.12))/.14)));P=V((.02,.0,3.85));m((-1.6,46,34.5+.5*(1-math.exp(-max(0,t-tc)*8))*(1+.35*math.exp(-max(0,t-tc)*5)*math.sin(max(0,t-tc)*30))),turn=0);e=max(0,t-tc)
        if e<=0:up(P,m.knot(),0,t);lo((-.35,-.3,-1),P,0,t)
        else:
            u_=np.linspace(0,1,48)[:,None];k=1-math.exp(-e*3.0);K_=np.array(m.knot());P_=np.array(P)+(K_-np.array(P))*u_;ret=np.array([0,0,1.7])*k;cu=np.exp(-u_[:,0]*26)*k;P_=P_+ret*(1-u_)**3+np.stack([.24*np.sin(u_[:,0]*150+t*7)*cu,.0*u_[:,0],.16*np.cos(u_[:,0]*150+t*7)*cu],1);up.pts(P_)
            f=np.stack([np.interp(u_[:,0],[0,1],[-.35,.02])+.30*k*np.sin(u_[:,0]*8+t*5)*u_[:,0],0*u_[:,0]-.1,-1+(4.85)*u_[:,0]*max(.0,1-1.25*min(1,e*e*1.1+.25*k))],1);lo.pts(f)
        for o,i in sp:
            a=i*.62;o.hide_render=not 0<e<.45;r_=e*(2.2+.9*(i%4));o.location=P+V((math.cos(a)*r_,-.3,math.sin(a)*r_-2*e*e));o.rotation_euler=(0,-a,0);q=max(.01,1-e/.45);o.scale=(3*q,q,q)
    return show(c,[],lambda t,u:(lambda k:(V((-.10*k,-6.2+3.6*k,1.55+1.9*k))+shake(t,tc,.10,5),(.05-.25*k,0,3.95+1.1*k)))(ss((t-.55)/1.15)),ex)
@shot(15)
def _():
    plaza('dark',bunting=0);c=camera(40);D_=[(dog(),(.0,0,0),.12,1.0),(dog('#5a4a54','#c8c0d0'),(-.78,1.3,0),.45,.88),(dog('#f4ece0','#ffffff'),(.80,1.5,0),-.4,.8)];key(-1.2,-2.2,1.6,38,'#fff0d0',look=(0,0,.6));ts=.38
    def ex(t,u):
        for i,(d,p,yw,s_) in enumerate(D_):
            k=t<ts;b=abs(math.sin(t*19+i)) if k else 0;f=M_(t,ts+.10+.1*i,.35);d['g'].location=(p[0],p[1],.05*b);d['g'].rotation_euler=(0,0,yw);d['g'].scale=(s_,)*3;d['j'].rotation_euler=(.55*b+.22*(1-k)*(1-M_(t,ts+.45,.4)),0,0);d['h'].rotation_euler=(-.22*b-.15*f,.0,.0)
            for q,e in d['ear']:e.rotation_euler=(.0,-q*(.25*b),0) if k else (0,-q*.55*f*(1-.4*M_(t,ts+.5,.4)),0)
            d['tail'].rotation_euler=(0,.6*math.sin(t*22) if k else 0,0)
    return show(c,[],((.25,-2.5,.52),(0,0,.62),(.15,-2.1,.45),(0,0,.66)),ex)
@shot(16)
def _():
    sky5('dark');H=roofset('dark',rows=9,chim=0);c=camera(27);m=Moon(6.2);r=random.Random(3);J=[(p,k,.12+.75*(1-min(1,(p.location.y-7)/52))+r.uniform(-.06,.06)) for p,k in H];s0=String(r=.02);g=sc.world.node_tree.nodes['Background'].inputs[1]
    def ex(t,u):
        for p,k,q in J:p.data=hs(k,1 if t<q else 0).data
        d=M_(t,.25,.8);m.em.default_value=.42-.27*d;m((1.2,62,25),dim=1-.8*d);g.default_value=.95-.45*d;K_=m.knot();s0(K_,K_+V((.4*math.sin(t*2),0,-5.5)),0,t,.4)
    return show(c,[],((0,-1.5,3.2),(0,20,2.0),(0,-.6,3.2),(0,20,2.3)),ex)
def bigmoon(c,r=13,y=46,z=17,em=.36,rows=6,mood='dark',dim=.55):
    sky5(mood);roofset(mood,rows=rows,lit=0,chim=0);m=Moon(r,em=em);l=light('SUN',(0,0,0),1.6,'#fff0cc',.05,look=(-.55,.8,-.35));s0=String(r=.03)
    def f(t,turn,pos=None,**k):m(pos or(0,y,z),turn=turn,dim=dim);K_=m.knot();s0(K_,K_+V((.9*math.sin(t*1.6),0,-r*.55)),0,t,.9);return m
    return m,f
@shot(17)
def _():
    c=camera(30);m,f=bigmoon(c);A=Act(milo5(wrap=1),x=-.55,y=-.1,yaw=pi).K(-1,'rest','dead4').go();B=Act(snip(),x=1.02,y=.05,yaw=pi).K(-1,'limp','shock').K(1.2,hp=-.3,lean=-.08).go();T0=.35
    return show(c,[A,B],((.05,-5.4,1.5),(0,8,3.4),(.0,-4.8,1.5),(0,8,3.9)),lambda t,u:f(t,1.05*ss((t-T0)/(dur()-T0+.6))**1.0))
@shot(18)
def _():
    c=camera(30);m,f=bigmoon(c,r=14,y=40,z=12,em=.34);m.look(op=0)
    return show(c,[],((0,-2.5,4.5),(0,20,8.6),(0,-.5,4.5),(0,20,8.6)),lambda t,u:f(t,.95+1.35*u))
@shot(19)
def _():
    c=camera(28);m,f=bigmoon(c,r=14,y=40,z=13.5,em=.36,dim=.9);to=w('head')-.02
    def ex(t,u):
        m.em.default_value=.36+.18*M_(t,to,.4);o=ss((t-to)/.30);bl=1-.9*max(0,1-abs(t-to-1.02)/.07);g=M_(t,to+.42,.12)-2*M_(t,to+.80,.14)+1.0*M_(t,to+1.20,.12);m.look(op=(.0+1.0*o)*bl,gx=g*.9,gz=-.75*M_(t,to+.40,.15),ms=-.25,ba=.55*M_(t,to+.45,.3),bh=.8*o);f(t,2.30+(pi-2.30)*ss(t/(to+.1)))
    return show(c,[],lambda t,u:(V((0,-3.4+.9*u,5.4))+shake(t,to,.14,3),(0,20,9.5)),ex)
# =============================================================== 20..28 she comes down
@shot(20)
def _():
    sky5('silver');street(night=1,seed=2,n=9);c=camera(24);m=Moon(12);m.look(ms=-.5,ba=.8,bh=.6,gz=-.7,mo=.25);b=Bits(46,((-2.6,2.6),(1,16),(0,7)));l=moonkey(2.5,(0,-.9,-.5))
    def ex(t,u):e=ss(t/(dur()*1.1));m((0,50-14*e,36-21*e),turn=pi,tilt=.26*e);b(t,3.2)
    return show(c,[],lambda t,u:(V((.0,-1.5,.75))+shake(t,0,.05,0),(0,12,5.6)),ex)
@shot(21)
def _():
    sky5('silver');hills(1);meshobj([(-150,-40,-.02),(150,-40,-.02),(150,150,-.02),(-150,150,-.02)],[(0,1,2,3)],mat('#24506a',1,var=.25));r=random.Random(4);[dup(hs((i*5+j*3)%6,0),((i-4)*4.6+r.uniform(-.6,.6),20+j*5.2,0),r.uniform(-.1,.1),.9) for j in range(4) for i in range(9)];c=camera(27);m=Moon(11);m.look(ms=-.5,ba=.8,bh=.6,gz=-.8,mo=.2);tc=w('clouds');CL=[(cloud(x,y,0,s,'#c8d4ff',seed=i,em=.50),x,y,z,s) for i,(x,y,z,s) in enumerate([(-9,44,31,3.2),(8,43,32,3.4),(-1.5,42,30,3.0),(16,50,33,3.6),(-17,50,33,3.4),(3,39,34,2.4),(-6,38,35,2.2)])];l=moonkey(2.2,(0,-.6,-.9))
    def ex(t,u):
        e=t/dur();z=52-33*ss(e*.55+.22*e*e+.12);m((0,52,z),turn=pi,tilt=.14)
        for o,x,y,z0,s in CL:k=ss((41-z)/9);o.location=(x*(1+1.5*k)+(k*6 if x>0 else -k*6),y,z0+2.0*k);o.scale=(s*(1+.4*k),s,s*.8*(1-.35*k))
    return show(c,[],lambda t,u:(V((.3,-2,7.0))+shake(t,w('mountains'),.12,1.5),(0,40,17.2-2.2*u)),ex)
def close_moon(c,r=9,pos=(0,17,7),tilt=-.25,**k):
    m=Moon(r,em=.40);m.look(**{**dict(ms=-.5,ba=.9,bh=.7,gz=-.6),**k});m(pos,turn=pi,tilt=tilt);return m
@shot(22)
def _():
    plaza('silver',houses=1,bunting=0,y=24);c=camera(40);m=close_moon(c,8,(0,18,4.9),.0,gz=-.9);p=snip();speak(p,'snip');A=Act(p,y=.2,yaw=.06).K(-1,'cheeks','shock',talk=1,hp=-.08,ez=1.3,bh=1.4,Lp=1.9,Rp=1.9,Lo=.28,Ro=.28,Le=1.1,Re=1.1).K(w('want')-.1,talk=1,hp=.02,hy=-.12,gx=-.6).go(lambda t,q:dict(hx=.014*math.sin(t*57)));key(-1.3,-2.2,1.6,60,'#ffe9c8',look=(0,.2,1.8));b=Bits(22,((-1.6,1.6),(.6,4),(0,4)),sz=(.04,.09))
    def ex(t,u):m((.0,18,4.9-.5*u),turn=pi,tilt=0);b(t,2.4)
    return show(c,[A],((.10,-3.2,1.45),(0,.2,1.98),(.05,-2.8,1.45),(0,.2,2.04)),ex)
@shot(23)
def _():
    plaza('silver',houses=1,bunting=0,y=24);c=camera(44);m=close_moon(c,8,(0,18,4.6),.0,gz=-.8,mw=0);a=milo5();speak(a,'kid');A=Act(a,x=-.05,yaw=.14).K(-1,'rest','dead4',talk=1,Rp=1.15,Ro=-.42,Re=1.55,hp=-.06).go();key(-1.3,-2.0,1.8,55,'#ffe9c8');S_=String(r=.010);b=Bits(20,((-1.4,1.4),(.5,4),(0,3)),sz=(.03,.07))
    def ex(t,u):h=np.array(hand(a));u_=np.linspace(0,1,48);S_.pts(np.stack([h[0]+.11*np.sin(u_*pi*.6)+.03*np.sin(u_*9+t*6)*u_,h[1]-.16*np.sin(u_*pi*.5),h[2]+.02+.30*np.sin(u_*pi)-.50*u_**2],1));b(t,2.0)
    return show(c,[A],((.2,-2.35,.98),(.03,0,1.12),(.1,-2.0,.98),(.03,0,1.15)),ex)
@shot(24)
def _():
    plaza('silver',houses=1,bunting=0,y=26);c=camera(24);m=close_moon(c,10,(0,24,13),.2);b=Bits(40,((-3,3),(0,9),(0,6)));L=[]
    for i,(x,y) in enumerate([(-.9,1.6),(.95,2.1),(-.15,3.2),(-1.8,3.4),(1.9,3.6),(.7,4.8),(-1.0,5.2)]):L.append(Act(townsfolk(i+1),x=x).K(-1,'up','wail',tr=0,run=1.0,swing=.2,lean=.10).go(lambda t,q,y=y,i=i:dict(y=y-4.6*t,ph=t*2.9+i*.3,Lo=.3+.2*math.sin(t*20+i),Ro=.3-.2*math.sin(t*20+i))))
    k=[Act(porter(3),x=2.6).K(-1,'up','wail',run=1,tr=0).go(lambda t,q:dict(y=5.6-4.6*t,ph=t*2.9))]
    def ex(t,u):m((0,24-2*u,13.5-1.2*u),turn=pi,tilt=.22);b(t,3)
    return show(c,L+k,lambda t,u:(V((.0,-3.0,.55))+shake(t,0,.05,0),(0,4,2.35),.02),ex)
@shot(25)
def _():
    plaza('silver',houses=1,bunting=0,y=24);c=camera(37);m=close_moon(c,8,(-1.0,19,5.6),0,gz=-.8);A=Act(milo5(),x=-.05,y=0,yaw=.0).K(-1,'rest','dead4').K(.45,gx=.9,hy=.22).go();B=Act(snip(),x=.56,y=.62,yaw=-.15).K(-1,'straps','shock',hz=.0,lean=.0,x=1.9).K(.05,x=.56,lean=.45,hz=-.42,Ll=1.1,Rl=1.1,Lk=1.6,Rk=1.6,Lp=1.2,Rp=1.2,Re=1.5,Le=1.5,hp=-.35).go(lambda t,q:dict(hx=.016*math.sin(t*61)));key(-1.3,-2.4,1.8,65,'#ffe9c8');b=Bits(16,((-1.6,1.6),(.8,4),(0,4)),sz=(.03,.08))
    return show(c,[A,B],((.1,-3.3,1.0),(.10,.2,1.18),(.05,-3.0,1.0),(.10,.2,1.20)),lambda t,u:(b(t,2),m((-1.0,19,5.6-.4*u),turn=pi)))
@shot(26)
def _():
    plaza('silver',houses=1,bunting=0,y=24);c=camera(62);a=milo5();A=Act(a,y=0).K(-1,'rest','open',hp=.16).K(.25,hp=0).go();l=light('POINT',(0,-1.0,1.2),0,'#fff0c0',.2);key(-1.3,-2.0,1.8,30,'#ffe9c8');b=Bits(26,((-1.0,1.0),(-.5,2),(.4,2.2)),sz=(.010,.03),cols=('#fff6d8','#ffe9b0'));m=close_moon(c,7,(3.5,26,9),-.1)
    def ex(t,u):k=M_(t,w('color')-.1,.35);a.pw=k;l.data.energy=7*k;b(t,.8)
    return show(c,[A],((.10,-3.0,1.10),(0,0,1.16),(.03,-1.75,1.12),(0,0,1.17)),ex)
def meet(r=6,ph=.887):
    n=V((0,math.cos(ph),math.sin(ph)));return n
@shot(27)
def _():
    plaza('silver',houses=1,bunting=0,y=34,lamps=1);c=camera(23);a=milo5();a.pw=1;A=Act(a,y=0,yaw=pi).K(-1,'rest','open',hp=-.2).K(.30,'point',Rp=2.35,Ro=.38,Re=.0,hp=-.35).go();B=Act(snip(),x=1.50,y=.45,yaw=pi-.7).K(-1,'straps','shock',lean=.6,hz=-.55,Ll=1.1,Rl=1.1,Lk=1.6,Rk=1.6,Lp=2.2,Rp=2.2).go(lambda t,q:dict(hx=.016*math.sin(t*61)));m=Moon(6,em=.40);b=Bits(60,((-4,4),(.5,8),(0,7)));n=meet();l=moonkey(2.4,(0,-.7,-.6))
    def ex(t,u):h=V((-.52,.48,1.62));g=9.0*(1-u)+2.0;m(h+n*(6+g),turn=pi,tilt=.72);m.look(ms=-.6,ba=1.0,bh=.8,gz=-.7,mo=.3);b(t,3)
    return show(c,[A,B],lambda t,u:(V((.35,-4.9,.55))+shake(t,0,.035,0),(-.05,2,2.75)),ex)
@shot(28)
def _():
    plaza('silver',houses=1,bunting=0,y=34,lamps=1);c=camera(22);a=milo5();a.pw=1;A=Act(a,y=0,yaw=pi).K(-1,'point','open',Rp=2.35,Ro=.38,Re=0,hp=-.35).go();B=Act(snip(),x=1.62,y=.55,yaw=pi-.7).K(-1,'straps','shock',lean=.6,hz=-.55,Ll=1.1,Rl=1.1,Lk=1.6,Rk=1.6,Lp=2.2,Rp=2.2).K(1.5,'limp','shock',lean=.1,hz=-.55,Ll=1.1,Rl=1.1,Lk=1.6,Rk=1.6,hp=-.45).go();m=Moon(6,em=.42);b=Bits(70,((-5,5),(-1,9),(0,8)));n=meet();l=moonkey(2.4,(0,-.7,-.6));th=w('stopped')-.02;ring=nov(torus(1,.018,(0,0,.12),addglow('#fff0c0',.35),n=80,k=8));r2=nov(torus(1,.022,(0,0,0),addglow('#fff0c0',.40),n=80,k=8));pf=puffs(60,'#cfcbe4',4,.05)
    def ex(t,u):
        h=hand(a);h.y+=.10;e=max(0,t-th);g=2.4*(max(0,1-t/th)**1.0) if t<th else -.10*math.exp(-e*9)*math.sin(e*40)*0;m(h+n*(6*1.005+g),turn=pi,tilt=.72);o=1;m.look(op=o,ms=-.6+.5*M_(t,th+.5,.6),ba=1.0-.2*M_(t,th+.6,.5),bh=.8,gz=-.9,gx=-.12,mw=0)
        ring.hide_render=r2.hide_render=not 0<e<.8;k=.3+15*(1-math.exp(-e*3.2));ring.location=(0,.3,.12);ring.scale=(k,k,.6*max(.02,1-e/.8));q=.2+7*(1-math.exp(-e*4));r2.location=h+n*.0;r2.rotation_euler=(n.to_track_quat('Z','Y').to_euler());r2.scale=(q,q,max(.02,1-e/.8))
        if e>0:
            pf(e,(0,3.2,.0),5.0,.15,.9,1.1,.3)
            tt_=th*1.0+(.35*(1-math.exp(-e*4)));b(tt_,3)
        else:b(t,3)
    return show(c,[A,B],lambda t,u:(V((.35-.30*u,-5.4-2.0*ss(u*1.15),.55))+shake(t,th,.20,3.2),(-.05,2,3.15+.75*ss(u*1.15))),ex)
# =============================================================== 29..33 one baron
@shot(29)
def _():
    plaza('silver',houses=1,bunting=0,y=12);c=camera(31);a=milo5();speak(a,'kid');a.pw=0;A=Act(a,x=-.92,y=.0,yaw=1.25).K(-1,'point','cool',talk=1,Rp=1.52,Ro=.02,Re=.05,hp=-.18).K(w('got')-.1,'point','smile',talk=1,Rp=1.52,Ro=.02,Re=.05,hp=-.15).go();m=Moon(2.35,em=.44,halo=1);HB=hearts(6,'#ffd98a',.075,2);key(-1.8,-2.2,2.0,55,'#ffe9c8',look=(-.6,0,1.1));light('AREA',(1.0,-3.4,2.6),60,'#fff0d0',1.8,look=(1.2,1,1.6))
    def ex(t,u):
        k=M_(t,w('okay'),.5);k2=M_(t,w('got'),.45);m((1.52,1.05,1.92+.03*math.sin(t*2.4)),turn=pi-.72,tilt=-.10,roll=.0+.10*k2);bl=max(0,1-abs(t-w('okay')-.45)/.07);m.look(op=(1-.03*k2)*(1-.9*bl),gx=-.75,gz=-.45,ms=-.6+1.5*k2,ba=1.0-.65*k2,bh=.6,mo=0);HB(t,(-.05,-.35,1.75),c,on=t>w('got')+.1,sp=.5,rise=1.1)
    return show(c,[A],((.05,-5.1,1.45),(-.02,.4,1.58),(.02,-4.6,1.45),(-.02,.4,1.62)),ex)
@shot(30)
def _():
    plaza('silver',houses=1,bunting=0,y=9,lit=1);c=camera(30);A=Act(milo5(),x=-.05,yaw=.0).K(-1,'point','dead4',Rp=2.75,Ro=.02,Re=.0,Lp=.5,Lo=.12,Le=.5,hp=-.35,gy=1).go(lambda t,q:dict(hz=.075*abs(math.sin(t*8.5)) if t<1.15 else 0,z=0)).K(1.18,hp=0,gy=0,gx=1,hy=.55);A.go(A.f);B=Act(snip(),x=2.6,y=.5,yaw=-.5).K(-1,'fists','worry').K(1.02,x=1.12).K(1.42,'shrug','shock',lean=-.12).go();up,lo=String(r=.018),String(r=.018);key(-1.3,-2.4,2.0,55,'#ffe9c8');pk=cyl(.05,.06,.42,(-.62,-.15,0),D('#8a5a38'));torus(.055,.018,(-.62,-.15,.36),STR(),n=20,k=7);m=Moon(5,em=.44,face=0);cf=0
    def ex(t,u):
        m((-2.4,44,26));h=hand(A.p);b=V((h.x+.03+.04*math.sin(t*2),h.y-.02,h.z+.60));u_=np.linspace(0,1,48);T_=np.array(b)+(np.array([-.35,6,9])-np.array(b))*u_[:,None];T_[:,0]+=.10*np.exp(-u_*30)*np.sin(u_*120);up.pts(T_);lh=np.array(hand(A.p,0));lo((-.62,-.15,.36),h,.0,t)
    return show(c,[A,B],((.25,-4.2,1.1),(.12,0,1.45),(.15,-3.9,1.1),(.12,0,1.48)),ex)
def skyday():sky5('day');clouds5(((-16,74,12,4.2),(15,80,20,5.4),(34,72,8,3.4),(-30,78,24,4.8),(-6,70,-6,3.0),(9,66,-9,3.0),(0,84,34,5)))
def tied(t0=0,face='shock',arms=None):
    p=snip();b=p.bod;[torus(p.tw*.56,.018,(0,0,.20+.045*i),STR(),b,rot=(.05*(i-1),.05*(1-i),0),n=40,k=7,scale=(1.0,.66,1)) for i in range(4)];rd=mat('#ff4a3e',.5,em=.25);k=empty(b,(0,-p.td/2-.07,.27))
    for q in(-1,1):ball(1,(q*.13,0,.02),rd,k,scale=(.12,.05,.075),seg=20);tube(crom([(0,0,0),(q*.07,-.01,-.10),(q*.10,0,-.24)],8),np.linspace(.03,.04,8),8,rd,k,flat=.35)
    ball(.045,(0,-.03,.02),rd,k,seg=14);return p
def strs(p,U,L_,r=.016):
    a,b=String(r=r),String(r=r)
    def f(t):
        M=p.bod.matrix_world;hA=hand(p,1);a(hA,U,0,t);w_=M@V((0,-.05,.18));b(L_,w_,0,t);
    return f
@shot(31)
def _():
    skyday();c=camera(29);p=tied();tr=w('one')-.05 if 0 else .0;A=Act(p,y=0,yaw=.15).K(-1,'point','shock',Rp=2.85,Ro=.0,Re=.0,Lp=.3,Lo=.9,Le=.3).K(w('baron')+.35,'point','worry',Rp=2.85,Ro=0,Re=0,Lp=.2,Lo=.4,Le=.4,gy=-1,hp=.28).go(lambda t,q:dict(z=.05*math.sin(t*2.6),roll=.10*math.sin(t*2.1),Ll=.35*math.sin(t*7),Rl=-.35*math.sin(t*7),Lk=.4,Rk=.4));f=strs(p,(.9,3,14),(-.9,-1.0,-9));G_=[gull() for _ in range(2)]
    def ex(t,u):
        f(t)
        for i,(g,h) in enumerate(G_):h(t+i*.3);g.location=(-2.4+1.5*t+2.0*i,2.5+i,2.9-.9*i+.1*math.sin(t*3));g.rotation_euler=(0,0,1.4)
    return show(c,[A],lambda t,u:((-.2+.2*u,-4.6-.9*ss((t-.7)/.9),.85),(0,0,1.45+.12*u)),ex)
@shot(32)
def _():
    sky5('day');clouds5(((-17,74,26,4.2),(17,80,34,5.0),(-30,78,12,4.8),(26,70,16,3.4)));roofset('day',lit=0,rows=6);c=camera(23);A=Act(milo5(),y=0,yaw=-.15).K(-1,'rest','dead4',Rp=2.5,Ro=.05,Re=.15).go();p=tied();B=Act(p,x=.75,y=6,z=5.55,yaw=.1).K(-1,'point','wail',tr=0,Rp=2.85,Ro=0,Re=0,Lp=1.2,Lo=.9).go(lambda t,q:dict(roll=.12*math.sin(t*2.4),Lp=1.4+.9*math.sin(t*12),Ll=.5*math.sin(t*9),Rl=-.5*math.sin(t*9),Lk=.4,Rk=.4));m=Moon(5.4,em=.80,hc='#ffffff');a,b=String(r=.014),String(r=.014)
    def ex(t,u):m((5.0,42,49),turn=.1*t);h=hand(p);a(h,m.knot(),0,t);b(hand(A.p),p.bod.matrix_world@V((0,-.05,.18)),.0,t)
    return show(c,[A,B],((.25,-4.6,.5),(.10,3,4.05),(.20,-5.0,.5),(.10,3,4.10)),ex)
@shot(33)
def _():
    skyday();c=camera(29);p=tied();A=Act(p,x=-.30,y=.25,yaw=.12).K(-1,'hugopen','tired',Lp=1.45,Rp=1.45,Lo=1.35,Ro=1.35,Le=.0,Re=.0).K(1.2,gx=1,hy=.3).go(lambda t,q:dict(roll=.04*math.sin(t*2.0)));wd=D('#b8703a');ld=empty(None,(1.16,.55,-4.12));[box((.07,.07,7),(q*.26,0,2.0),wd,ld,bev=.01) for q in(-1,1)];[box((.52,.06,.06),(0,0,.2+.42*i),wd,ld,bev=.01) for i in range(12)];F_=Act(finch(s=.95),x=1.16,y=.30,z=-.22,yaw=-.75).K(-1,'point','smile',Rp=1.5,Lp=1.7,Re=.35,Le=.35).K(.8,'joy',hp=-.1).go(lambda t,q:dict(Lp=1.7+.15*math.sin(t*6)));f=strs(p,(.0,2,14),(-.6,-1.0,-9));S0=String(r=.016);X=[sock(*SOX[i],s=1.0) for i in range(6)];g,gf=gull()
    def ex(t,u):
        S0(p.bod.matrix_world@V((0,.12,.3)),(.3,3,14),0,t);S2(p.bod.matrix_world@V((0,-.05,.18)),(-.9,-1,-9),0,t)
        for i,s_ in enumerate(X):
            q=i//3;M=p.arms[q][3 if i%3<2 else 2].matrix_world;s_.location=M@V((0,0,(-.30,-.05,.02)[i%3]))+V((0,-.13,-.02));s_.rotation_euler=(.1*math.sin(t*4+i),.30*math.sin(t*5+i*.8)+.12,0)
        gf(0,0);[setattr(e,'scale',(.35,.8,.5)) for e in g.children if e.type=='EMPTY'];g.location=p.hat.matrix_world@V((0,0,.74));g.rotation_euler=(0,0,.5+.4*(math.sin(t*4)>.3))
    S2=String(r=.016);return show(c,[A,F_],((.1,-5.0,1.35),(.16,.2,1.50),(.05,-4.6,1.35),(.16,.2,1.54)),ex)
# =============================================================== 34..37 why
@shot(34)
def _():
    sky5('night');roofset('night');c=camera(29);A=Act(milo5(),x=-.25,y=-.18,yaw=pi+.45,z=-.44).K(-1,'rest','cool',Ll=1.35,Rl=1.25,Lk=.55,Rk=.5,Rp=1.7,Ro=.10,Re=.35,Lp=-.35,Lo=.35,hp=-.22).go();m=Moon(7.4);S_=String();key(-1.8,-2.6,1.8,38);k=cat();k['g'].scale=(.75,)*3;k['g'].location=(.62,.02,.02);k['g'].rotation_euler=(0,0,pi-.2)
    def ex(t,u):m((1.8,34,18.5+.2*math.sin(t)),turn=.08*t);S_(hand(A.p),m.knot(),.02,t,.04);k['tail'][1].rotation_euler=(-.1,.3*math.sin(t*2.5),0)
    return show(c,[A],((.5,-4.6,1.15),(.05,0,1.85),(.35,-4.1,1.05),(.05,0,1.85)),ex)
def bedroom(k=1.0,y=2.4):
    world('#0a0e38','#141c55',.55*k);wl=D('#5566b8',.9);fl=D('#4a3a6a',.7);meshobj([(-6,-8,0),(6,-8,0),(6,y,0),(-6,y,0)],[(0,1,2,3)],fl)
    return wl
@shot(35)
def _():
    wl=bedroom(1.1);meshobj([(-6,2.4,0),(6,2.4,0),(6,2.4,5),(-6,2.4,5)],[(0,1,2,3)],wl,smooth=False);c=camera(38);g=bed(0,.2);b=quilt(g,1.95,.72,'#3f5ac0');p=little();A=Act(p,x=0,y=.95,z=.62,yaw=0).K(-1,'cheeks','worry',Ll=1.5,Rl=1.5,Lp=1.05,Rp=1.05,Le=1.5,Re=1.5,Lo=-.1,Ro=-.1,bh=1.0).K(.7,hy=.35,gx=1).K(1.25,hy=-.35,gx=-1).go(lambda t,q:dict(hx=.012*math.sin(t*46)));q_=box((1.5,.62,.40),(0,.50,.86),D('#3f5ac0',.85),bev=.20,seg=5);box((1.52,.14,.16),(0,.64,1.02),D('#fff4dc',.85),bev=.06);light('AREA',(-1.8,-1.6,2.6),85,'#a8bcff',1.0,look=(0,.8,1.1));light('AREA',(2.2,-1,1.0),20,'#ffb0a0',1.0,look=(0,.8,1.1))
    sh=[meshobj([(x+dx*k,2.38,z*k+.9) for dx,z in((-.5,0),(-.32,1.2),(-.42,1.9),(-.16,1.45),(0,1.6),(.16,1.45),(.42,1.9),(.32,1.2),(.5,0))],[tuple(range(9))],glow('#080a24',1),smooth=False) for x,k in((-.92,.72),(.95,.85))];tb=ball(.13,(.52,.40,1.30),mat('#c88a4a',.9,bump=.6,bs=20));[ball(.05,(.52+q*.09,.40,1.41),mat('#c88a4a',.9,bump=.6,bs=20)) for q in(-1,1)];[ball(.016,(.52+q*.045,.28,1.325),D('#1a1210'),seg=8) for q in(-1,1)]
    def ex(t,u):
        for i,o in enumerate(sh):o.scale=(1,1,1+.10*u+.03*math.sin(t*3+i))
    return show(c,[A],((.0,-2.9,1.62),(0,.9,1.34),(.0,-2.4,1.55),(0,.9,1.36)),ex)
@shot(36)
def _():
    world('#0c1550','#3f63c8',.62,stars=4.0,mid=.5);wl=D('#5566b8',.9);y=1.6;tr=D('#e8ecff',.6);X=.85;z0,z1=1.05,2.75
    for a in((-6,-X,0,5),(X,6,0,5),(-X,X,0,z0),(-X,X,z1,5)):box((a[1]-a[0],.18,a[3]-a[2]),((a[0]+a[1])/2,y,(a[2]+a[3])/2),wl,bev=0)
    for a in(((2*X+.24,.24,.12),(0,y-.06,z0-.04)),((2*X+.24,.14,.12),(0,y-.03,z1+.05)),((.12,.14,z1-z0),(-X-.05,y-.03,(z0+z1)/2)),((.12,.14,z1-z0),(X+.05,y-.03,(z0+z1)/2))):box(a[0],a[1],tr,bev=.02)
    for q in(-1,1):e=empty(None,(q*X,y-.10,(z0+z1)/2));e.rotation_euler=(0,0,-q*1.25);[box(s_,(l[0]-q*X/2,l[1],l[2]),tr,e,bev=.01) for s_,l in(((X,.05,.07),(0,0,(z1-z0)/2-.04)),((X,.05,.07),(0,0,-(z1-z0)/2+.04)),((X,.05,.05),(0,0,0)),((.06,.05,z1-z0),(-X/2+.03,0,0)),((.06,.05,z1-z0),(X/2-.03,0,0)))]
    meshobj([(-6,-8,0),(6,-8,0),(6,y,0),(-6,y,0)],[(0,1,2,3)],D('#4a3a6a',.7));box((.9,.6,.52),(-.40,.95,.26),D('#a8623a'),bev=.03);c=camera(31);p=little(pin=1);A=Act(p,x=-.40,y=.95,z=.52,yaw=pi-1.12).K(-1,'rest','worry',hp=-.2).K(w('string')+.1,'rest','shock',hp=-.35).K(w('past')+.25,'point','smile',Rp=1.80,Ro=.12,hp=-.22,lean=.10).go();S_=String(r=.018,m=glow('#fff2c4',1.7));rd=mat('#ff4a3e',.5,em=.5);bw=empty();[ball(1,(q*.075,0,0),rd,bw,scale=(.07,.03,.045),seg=16) for q in(-1,1)];l=light('POINT',(.15,1.75,2.2),0,'#ffe9b0',.15);light('AREA',(.6,4,4.6),340,'#ffeec4',1.6,look=(-.1,.6,.9));light('AREA',(-1.6,-2.2,2.4),120,'#a8bcff',1.4,look=(0,1,1.3));tn=meshobj([(-70,30,-8),(70,30,-8),(70,30,-1),(-70,30,-1)],[(0,1,2,3)],D('#1c2a66'))
    ts=w('string',1)-.25
    def ex(t,u):z=4.2-2.62*ss((t-ts)/.95)+.03*math.sin(t*4);S_((.22+.04*math.sin(t*2.2),1.95,z),(.36,3.4,9),0,t,.02);q=S_.P[0];bw.location=q;l.data.energy=16*M_(t,ts,.7);l.location=(q[0],1.75,z+.15)
    return show(c,[A],((.35,-1.95,1.62),(-.04,1.2,1.62),(.20,-1.45,1.66),(-.04,1.2,1.66)),ex)
@shot(37)
def _():
    sky5('night');roofset('night',lit=0,rows=5,chim=0);c=camera(28);p=little();A=Act(p,x=-.62,y=-.20,yaw=pi-.85,z=-.27).K(-1,'rest','worry',Ll=1.35,Rl=1.25,Lk=.55,Rk=.5,Rp=1.55,Ro=.0,Re=.25,Lp=-.3,Lo=.3,hp=-.10).K(w('she')+.05,'rest','smile',Ll=1.35,Rl=1.25,Lk=.55,Rk=.5,Rp=1.55,Ro=.0,Re=.25,Lp=-.3,Lo=.3,hp=-.28).go();m=Moon(6.4,em=.46);S_=String();key(-1.6,-2.4,1.5,42);l=light('AREA',(2.2,3.5,3.5),120,'#ffeec4',2.0,look=(-.6,0,.5));ts=w('so')
    def ex(t,u):
        e=ss((t-ts+.15)/1.0);pk=ss(t/.8);z=-5.6+2.9*pk+6.0*e+.12*math.sin(t*1.8);m((1.5,21,z),turn=pi-.02,tilt=-.05,roll=.05*math.sin(t*1.5));bl=max(0,1-abs(t-1.0)/.07);k=M_(t,ts+.55,.5);sl=M_(t,ts+1.40,.95);m.look(op=(1-.04*(1-e))*(1-.9*bl)*(1-sl),gx=-.75,gz=-.35+.1*e,ms=-.45+1.5*k,ba=1.0-.8*k,bh=.9-.5*k);S_(hand(p),m.knot(),.008,t,.05)
    return show(c,[A],((.25,-4.3,1.35),(.05,0,1.62),(.15,-3.8,1.35),(.05,0,1.72)),ex)
