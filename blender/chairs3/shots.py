from kit15 import *
def dusk(e=1.0,bnt=0):
    S=arena('eve',bnt=bnt);area((-7,-4,12),620*e,'#ffcf80',5,(0,3,1));return S
def ringpos(n=60,seed=3,r0=2.0,y0=-1.0,y1=14,xm=5.6,d=.95):
    """people who stand in the square, nobody on top of another"""
    r=random.Random(seed);P_=[];k=0
    while len(P_)<n and k<9000:
        k+=1;x,y=r.uniform(-xm,xm),r.uniform(y0,y1)
        if math.hypot(x,y)<r0 or any(math.hypot(x-a,y-b)<d for a,b in P_):continue
        P_.append((x,y))
    return P_
def putall(B,P_,seed=5,look=None,s=1.0):
    r=random.Random(seed);E=[]
    for x,y in P_:a=r.uniform(-.35,.35) if look is None else math.atan2(look[0]-x,-(look[1]-y))+r.uniform(-.2,.2);E.append((r.choice(B).put((x,y,0),a,s*r.uniform(.94,1.05)),r.uniform(0,6.28)))
    return E
def sway(E,t,a=.03,hop=0):
    for e,f in E:e.rotation_euler=(a*math.sin(t*4+f),a*1.3*math.sin(t*5+f),e.rotation_euler.z);e.location.z=hop*abs(math.sin(t*7+f))
class FeetGone:
    """gold dust that leaves people from below"""
    def __init__(s,P_,n=26,seed=2,k=.012):g=np.random.default_rng(seed);s.P=np.array(P_,float);s.m=len(s.P);s.n=n;s.r=g.random((s.m,n,5));s.G=Glit(s.m*n,6);s.k=k
    def __call__(s,t,h=.35,op=1.0):
        r=s.r;u=(r[...,0]+t*(.5+.5*r[...,1]))%1;x=s.P[:,None,0]+(r[...,2]-.5)*.55+.35*u*(r[...,3]-.2);y=s.P[:,None,1]+(r[...,4]-.5)*.4;z=h*r[...,1]+1.1*u**1.3;s.G(np.stack([x,y,z],2).reshape(-1,3),(s.k*op*(1-u)*(.4+r[...,3])).reshape(-1))
# ------------------------------------------------------------------ nobody left to remember
@shot(0)
def _():
    S=dusk();c=camera(31,2.4);p=mb();ch=chair(3,(0,0,0),0);B=crowdS('worry');E=putall(B,ringpos(34,3,1.5,.9,13));nkey(.95,0,1.1,-3.3);FG=FeetGone([(e.location.x,e.location.y) for e,_ in E],20);A=Act(p,x=0,y=-.02,z=sitz(p)).K(-1,'rest','worry',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35).K(1.3,'rest','worry',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,hy=.45,gx=.8).go();MT=Motes(30)
    return show(c,[A],lambda t,u:(L3((-.35,-3.3,1.15),(.0,-3.6,1.25),ss(u))+hh(t,.6),L3((0,0,1.02),(0,.1,1.06),ss(u)),0,3.3),lambda t,u:(sway(E,t),FG(t),MT(t,[(0,0,.2,1.3)]),p.blow(t,(.02,.03,0),1.2)))
@shot(1)
def _():
    S=dusk();c=camera(33,2.4);p=mb();ch=chair(3,(0,0,0),0);B=crowdS('worry');E=putall(B,ringpos(30,3,1.5,.9,13));nkey(.95,0,1.1,-3.3);tv=.72;CG=ChairsGone([ch],[tv],1500,3,.0085);A=Act(p,x=0,y=-.02,z=sitz(p)).K(-1,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35).K(tv+.02,'rest','shock',**SIT,Lp=1.5,Rp=1.5,Lo=.6,Ro=.6,Le=.2,Re=.2,Lf=.05,Rf=.05).K(tv+.34,'rest','dead4',Ll=1.5,Rl=1.5,Lk=.15,Rk=.15,Ls=.15,Lp=.3,Rp=.3,Lo=.35,Ro=.35).go(lambda t,q:dict(z=(sitz(p) if t<tv else max(-p.leg*p.c['s']+.10,sitz(p)-5.0*(t-tv)**2*1.2))))
    return show(c,[A],lambda t,u:(L3((.10,-3.4,1.10),(.05,-3.1,.95),ss(u))+hh(t,.6)+shake(t,tv+.30,.03,8),L3((0,0,.95),(0,0,.72),ss((t-tv)/.35)),0,3.2),lambda t,u:(sway(E,t),CG(t,(.5,.2,1.2)),p.blow(t,(.02,.03,.12*(tv<t<tv+.35)),1.6)))
@shot(2)
def _():
    S=dusk();c=camera(47,1.8);p=mb();nkey(.8,0,.5,-2.6);area((.5,-1.8,1.0),10,'#ffd890',.5,(0,-.4,.3));B=crowdS('worry',4);E=putall(B,ringpos(14,4,1.7,1.4,9));fe=[o for o in p.root.children_recursive if o.type in('MESH',) ];n=2600;g=np.random.default_rng(3);r1=g.random((n,5));G_=Glit(n,6);A=Act(p,x=0,y=-.1,z=-p.leg*p.c['s']+.10).K(-1,'rest','worry',Ll=1.5,Rl=1.5,Lk=.10,Rk=.10,Ls=.16,Lp=.8,Rp=.8,Lo=.1,Ro=.1,Le=.5,Re=.5,hp=.35,gy=-1).go();LL=light('POINT',(0,-.75,.35),0,'#ffc040',.15)
    def ex(t,u):
        k=ss((t-.35)/1.2);bpy.context.view_layer.update();F_=[l[2].matrix_world@V((0,-.02,-.20)) for l in p.legs];b=(r1[:,0]>.5).astype(int);c0=np.array([tuple(F_[0]),tuple(F_[1])])[b];w_=(r1[:,4]*1.0+t*(.6+.5*r1[:,1]))%1;P_=c0+np.stack([(r1[:,1]-.5)*.17+.35*w_*(r1[:,3]-.25),(r1[:,2]-.5)*.20,(r1[:,3]-.45)*.20+.62*w_**1.5],1);G_(P_,.0046*k*(1-w_)*(.5+r1[:,2]));LL.data.energy=4*k
        for i,l in enumerate(p.legs):
            for o in l[2].children_recursive:
                if o.type in('MESH','CURVES') and t>.95+.35*i:o.hide_render=True
        sway(E,t);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((.25,-2.15,.95),(.10,-1.75,.80),ss(u))+hh(t,.35),L3((0,-.35,.46),(0,-.45,.34),ss(u)),0,1.55),ex)
@shot(3)
def _():
    S=arena('eve',lm=0);c=camera(24,0);MO=Moth(24);mkey(.8,(0,40,31));n=260;g=np.random.default_rng(3);CT=curves(np.zeros((n,20,3)),.055*np.linspace(1,.5,20),yarnG(2.6),None,'nomask_ct');r1=g.random((n,5));D_=Dust(900,((-14,14),(10,40),(6,44)),4,2.4,6);area((-6,18,26),1900,'#ffd0a0',4,(0,40,34))
    def ex(t,u):
        MO((0,42,30.0+.4*math.sin(t*2)),t,flapw(.14,.26,.7),rev=.45,moon=2.8,hp=.35,hy=.12*math.sin(t*1.7));bpy.context.view_layer.update();m=np.array(MO.P((0,-.13,-.06)));q=np.linspace(0,1,20)[None];a=r1[:,0:1]*6.283;L_=2.0+5.0*r1[:,1:2];x=m[0]+(1.4+1.3*r1[:,2:3])*np.cos(a)*(1-.2*q)+.8*np.sin(q*9+a+t*2)*q;y=m[1]-1.2-.7*np.sin(a)*.6-.9*q*(1-q)*4;z=m[2]+3.5*(r1[:,3:4]-.4)-L_*q+.4*np.sin(q*14+a*3-t*3)*q;setc(CT,np.stack([x,y+0*q,z],2));D_(t,vel=(0,1,3));FX['pts']={}
    return show(c,[],lambda t,u:(L3((2.4,12.5,27.0),(1.2,15.5,29.0),ss(u))+hh(t,2),L3((0,42,31.4),(0,42,32.4),ss(u)),.02),ex)
@shot(4)
def _():
    S=dusk(.9);c=camera(24,0);B=crowdS('worry');P_=ringpos(64,3,.1,-.5,16);E=putall(B,P_);nkey(.9,0,1.2,-4.5);FG=FeetGone(P_,30,2,.016);D_=Dust(500,((-7,7),(-3,18),(0,8)),4,.9,6)
    return show(c,[],lambda t,u:(L3((-1.4,-5.2,2.3),(1.0,-5.6,3.2),ss(u))+hh(t),L3((0,4,1.1),(0,5,1.2),ss(u)),0),lambda t,u:(sway(E,t),FG(t),D_(t,vel=(.1,0,.6))))
def talk1(who,mk,face,cam=((-.20,-2.25,1.18),(-.05,-1.85,1.16)),lens=42,keys=(),y0=.25,extra=None,crowd_=1,**k):
    S=dusk();c=camera(lens,2.0);p=speak(mk(),who);nkey(.9,0,1.1,-3);E=putall(crowdS('worry',4),ringpos(18,6,1.8,1.6,11)) if crowd_ else [];A=Act(p,x=.03,y=0,**k).K(-1,'rest',face,talk=1)
    for t,pose,f,kw in keys:A.K(t,pose,f,**{'talk':1,**kw})
    A.go();MT=Motes(26);FG=FeetGone([(.03,0)],60,2,.006)
    return show(c,[A],lambda t,u:(L3(*cam,ss(u))+hh(t,.5),(.03,0,1.13),0,2.0),lambda t,u:(sway(E,t),MT(t,[(.03,0,.2,1.4)]),FG(t),p.blow(t,(.03,.02,0),1.3)))
def og():return ghost(nohat(oldman8()))
@shot(5)
def _():return talk1('J',jg,'worry',keys=((.0,'rest','worry',dict(hp=.25,gy=-1)),(.55,'rest','worry',dict(hp=.0,hy=-.35)),),yaw=-.08)
@shot(6)
def _():return talk1('G',og,'sad',cam=((.30,-2.2,1.22),(.12,-1.85,1.20)),keys=((.0,'rest','sad',dict(hy=.45,gx=.8)),(.9,'rest','calm',dict(hy=.50,gx=.8,hp=-.10))),yaw=.05)
@shot(7)
def _():return talk1('M',mb,'worry',cam=((.0,-2.0,1.12),(.0,-1.55,1.11)),lens=43,keys=((.0,'rest','worry',dict(hp=.2,gy=-1)),(.22,'rest','dead4',dict(hy=.42,gx=.9))))
@shot(8)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(33,2.4);r_=rex8();r_.root.scale=(.80,)*3;D9=duck9(1.0);T1,T2=Tear(r_,1),Tear(r_,-1);scatter(26,-6,6,3,20,4);keyl(-2.0,-3.4,2.4,120,'#ffe4c0',1.4,(0,.1,.7));tc=w('cried')-.05;tl=w('looked')
    A=Act(r_,x=.38,y=.25,yaw=-.75).K(-1,'rest','smug',Lp=1.0,Le=1.2,Lo=-.1).K(tc-.35,'rest','shock',hp=.25,gy=-1).K(tc,'cheeks','sad',mo=.9,eyes='squeeze',hp=-.15).go(lambda t,q:dict(hz=.02*abs(math.sin(t*16))*(t>tc),mo=(.6+.5*abs(math.sin(t*8))) if t>tc else q['mo']))
    def ex(t,u):D9((-.42,-.05,0),yaw=1.95,t=t,walk=0,hx=0,hy=0,hr_=.0+.30*ss((t-tl)/.15));T1((t*1.4)%1.0 if t>tc else 0);T2((t*1.4+.5)%1.0 if t>tc else 0);r_.blow(t,(.02,.03,0),1)
    return show(c,[A],lambda t,u:(L3((.05,-3.3,.85),(-.02,-2.5,.78),ss(u))+hh(t,.5),L3((0,.1,.72),(-.02,.1,.68),ss(u)),0,3.0),ex)
@shot(9)
def _():return talk1('R',rg,'shock',cam=((.15,-3.1,1.32),(.0,-2.65,1.32)),keys=((.10,'point','yell',dict(Rp=1.5,Re=.2,Ro=-.2,Rf=.55,hy=-.2)),(1.0,'fists','angry',dict(ba=-.8,hy=-.1,mo=.4))))
@shot(10)
def _():
    S=dusk();c=camera(33,2.0);p=mb();r_=rg();nkey(.85,0,1.0,-3.2);E=putall(crowdS('worry',4),ringpos(18,6,2.2,1.8,11));Y=Yarn(70,.010,4.5);tg=.30;l=light('POINT',(0,-.2,.9),0,'#ffc040',.15);G_=Glit(260,7);g=np.random.default_rng(3);r1=g.random((260,4))
    A=Act(p,x=-.56,y=0,yaw=.80).K(-1,'rest','smile',hy=.1).K(tg+.45,'rest','shock',mo=.2,hp=.25,gy=-1).go();B=Act(r_,x=.60,y=.05,yaw=-.80).K(-1,'fists','angry',ba=-.8).K(tg+.35,'rest','shock',mo=.2,hp=.25,gy=-1).go()
    def ex(t,u):
        sway(E,t);bpy.context.view_layer.update();a=np.array(r_.root.matrix_world@V((0,-.17,.82)));b=np.array(p.root.matrix_world@V((0,-.15,.76)));k=ss(seg(t,tg,tg+.55));q=np.linspace(0,1,70)[:,None]*k;P_=a+(b-a)*q;P_[:,2]-=(.16*4*q*(1-q))[:,0];P_[:,2]+=.03*np.sin(q[:,0]*14-t*8)*np.sin(np.pi*q[:,0]);Y(P_,.0105*(k>.01));l.data.energy=14*k;x=r1[:,0]*k;G_(a+(b-a)*x[:,None]+np.stack([.05*(r1[:,1]-.5),.05*(r1[:,2]-.5),-.16*4*x*(1-x)+.35*((r1[:,3]+t*.8)%1)],1),.006*k*(1-((r1[:,3]+t*.8)%1)));p.blow(t,(.02,.02,0),1);FX['pts']={}
    return show(c,[A,B],lambda t,u:(L3((.05,-3.8,1.15),(.0,-3.2,1.06),ss(u))+hh(t,.5),L3((0,0,1.05),(0,0,1.0),ss(u)),0,3.4),ex)
@shot(11)
def _():
    S=dusk();c=camera(38,2.0);nkey(1.0,0,1.1,-3.5);fk=[(jg(),-1.5,.2,'worry'),(ghost(folk8(1)),-.55,.5,'sad'),(ghost(folk8(2)),.35,.15,'worry'),(ghost(folk8(4)),1.25,.45,'sad'),(og(),2.15,.2,'worry'),(ghost(folk8(3)),3.0,.5,'worry')];E=putall(crowdS('worry',4),[(x,y) for x,y in ringpos(26,6,.1,1.7,11,6.5)]);AC_=[Act(p,x=x,y=y,yaw=-.1).K(-1,'rest',f,hy=.2*(-1)**i).K(.7+.25*i,'rest','calm',ba=-.5,bh=.4,hy=-.15*(-1)**i).go() for i,(p,x,y,f) in enumerate(fk)];FG=FeetGone([(x,y) for _,x,y,_ in fk],40,2,.007)
    return show(c,AC_,lambda t,u:(L3((-1.25,-2.6,1.22),(2.1,-2.7,1.20),ss(u)*.6+u*.4)+hh(t,.6),L3((-.95,0,1.12),(1.95,0,1.12),ss(u)*.6+u*.4),0,2.7),lambda t,u:(sway(E,t),FG(t)))
@shot(12)
def _():
    S=dusk(1.1);c=camera(21,0);B=crowdS('worry');P_=ringpos(100,3,.1,-1,25,5.9,.88);E=putall(B,P_);nkey(.9,0,1.2,-4.5);area((0,6,14),700,'#ffcf80',6,(0,12,0));D_=Dust(900,((-7,7),(-3,26),(0,9)),4,1.0,6)
    return show(c,[],lambda t,u:(L3((0,-3.0,2.0),(0,-7.0,8.0),back(min(1,u*1.1),.3))+hh(t),L3((0,5,1.0),(0,9,.6),ss(u)),0),lambda t,u:(sway(E,t),D_(t,vel=(.1,0,.6))))
@shot(13)
def _():
    S=dusk();c=camera(33,2.2);p=speak(mb(),'M');nkey(.95,0,1.1,-3.3);E=putall(crowdS('worry',5),ringpos(26,6,1.7,1.4,12));te,ts=w('everybody!'),w('say');A=Act(p,x=0,y=0,z=.0).K(-1,'rest','worry',talk=1).K(te-.05,'pyell','yell',talk=1,ba=-.3,Lp=2.0,Rp=2.0,Le=1.75,Re=1.75,Lo=.10,Ro=.10,Lf=.4,Rf=.4,lean=-.06,hp=-.12).K(ts+.35,'up','yell',talk=1,ba=-.3,Lp=2.5,Rp=2.5,Lo=.5,Ro=.5,Le=.2,Re=.2,Lf=.1,Rf=.1,lean=-.08,hp=-.16).go();MT=Motes(30)
    return show(c,[A],lambda t,u:(L3((-.15,-3.3,.90),(.05,-2.8,.82),back(u,.5))+hh(t,.8),L3((0,0,1.25),(0,0,1.40),ss(u)),.02,2.9),lambda t,u:(sway(E,t),MT(t,[(0,0,.2,1.5)]),p.blow(t,(.02,.03,.02),1.5)))
MAIN=((-.9,-.3),(.9,-.3),(-1.9,.5),(1.9,.5))
@shot(14)
def _():
    S=dusk(1.0);c=camera(21,0);B=crowdS('shout');P_=ringpos(96,3,1.0,-1,24,5.9,.90);E=putall(B,P_,look=(0,5));nkey(.9,0,1.2,-4.5);area((0,6,14),700,'#ffcf80',6,(0,12,0));W1=Web(links([(x,y,1.0) for x,y in P_],2.4,3,2,.10,.075,(0,2)),14,.020,4.2);D_=Dust(1400,((-7,7),(-3,26),(0,9)),4,1.1,6);LL=light('POINT',(0,6,3.0),0,'#ffc040',2.0)
    def ex(t,u):sway(E,t,.05,.10);W1(t,.35);D_(t,vel=(.1,0,2.0));LL.data.energy=900*ss(t/1.4);FX['pts']={}
    return show(c,[],lambda t,u:(L3((-2.2,-3.6,1.9),(1.0,-7.0,10.0),ss(u)*.7+u*.3)+hh(t),L3((0,4,1.1),(0,9,.5),ss(u)),.04-.06*u),ex)
def netfaces(who,mk,cam,keys,face='shock',lens=40,seed=2):
    S=dusk(1.0);c=camera(lens,2.0);p=speak(mk(),who);nkey(.9,0,1.1,-3);B=crowdS('joy');P_=ringpos(46,6,1.3,.8,14);E=putall(B,P_);Q_=[(x,y,1.0) for x,y in P_]+[(.03,-.05,.95)]*3;W1=Web(links(Q_,2.6,3,seed,-2,.0),14,.011,4.0);W2=Web([((.03,-.12,.92),(x,y,1.0),-2) for x,y in sorted(P_,key=lambda q:math.hypot(*q))[:7]],14,.010,4.5);A=Act(p,x=.03,y=0,yaw=keys[0][3].pop('yaw',0)).K(-1,'rest',face,talk=1)
    for t,pose,f,kw in keys:A.K(t,pose,f,**{'talk':1,**kw})
    A.go();MT=Motes(30);l=light('POINT',(.03,-.5,.9),9,'#ffc040',.1)
    return show(c,[A],lambda t,u:(L3(*cam,ss(u))+hh(t,.5),(.03,0,1.10),0,2.2),lambda t,u:(sway(E,t,.04),W1(t,.35),W2(t,.35),MT(t,[(.03,0,.2,1.4)]),p.blow(t,(.03,.02,0),1.3)))
@shot(15)
def _():return netfaces('J',jg,((-.25,-2.5,1.16),(-.05,-2.1,1.14)),((-.5,'rest','shock',dict(hp=.2,gy=-1,yaw=-.1)),(.5,'rest','shock',dict(hy=-.4,mo=.2)),(1.1,'rest','calm',dict(hy=.2,bh=.5))))
@shot(16)
def _():return netfaces('J',jg,((-.05,-2.1,1.14),(.05,-1.7,1.14)),((-.5,'rest','calm',dict(bh=.5,yaw=-.05)),(.35,'fists','grin',dict(ba=.5,Lf=1,Rf=1))),'calm',44)
@shot(17)
def _():
    S=dusk(1.0);onewin();c=camera(20,0);B=crowdS('joy');P_=ringpos(80,3,.9,-1,20,5.9,.92);E=putall(B,P_);nkey(.9,0,1.2,-4.5);W1=Web(links([(x,y,1.0) for x,y in P_],2.5,3,2,-3,.0),14,.026,5.5);LL=light('POINT',(0,6,3.5),900,'#ffc040',2.0);D_=Dust(1400,((-8,8),(-3,26),(0,18)),4,1.4,6);ta=w('a',1) if 0 else .95;MO=Moth(23);mkey(.4,(0,44,30))
    def ex(t,u):sway(E,t,.05,.08);W1(t,.35);k=ss((t-ta)/.5);LL.data.energy=900+2200*k;D_(t,vel=(.1,0,2.0));q=ss((t-1.35)/.6);MO((2,46,8+20*q),t,flapw(.10,.2,.6),rev=.06+.25*q,lit=.02+.68*q,moon=2.6*q+.001,hp=.2);FX['pts']={}
    return show(c,[],lambda t,u:(L3((0,-7.4,5.2),(0,-8.2,3.6),ss(u))+hh(t),L3((0,8,1.2),(0,14,7.5),ss((t-.8)/1.0)),0),ex)
@shot(18)
def _():
    S=arena('eve',lm=0);c=camera(27,0);MO=Moth(24);mkey(.6,(0,40,31));area((-6,18,26),1500,'#ffd0a0',4,(0,40,34));l=light('POINT',(0,26,20),2600,'#ffc040',3);D_=Dust(800,((-14,14),(16,40),(12,46)),4,2.4,6);ts=w('smelled')-.1
    def ex(t,u):k=back(seg(t,.35,.75),1.0);sn=math.sin(t*16)*(t>ts)*.05;MO((0,42,30.0+.3*math.sin(t*2)),t,flapw(.10,.22,.6),rev=.42,moon=2.8,hp=.62-.34*k+sn,hy=.55*(1-k)+.12*math.sin(t*2)*k);[setattr(g,'rotation_euler',(.10-.30*k+.12*math.sin(t*22+q)*(t>ts),q*(.35-.45*k),0)) for q,g in MO.an];D_(t,vel=(0,1,3.5));FX['pts']={}
    return show(c,[],lambda t,u:(L3((-2.2,17,29.0),(-.6,21.8,32.2),ss(u))+hh(t,1.6),L3((0,42,33.6),(0,42,34.4),ss(u)),-.02),ex)
@shot(19)
def _():return netfaces('M',mb,((.25,-2.3,1.12),(.05,-1.9,1.11)),((-.5,'rest','shock',dict(hp=-.3,gy=1,yaw=0)),(.05,'rest','dead4',dict(hp=-.05,hy=.35,gx=.8)),(1.0,'rest','dead4',dict(hy=.35,gx=.8,hr=.10,bh=.3)),(2.0,'rest','cool',dict(hy=.30,gx=.6))),'shock',42,5)
@shot(20)
def _():return netfaces('J',jg,((-.10,-1.75,1.15),(-.05,-1.5,1.15)),((-.5,'rest','smug',dict(hy=-.30,gx=-.6,yaw=0)),(.3,'rest','grin',dict(hy=-.30,gx=-.6,hr=.10))),'smug',46,7)
# ------------------------------------------------------------------ the lamp and the net
def standers(seed=3,n=26,mood='worry',r0=4.2,xm=6.0,y1=13,y0=-1.0):return [(x,y) for x,y in ringpos(160,seed,r0,y0,y1,xm,.9)][:n]
@shot(21)
def _():
    S=arena('storm',lm=1);c=camera(27,2.4);p=speak(mb(0),'M');nkey(.8,-1,1.1,-3.5);P_=standers(3,30,'worry',2.8,6,14);E=putall(crowdS('worry'),P_,look=(0,1));D_=Dust(600,((-5,5),(-4,10),(0,6)),5,.9,6);W1=Web(links([(x,y,.10) for x,y in P_]+[(math.cos(a)*r,1+math.sin(a)*r,.02) for a in np.linspace(0,6.28,15)[:-1] for r in(1.1,2.1)],2.4,3,4,-3,0),12,.010,3.0)
    A=Act(p,yaw=.0).K(-1,'rest','cool',hp=.12).K(1.15,'rest','cool',hp=.02).K(1.5,'fists','dead4',Lf=.8,Rf=.8,hp=-.10).go(lambda t,q:dict(x=0,y=1.2-1.55*ss(t/1.25),run=.42*(t<1.2),ph=t*1.5))
    return show(c,[A],lambda t,u:(L3((-.5,-4.9,.75),(.0,-4.3,.62),ss(u))+hh(t,.7),L3((0,0,1.05),(0,0,1.25),ss(u)),.0,3.9),lambda t,u:(sway(E,t),W1(t,.1),D_(t,vel=(2.0,-.6,.3)),p.blow(t,(.10,.03,.02),2)))
@shot(22)
def _():
    S=arena('storm',lm=1);c=camera(24,2.2);p=mb(0);TH=.85;P_=standers(3,24,'worry',3.0,6,14);E=putall(crowdS('worry'),P_,look=(0,-.4));l=light('POINT',(0,-1.0,1.5),0,'#c8ecff',.4);l2=light('POINT',(0,1.2,1.0),0,'#9ae4ff',.4);sp=Splash(170,4,(.02,.06),'#ffffff');keyl(-2.8,-3.9,2.4,60,'#ffc890',1.2,(0,-.4,1.2));area((3,2,3),110,'#8ab0ff',1.2,(0,-.4,1.2));D_=Dust(900,((-5,5),(-4,8),(0,7)),6,1.0,6)
    A=Act(p,y=-.4).K(-1,'fists','dead4',Lf=.8,Rf=.8,hp=-.10).K(TH-.30,'rest','peace',hp=.10,Lf=.6,Rf=.6).K(TH-.02,'hugopen','angry',Lp=.75,Rp=.75,Lo=1.0,Ro=1.0,Le=.25,Re=.25,Lf=.05,Rf=.05,hp=-.28,lean=-.08,Ls=.12).go(lambda t,q:dict(z=.35*ss((t-TH)/1.0)))
    def ex(t,u):
        e=t-TH;on=e>=0;a=ss((t-TH+.75)/.70)*.30;p.pw=1 if on else a;p.blow(t,(.02*math.sin(t*7),.02,(.12+.03*math.sin(t*11)) if on else .01),3.4 if on else 1.0);sway(E,t,.03)
        if e<0:D_(0,d=(1.0*t*(1-t/(2*TH)),.2*t,-.4*t*(1-t/(2*TH))))
        else:D_(0,d=(.5,.2+9*(1-math.exp(-2.0*e)),-.2+6*(1-math.exp(-2.0*e))),vel=(0,9*math.exp(-2*e)*2,6*math.exp(-2*e)*2+.5))
        l.data.energy=(20+230*math.exp(-e*5)) if on else 14*a;l2.data.energy=(190+520*math.exp(-e*3)) if on else 0;sp(e,(0,-.4,.1),3.0,5.0,3.0,.5);FX['aura']=[(p,1.0 if on else a*.5)];FX['pts']={'hit':(0,-.4,.9),'m':(0,-.85,1.15)};FX['th']=TH
    def cm(t,u):
        if t<TH:q=t/TH;return(V((-.15+.15*q,-3.4+.35*q,1.15))+hh(t,.5),(0,-.4,1.12),0,2.9-.3*q)
        e=t-TH;k=back(e/.55,.7);return(V((0,-3.05-2.1*k-.4*e,1.15-.62*k))+shake(t,TH,.12,3)+hh(t),(0,-.4,1.12+.62*k+.15*e),.0,2.6+2.2*k)
    return show(c,[A],cm,ex)
@shot(23)
def _():
    S=arena('storm',lm=1);c=camera(20,0);p=mb(0);MO=Moth(20);mkey(.9,(0,26,24));P_=standers(3,26,'worry',2.6,6,13);E=putall(crowdS('shout'),P_,look=(0,1));l=light('POINT',(0,-1.0,2.0),170,'#c8ecff',.6);D_=Dust(1300,((-9,9),(-4,24),(0,24)),4,1.8,6);A=Act(p,y=0,z=.35,yaw=pi).K(-1,'hugopen','angry',Lp=.8,Rp=.8,Lo=1.0,Ro=1.0,Le=.25,Re=.25,Lf=.05,Rf=.05,hp=-.45,lean=-.10).go()
    def ex(t,u):q=(t/1.7)**1.9;MO((1.5*(1-q),34-27*q,31-24.5*q),t,flapw(.40,-.25+.35*q,1.5),pitch=-.15-.35*q,rev=.55,moon=3.2,hp=.55);sway(E,t,.04);p.pw=1;p.blow(t,(0,.05,.10),3.4);D_(t,d=(0,-3*t,-4*t*t),vel=(0,-6,-8));FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(MO.P((0,-.1,.1)))};FX['speed']=1
    return show(c,[A],lambda t,u:(L3((.9,-5.4,.55),(.3,-5.9,.50),ss(u))+hh(t)+shk3(t,.02+.03*u),L3((0,12,11.5),(0,9,7.0),ss(u)),.0),ex)
@shot(24)
def _():
    S=arena('storm');c=camera(36,2.0);p=speak(jg(),'J');nkey(.9,0,1.1,-3);E=putall(crowdS('shout'),ringpos(24,6,1.4,1.0,12));l=light('POINT',(1.8,-1.4,1.6),50,'#a8e4ff',.3);D_=Dust(500,((-3,3),(-1.8,8),(0,4.5)),6,.75,6);tp=w('pull!');YS=[Yarn(40,.016,3.4) for _ in(0,1)];A=Act(p,x=-.05,y=0,yaw=.45).K(-1,'fists','angry',talk=1,Lp=1.2,Rp=1.2,Le=.9,Re=.9,Lo=-.1,Ro=-.1,Lf=1,Rf=1).K(tp-.12,'fists','yell',talk=1,Lp=1.5,Rp=1.5,Le=.2,Re=.2,Lo=-.1,Ro=-.1,Lf=1,Rf=1,lean=.25).K(tp+.12,'fists','yell',talk=1,Lp=1.1,Rp=1.1,Le=1.3,Re=1.3,Lo=.0,Ro=.0,Lf=1,Rf=1,lean=-.40,hp=-.1).go()
    def ex(t,u):bpy.context.view_layer.update();h=(onhand(p,0)+onhand(p,1))/2;YS[0].line(h,h+V((1.9,-2.6,1.4)),.10*(t<tp),t,.02);YS[1].line(h,h+V((-.7,.9,-.75)),.05,t,.02);sway(E,t,.05,.05);D_(t,vel=(3.0,-.6,.4));p.blow(t,(.10,.05,.02),2.4)
    return show(c,[A],lambda t,u:(L3((.25,-2.9,1.20),(.0,-2.45,1.12),back(u,.6))+hh(t,1.0)+shk3(t,.006),(.02,0,1.14),-.03,2.5),ex)
NC=V((0,6.0,8.0))
class NetOn:
    """a net of light round the moth, held by the people below"""
    def __init__(s,hold,R_=(8.6,4.2,7.4)):
        s.R=np.array(R_,float);n,m=9,26;s.k=m;L_=[]
        for i in range(n):b=-1.15+2.3*i/(n-1);t=np.linspace(0,2*pi,m);L_.append(np.stack([np.cos(t)*np.cos(b),np.sin(t)*np.cos(b),np.full(m,np.sin(b))],1))
        for j in range(14):a=2*pi*j/14;t=np.linspace(-1.35,1.35,m);L_.append(np.stack([np.cos(a)*np.cos(t),np.sin(a)*np.cos(t),np.sin(t)],1))
        s.L=np.array(L_);s.o=curves(np.zeros_like(s.L),np.full(m,.045),yarnG(3.6),None,'nomask_net');s.o.visible_shadow=False;s.H=np.array(hold,float);s.w=curves(np.zeros((len(hold),16,3)),np.full(16,.028),yarnG(3.6),None,'nomask_rope');s.w.visible_shadow=False
    def __call__(s,t,c,k=1.0,close=1.0,wob=.05,H=None):
        P_=s.L*s.R*k*(1+wob*np.sin(s.L[...,:1]*9+t*17)+wob*np.sin(s.L[...,2:]*7-t*13));P_[...,2]=np.where(P_[...,2]<0,P_[...,2]*1.0,P_[...,2]);P_=P_*np.array((1,1,close))+np.array(c)+np.array((0,0,(1-close)*4.5));setc(s.o,P_);h=s.H if H is None else np.asarray(H,float);d=h-np.array(c);d[:,2]*=.6;d/=np.linalg.norm(d/s.R,axis=1)[:,None]*1.0+1e-6;e=np.array(c)+d*k*.98;u=np.linspace(0,1,16)[None,:,None];Q_=h[:,None]*(1-u)+e[:,None]*u;Q_[...,2]+=.05*np.sin(u[...,0]*30-t*40)*np.sin(np.pi*u[...,0]);setc(s.w,Q_)
def pullers(P_,look):
    U=dict(Lp=1.25,Rp=1.25,Le=1.0,Re=1.0,Lo=-.05,Ro=-.05,Lf=1,Rf=1,lean=-.38,Ll=.45,Rl=-.15,Lk=.5,Rk=.1);B=[standing(folk8(i%5),1,face=('yell','strain','angry','yell','strain')[i%5],**U) for i in range(5)];return putall(B,P_,look=look)
@shot(25)
def _():
    S=arena('storm',lm=1);c=camera(20,0);MO=Moth(13);mkey(.8,(0,10,12));P_=[(x,y) for x,y in standers(3,34,'',3.4,6.4,15,-1.5)];E=pullers(P_,(0,6));NT=NetOn([(x,y,1.0) for x,y in P_]);l=light('POINT',(0,2,4),420,'#c8ecff',1.0);tc=.50;D_=Dust(1300,((-9,9),(-4,24),(0,22)),4,1.6,6)
    def ex(t,u):k=ss(t/tc);cl=back(seg(t,.15,tc+.1),.8);MO((.0+.5*math.sin(t*9)*(t>tc),6,8.6-1.2*k+.4*math.sin(t*13)*(t>tc)),t,(lambda x:.55*math.sin(x*17)+.35),yaw=.15*math.sin(t*7),roll=.12*math.sin(t*8),rev=.6,moon=3.2,hp=.3,open_=1.05-.5*k);NT(t,(0,6,8.0),1.35-.35*cl,cl,.02+.05*(t>tc));sway(E,t,.05);D_(t,vel=(0,-1,-3));FX['pts']={'m':(0,6,8)};FX['th']=tc
    return show(c,[],lambda t,u:(L3((1.4,-10.6,1.6),(-.4,-11.6,2.6),ss(u))+hh(t)+shake(t,tc,.18,3)+shk3(t,.02),L3((0,6,7.6),(0,6,6.4),ss(u)),.02),ex)
@shot(26)
def _():
    S=arena('storm',lm=1);c=camera(24,2.2);nkey(1.0,0,1.2,-3.6);W_=[(jg(),-.95,-.15),(rg(),.15,.10),(og(),1.25,-.05),(ghost(folk8(1)),-2.0,.5),(ghost(folk8(4)),2.3,.55)];AC_=[];YS=[Yarn(40,.016,3.4) for _ in W_];E=pullers([(x,y) for x,y in ringpos(20,6,.1,1.6,10)],(0,-8));l=light('POINT',(-.5,-3.5,4.0),260,'#ffd890',.8);D_=Dust(700,((-4,4),(-2.5,9),(0,5)),6,.9,6)
    for i,(p,x,y) in enumerate(W_):AC_.append(Act(p,x=x,y=y,yaw=.12*(-1)**i).K(-1,'rest','strain',Lp=1.35,Rp=1.35,Le=.75,Re=.75,Lo=-.05,Ro=-.05,Lf=1,Rf=1,lean=-.42,Ll=.5,Rl=-.1,Lk=.6,Rk=.15,mo=.35).go(lambda t,q,i=i,y=y:dict(y=y-.55*ss(t/1.6)-.05*math.sin(t*9+i),lean=-.42+.16*math.sin(t*4.5+i),hz=-.03*abs(math.sin(t*7+i)))))
    def ex(t,u):
        bpy.context.view_layer.update()
        for y_,(p,x,y) in zip(YS,W_):h=(onhand(p,0)+onhand(p,1))/2;y_.line(h,(x*.7-2.3,-5.2,3.3),.02,t*3,.012)
        sway(E,t,.05);D_(t,vel=(0,-2,2));FX['pts']={}
    return show(c,AC_,lambda t,u:(L3((-.45,-4.6,.95),(.35,-4.5,.85),ss(u))+hh(t)+shk3(t,.012),(.12,0,1.12),.02,4.4),ex)
@shot(27)
def _():
    S=arena('storm',lm=1);c=camera(20,0);MO=Moth(13);mkey(.8,(0,14,16));P0=[(x*.9,y) for x,y in standers(3,24,'',2.6,6.0,13,-1.0)];E=pullers(P0,(0,6));NT=NetOn([(x,y,1.0) for x,y in P0]);l=light('POINT',(0,2,6),420,'#ffd890',1.0);D_=Dust(1100,((-9,9),(-4,24),(0,26)),4,1.6,6);r=random.Random(5);dl=[r.uniform(0,.5) for _ in P0]
    def ex(t,u):
        z=6.2*ss(t/1.8)**1.3;MO((.6*math.sin(t*5),6,8.0+z),t,(lambda x:.60*math.sin(x*15)+.25),yaw=.18*math.sin(t*6),roll=.14*math.sin(t*7),rev=.6,moon=3.2,hp=.3,open_=.8);H=[]
        for (e,f),(x,y),d in zip(E,P0,dl):zz=max(0,z-.9*d-.35)*(.75+.25*math.sin(f));e.location=(x*(1-.10*zz/6),y,zz);e.rotation_euler=(-.35*min(1,zz)+.15*math.sin(t*6+f),.25*min(1,zz)*math.sin(t*5+f),e.rotation_euler.z);H.append((e.location.x,e.location.y,zz+1.05))
        NT(t,(.6*math.sin(t*5),6,8.0+z),1.0,1.0,.06,H);D_(t,vel=(0,-1,-4));FX['pts']={'m':(0,6,8+z)}
    return show(c,[],lambda t,u:(L3((.4,-11.0,1.2),(-.6,-11.8,2.0),ss(u))+hh(t)+shk3(t,.03),L3((0,6,6.6),(0,6,10.6),ss(u)),-.02+.04*u),ex)
KNM='#f0ae1c'
@shot(28)
def _():
    S=arena('storm',lm=0);c=camera(50,1.5);O=V((0,9,16));wv=pbr('mfur','#d8c4a8',.9);leg=tube(crom([O+V(q) for q in((-.95,.30,.62),(-.42,.12,.30),(.05,.0,.05),(.40,-.05,-.55))],40),np.linspace(.085,.055,40),18,pbr('mleg','#3a2440',.5),None,name='lg');f=furball(leg,'#6a4a7a','#8a6a9a',2600,.05,r=.0010,seed=3,par=None,flow=(0,0,-1),droop=.3);MO=Moth(7,legs=0);n=420;th=np.linspace(0,1,n);TW=8.0;P_=np.array([O+V((.02+.035*0,0,.05))]*n);a=th*TW*2*pi;ax=np.linspace(-.13,.16,n);d_=np.array((.62,-.08,-.42));d_/=np.linalg.norm(d_);e1=np.cross(d_,(0,1,0));e1/=np.linalg.norm(e1);e2=np.cross(d_,e1);B0=np.array(O)+np.array((-.02,.0,.09));P_=B0+ax[:,None]*d_+(.105*np.cos(a))[:,None]*e1+(.105*np.sin(a))[:,None]*e2;Y=tube(P_,.0135,9,cloth8('#f2b01e','knit',3) if 0 else pbr('yarnY','#ffb81c',.85,Sheen_Weight=.6,Emission_Color='#ffa010',Emission_Strength=.28),None,name='nomask_y');YT=Yarn(60,.0125,.6);area((-1.2,7.6,17.2),46,'#ffe0a8',.6,O);area((1.5,8.0,15.4),24,'#90b0ff',.6,O);D_=Dust(300,((-3,3),(8,16),(13,19)),5,.6,6)
    def ex(t,u):MO((.9,14.5,16.4),t,flapw(.25,.2,1.4),rev=.45,moon=2.6);q=np.linspace(0,1,60)[:,None];YT(P_[-1]+np.concatenate([.05*np.sin(q*9+t*7)*q+.10*q,-.10*q,-.62*q+.03*np.sin(q*13-t*9)*q],1));D_(t*.4,vel=(-.4,0,.5));FX['pts']={}
    return show(c,[],lambda t,u:(O+L3((-.45,-2.2,.10),(-.05,-1.45,.06),ss(u))+hh(t,.35)+shk3(t,.004),O+L3((.0,0,.05),(.03,0,-.03),ss(u)),.03,L3((2.2,0,0),(1.42,0,0),ss(u)).x),ex)
def skytalk(who,mk,face,keys,cam,lens=42,yaw=0,hang=1):
    S=arena('storm',lm=0);c=camera(lens,2.0);O=V((0,9,15));p=speak(mk(),who);YN=Yarn(50,.014,3.4);MO=Moth(14);mkey(.7,(0,30,24));area((-1.6,6.4,17.4),60,'#ffd8a0',.9,O+V((0,0,1.1)));area((2.0,7.4,16.0),40,'#90b0ff',.9,O+V((0,0,1.1)));D_=Dust(600,((-5,5),(4,20),(11,21)),5,1.0,6)
    A=Act(p,x=0,y=9,z=15,yaw=yaw).K(-1,'rest',face,talk=1,Lp=2.9,Le=.15,Lo=.05,Lf=1,Ll=.3,Rl=-.2,Lk=.5,Rk=.7)
    for t,f,kw in keys:A.K(t,'rest',f,**{**dict(talk=1,Lp=2.9,Le=.15,Lo=.05,Lf=1,Ll=.3,Rl=-.2,Lk=.5,Rk=.7),**kw})
    A.go(lambda t,q:dict(roll=.07*math.sin(t*3.4),z=15+.04*math.sin(t*5)))
    def ex(t,u):bpy.context.view_layer.update();h=onhand(p,0,(0,-.02,-.08));YN.line(h,h+V((.12,.4,3.0)),.0,t,.01);MO((2.5,31,23+.4*math.sin(t*5)),t,(lambda x:.5*math.sin(x*13)+.2),rev=.5,moon=3.0,hp=.5,roll=.1*math.sin(t*5));p.blow(t,(.06,.05,.05),2.5);D_(t,vel=(-1.5,-1,-4));FX['pts']={}
    return show(c,[A],lambda t,u:(O+L3(*cam,ss(u))+hh(t,1.0)+shk3(t,.006),O+V((0,0,1.14)),.03,2.4),ex)
@shot(29)
def _():return skytalk('J',jg,'shock',((.55,'worry',dict(ba=.2,hy=-.25,hp=-.05)),(1.2,'dead4',dict(hy=-.30,Rp=1.7,Re=.9,Ro=.1,Rf=.45,hp=.0))),((.35,-2.6,1.15),(.15,-2.2,1.18)),40,-.1)
@shot(30)
def _():return skytalk('M',lambda:mb(0),'dead4',((.55,'dead4',dict(hy=.0)),(.80,'cool',dict(ms=1.0,hy=.05))),((-.10,-1.75,1.16),(-.02,-1.35,1.16)),46,.05)
@shot(31)
def _():
    S=arena('storm',lm=0);c=camera(24,0);p=mb(0);MO=Moth(14);mkey(.9,(0,22,22));O=V((-.6,9,14.5));l=light('POINT',(0,0,0),160,'#c8ecff',.4);Y=Yarn(80,.035,4.0);tp=.48;D_=Dust(900,((-10,10),(-4,30),(4,28)),5,1.6,6);A=Act(p).K(-1,'rest','angry',Rp=2.7,Re=.3,Ro=.1,Rf=1,Lp=2.2,Le=.6,Lf=1,Ll=.4,Rl=-.2,Lk=.7,Rk=.9).K(tp-.12,'rest','angry',Rp=2.9,Re=.05,Ro=.1,Rf=1,Lp=2.9,Le=.1,Lf=1,Ll=.2,Rl=.1,Lk=.4,Rk=.5).K(tp+.12,'rest','yell',Rp=1.0,Re=1.4,Ro=.3,Rf=1,Lp=.9,Le=1.4,Lo=.3,Lf=1,lean=.45,Ll=1.2,Rl=.9,Lk=1.7,Rk=1.5).go(lambda t,q:(lambda e:dict(x=O.x-1.2*e*e,y=9,z=O.z-1.2*e-4.6*e*e,yaw=pi-.5))(max(0,t-tp)))
    def ex(t,u):bpy.context.view_layer.update();h=(onhand(p,0)+onhand(p,1))/2;MO((3.6,22,21.5),t,(lambda x:.5*math.sin(x*15)+.2),rev=.6,moon=3.2,hp=.6,hy=-.4);e=MO.P((.115,-.09,-.10));Y.line(h,e,.5*(t<tp)*(1-t/tp),t,.05,.035);p.pw=1;l.location=V((h.x-.8,7.6,h.z+1));p.blow(t,(0,.05,.10),3);D_(t,vel=(-1,-1,5 if t>tp else -3));FX['aura']=[(p,1.0)];FX['pts']={'hit':tuple(e),'m':tuple(h)};FX['th']=tp
    return show(c,[A],lambda t,u:(L3((-2.6,3.6,13.6),(-3.6,2.6,11.8),ss(u))+hh(t,1.0)+shake(t,tp,.16,3),L3((.2,10,16.2),(.4,10,14.6),ss(u)),.05-.08*u),ex)
# ------------------------------------------------------------------ it comes undone
@shot(32)
def _():
    S=arena('storm',lm=1);c=camera(19,0);MO=UnMoth(17,190,2);mkey(1.1,(0,26,20));p=mb(0);Y=Yarn(260,.085,4.2,8);CO=Coils(110,30,.045,3,2.4);g=np.random.default_rng(4);cd=g.normal(size=(110,3));cd/=np.linalg.norm(cd,axis=1)[:,None];ct=np.sort(g.uniform(.1,2.6,110));D_=Dust(1300,((-12,12),(-4,34),(0,34)),5,1.8,6);LL=light('POINT',(0,16,20),0,'#ffc040',3);DUR=2.75
    A=Act(p,yaw=pi-.15).K(-1,'rest','yell',Rp=1.3,Re=.8,Lp=1.1,Le=.9,Rf=1,Lf=1,lean=.40,Ll=1.1,Rl=-.2,Lk=1.5,Rk=.8).go(lambda t,q:dict(x=-1.2+.7*t,y=-1.4-.35*t,z=.0,run=1.0,ph=t*2.4))
    def ex(t,u):
        e=min(.985,(t/DUR)**1.15);sp_=t*7+2.0*t*t;MO.undo(e,t,(0,24,19.5+.6*math.sin(t*3)),t,(lambda x:.22*math.sin(x*9)+.12),roll=.25*math.sin(t*3.0)*(1-e),yaw=.12*math.sin(t*9),rev=.65,moon=3.4,hp=.2,open_=1.05*(1-.6*e));bpy.context.view_layer.update();h=np.array((onhand(p,0)+onhand(p,1))/2);cen=np.array((0,24,19.5));R_=17*(1.05*(1-e)+.06);x=np.linspace(0,1,260);edge=cen+np.array((R_*math.cos(sp_)*.95,-.6,R_*math.sin(sp_)*.80));P_=h+(edge-h)*x[:,None];amp=2.6*np.sin(np.pi*np.clip(x*1.15-.08,0,1))*np.clip(x*2.5,0,1);P_[:,0]+=amp*np.cos(x*30-t*16);P_[:,2]+=amp*.85*np.sin(x*30-t*16)+1.0*np.sin(np.pi*x);Y(P_,np.interp(x,[0,.1,1],[.02,.06,.11]))
        a=np.clip(t-ct,0,None);CP=cen+cd*(R_*.75)[...] if 0 else cen+cd*(6+7*g_[:,None])+cd*(5*a)[:,None]+np.stack([0*a,-5.5*a,-2.4*a*a],1);CO(CP,1.6,t*2,(np.minimum(1,a*4))[:,None]);D_(t,vel=(0,-3,-1));LL.data.energy=9000*ss(e);p.blow(t,(0,.10,.05),2.5);FX['pts']={'m':tuple(cen),'hit':tuple(cen)};FX['e']=float(e)
    g_=np.random.default_rng(6).random(110)
    return show(c,[A],lambda t,u:(L3((.4,-6.4,.9),(-.3,-6.8,1.4),ss(u))+hh(t)+shk3(t,.02+.03*u),L3((0,10,8.6),(0,10,9.4),ss(u)),.03-.06*u),ex)
@shot(33)
def _():
    S=arena('eve',lm=1,bnt=1);c=camera(21,0);nkey(.9,0,1.2,-4);P_=ringpos(46,3,.6,-1,14,5.9,1.0);E=putall(crowdS('joy'),P_,look=(0,6));CO=Coils(260,26,.030,3,2.4);g=np.random.default_rng(4);r1=g.random((260,5));D_=Dust(2600,((-8,8),(-4,20),(0,18)),5,1.5,6);LL=light('POINT',(0,8,12),3800,'#ffc040',3)
    def ex(t,u):q=1-math.exp(-1.8*t);C0=np.stack([(r1[:,0]-.5)*17*q+0,6+(r1[:,1]-.4)*17*q,17-3*(1-q)-(2.2+3.4*r1[:,2])*t-1.2*t*t*r1[:,3]+8*(r1[:,4]-.5)*q],1);CO(C0,.95,t*1.6,1.0);sway(E,t,.05,.18);D_(t,d=(0,0,-2.5*t),vel=(0,0,-4));LL.data.energy=3800*math.exp(-t*1.4)+300;FX['pts']={'hit':(0,8,15)};FX['th']=0
    return show(c,[],lambda t,u:(L3((-.6,-6.0,1.5),(.5,-6.6,1.9),ss(u))+hh(t),L3((0,8,9.5),(0,8,5.2),ss(u)),-.03+.05*u),ex)
def tinymoth(K=.085):m=Moth(K);return m
@shot(34)
def _():
    S=arena('eve',bnt=1);area((-7,-4,12),620,'#ffcf80',5,(0,3,1));c=camera(44,1.7);p=speak(mb(0),'M');nkey(.9,0,1.1,-3);tm=tinymoth(.12);CO=Coils(60,26,.012,5,2.0);g=np.random.default_rng(4);C0=np.stack([g.uniform(-3,3,60),g.uniform(.8,7,60),g.uniform(.0,3.2,60)],1);tl=.75;D_=Dust(400,((-3,3),(-1.5,8),(0,4)),5,.7,6)
    A=Act(p,x=0,y=0,yaw=.10).K(-1,'rest','dead4',talk=1,Rp=1.75,Re=1.05,Ro=.42,Rf=.15,hy=.10,hp=-.10,gy=1).K(tl+.1,'rest','shock',talk=1,mo=.1,Rp=1.75,Re=1.05,Ro=.42,Rf=.15,hy=.15,hp=.05,hr=.10).K(1.7,'rest','smile',talk=1,Rp=1.75,Re=1.05,Ro=.42,Rf=.15,hy=.15,hp=.05,hr=.12,ms=.6).go()
    def ex(t,u):bpy.context.view_layer.update();h=onhand(p,1,(0,-.03,-.20));k=ss(t/tl);q=h+V((.55*(1-k),-.15*(1-k),.55*(1-k)+.045+.02*math.sin(t*9)*(1-k)));tm(tuple(q),t,(lambda x:.55*math.sin(x*(26 if t<tl else 5))+.35),yaw=-.25,pitch=-.25,rev=.35,moon=1.2,hp=.2,ripple=.3);C1=C0.copy();C1[:,2]=np.maximum(.03,C1[:,2]-.6*t);CO(C1,.16,t*.4);D_(t,vel=(.1,0,-.5));p.blow(t,(.02,.02,0),1);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((.20,-2.4,1.18),(.16,-1.75,1.24),ss(u))+hh(t,.4),L3((.10,0,1.14),(.16,-.1,1.20),ss(u)),0,L3((2.2,0,0),(1.5,0,0),ss(u)).x),ex)
@shot(35)
def _():
    S=arena('eve',bnt=1);area((-7,-4,12),620,'#ffcf80',5,(0,3,1));c=camera(42,2.0);p=speak(rex8(),'R');nkey(.95,0,1.2,-3);E=putall(crowdS('joy',4,0),ringpos(18,6,1.6,1.5,11));A=Act(p,x=.02,y=0).K(-1,'rest','flat',talk=1).K(.10,'shrug','shock',talk=1,Lo=.9,Ro=.9,Lp=.8,Rp=.8,Lf=.05,Rf=.05,ba=.6).K(1.05,'shrug','flat',Lo=.9,Ro=.9,Lp=.8,Rp=.8,Lf=.05,Rf=.05,bh=.4).go()
    return show(c,[A],lambda t,u:(L3((-.2,-3.4,1.30),(-.02,-2.9,1.30),ss(u))+hh(t,.6),(.02,0,1.26),0,3.1),lambda t,u:(sway(E,t),p.blow(t,(.02,.02,0),1.2)))
@shot(36)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(37,2.0);p=rex8();scatter(20,-6,6,3,20,4);keyl(-2.0,-3.2,2.4,110,'#ffe4c0',1.3,(0,0,1.0));sk=skin8('#f2c6a0');dk=pbr('hole','#3a1418',.95);w_,z0=p.tw*.40,p.tor;HO=[(-.12,.62,.050),(.13,.70,.062),(-.05,.34,.056),(.15,.30,.044),(-.17,.44,.036),(.05,.52,.040)]
    for x,z,r_ in HO:o=uvloft(np.array([np.stack([np.cos(q)*r_*k*(1+.14*np.sin(5*q)),np.full(30,-d_),np.sin(q)*r_*k*(1+.12*np.cos(4*q))],1) for k,d_ in((1.05,0),(.92,.006),(.5,.006),(.01,.006)) for q in[np.linspace(0,2*pi,30,endpoint=False)]]),dk,p.bod,name='nomask_hole');o.location=(x,-p.td/2-.018,z*p.tor)
    TM=[tinymoth(.055) for _ in range(3)];ti=.98;A=Act(p,x=0,y=0).K(-1,'hips','smug',hy=.2).K(ti-.15,'hips','smug',hp=.0).K(ti+.10,'rest','shock',hp=.42,gy=-1,Lp=.7,Rp=.7,Lo=.6,Ro=.6,Le=.5,Re=.5).K(1.75,'cheeks','wail',hp=-.1).go()
    def ex(t,u):[m((.42*math.cos(t*2.2+i*2.1),-.45+.25*math.sin(t*2.2+i*2.1),1.0+.35*i+.10*math.sin(t*5+i)),t+i,(lambda x:.6*math.sin(x*30)+.3),yaw=t*2.2+i,rev=.25,moon=1.0,ripple=.2) for i,m in enumerate(TM)];p.blow(t,(.02,.03,0),1.2)
    return show(c,[A],lambda t,u:(L3((-.15,-2.9,1.20),(.0,-2.35,1.05),ss(u))+hh(t,.5),L3((0,0,1.18),(0,0,1.00),ss(u)),0,2.5),ex)
# ------------------------------------------------------------------ home
@shot(37)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(20,0);n=70;g=np.random.default_rng(3);r1=g.random((n,6));YS=curves(np.zeros((n,24,3)),.06*np.sin(np.pi*np.linspace(.04,.96,24)),yarnG(3.2),None,'nomask_fly');YS.visible_shadow=False;P_=ringpos(44,3,.6,0,16,5.6,1.05);BG=crowdS('worry',5);BJ=crowdS('joy',5,0);r=random.Random(4);EA=putall(BG,P_,5);EB=putall(BJ,P_,5);T0=[.35+.055*y+r.uniform(0,.25) for x,y in P_];D_=Dust(900,((-8,8),(-3,20),(0,14)),5,1.0,6)
    def ex(t,u):
        for (a,f),(b,f2),t0 in zip(EA,EB,T0):on=t>=t0;[setattr(o,'hide_render',on) for o in a.children];[setattr(o,'hide_render',not on) for o in b.children];q=max(0,t-t0);b.location.z=.35*4*min(1,q/.4)*(1-min(1,q/.4)) if on else 0;s_=1+.12*spr(q,4,6) if on else 1;b.scale=(s_,s_,2-s_)
        x=np.linspace(0,1,24)[None];i=(r1[:,0]*len(P_)).astype(int);tg=np.array([(P_[k][0],P_[k][1],1.0) for k in i]);t0=np.array([T0[k] for k in i])-.10*r1[:,5];hd_=np.clip((t-t0+.75)/.75,0,1)[:,None];tl_=np.clip((t-t0+.35)/.75,0,1)[:,None];v=tl_+(hd_-tl_)*x;st=np.stack([(r1[:,1]-.5)*26,10+16*r1[:,2],22+10*r1[:,3]],1);Q_=st[:,None]*(1-v[...,None])+tg[:,None]*v[...,None];Q_[...,0]+=2.0*np.sin(v*9+r1[:,4:5]*6)*(1-v);Q_[...,2]+=3.0*np.sin(np.pi*v)*.6;setc(YS,Q_);D_(t,vel=(0,0,-1.5));FX['pts']={}
    return show(c,[],lambda t,u:(L3((-1.0,-5.6,2.0),(.8,-6.6,4.2),ss(u))+hh(t),L3((0,8,8.0),(0,7,2.0),ss(u*1.25)),-.03+.05*u),ex)
@shot(38)
def _():
    skyeve(1.0,'dawn');W_=Window();daysun();c=camera(33,2.4);b=baker8();r=random.Random(3);[loaf(i%3,(r.uniform(-.55,.55),-.06+r.uniform(-.06,.04),1.12+.10*(i//5)),r.uniform(-3,3),.80) for i in range(13)];lf=loaf(1,(0,0,0),.3,1.0);U=dict(Rp=2.3,Re=.35,Ro=.30,Rf=.05,hp=-.15);CR=[(folk8(1),-.85,-1.25),(folk8(2),.05,-1.55),(folk8(4),.95,-1.25),(folk8(0),-1.55,-2.0),(folk8(3),1.6,-2.0)];AC_=[Act(p,x=x,y=y,yaw=pi-.25*x).K(-1,'rest','joy',**U).go(lambda t,q,i=i:dict(hz=.05*abs(math.sin(t*7+i)),Rp=2.3+.25*math.sin(t*9+i*2))) for i,(p,x,y) in enumerate(CR)];ts=w('sold');keyl(-2.0,-3.6,2.8,90,'#ffe4c0',1.4,(0,0,1.5));area((.6,.0,2.7),40,'#ffd8a0',.6,(0,.6,1.6))
    A=Act(b,x=0,y=.55,z=.55).K(-1,'hold','shock',mo=.2).K(.55,'hold','joy').K(ts-.10,'rest','joy',Lp=1.6,Rp=1.6,Le=.1,Re=.1,Lo=-.1,Ro=-.1,lean=.30).K(ts+.5,'cheeks','tearjoy').go(lambda t,q:dict(hr=.05*math.sin(t*8)))
    def ex(t,u):W_(1);bpy.context.view_layer.update();h=(onhand(b,0,(0,-.02,-.08))+onhand(b,1,(0,-.02,-.08)))/2;g=onhand(CR[1][0],1,(0,0,-.14));lf.location=L3(h,g,ss(seg(t,ts,ts+.30)))
    return show(c,[A]+AC_,lambda t,u:(L3((-.35,-5.0,1.95),(.20,-4.6,1.85),ss(u))+hh(t,.6),L3((0,-.3,1.50),(0,-.2,1.58),ss(u)),0,4.6),ex)
@shot(39)
def _():
    S=classroom();c=camera(22,0);B=crowdJ(6);r=random.Random(7);tc=teacher8();ta=w('and')-.05;A=Act(tc,x=.0,y=-4.35,yaw=pi).K(-1,'point','smile',Rp=1.45,Re=.15,Ro=.0,Rf=.5).K(ta-.15,'point','smile',Rp=1.45,Re=.15,Ro=.0,Rf=.5).K(ta+.12,'up','joy',Lp=2.7,Rp=2.7,Lo=.4,Ro=.4,Le=.2,Re=.2,Lf=.05,Rf=.05).go(lambda t,q:dict(Ro=-.35+.75*(.5+.5*math.sin(t*6.5)),yaw=pi+.25*math.sin(t*6.5)) if t<ta-.1 else dict(hz=.16*abs(math.sin((t-ta)*8.5))));E_=[]
    for k,(x,y) in S.seat.items():E_.append((r.choice(B).put((x,y+.02,0),r.uniform(-.1,.1),.97),r.uniform(0,6)))
    area((1.5,-6.2,3.6),150,'#fff0d0',1.4,(0,-3.5,1));area((0,-1,4.0),300,'#fff0d0',3,(0,1.5,.5))
    def ex(t,u):
        for e,f in E_:e.rotation_euler=(.03*math.sin(t*4+f),.05*math.sin(t*6+f),e.rotation_euler.z);e.location.z=.06*abs(math.sin((t-ta)*8+f))*(t>ta)
        FX['pts']={}
    return show(c,[A],lambda t,u:(L3((1.0,-6.4,2.45),(.35,-6.2,2.25),ss(u))+hh(t,.6),(0,-.6,.95),0),ex)
@shot(40)
def _():
    S=kitchen(1);c=camera(27,2.4);o=nohat(oldman8());M_=[Mug(1.25) for _ in range(3)];p=barearm(milo8(),1);p.thr.hide_render=True;j=june8();td=1.15;A=Act(o,**GPK).K(-1,'rest','smile',Rp=1.15,Re=.55,Ro=-.40,Rf=.8,hp=.22,hy=.25,lean=.10).K(td,'rest','smile',Rp=1.02,Re=.18,Ro=-.50,Rf=.7,hp=.24,hy=.30,lean=.12).K(td+.45,'rest','joy',hp=.05,hy=.0).go();B=msit(p).K(-1,'rest','smile',**SITA,hy=-.3,ms=.6).go();C_=jsit(j).K(-1,'rest','joy',**SITA,hy=.25).go();H=hathand(o);H.location=(-1.75,2.35,1.55);H.rotation_euler=(.35,0,0)
    def ex(t,u):
        [m(P_,t,(0,0,a)) for m,P_,a in zip(M_,MX3,(-.5,.1,2.6))];q=ss(seg(t,td-.35,td));h=onhand(o,1,(0,-.05,-.12));M_[2](L3(h,MX3[2],q),t,(0,.05*spr(t-td,5,7),2.6));FX['pts']={}
    return show(c,[A,B,C_],lambda t,u:(L3((-.25,-2.3,1.60),(.05,-1.95,1.50),ss(u))+hh(t,.4),(0,1.25,.96),0,3.4),ex)
def grandtalk(keys,cam,yaw=-.30,fz=(2.5,2.1)):
    S=kitchen(1);M_=trio(S);c=camera(44,2.0);o=speak(nohat(oldman8()),'G');A=Act(o,**{**GPK,'yaw':yaw})
    for t,f,kw in keys:A.K(t,'rest',f,**{'talk':1,**kw})
    A.go();keyl(-1.3,-1.0,2.2,38,'#fff0d8',.9,(0,1.7,1.3));return show(c,[A],lambda t,u:(L3(*cam,ss(u))+hh(t,.35),(-.05,1.7,1.23),0,L3((fz[0],0,0),(fz[1],0,0),ss(u)).x),lambda t,u:o.blow(t,None,.7))
@shot(41)
def _():return grandtalk(((-1,'smile',{}),(.5,'joy',dict(hr=.08)),(1.2,'smile',dict(hr=.05))),((-.50,-1.05,1.36),(-.42,-.62,1.33)))
@shot(42)
def _():return grandtalk(((-1,'smile',dict(hy=.0)),(.15,'tearsmile',dict(hy=.0)),(1.1,'tearjoy',dict(hy=.0,hr=-.08))),((.42,-.95,1.36),(.34,-.45,1.33)),.32)
@shot(43)
def _():
    S=kitchen(1);c=camera(26,2.4);M_=trio(S);o=nohat(oldman8());p=barearm(milo8(),1);p.thr.hide_render=True;j=june8();UP=dict(Rp=1.45,Re=.95,Ro=-.05,Rf=.7);A=gsit(o).K(-1,'rest','joy',**SITA).go(lambda t,q:dict(hr=.05*math.sin(t*6)));B=msit(p).K(-1,'rest','dead4',**SITA,hy=-.45).K(.75,'rest','smile',**SITA,hy=-.55,hr=.06,ms=.8).go();C_=jsit(j).K(-1,'rest','laugh',**SITA,hy=.2).go(lambda t,q:dict(hz=.015*abs(math.sin(t*18))))
    return show(c,[A,B,C_],lambda t,u:(L3((.0,-1.7,1.45),(.0,-2.15,1.55),ss(u))+hh(t,.4),(0,1.3,.99),0,3.2),lambda t,u:S.t(t))
def miloS():return newsleeve(milo8())
@shot(44)
def _():
    S=kitchen(1);c=camera(38,2.0);p=miloS();j=june8();A=Act(p,x=-.20,y=.05,yaw=.12).K(-1,'rest','calm').K(.55,'rest','dead4',Rp=1.60,Re=.15,Ro=.35,Rf=.1,hy=.35,gx=.8).go();B=Act(j,x=.78,y=.45,yaw=-.55).K(-1,'hold','grin').K(.9,'hold','joy',hr=.10).go();keyl(.2,-2.6,2.2,34,'#fff0d8',1.0,(.2,.1,1.0))
    return show(c,[A,B],lambda t,u:(L3((-.05,-2.6,1.22),(.15,-2.25,1.18),ss(u))+hh(t,.4),(.18,.1,1.02),0,2.5),lambda t,u:(p.blow(t,None,.6),j.blow(t,None,.6)))
@shot(45)
def _():
    S=kitchen(1);c=camera(46,1.8);p=miloS();A=Act(p,x=0,y=.05,yaw=.0).K(-1,'rest','dead4',Lp=1.55,Rp=1.55,Le=.55,Re=.55,Lo=.05,Ro=.05,Lf=.05,Rf=.05,hp=.18,gy=-.8).K(.6,'rest','flat',Lp=1.65,Rp=1.65,Le=.55,Re=.55,Lo=.05,Ro=.05,Lf=.05,Rf=.05,hp=.15,gy=-.8,hr=.12).go();keyl(.2,-2.4,2.3,34,'#fff0d8',1.0,(.0,-.3,1.0))
    return show(c,[A],lambda t,u:(L3((.0,-2.15,1.35),(.0,-1.95,1.32),ss(u))+hh(t,.4),(0,-.15,1.0),0,1.85),lambda t,u:p.blow(t,None,.6))
@shot(46)
def _():
    S=kitchen(1);c=camera(46,1.9);p=miloS();A=Act(p,x=0,y=.05,yaw=.05).K(-1,'rest','dead4').K(.35,'rest','calm',Rp=1.25,Lp=1.05,Re=1.35,Le=1.55,Lo=-.45,Ro=-.45,Rf=.3,Lf=.3,hp=.05).K(.85,'rest','peace',Rp=1.25,Lp=1.05,Re=1.4,Le=1.6,Lo=-.48,Ro=-.48,Rf=.3,Lf=.3,hp=.06,hr=.10).go();keyl(.2,-2.4,2.2,32,'#fff0d8',1.0,(.0,0,1.0))
    return show(c,[A],lambda t,u:(L3((.08,-1.95,1.20),(.03,-1.65,1.18),ss(u))+hh(t,.4),(0,0,1.05),0,1.75),lambda t,u:p.blow(t,None,.6))
@shot(47)
def _():
    S=bedroom2(lampk=.9);c=camera(26,0);p=miloS();j=speak(june8(),'J');qx=cloth8('#3f62b8','knit',2.2);n=40;u_=np.linspace(-1,1,n);X,Y=np.meshgrid(u_,np.linspace(0,1,n));qn=fbm(n,5,3,0,5)-.5;Z0=np.where(np.abs(X)>.80,.70-(np.abs(X)-.8)*1.6+qn*.05,.72+.20*np.exp(-(X/.46)**4)*(1-.35*Y)+qn*.07);XY=np.stack([-1.18+np.sign(X)*np.minimum(np.abs(X)*.70,.57),.55-1.45*Y],2);Q_=meshobj(np.concatenate([XY,Z0[...,None]],2).reshape(-1,3),gridfaces(n,n,closed=False,cap=False),qx,None)
    A=Act(p,x=-1.18,y=.02,z=.60,pitch=-1.22).K(-1,'rest','dead4',eyes='shut',Lp=.2,Rp=.2).go(lambda t,q:dict(mo=.9*max(0,math.sin(t*4.4+.6))));B=Act(j,x=1.18,y=.92,z=.22).K(-1,'rest','smile',Ll=1.5,Rl=1.5,Lp=1.0,Rp=1.0,Le=1.2,Re=1.2,Lo=-.3,Ro=-.3,hy=-.55,gx=-.8,talk=1).K(1.0,'rest','joy',Ll=1.5,Rl=1.5,Lp=1.0,Rp=1.0,Le=1.2,Re=1.2,Lo=-.3,Ro=-.3,hy=-.55,hr=.08,talk=1).go();keyl(.6,-3.2,2.6,60,'#a8c0ff',1.3,(.2,.5,.9))
    def ex(t,u):z=Z0+.07*math.sin(t*4.4+.6)*np.exp(-(X/.5)**4)*(1-Y);setv(Q_,np.concatenate([XY,z[...,None]],2).reshape(-1,3));j.blow(t,None,.6);FX['pts']={}
    return show(c,[A,B],lambda t,u:(L3((-.15,-3.5,2.00),(.25,-2.9,1.80),ss(u))+hh(t,.4),L3((-.08,.6,1.0),(.20,.7,1.08),ss(u)),0),ex)
# ------------------------------------------------------------------ the table in the square, and one chair
def feast(mood='dawn',rows=11,front=1):
    """a long table through the square with everybody at it; the head end (near us) has the empty chair"""
    S=arena(mood,bnt=1);longtable(.2,rows,1.15);B=crowdJ(6);r=random.Random(5);E=[]
    for i in range(int(rows*1.55/.82)):
        y=-.35+.82*i
        for q in(-1,1):chair(r.randrange(8),(q*1.02,y,0),-q*pi/2+0*pi);E.append((r.choice(B).put((q*1.02,y,0),q*pi/2,r.uniform(.94,1.04)),r.uniform(0,6)))
    for i in range(rows*3):
        y=-.3+.50*i
        for q in(-1,1):
            if r.random()<.75:m=Mug(1.15);m((q*.38+r.uniform(-.05,.05),y,.725),0,(0,0,r.uniform(0,6)))
        if i%2==0:loaf(i%3,(r.uniform(-.1,.1),y+.2,.80),r.uniform(-.5,.5),1.0)
    return S,E
@shot(48)
def _():
    S,E=feast('dawn');daysun();c=camera(23,0);keyl(-2.4,-4.0,3.0,120,'#ffe4c0',1.6,(0,1,1.0));p=miloS();j=june8();o=nohat(oldman8());D_=Dust(300,((-6,6),(-3,18),(0,7)),3,.6,5)
    def ex(t,u):
        for e,f in E:e.location.z=.03*abs(math.sin(t*5+f));e.rotation_euler=(.04*math.sin(t*4+f),.04*math.sin(t*5+f),e.rotation_euler.z)
        D_(t,vel=(.1,0,-.3));FX['pts']={}
    for q in(p,j,o):[setattr(x,'hide_render',True) for x in q.root.children_recursive]
    return show(c,[],lambda t,u:(L3((-1.8,-3.6,2.2),(.6,-5.2,4.6),ss(u)*.7+u*.3)+hh(t),L3((0,4,1.0),(0,6.5,.7),ss(u)),0),ex)
def headend(mood,lens=33,milo=1,cup=0,cups=1):
    """the head of the table with the empty chair turned to us"""
    S,E=feast(mood,6);c=camera(lens,2.2);ch=chair(5,(0,-1.35,0),pi+.28,1.05);return S,E,c,ch
@shot(49)
def _():
    S,E,c,ch=headend('dawn',36);daysun();keyl(-2.0,-4.4,2.6,120,'#ffe4c0',1.3,(0,-1.2,.7));sp=area((.0,-2.4,4.2),70,'#fff0c8',.5,(0,-1.35,.4))
    def ex(t,u):[setattr(e,'rotation_euler',(.03*math.sin(t*4+f),.03*math.sin(t*5+f),e.rotation_euler.z)) for e,f in E]
    return show(c,[],lambda t,u:(L3((.55,-4.9,1.45),(.25,-3.9,1.15),ss(u))+hh(t,.5),L3((0,-1.2,.70),(0,-1.35,.60),ss(u)),0,2.9),ex)
@shot(50)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(34,2.2);b=baker8();p=miloS();ch=chair(5,(0,0,0),0);scatter(16,-6,6,5,20,4);keyl(-2.0,-3.4,2.5,120,'#ffe4c0',1.4,(0,.2,1.0));A=Act(p,x=-.55,y=.10,yaw=.75).K(-1,'point','dead4',Rp=.0,Lp=1.0,Le=.1,Lo=-.55,Lf=.4,hy=.0).go();B=Act(b,x=.62,y=.35,yaw=-.65).K(-1,'rest','calm',hp=.1).K(.45,'shrug','flat',bh=.5,hr=.12).go(lambda t,q:dict(hy=.22*math.sin(t*9)*(t>.45)));ch.location=(.02,-.30,0);ch.rotation_euler=(0,0,.2)
    return show(c,[A,B],lambda t,u:(V((.05-.1*u,-3.5+.2*u,1.25))+hh(t,.6),(.03,.1,1.0),0,3.4),lambda t,u:p.blow(t,(.02,.03,0),1.2))
@shot(51)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(33,2.4);W_=[(teacher8(),-.92,.1),(rex8(),0.0,.05),(june8(),.92,.1)];scatter(18,-6,6,4,20,4);keyl(-2.0,-3.4,2.5,130,'#ffe4c0',1.4,(0,.1,1.1));AC_=[Act(p,x=x,y=y).K(-1,'rest','calm').K(.12+.24*i,'shrug',('flat','smug','worry')[i],bh=.5,hr=.12*(-1)**i).K(1.25,'shrug',('flat','smug','worry')[i],bh=.5,hr=.12*(-1)**i).go() for i,(p,x,y) in enumerate(W_)]
    return show(c,AC_,lambda t,u:(V((-.15+.3*u,-4.5+.2*u,1.30))+hh(t,.6),(0,0,1.10),0,4.3),lambda t,u:[p.blow(t,(.02,.03,0),1.1) for p,_,_ in W_] and None)
@shot(52)
def _():
    S,E,c,ch=headend('eve',36);nkey(1.0,-1.2,.9,-3.2);area((0,-2.6,3.6),60,'#ffd8a0',.6,(0,-1.0,.6));o=speak(nohat(oldman8()),'G');m_=Mug(1.25);td=.95;A=Act(o,x=-.92,y=-1.35,yaw=.95).K(-1,'rest','tiredsmile',talk=1,Rp=1.45,Re=.70,Ro=-.15,Rf=.8,hp=.05).K(td-.03,'rest','smile',talk=1,Rp=1.15,Re=.10,Ro=-.42,Rf=.8,hp=.22,lean=.18).K(td+.45,'rest','tiredsmile',talk=1,Rp=.9,Re=.5,Ro=-.25,Rf=.4,hp=.05).go()
    def ex(t,u):bpy.context.view_layer.update();h=onhand(o,1,(0,-.05,-.12));g=V((0,-.45,.725));q=ss(seg(t,td-.30,td));m_(L3(h,g,q),t,(0,.05*spr(t-td,5,7),.6));[setattr(e,'rotation_euler',(.03*math.sin(t*4+f),.03*math.sin(t*5+f),e.rotation_euler.z)) for e,f in E];o.blow(t,(.02,.02,0),1);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((.55,-4.2,1.45),(.35,-3.7,1.32),ss(u))+hh(t,.5),(-.32,-1.1,.90),0,3.0),ex)
@shot(53)
def _():
    S,E,c,ch=headend('eve',27);nkey(1.0,-1.2,.9,-3.6);area((0,2,6),420,'#ffcf80',3,(0,3,.8));m_=Mug(1.25);p=miloS();j=june8();D_=Dust(300,((-6,6),(-4,14),(0,7)),3,.7,5);A=Act(p,x=-1.0,y=-.38+0,z=sitz(p),yaw=pi/2).K(-1,'rest','smile',**SITA,ms=.5).go();[setattr(o,'hide_render',True) for o in p.root.children_recursive+j.root.children_recursive]
    def ex(t,u):m_((0,-.45,.725),t,(0,0,.6));[(setattr(e,'rotation_euler',(.03*math.sin(t*4+f),.04*math.sin(t*5+f),e.rotation_euler.z)),setattr(e.location,'z',.02*abs(math.sin(t*5+f)))) for e,f in E];D_(t,vel=(.1,0,-.25));FX['pts']={}
    return show(c,[],lambda t,u:(L3((1.5,-5.6,2.6),(-.4,-5.2,2.0),ss(u))+hh(t,.6),L3((0,1.0,.8),(0,.0,.8),ss(u)),0,5.0),ex)
@shot(54)
def _():
    S,E,c,ch=headend('eve',38);nkey(1.0,-1.6,.9,-3.0);area((0,2,6),420,'#ffcf80',3,(0,3,.8));m_=Mug(1.25);p=miloS();A=Act(p,x=-.72,y=-1.70,yaw=.42).K(-1,'rest','calm',hy=.65,gx=.8,hp=.10).K(.55,'rest','calm',hy=.05,hp=.0).K(1.1,'rest','tiredsmile',hy=-.10,hp=.0).go();D_=Dust(260,((-5,5),(-4,12),(0,6)),3,.6,5)
    def ex(t,u):m_((0,-.45,.725),t,(0,0,.6));D_(t,vel=(.1,0,-.25));p.blow(t,(.02,.02,0),1);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((.10,-4.2,1.22),(-.10,-3.8,1.18),ss(u))+hh(t,.5),(-.36,-1.6,.95),0,2.5),ex)
@shot(55)
def _():
    S=arena('eve',bnt=1);area((0,3,6),420,'#ffcf80',3,(0,1,.6));longtable(.2,5,1.15);c=camera(34,2.0);ch=chair(5,(0,-1.20,0),pi-.04,1.05);nkey(.9,-1.3,.6,-3.0);sp=area((-.4,-2.6,3.8),75,'#ffe0a8',.4,(0,-1.1,.5));m_=Mug(1.25);r=random.Random(5)
    for i in range(9):
        y=.45+.82*i
        for q in(-1,1):chair(r.randrange(8),(q*1.02,y,0),-q*pi/2);m2=Mug(1.15);m2((q*.38,y,.725),0,(0,0,r.uniform(0,6)))
    D_=Dust(500,((-5,5),(-4,12),(0,6)),3,.75,5);ts=2.75;SP_=light('POINT',(0,-.6,1.1),0,'#ffc040',.15);ST=[nov(ball(1,(0,0,0),mat('#ffffff',1,em=.12,alpha=.05),None,seg=14)) for _ in range(9)]
    def ex(t,u):
        k=back(seg(t,ts,ts+.42),1.0);ch.location=(.05*k,-1.20-.22*k,0);ch.rotation_euler=(0,0,pi-.04+.34*k);m_((0,-.45,.725),t,(0,0,.6));D_(t,vel=(.1,0,-.22));SP_.data.energy=3.5*ss((t-ts)/.6)
        for i,o in enumerate(ST):q=(t*.38+i/9)%1;o.location=(.04*math.sin(q*7+i),-.45+.03*math.cos(q*6+i),.96+q*.50);s_=.016+.045*q;o.scale=(s_,s_,s_*1.9);o.hide_render=q>.93
        FX['pts']={}
    return show(c,[],lambda t,u:(L3((1.25,-4.3,1.55),(.85,-3.35,1.30),ss(u*1.1))+hh(t,.4),L3((.05,-.9,.76),(.05,-1.0,.70),ss(u)),0,2.6),ex)
