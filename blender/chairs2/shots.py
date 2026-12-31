from kit14 import *
import kit14
MILK=dict(x=-1.40,y=.35,yaw=.75)
def kit_night():return kitchen(0)
def crowdset(n=60,seed=3,y1=20,xm=5.4,skip=None):
    """places of chairs in the square: list of (x,y,yaw)"""
    r=random.Random(seed);L_=[]
    for j in range(40):
        for i in range(-5,6):
            x=i*1.12+(.56 if j%2 else 0);y=.0+j*1.30
            if abs(x)>xm or y>y1:continue
            if skip and skip(x,y):continue
            L_.append((x+r.uniform(-.10,.10),y+r.uniform(-.12,.12),r.uniform(-.18,.18)))
    return L_[:n]
# ------------------------------------------------------------------ nobody goes missing
@shot(0)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(33,2.2);p=mb();chair(3,(0,0,0),0);[chair(i%8,(x,y,0),a) for i,(x,y,a) in enumerate(crowdset(60,skip=lambda x,y:abs(x)<.8 and y<1.6))];A=Act(p,x=0,y=-.02,z=sitz(p)).K(-1,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35).K(1.25,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,hy=.35,gx=.8).K(1.95,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,hy=.0).go();keyl(-2.0,-3.6,2.6,150,'#ffe4c0',1.4,(0,0,1.0));MT=Motes(30)
    return show(c,[A],lambda t,u:(L3((-.45,-3.1,1.05),(.05,-3.5,1.25),ss(u))+hh(t,.7),L3((0,0,1.05),(0,.2,1.14),ss(u)),0,3.2),lambda t,u:(MT(t,[(0,0,.2,1.4)]),p.blow(t,(.03,.03,0),1.3)))
@shot(1)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(24,0);p=mb();chair(3,(0,0,0),0);B=crowd(6);r=random.Random(5);L_=crowdset(74,seed=3,y1=17,skip=lambda x,y:abs(x)<.8 and y<1.6);E_=[]
    for i,(x,y,a) in enumerate(L_):chair(i%8,(x,y,0),a);E_.append((r.choice(B).put((x,y,0),a,r.uniform(.94,1.04)),r.uniform(0,6),r.uniform(.05,.35)+y*.030))
    A=Act(p,x=0,y=-.02,z=sitz(p)).K(-1,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35).go();keyl(-2.0,-3.6,2.6,150,'#ffe4c0',1.4,(0,0,1.0));D_=Dust(700,((-7,7),(-3,18),(0,6)),3,.8,6)
    def ex(t,u):
        for e,f,t0 in E_:q=back(seg(t,t0,t0+.16),1.4);e.scale=(q+1e-3,)*3;e.rotation_euler=(.03*math.sin(t*5+f),.045*math.sin(t*6.5+f),e.rotation_euler.z)
        D_(t,vel=(.1,0,.35));p.blow(t,(.03,.03,0),1.3)
    return show(c,[A],lambda t,u:(L3((0,-3.6,1.4),(0,-7.0,4.3),back(min(1,u*1.25),.4))+hh(t),L3((0,1,1.3),(0,5,1.7),ss(u)),0),ex)
@shot(2)
def _():
    S=arena('eve',bnt=1);c=camera(20,0);MO=Moth(24);mkey(1.1,(0,20,34));D_=Dust(3400,((-20,20),(-26,34),(0,30)),9,4.2,6);scatter(60,-6,6,-20,24,6);p=barearm(milo8(),1);p.thr.hide_render=True;A=Act(p,x=.2,y=-26,yaw=pi).K(-1,'rest','dead4',hp=-.3).go()
    def ex(t,u):MO((1.0*math.sin(t*.8),34-13*ss(u),29-2*ss(u)),t,flapw(.55,.10,.95,.6),pitch=-.35,rev=.55,moon=3.0,hp=.45);D_(t,vel=(.6,-1.2,-4.6));FX['pts']={}
    return show(c,[A],lambda t,u:(L3((-1.6,-30.6,2.2),(.6,-30.2,1.2),ss(u))+hh(t,1.4),L3((0,14,14.0),(0,14,15.6),ss(u)),-.03),ex)
@shot(3)
def _():
    S=goldnight();c=camera(56,1.6);p=mb(0);scatter(14,-6,6,4,22,11);nkey(.8,0,1.1,-3);area((.9,-1.6,1.8),16,'#ffd890',.5,(.3,-.5,1.0));A=Act(p,x=0,y=0).K(-1,'rest','dead4',Rp=1.10,Re=.75,Ro=.10,Rf=.02,hp=.2,Rt=-1.3).go();G_=Glit(1,7);D_=Dust(420,((-2,2),(-1.3,5),(0,3)),6,.6,6);lg=light('POINT',(0,0,0),0,'#ffc040',.05)
    H_=[V((.2,-.6,1.0))]
    def ex(t,u):bpy.context.view_layer.update();hc=p.hands[1].g.matrix_world@V((-.02,0,-.075));H_[0]=hc;e=min(1,t/.85);P_=np.array(hc)+np.array((.05*math.sin(t*5)*(1-e),0,.05+.42*(1-e)));G_(P_[None],[.011]);lg.location=hc+V((0,-.02,.10));lg.data.energy=1.6*ss((t-.75)/.15);D_(t,vel=(.1,-.05,-.55));FX['pts']={}
    def f_(t,u):h=H_[0];return (h+L3((-.18,-.98,.42),(-.06,-.74,.32),ss(u))+hh(t,.25),h+V((0,.02,.08-.05*ss(u))),0,.95-.18*ss(u))
    def g_(t,u):A(t);ex(t,u);aim(c,*f_(t,u));bpy.context.view_layer.update()
    return g_
@shot(4)
def _():
    S=kitchen(1);M_=trio(S);c=camera(28,2.2);o=oldman8();p=mb();A=Act(o,**GPK).K(-1,'rest','smile',yaw=-.45).K(.9,'rest','smile',yaw=-.45,hr=.14,bh=.5).K(1.5,'shrug','calm',yaw=-.40,hr=.10,bh=.5).go();B=Act(p,**MILK).K(-1,'rest','worry',ms=-.25).go();MT=Motes(26);keyl(-1.3,-1.0,2.2,34,'#fff0d8',.9,(0,1.7,1.3))
    return show(c,[A,B],lambda t,u:(L3((-.45,-2.6,1.40),(-.60,-2.1,1.36),ss(u))+hh(t,.4),(-.72,1.2,1.08),0,3.6),lambda t,u:MT(t,[(-1.4,.35,.2,1.3)]))
JH=dict(**SIT,Lp=1.15,Rp=1.15,Le=1.25,Re=1.25,Lo=-.32,Ro=-.32,Lf=.6,Rf=.6)
def cocoa_lip(j):
    m=pbr('cocom','#5a2c16',.35,Coat_Weight=.5);[ball(.021,(q*.024,-j.D/2-.004,-.082),m,j.hc,seg=16,scale=(1.35,.35,.62)) for q in(-1,1)]
def junetalk(face0='smile',keys=(),lens=44,cam=((.30,-1.05,1.20),(.45,-.72,1.18)),fz=(2.3,1.95),lip=1,night=0):
    S=kitchen(0 if night else 1);M_=trio(S);c=camera(lens,1.8);j=speak(jg(),'J');[setattr(x,'hide_render',True) for x in M_[2].g.children_recursive];M3=Mug(1.25)
    if lip:cocoa_lip(j)
    B=jsit(j).K(-1,'rest',face0,**JH,talk=1,hy=.45)
    for t,f,kw in keys:B.K(t,'rest',f,**JH,**{'talk':1,'hy':.45,**kw})
    B.go();keyl(.2,-1.2,2.1,32,'#fff0d8',.9,(1.0,1.0,1.1));MT=Motes(24)
    def ex(t,u):a,b=onhand(j,0,(0,-.03,-.06)),onhand(j,1,(0,-.03,-.06));M3((a+b)/2+V((0,0,-.09)),t,(0,0,2.6));j.blow(t,None,.7);MT(t,[(1.1,1.1,.4,1.1)]);FX['pts']={}
    return show(c,[B],lambda t,u:(L3(*cam,ss(u))+hh(t,.35),L3((1.05,1.08,1.10),(1.05,1.08,1.13),ss(u)),0,L3((fz[0],0,0),(fz[1],0,0),ss(u)).x),ex)
@shot(5)
def _():return junetalk('grin',((.6,'grin',dict(hr=.12)),(1.45,'grin',dict(hr=.12,talk=0,mo=0))))
def milotalk(keys,cam=((-.75,-1.55,1.12),(-.90,-1.10,1.10)),fz=(2.0,1.55),night=0):
    S=kitchen(0 if night else 1);M_=trio(S);c=camera(45,1.9);p=speak(mb(),'M');A=Act(p,**MILK)
    for i,(t,f,kw) in enumerate(keys):A.K(t,'rest',f,**{'talk':1,**kw})
    A.go();keyl(-.4,-1.6,2.0,28,'#fff0d8',.9,(-1.4,.4,1.1));MT=Motes(24)
    return show(c,[A],lambda t,u:(L3(*cam,ss(u))+hh(t,.35),(-1.38,.35,1.06),0,L3((fz[0],0,0),(fz[1],0,0),ss(u)).x),lambda t,u:(MT(t,[(-1.4,.35,.2,1.3)]),p.blow(t,None,.6)))
@shot(6)
def _():return milotalk(((-1,'worry',dict(yaw=.95)),(.5,'worry',dict(yaw=.95,hr=.10))))
@shot(7)
def _():
    S=kitchen(1);M_=trio(S);c=camera(38,1.8);p=mb();j=speak(jg(),'J');[setattr(x,'hide_render',True) for x in M_[2].g.children_recursive];tm=w('made')
    A=Act(p,x=.25,y=.42,yaw=1.15).K(-1,'rest','shock',mo=0).K(tm+.1,'rest','worry',hp=.30,gy=-1).go();B=Act(j,x=1.10,y=1.0,yaw=-pi/2+.35).K(-1,'rest','smile',talk=1,hy=.1).K(tm-.15,'rest','smile',talk=1,hy=.1).K(tm+.12,'point','smile',talk=1,Rp=1.35,Re=.25,Ro=-.15,Rf=.45,hp=.12).go(lambda t,q:dict(Re=.25+.22*abs(math.sin((t-tm)*7))*(tm<t<tm+.9)));keyl(.4,-1.6,2.1,36,'#fff0d8',.9,(.7,.8,1.0));MT=Motes(20,2)
    return show(c,[A,B],lambda t,u:(L3((.45,-2.55,1.28),(.60,-2.25,1.20),ss(u))+hh(t,.4),(.66,.75,.98),0,3.1),lambda t,u:(MT(t,[(.25,.42,.2,1.3),(1.1,1.0,.2,1.4)]),j.blow(t,None,.6),p.blow(t,None,.6)))
@shot(8)
def _():return milotalk(((-1,'worry',dict(yaw=.9)),(.25,'dead4',dict(yaw=.9)),(.8,'dead4',dict(yaw=.9,hr=-.08,bh=.3))),fz=(1.9,1.6))
@shot(9)
def _():return junetalk('smug',((.8,'smug',dict(hr=.10,bh=.6)),(1.55,'dead4',dict(hr=.10,hp=.05)),(2.1,'smug',dict(hr=.0))),lens=46)
# ------------------------------------------------------------------ nine years
@shot(10)
def _():
    S=bedroom2(lampk=.6);c=camera(24,0);p=mb(0);j=jg();qx=cloth8('#3f62b8','knit',2.2);n=40;u_=np.linspace(-1,1,n);X,Y=np.meshgrid(u_,np.linspace(0,1,n));qn=fbm(n,5,3,0,5)-.5;Z0=np.where(np.abs(X)>.80,.70-(np.abs(X)-.8)*1.6+qn*.05,.72+.20*np.exp(-(X/.46)**4)*(1-.35*Y)+qn*.07);XY=np.stack([-1.18+np.sign(X)*np.minimum(np.abs(X)*.70,.57),.55-1.45*Y],2);Q_=meshobj(np.concatenate([XY,Z0[...,None]],2).reshape(-1,3),gridfaces(n,n,closed=False,cap=False),qx,None);P_=Pillow(.95)
    A=Act(p,x=-1.18,y=.02,z=.60,pitch=-1.22).K(-1,'rest','dead4',eyes='shut',Lp=.2,Rp=.2).go(lambda t,q:dict(mo=.9*max(0,math.sin(t*4.4)),hz=.012*math.sin(t*4.4)));B=Act(j,x=1.18,y=.92,z=.22).K(-1,'rest','dead4',Ll=1.5,Rl=1.5,Lp=2.55,Rp=2.55,Le=1.25,Re=1.25,Lo=.30,Ro=.30,hy=-.45,gx=-.8).go(lambda t,q:dict(hr=.03*math.sin(t*9)));keyl(.6,-3.2,2.6,70,'#a8c0ff',1.3,(.2,.5,.9));MT=Motes(26)
    def ex(t,u):
        z=Z0+.07*math.sin(t*4.4)*np.exp(-(X/.5)**4)*(1-Y);setv(Q_,np.concatenate([XY,z[...,None]],2).reshape(-1,3));P_(tuple(j.hc.matrix_world@V((0,.10,j.H*.62))),(1,0,0),(0,.4,1));MT(t,[(1.18,.9,.6,1.0)])
    return show(c,[A,B],lambda t,u:(L3((-.25,-3.5,2.05),(.15,-3.2,1.90),ss(u))+hh(t,.4),L3((-.12,.6,.98),(.12,.6,1.02),ss(u)),0),ex)
@shot(11)
def _():
    S=classroom();c=camera(38,2.0);p=mb(0);x,y=S.seat[(0,2)];A=Act(p,x=x,y=y-.02,z=sitz(p)).K(-1,'rest','dead4',**SIT,Lp=.9,Rp=.9,Le=.8,Re=.8,Lo=-.1,Ro=-.1).go();j=jg();B=Act(j,x=x+.66,y=y+.30,yaw=-.25).K(-1,'rest','grin',Rp=.4,Lp=2.15,Le=.55,Lo=.62,Lf=.12,hr=.14,hy=-.25).go(lambda t,q:dict(Lo=.62+.10*math.sin(t*15)));keyl(-1.6,-4.2,2.2,45,'#fff0d8',1.2,(0,-2.1,1));MT=Motes(24)
    return show(c,[A,B],lambda t,u:(V((-.30+.15*u,-4.6,1.30))+hh(t,.5),(.28,-2.0,1.12),0,2.6),lambda t,u:(MT(t,[(x+.66,y+.30,.3,1.3)]),j.blow(t,None,.5)))
@shot(12)
def _():
    S=kitchen(1);M_=trio(S);c=camera(36,2.0);[setattr(x,'hide_render',True) for x in M_[2].g.children_recursive];M3=Mug(1.25);p=mb(0);o=oldman8();j=jg();A=msit(p).K(-1,'rest','dead4',**SITA,hy=-.55).go();C_=gsit(o).K(-1,'rest','joy',**SITA,hy=-.60).go(lambda t,q:dict(hz=.01*abs(math.sin(t*12))));td=.75
    B=jsit(j).K(-1,'rest','smile',**JH,hy=.30).K(.35,'rest','calm',eyes='shut',**{**JH,'Lp':1.62,'Rp':1.62,'Le':1.50,'Re':1.50},hp=-.18,hy=.30).K(1.05,'rest','calm',eyes='shut',**{**JH,'Lp':1.66,'Rp':1.66,'Le':1.55,'Re':1.55},hp=-.30,hy=.30).go();keyl(.4,-1.6,2.1,30,'#fff0d8',.9,(.9,1.0,1.1));MT=Motes(24)
    def ex(t,u):a,b=onhand(j,0,(0,-.03,-.06)),onhand(j,1,(0,-.03,-.06));k=ss(t/.5);M3((a+b)/2+V((0,0,-.09)),t,(.55*k,-.25*k,2.6));MT(t,[(1.1,1.1,.4,1.1)]);S.t(t);FX['pts']={}
    return show(c,[A,B,C_],lambda t,u:(L3((.10,-2.35,1.40),(.42,-1.85,1.32),ss(u))+hh(t,.4),L3((.0,1.2,1.0),(.62,1.1,1.02),ss(u)),0,3.0),ex)
@shot(13)
def _():return junetalk('grin',((.9,'grin',dict(hr=.14)),(1.7,'smug',dict(hr=.05,bh=.6))),lens=47,cam=((.42,-.86,1.20),(.52,-.52,1.18)),fz=(2.1,1.75))
# ------------------------------------------------------------------ Rex is taking it well
def bakerstand():
    S=arena('dawn',bnt=1);daysun();table9(.9,.35,1.7,.8,.72);r=random.Random(3);[loaf(i%3,(.9+r.uniform(-.65,.65),.35+r.uniform(-.25,.25),.82+.14*(i%3)),r.uniform(-3,3),.95) for i in range(7)];scatter(40,-6.5,6.5,3,22,4);return S
@shot(14)
def _():
    S=bakerstand();c=camera(31,2.6);b=baker8();r_=speak(rg(),'R');t1,t2=w("it's"),w('rex!');A=Act(b,x=.85,y=1.05).K(-1,'hold','smile',hp=.05).K(1.4,'hold','calm',hp=.0,hy=-.2,gx=-.6).go();lf=loaf(1,(0,0,0),0,1.0);B=Act(r_,x=-.45,y=.15,yaw=.75).K(-1,'rest','shock',talk=1).K(.12,'wave','yell',talk=1,yaw=.9).K(t1,'point','yell',talk=1,Rp=.9,Re=2.1,Ro=-.35,Rf=.9,yaw=.6).K(t2,'up','yell',talk=1,yaw=.35).go(lambda t,q:dict(z=.38*abs(math.sin(t*6.2))*(t>.15)));keyl(-2.0,-3.6,2.6,130,'#ffe4c0',1.4,(0,.4,1.1));MT=Motes(30)
    def ex(t,u):bpy.context.view_layer.update();lf.location=(onhand(b,0,(0,-.02,-.08))+onhand(b,1,(0,-.02,-.08)))/2;MT(t,[(-.45,.15,.2,1.5)]);r_.blow(t,(0,.02,-.03*math.sin(t*12)),1.5)
    return show(c,[A,B],lambda t,u:(V((-.2+.3*u,-4.4+.4*u,1.35))+hh(t,.8),(.12,.4,1.18),0,4.6),ex)
@shot(15)
def _():
    S=bakerstand();c=camera(44,2.0);b=baker8();r_=speak(rg(),'R');A=Act(b,x=.50,y=.62,yaw=.05).K(-1,'rest','calm').K(.45,'rest','flat',Lp=2.35,Le=1.95,Lo=.18,Lf=.9,hr=-.10).go(lambda t,q:dict(Lt=.3*math.sin(t*30)*(t>.45)));B=Act(r_,x=-.12,y=.42,yaw=1.10).K(-1,'fists','yell',talk=0,mo=1.35,lean=.18,hp=-.10).go(lambda t,q:dict(hz=.012*math.sin(t*46),hr=.03*math.sin(t*39)));keyl(-1.6,-2.6,2.3,70,'#ffe4c0',1.1,(.1,.5,1.2));MT=Motes(20)
    return show(c,[A,B],lambda t,u:(L3((.05,-2.9,1.30),(.08,-2.45,1.30),ss(u))+hh(t,.8)+shk3(t,.008),(.20,.5,1.30),.03,3.2),lambda t,u:(MT(t,[(-.12,.42,.2,1.5)]),r_.blow(t,(-.05,.03,.02),2.2)))
@shot(16)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(33,2.4);r=random.Random(8);[loaf(r.randrange(3),(r.uniform(-1.3,1.3),.55+.6*r.random(),.08+.5*r.random()*r.random()),r.uniform(-3,3),1.05) for i in range(70)];scatter(40,-6.5,6.5,2.6,22,4);p=rg();T1,T2=Tear(p,1),Tear(p,-1);L1=loaf(1,(0,0,0),0,1.35);A=Act(p,x=0,y=-.05,z=.12-p.leg*p.c['s']+.10).K(-1,'hug','sad',Lp=.95,Rp=.95,Ll=1.5,Rl=1.5,Lk=.1,Rk=.1,Ls=.25,mo=.8,eyes='squeeze',hp=-.18).go(lambda t,q:dict(mo=.55+.45*abs(math.sin(t*7)),hz=.018*abs(math.sin(t*11)),hr=.06*math.sin(t*3)));keyl(-2.0,-3.6,2.4,130,'#ffe4c0',1.4,(0,0,.8));MT=Motes(26)
    def ex(t,u):bpy.context.view_layer.update();L1.location=(onhand(p,0)+onhand(p,1))/2+V((0,.08,-.02));L1.rotation_euler=(0,.25,.1);T1((t*1.3)%1.0);T2((t*1.3+.5)%1.0);MT(t,[(0,0,.1,1.0)])
    return show(c,[A],lambda t,u:(L3((.15,-3.4,.85),(.0,-2.9,.80),ss(u))+hh(t,.6),(0,0,.66),0,3.1),ex)
# ------------------------------------------------------------------ the rule
@shot(17)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(33,2.4);p=speak(mb(),'M');j=jg();scatter(46,-6.5,6.5,2.8,24,4);[chair(i%8,(q*x,y,0),.3*q) for i,(q,x,y) in enumerate(((-1,1.9,.8),(1,2.0,.9),(-1,2.6,-.3),(1,2.7,-.2)))];A=Act(p,yaw=.22).K(-1,'rest','worry',talk=1,hy=.35).go(lambda t,q:dict(x=-.42,y=.2-.75*t,run=.45,ph=t*1.6));B=Act(j,yaw=-.10).K(-1,'rest','calm',hy=-.3).K(.9,'rest','calm',hy=-.45).go(lambda t,q:dict(x=.42,y=.2-.75*t,run=.45,ph=t*1.6+.45));keyl(-2.0,-3.9,2.6,130,'#ffe4c0',1.4,(0,-.4,1.0));MT=Motes(22,2)
    return show(c,[A,B],lambda t,u:(V((.12,-3.55-.75*t,1.18))+hh(t,.9),(0,-.75*t,1.02),0,3.7),lambda t,u:(MT(t,[(-.42,.2-.75*t,.2,1.3),(.42,.2-.75*t,.2,1.4)]),p.blow(t,(.02,.05,0),1.3),j.blow(t,(.02,.05,0),1.3)))
@shot(18)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(42,2.0);j=speak(jg(),'J');scatter(40,-6,6,3.0,24,8);A=Act(j,x=.05,y=0,yaw=-.12).K(-1,'rest','calm',talk=1,hy=-.10).K(1.0,'rest','calm',talk=1,hy=.05,hp=.04).go();keyl(-1.7,-2.8,2.4,74,'#ffe4c0',1.1,(0,0,1.1));MT=Motes(24)
    return show(c,[A],lambda t,u:(L3((-.22,-2.25,1.18),(-.05,-1.85,1.18),ss(u))+hh(t,.5),(.05,0,1.13),0,2.0),lambda t,u:(MT(t,[(.05,0,.2,1.4)]),j.blow(t,(.05,.02,0),1.4)))
@shot(19)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(33,2.4);p=mb();tc=teacher8();scatter(40,-6,6,3.0,24,8);A=Act(p,x=-.40,y=-.35,yaw=pi-.55).K(-1,'wave','worry',Ro=.85,Rp=2.5).K(.9,'wave','worry',hy=-.4,Ro=.85,Rp=2.5).K(1.25,'rest','sad',hp=.15,hy=-.5).go();B=Act(tc,yaw=.05).K(-1,'rest','smile').go(lambda t,q:dict(x=.10+.42*ss(t/.8),y=2.3-2.35*t,run=.55,ph=t*1.75));keyl(-1.9,-3.4,2.5,120,'#ffe4c0',1.3,(0,0,1.1));MT=Motes(26)
    return show(c,[A,B],lambda t,u:(L3((-.25,-3.4,1.28),(-.05,-3.2,1.25),ss(u))+hh(t,.7),(.0,.2,1.10),0,3.2),lambda t,u:(MT(t,[(-.4,-.35,.2,1.3)]),p.blow(t,(.03,-.05*(t>.8),0),1.5)))
@shot(20)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(42,2.0);j=speak(jg(),'J');scatter(40,-6,6,3.0,24,8);A=Act(j,x=.05,y=0,yaw=-.12).K(-1,'rest','smile',talk=1,hy=.05).K(.75,'point','smile',talk=1,Lp=1.5,Le=.15,Lo=.55,Lf=.35,hy=-.40,gx=-.6).go();keyl(-1.7,-2.8,2.4,74,'#ffe4c0',1.1,(0,0,1.1));MT=Motes(24)
    return show(c,[A],lambda t,u:(L3((.20,-2.05,1.18),(.05,-1.85,1.16),ss(u))+hh(t,.5),(.0,0,1.12),0,2.0),lambda t,u:(MT(t,[(.05,0,.2,1.4)]),j.blow(t,(.05,.02,0),1.4)))
@shot(21)
def _():
    S=bakerstand();c=camera(33,2.2);b=baker8();r_=rg();chair(1,(-.62,.55,0),.5,1.05);td=.85;lf=loaf(1,(0,0,0),.4,1.15);A=Act(b,x=.62,y=1.25,yaw=-.75).K(-1,'hold','smile',hp=.12).K(td-.12,'carry','smile',lean=.42,hp=.18,Lp=1.15,Rp=1.15).K(td+.35,'rest','smile',lean=.10,hy=.6,gx=.8).go();B=Act(r_,x=-.62,y=.50,z=sitz(r_),yaw=.35).K(-1,'rest','sad',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,hp=.20).K(td+.10,'rest','shock',**SIT,Lp=.9,Rp=.9,Le=.9,Re=.9,Lo=-.1,Ro=-.1,hp=.35,gy=-1).K(td+.65,'rest','smile',**SIT,Lp=.95,Rp=.95,Le=1.0,Re=1.0,Lo=-.15,Ro=-.15,hp=.05,hy=.7,gx=.8).go();keyl(-2.0,-3.2,2.5,120,'#ffe4c0',1.3,(0,.6,1.0));MT=Motes(26)
    def ex(t,u):
        bpy.context.view_layer.update();h=(onhand(b,0,(0,-.02,-.08))+onhand(b,1,(0,-.02,-.08)))/2;g=(onhand(r_,0,(0,-.03,-.02))+onhand(r_,1,(0,-.03,-.02)))/2+V((0,-.02,.10));lf.location=L3(h,g,ss(seg(t,td-.05,td+.14)));MT(t,[(-.62,.5,.4,1.2)])
    return show(c,[A,B],lambda t,u:(L3((-.35,-2.9,1.35),(-.42,-2.45,1.22),ss(u))+hh(t,.6),(-.12,.7,.98),0,3.2),ex)
@shot(22)
def _():
    S=classroom();c=camera(22,0);B=crowd(6);r=random.Random(7);tc=teacher8();A=Act(tc,x=.0,y=-4.35,yaw=pi).K(-1,'point','smile',Rp=1.45,Re=.15,Ro=.0,Rf=.5).go(lambda t,q:dict(Ro=-.35+.75*(.5+.5*math.sin(t*5.2)),yaw=pi+.25*math.sin(t*5.2)));E_=[]
    for k,(x,y) in S.seat.items():
        if k[0]<6:E_.append((r.choice(B).put((x,y+.02,0),r.uniform(-.1,.1),.97),r.uniform(0,6)))
    D_=Dust(260,((-3.5,3.5),(-3,6),(.3,3.5)),3,.55,5);area((1.5,-6.2,3.6),150,'#fff0d0',1.4,(0,-3.5,1));area((0,-1,4.0),260,'#fff0d0',3,(0,1.5,.5))
    def ex(t,u):
        for e,f in E_:e.rotation_euler=(.03*math.sin(t*4+f),.04*math.sin(t*5+f),e.rotation_euler.z)
        D_(t,vel=(.05,0,.25));FX['pts']={}
    return show(c,[A],lambda t,u:(L3((1.0,-6.4,2.45),(.35,-6.2,2.25),ss(u))+hh(t,.6),(0,-.6,.95),0),ex)
@shot(23)
def _():
    S=kitchen();c=camera(27,2.4);o=oldman8();M_=[Mug(1.25) for _ in range(3)];X=((-.66,1.10,.765),(-.05,1.30,.765),(.60,1.10,.765));p=mb();j=jg();td=1.25;A=Act(o,**GPK).K(-1,'rest','smile',Rp=1.15,Re=.55,Ro=-.40,Rf=.8,hp=.22,hy=.25,lean=.10).K(td,'rest','smile',Rp=1.02,Re=.18,Ro=-.50,Rf=.7,hp=.24,hy=.30,lean=.12).K(td+.5,'rest','joy',hp=.10,hy=.0).go();B=msit(p).K(-1,'rest','calm',**SITA,hy=-.3).K(1.3,'rest','smile',**SITA,hy=-.1).go();C_=jsit(j).K(-1,'rest','smile',**SITA,hy=.25).K(1.5,'rest','joy',**SITA,hy=.10).go();MT=Motes(24,2);area((0,-1.6,2.4),30,'#ffe0b0',.9,(0,1.1,.9))
    def ex(t,u):
        S.t(t);[m(P_,t,(0,0,a)) for m,P_,a in zip(M_,X,(-.5,.1,2.6))];q=ss(seg(t,td-.35,td));h=onhand(o,1,(0,-.05,-.12));M_[2](L3(h,X[2],q),t,(0,.05*spr(t-td,5,7),2.6));MT(t,[(-1.2,1.1,.4,1.1),(1.1,1.1,.4,1.1)]);FX['pts']={}
    return show(c,[A,B,C_],lambda t,u:(L3((-.25,-2.3,1.60),(.05,-1.95,1.50),ss(u))+hh(t,.4),(0,1.25,.96),0,3.4),ex)
@shot(24)
def _():return junetalk('smile',((1.0,'smile',dict(hr=.08)),(1.9,'joy',dict(hr=.10,talk=0))),lens=46,night=1)
# ------------------------------------------------------------------ the threads
@shot(25)
def _():
    S=kitchen();M_=trio(S);c=camera(40,1.9);j=jg();p=mb();ts=.55;Y=Yarn(60,.0075,3.0);YB=Yarn(60,.0065,3.0);A=Act(p,x=-.05,y=.05,yaw=.95).K(-1,'rest','calm').K(ts+.25,'rest','shock',mo=.25,hp=.05).go();B=Act(j,x=.72,y=.22,yaw=-.85).K(-1,'rest','smile',Rp=.5).K(ts-.1,'rest','smile',Rp=1.35,Re=1.0,Ro=-.10,Rf=.55,hp=.10).K(ts+.5,'rest','smile',Rp=1.75,Re=1.05,Ro=-.10,Rf=.55,hp=.0).go();l=light('POINT',(0,0,0),0,'#ffc040',.05);keyl(.2,-2.6,2.2,26,'#ffd8a8',1.0,(.3,.1,1.1));MT=Motes(20,2)
    def ex(t,u):
        bpy.context.view_layer.update();h=np.array(onhand(j,1,(0,-.03,-.10)));g=ss(seg(t,ts-.1,ts+.55));q=np.linspace(0,1,60)[:,None];up=h+np.concatenate([.07*np.sin(q*9+t*3)*q-.25*q,.04*np.cos(q*7+t*2)*q,.75*q],1)*g;Y(up,.0075*np.linspace(1,.7,60)*(g>.01));ch=np.array(j.root.matrix_world@V((0,-.14,.80)));b=h+(ch-h)*q;b[:,2]-=.30*4*q[:,0]*(1-q[:,0])*g;YB(b,.0065*(g>.01));l.location=V(h)+V((0,-.08,.15));l.data.energy=7*g;MT(t,[(-.05,.05,.2,1.3),(.72,.22,.2,1.4)]);j.blow(t,None,.6);p.blow(t,None,.6)
    return show(c,[A,B],lambda t,u:(L3((.25,-2.5,1.28),(.34,-2.05,1.26),ss(u))+hh(t,.4),(.34,.15,1.10),0,2.3),ex)
@shot(26)
def _():
    S=arena('eve',bnt=0);c=camera(22,0);B=crowd(6);r=random.Random(5);L_=crowdset(70,seed=3,y1=18,skip=lambda x,y:abs(x)<1.3 and y<1.6);E_=[];nkey(.8,0,1.2,-5);area((0,-3,9),520,'#ffcf80',5,(0,7,1));p=mb();j=speak(jg(),'J')
    for i,(x,y,a) in enumerate(L_):chair(i%8,(x,y,0),a);E_.append((r.choice(B).put((x,y,0),a,r.uniform(.94,1.04)),r.uniform(0,6)))
    P_=[(x,y,1.0) for x,y,a in L_]+[(-.42,-.02,.95),(.42,-.02,.95)];CT=Cut(P_,(2.6,6.5),26,.017,3,2.6);D_=Dust(900,((-8,8),(-3,20),(0,9)),4,.9,6);A=Act(p,x=-.42,y=0,yaw=pi-.3).K(-1,'rest','shock').K(1.0,'rest','shock',hp=-.35).go();C_=Act(j,x=.42,y=0,yaw=pi+.35).K(-1,'rest','smile',hp=-.1).K(.8,'point','smile',Rp=2.2,Re=.1,Ro=.25,Rf=.2,hp=-.25).go()
    def ex(t,u):
        for e,f in E_:e.rotation_euler=(.03*math.sin(t*4+f),.04*math.sin(t*5+f),e.rotation_euler.z)
        CT(t,lambda b:np.clip((t*1.7-.05-b[:,1]*.055)/.75,0,1)**.7);D_(t,vel=(.1,0,.5));p.blow(t,(.02,0,.03),1.2)
    return show(c,[A,C_],lambda t,u:(L3((0,-3.4,1.25),(0,-6.4,3.0),ss(u))+hh(t),L3((0,3,1.7),(0,6,4.4),ss(u)),0),ex)
@shot(27)
def _():
    S=arena('eve',lm=0);c=camera(27,0);MO=Moth(24);mkey(.55,(0,40,31));area((-6,18,26),1900,'#ffd0a0',4,(0,40,34));n=9;YS=[Yarn(50,.16,3.0,8) for _ in range(n)];r=random.Random(3);Q_=[(r.uniform(-11,11),r.uniform(10,20),r.uniform(12,17),r.uniform(0,6)) for _ in range(n)];D_=Dust(700,((-14,14),(16,40),(16,46)),4,2.6,6)
    def ex(t,u):
        ch=.5+.5*math.sin(t*11);MO((0,42,30.0+.3*math.sin(t*2)),t,flapw(.10,.30,.6),rev=.40,moon=2.8,hp=.42+.06*ch,hy=.10*math.sin(t*2.1));bpy.context.view_layer.update();m=np.array(MO.hd.matrix_world@V((0,-.050,-.052)))
        for i,(y,(x,yy,z,f)) in enumerate(zip(YS,Q_)):
            q=np.linspace(0,1,50)[:,None];a=np.array((x,yy,z));s_=np.array((.7*math.sin(i*2.1),-.1,-.5-.25*(i%3)));P_=a*(1-q)**2+2*q*(1-q)*np.array((x*.35,yy+12,z+4))+q*q*(m+s_*(1-q));P_[:,0]+=.25*np.sin(q[:,0]*16-t*12+f)*np.sin(np.pi*q[:,0]);y(P_,.15*np.linspace(1.0,.55,50))
        D_(t,vel=(0,2,4));FX['pts']={}
    return show(c,[],lambda t,u:(L3((-2.6,17,29.5),(-1.2,21.5,32.5),ss(u))+hh(t,2),L3((0,42,33.6),(0,42,34.4),ss(u)),-.02),ex)
WN=V((8.30,17,6.2))
def onewin():
    """one lit window in the wall on the right: grandpa's"""
    box((.10,2.1,2.6),WN+V((.03,0,0)),pbr('gwinf','#f4ead4',.5),None,bev=.03);box((.10,1.7,2.2),WN-V((.03,0,0)),glow('#ffc868',8.0,'gwin'),None,bev=0);box((.05,.07,1.6),WN-V((.10,0,0)),pbr('gwinf','#f4ead4',.5),None,bev=0);box((.05,1.2,.07),WN-V((.10,0,0)),pbr('gwinf','#f4ead4',.5),None,bev=0);light('POINT',WN-V((.9,0,0)),260,'#ffb850',.3)
@shot(28)
def _():
    S=arena('eve',bnt=0,lm=0);onewin();c=camera(21,0);j=jg();p=mb();nkey(.55,0,1.0,-4);r=random.Random(5);B=crowd(4);E_=[]
    for i,(x,y,a) in enumerate(crowdset(46,seed=3,y1=14,skip=lambda x,y:abs(x)<1.3 and y<2.2)):chair(i%8,(x,y,0),a);E_.append(r.choice(B).put((x,y,0),a) if i%2 else None)
    Y=Yarn(90,.045,4.0);A=Act(j,x=.35,y=0,yaw=pi-.5).K(-1,'point','calm',Rp=1.7,Re=.2,Ro=-.05,Rf=.5,hp=-.12).go();C_=Act(p,x=-.40,y=.1,yaw=pi-.45).K(-1,'rest','shock',hp=-.22).go()
    def ex(t,u):bpy.context.view_layer.update();h=onhand(j,1,(0,-.03,-.10));Y.line(h,WN,1.3,t,.10,np.interp(np.linspace(0,1,90),[0,.15,1],[.012,.045,.07]));FX['pts']={}
    return show(c,[A,C_],lambda t,u:(L3((-2.2,-4.8,2.0),(-4.6,-6.8,7.6),ss(u))+hh(t),L3((1.2,5,3.0),(2.6,8,3.4),ss(u)),-.03*u),ex)
@shot(29)
def _():
    skyeve(1.0,'eve');W_=Window('#b8a0a8');c=camera(38,2.4);o=oldman8();Y=Yarn(60,.011,4.0);m_=Mug(1.15);A=Act(o,x=0,y=.50,z=.50).K(-1,'rest','smile',Lp=1.05,Rp=1.05,Le=1.3,Re=1.3,Lo=-.30,Ro=-.30,Lf=.6,Rf=.6,hp=.10).K(.9,'rest','tiredsmile',Lp=1.05,Rp=1.05,Le=1.3,Re=1.3,Lo=-.30,Ro=-.30,Lf=.6,Rf=.6,hp=.0,hy=.25).go();keyl(-1.8,-3.2,2.6,90,'#a8b8ff',1.1,(0,0,1.6));area((1.0,.2,2.6),26,'#ffc880',.5,(0,.5,1.5));l=light('POINT',(0,0,0),5,'#ffc040',.05)
    def ex(t,u):W_(1);bpy.context.view_layer.update();a,b=onhand(o,0,(0,-.03,-.06)),onhand(o,1,(0,-.03,-.06));m_((a+b)/2+V((0,0,-.09)),t,(0,0,.3));h=o.root.matrix_world@V((.08,-.20,.86));Y.line((-1.5,-2.2,.55),h,.18,t,.03);l.location=h+V((0,-.12,.02));o.blow(t,None,.6)
    return show(c,[A],lambda t,u:(L3((.10,-3.5,1.55),(.05,-3.0,1.60),ss(u))+hh(t,.5),(0,0,1.66),0,3.1),ex)
@shot(30)
def _():
    S=arena('eve',lm=1);onewin();c=camera(22,0);MO=Moth(23);mkey(1.1,(0,34,30));Y=Yarn(90,.06,4.0);D_=Dust(1100,((-13,13),(0,34),(0,30)),3,2.6,5);p=mb();j=jg();nkey(.6,-1.2,1);A=Act(p,x=-.55,y=-1.0,yaw=pi-.1).K(-1,'rest','shock',hp=-.35).go();B=Act(j,x=.35,y=-1.05,yaw=pi+.05).K(-1,'point','shock',Rp=1.65,Re=.2,Ro=-.05,Rf=.5,hp=-.3).go()
    def ex(t,u):
        k=back(seg(t,.10,1.25),.7);MO((1.0,39,8+22.5*k),t,flapw(.22,.20-.35*(1-k),.8),rev=.10+.42*k,lit=.25+.75*k,moon=3.0,hp=.20+.55*ss(seg(t,1.2,1.8)),hy=-.50*ss(seg(t,1.25,1.85)));bpy.context.view_layer.update();h=onhand(j,1,(0,-.03,-.10));Y.line(h,WN,1.0,t,.12,np.interp(np.linspace(0,1,90),[0,.12,1],[.010,.03,.075]));D_(t,vel=(.2,-.8,-2.6));FX['pts']={}
    return show(c,[A,B],lambda t,u:(L3((-.9,-5.0,.75),(-.5,-5.6,1.0),ss(u))+hh(t)+shk3(t,.010)*(.3<t<1.2),L3((1.0,14,9.0),(1.0,14,9.8),ss(u)),-.02),ex)
# ------------------------------------------------------------------ the fight for the last thread
@shot(31)
def _():
    S=arena('storm');c=camera(40,2.0);j=speak(jg(),'J');scatter(36,-6,6,2.6,24,8);nkey(.85,0,1.1,-3);D_=Dust(500,((-3,3),(-1.8,8),(0,4.5)),6,.75,6);tc=w('chairs')-.08;A=Act(j,x=0,y=0,yaw=-.55).K(-1,'rest','shock',talk=1,hy=-.2,ba=.5).K(tc,'point','yell',talk=1,yaw=.15,Rp=1.75,Re=.05,Ro=.28,Rf=.15,lean=.16).go()
    return show(c,[A],lambda t,u:(L3((-.15,-2.7,1.10),(.10,-2.2,1.10),back(u,.6))+hh(t,1.0)+shk3(t,.005),(.05,0,1.15),.02,2.4),lambda t,u:(D_(t,vel=(3.0,-.6,.4)),j.blow(t,(.11+.03*math.sin(t*11),.03,.02),2.6)))
@shot(32)
def _():
    S=arena('storm');c=camera(31,2.2);p=speak(rg(),'R');scatter(40,-6,6,2.6,24,7);nkey(1.0,0,1.3,-4);C=[chair(i,(0,0,0),0,1.2) for i in(1,2,0,4)];A=Act(p,x=0,y=0).K(-1,'fists','grin',talk=1,hp=.1).K(.18,'up','grin',talk=1,Lp=2.6,Rp=2.6,Lo=.55,Ro=.55,Le=.15,Re=.15,Lf=1,Rf=1,lean=-.14,hp=-.18).go(lambda t,q:dict(hz=.05*abs(math.sin(t*9))));MT=Motes(24)
    def ex(t,u):
        for i in(0,1):h=onhand(p,i,(0,0,-.09));C[i].location=h+V((0,.03,.02));C[i].rotation_euler=(.1,.12*math.sin(t*8+i),(-1)**i*.6);C[i+2].location=h+V((0,.03,.60));C[i+2].rotation_euler=(.12,.18*math.sin(t*8+i+1),(-1)**i*1.4)
        MT(t,[(0,0,.2,1.5)]);p.blow(t,(.06,.03,.02),2)
    return show(c,[A],lambda t,u:(L3((-.2,-4.3,.75),(.05,-3.9,.62),back(u,.6))+hh(t),L3((0,0,1.6),(0,0,1.75),ss(u)),.03),ex)
def aimp(i):return V(((-1)**i*(1.2+.9*(i%4)),30-1.5*(i%3),17+2.2*(i%5)))
@shot(33)
def _():
    S=arena('storm',lm=1);onewin();c=camera(22,0);MO=Moth(22);mkey(1.1,(0,30,22));nkey(.8,-1.0,1.2);Q_=[(rg(),-1.0,-.9),(jg(),1.0,-1.1),(ghost(folk8(1)),-2.3,.6),(ghost(folk8(4)),2.4,.4),(ghost(folk8(0)),-3.6,2.0),(ghost(folk8(3)),3.6,1.8)];T0=[.18,.42,.30,.62,.50,.80];AC_=[]
    for (p,x,y),t0 in zip(Q_,T0):
        AC_.append(Act(p,x=x,y=y,yaw=pi).K(-1,'up','yell',Lp=2.9,Rp=2.9,Le=.4,Re=.4,Lf=1,Rf=1,lean=-.22).K(t0,'up','yell',Lp=2.9,Rp=2.9,Le=.4,Re=.4,Lf=1,Rf=1,lean=-.28).K(t0+.12,'rest','yell',Lp=1.3,Rp=1.3,Le=.05,Re=.05,Lf=.1,Rf=.1,lean=.45).K(t0+.7,'up','yell',Lp=2.9,Rp=2.9,Le=.4,Re=.4,Lf=1,Rf=1,lean=-.1).go())
    CH=[chair(i%8,(0,0,0),0,1.5) for i in range(18)];D_=Dust(900,((-9,9),(-3,24),(0,18)),4,1.6,5);r=random.Random(4)
    def ex(t,u):
        MO((1.0,33,20.5+.8*math.sin(t*3)),t,flapw(.35,.15,1.1),rev=.5,moon=3.0,hp=.5);bpy.context.view_layer.update()
        for i,o in enumerate(CH):
            p,x,y=Q_[i%6];t0=T0[i%6]+(.0,.50,.95)[i//6];e=t-t0-.05;h=(onhand(p,0,(0,0,-.09))+onhand(p,1,(0,0,-.09)))/2+V((0,.05,.25))
            if e<0:o.location=h if i<6 else (0,0,-50);o.rotation_euler=(0,0,pi+i)
            else:q=min(1.15,e/.75);a=V((x,y,1.9));o.location=a.lerp(aimp(i),q)+V((0,0,3.0*4*q*(1-q)*.35));o.rotation_euler=(-7*e,3*e*(-1)**i,pi+i+2*e)
        D_(t,vel=(.2,-1.2,-1.0));FX['pts']={'m':tuple(MO.P((0,-.1,0)))};FX['speed']=1
    return show(c,AC_,lambda t,u:(L3((.4,-6.4,1.1),(-.2,-6.8,1.6),ss(u))+hh(t)+shk3(t,.02),L3((.3,12,8.2),(.3,12,9.4),ss(u)),.03-.05*u),ex)
@shot(34)
def _():
    S=arena('storm');c=camera(23,0);MO=Moth(22);mkey(1.1,(0,30,22));tf=.34;CH=[chair(i%8,(0,0,0),0,1.5) for i in range(26)];r=random.Random(6);K_=[(V((r.uniform(-9,9),24+r.uniform(-2,3),r.uniform(11,24))),V((r.uniform(-4.4,4.4),-7,r.uniform(.4,5.2))),r.uniform(0,.35),V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))) for _ in CH];D_=Dust(1500,((-9,9),(-6,24),(0,18)),4,1.7,5);p=rg();nkey(.8,-1.0,1.2);A=Act(p,x=.55,y=-1.6,yaw=pi-.2).K(-1,'rest','shock',hp=-.2).K(tf+.30,'up','shock',Lp=1.9,Rp=1.9,Le=1.7,Re=1.7,Lo=-.1,Ro=-.1,lean=.55,Ll=.9,Rl=.9,Lk=1.6,Rk=1.6,hz=-.22,hp=.3).go()
    def fl(t):return -.80*ss(t/tf) if t<tf else -.80+1.85*back(seg(t,tf,tf+.24),1.0)-.5*ss((t-tf-.4)/.6)
    def ex(t,u):
        MO((0,30,19.5-1.6*pulse(t,tf-.1,tf+.6)),t,fl,rev=.6,moon=3.2,hp=.5)
        for o,(a,b,d,ax) in zip(CH,K_):e=max(0,t-tf-.06-d*.6);q=e/.62;o.location=a.lerp(b,q*(.55+.45*q))+V((0,0,1.5*4*q*(1-q)*(q<1)+(.5*t if e==0 else 0)));o.rotation_euler=tuple(ax*(t*2+e*12));o.hide_render=o.location.y<-5.6
        D_(t,d=(0,-1.0*t-15*max(0,t-tf),.5*max(0,t-tf)),vel=(0,-15 if t>tf else -1,.5));p.blow(t,(0,-.24*(t>tf+.1),.03),3.5);FX['pts']={'m':tuple(MO.P((0,-.1,0))),'gr':(0,6,0)};FX['th']=tf+.10;FX['speed']=int(t>tf)
    return show(c,[A],lambda t,u:(L3((-.3,-5.4,1.2),(-.1,-5.8,1.5),ss(u))+hh(t)+shake(t,tf+.12,.20,2.4),L3((0,14,8.8),(0,12,8.4),ss(u)),.03),ex)
@shot(35)
def _():
    S=arena('storm',lm=1);onewin();c=camera(25,2.2);p=mb(0);TH=.92;ST=Storm(34,6,(3.4,9),6,(1.0,11));l=light('POINT',(0,-1.0,1.5),0,'#c8ecff',.4);l2=light('POINT',(0,1.2,1.0),0,'#9ae4ff',.4);sp=Splash(170,4,(.02,.06),'#ffffff');keyl(-2.8,-3.9,2.4,60,'#ffc890',1.2,(0,-.4,1.2));area((3,2,3),110,'#8ab0ff',1.2,(0,-.4,1.2));D_=Dust(900,((-5,5),(-4,8),(0,7)),6,1.0,6)
    A=Act(p,y=-.4,yaw=.0).K(-1,'rest','cool',hp=.20).K(.40,'rest','cool',Rp=1.25,Re=1.2,Ro=-.05,Rf=.15,hp=.28,hy=.15,gy=-1).K(TH-.22,'rest','peace',Rp=1.25,Re=1.25,Ro=-.05,Rf=1,hp=.12,Lf=1).K(TH-.02,'fists','angry',Rp=1.75,Re=1.9,Ro=.10,Rf=1,Lf=1,hp=-.02,lean=.0,Ls=.10).go(lambda t,q:dict(z=.12*ss((t-TH)/.8)))
    def ex(t,u):
        e=t-TH;on=e>=0;a=ss((t-TH+.8)/.75)*.30;p.pw=1 if on else a;p.blow(t,(.02*math.sin(t*7),.02,(.10+.03*math.sin(t*11)) if on else .01),3 if on else 1.0*(1-.8*ss(t/TH)));k=1.2+min(t,TH)*.9*(1-.55*min(1,t/TH))+max(0,e)*2.2;ST(k,1.0+.5*back(seg(e,0,.5),1)*(e>0),1.4)
        if e<0:D_(0,d=(1.0*t*(1-t/(2*TH)),.2*t,-.4*t*(1-t/(2*TH))))
        else:D_(0,d=(.5,.2+9*(1-math.exp(-2.0*e)),-.2+6*(1-math.exp(-2.0*e))),vel=(0,9*math.exp(-2*e)*2,6*math.exp(-2*e)*2+.5))
        l.data.energy=(20+170*math.exp(-e*7)) if on else 14*a;l2.data.energy=(110+420*math.exp(-e*4)) if on else 0;sp(e,(0,-.4,.1),3.0,5.0,3.0,.5);FX['aura']=[(p,1.0 if on else a*.5)];FX['pts']={'hit':(0,-.4,.9),'m':(0,-.85,1.15)};FX['th']=TH
    def cm(t,u):
        if t<TH:q=t/TH;return(V((.35-.2*q,-3.3+.35*q,1.20))+hh(t,.5),(.10,-.4,1.12),0,2.8-.3*q)
        e=t-TH;k=back(e/.50,.8);return(V((.15+.45*k,-2.95-1.0*k+.5*ss((e-.5)/1.1),1.20-.74*k))+shake(t,TH,.12,3)+hh(t),(.0,-.4,1.12+.36*k),-.04*k,2.6+1.8*k)
    return show(c,[A],cm,ex)
@shot(36)
def _():
    S=arena('storm');c=camera(38,2.0);j=speak(jg(),'J');scatter(30,-6,6,2.6,24,8);nkey(.8,0,1.1,-3);l=light('POINT',(2.0,-1.6,1.6),60,'#a8e4ff',.3);D_=Dust(500,((-3,3),(-1.8,8),(0,4.5)),6,.75,6);tn=w('no');A=Act(j,x=-.05,y=0,yaw=.40).K(-1,'rest','shock',talk=1,mo=.4).K(tn-.05,'up','yell',talk=1,ba=-1.0,Lp=2.4,Rp=2.4,Lo=.35,Ro=.35,Le=.5,Re=.5,Lf=.05,Rf=.05,lean=.12).go(lambda t,q:dict(Lp=q['Lp']+.25*math.sin(t*22)*(t>tn),Rp=q['Rp']-.25*math.sin(t*22)*(t>tn)))
    return show(c,[A],lambda t,u:(L3((.10,-3.0,1.15),(.0,-2.55,1.15),ss(u))+hh(t,1.0)+shk3(t,.005),(-.02,0,1.24),-.02,2.7),lambda t,u:(setattr(l.data,'energy',55+25*math.sin(t*31)*math.sin(t*17)),D_(t,vel=(-3.0,-.6,.4)),j.blow(t,(-.11-.03*math.sin(t*11),.03,.02),2.6)))
@shot(37)
def _():
    S=arena('storm',lm=0);c=camera(30,0);MO=Moth(24);mkey(1.0,(0,40,31));area((-6,18,26),4200,'#ffd0a0',4,(0,40,34));tt=.42;L_=[nov(ball(.0115,(q*.044,-.0775,-.004),glow('#a8ecff',9),MO.hd,seg=14,scale=(1,.4,1.3))) for q in(-1,1)];l=light('POINT',(0,24,22),0,'#a8e4ff',1.5);D_=Dust(500,((-14,14),(16,40),(16,46)),4,2.4,6)
    def ex(t,u):
        k=back(seg(t,tt,tt+.22),1.2);MO((0,42,30.0+.2*math.sin(t*2)),t,flapw(.08,.20,.6),rev=.42,moon=2.8,hp=.10+.30*k,hy=-.75*(1-k));[setattr(o,'scale',((.2+1.0*k),.4,(.2+1.3*k))) for o in L_];[setattr(o,'hide_render',k<.05) for o in L_];l.data.energy=5200*k*(1+.15*math.sin(t*37))
        for q,g in MO.an:g.rotation_euler=(.10-.35*k,q*(-.25*k),0)
        D_(t,vel=(0,-1,-2));FX['pts']={}
    return show(c,[],lambda t,u:(L3((.5,19,31.5),(.2,23.0,32.6),back(u,.4))+hh(t,1.5),(0,42,34.9),.02),ex)
@shot(38)
def _():
    S=arena('storm',lm=1);c=camera(36,2.2);p=speak(mb(0),'M');MO=Moth(22);tm=w('moths');nkey(.8,0,1.0,-3);l=light('POINT',(1.1,-1.3,1.7),24,'#c8ecff',.4);D_=Dust(600,((-3,3),(-1.8,8),(0,4.5)),6,.8,6);mkey(.9,(0,24,14));A=Act(p,x=0,y=0,yaw=.05).K(-1,'rest','dead4',talk=1,gy=1,hp=-.20).K(.55,'rest','dead4',talk=1,hp=-.02).K(tm+.6,'rest','dead4',talk=1,hp=.02,hr=.10).K(1.95,'rest','flat',hp=-.02,hy=.35,gx=.9,bh=.3).go()
    def ex(t,u):MO((1.0,27-8*ss(u),17.5-4*ss(u)),t,flapw(.40,.10,1.1),rev=.5,moon=3.0,hp=.35);p.pw=1;p.blow(t,(.02*math.sin(t*7),.02,.10+.03*math.sin(t*11)),3);D_(t,vel=(.3,-2,.5));FX['aura']=[(p,.72)];FX['pts']={'m':(0,-.2,1.1)}
    return show(c,[A],lambda t,u:(L3((.12,-2.9,1.02),(.0,-2.55,1.02),ss(u))+hh(t,.7)+shk3(t,.004),(.0,0,1.20),.0,2.7),ex)
TA_,TB_=V((-7.6,-6,13.0)),V((7.9,34,13.6))                         # the last thread, high over the square
def onthread(q,t,dip=0):P=TA_.lerp(TB_,q);P.z-=1.6*4*q*(1-q)+dip;return P
def thr_pts(t,q0,dip=.45,n=90):
    q=np.linspace(0,1,n);P_=np.array([onthread(x,t) for x in q]);P_[:,2]-=dip*np.exp(-((q-q0)/.05)**2)+.0;P_[:,2]+=.05*np.sin(q*60-t*20)*np.sin(np.pi*q);return P_
RN=dict(run=1.25,Lo=.75,Ro=.75,Le=.35,Re=.35,Lf=.1,Rf=.1)
@shot(39)
def _():
    S=arena('storm',lm=1);onewin();c=camera(24,0);p=mb(0);Y=Yarn(90,.05,4.0);nkey(.8,0,1.6,-5);l=light('POINT',(0,0,0),110,'#c8ecff',.4);MO=Moth(22);mkey(.8,(0,36,20));A0,B0=V((-1.6,-1.5,.9)),WN;tj=.52;D_=Dust(700,((-8,8),(-4,16),(0,9)),5,1.0,6)
    def at(t):
        if t<tj:q=t/tj;return V((-3.2+1.9*q,-3.4+2.2*q,1.25*4*q*(1-q)*.8+1.02*q*q))
        q=.05+.36*(t-tj);P=A0.lerp(B0,q);return P-V((0,0,1.0*4*q*(1-q)))+V((0,0,.02))
    A=Act(p,yaw=pi-.55).K(-1,'fists','angry',lean=.30).K(tj-.02,'rest','angry',lean=.30,**{k:v for k,v in RN.items() if k!='run'}).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,run=1.1,ph=t*2.9))(at(t)))
    def ex(t,u):
        q=np.linspace(0,1,90);P_=np.array([A0.lerp(B0,x) for x in q]);P_[:,2]-=1.0*4*q*(1-q);k=(.05+.36*(t-tj)) if t>tj else -1;P_[:,2]-=.22*np.exp(-((q-k)/.06)**2);Y(P_,.045);p.pw=1;P=at(t);l.location=P+V((-1.2,-1.2,1.6));p.blow(t,(0,-.12,.04),3);MO((-9,42,24-3*u),t,flapw(.4,-.1,1.3),rev=.5,moon=3.0,hp=.5,yaw=-.1);D_(t,vel=(0,-3,.5));FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(P+V((0,0,.7)))};FX['speed']=1
    return show(c,[A],lambda t,u:(at(t)*.55+L3((-1.6,-5.6,1.2),(-1.9,-5.0,1.2),ss(u))+hh(t)+shk3(t,.015),at(t)+V((.3,1.2,.9)),.05-.08*u),ex)
@shot(40)
def _():
    S=arena('storm',lm=0);c=camera(22,0);p=mb(0);Y=Yarn(90,.075,4.0);MO=Moth(15);mkey(1.0,(0,18,16));l=light('POINT',(0,0,0),170,'#c8ecff',.4);D_=Dust(900,((-10,10),(-10,34),(4,22)),5,1.6,6);area((-9,0,20),4200,'#ffd0a0',5,(0,12,14))
    q_=lambda t:.42+.215*t;A=Act(p,yaw=pi-.37).K(-1,'rest','angry',lean=.34,**{k:v for k,v in RN.items() if k!='run'}).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,run=1.3,ph=t*3.0))(onthread(q_(t),t,.45)))
    def ex(t,u):
        k=q_(t);Y(thr_pts(t,k),.07);P=onthread(k,t,.45);p.pw=1;l.location=P+V((-1.6,-.6,1.5));p.blow(t,(0,-.15,.03),3.2);b=P+V((-3.0,-7.6+1.6*u,2.9+.5*math.sin(t*5)));MO(tuple(b),t,flapw(.62,.0,1.6),yaw=pi-.37,pitch=-.30,rev=.6,moon=3.0,hp=-.1);D_(t,vel=(-1.5,-5,.3));FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(P+V((0,0,.7)))};FX['speed']=1
    def cm(t,u):P=onthread(q_(t),t,.3);return(P+L3((-6.2,1.0,1.5),(-5.0,3.6,.7),ss(u))+hh(t,2)+shk3(t,.03),P+L3((-.4,-.95,1.0),(-.3,-.9,1.1),ss(u)),.05-.07*u)
    return show(c,[A],cm,ex)
@shot(41)
def _():
    S=arena('storm',lm=0);c=camera(24,0);p=mb(0);Y=Yarn(90,.075,4.0);MO=Moth(19);l=light('POINT',(0,0,0),190,'#c8ecff',.4);D_=Dust(900,((-10,10),(-10,40),(4,24)),5,1.6,6);area((8,30,20),5200,'#ffd0a0',5,(0,14,14));area((-10,26,24),3200,'#90a8ff',5,(0,14,16));q_=lambda t:.34+.22*t
    A=Act(p,yaw=pi-.37).K(-1,'rest','angry',lean=.30,**{k:v for k,v in RN.items() if k!='run'}).K(1.1,'rest','shock',lean=.36,hp=-.05,**{k:v for k,v in RN.items() if k!='run'}).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,run=1.35,ph=t*3.1))(onthread(q_(t),t,.45)))
    d_=(TB_-TA_).normalized()
    def ex(t,u):
        k=q_(t);Y(thr_pts(t,k),.07);P=onthread(k,t,.45);p.pw=1;l.location=P+d_*1.8+V((0,0,1.6));p.blow(t,(0,-.15,.03),3.2);b=P-d_*(13.5-6.0*ss(u))+V((0,0,3.6+.6*math.sin(t*6)));MO(tuple(b),t,flapw(.55,.18,1.7),yaw=pi-.37,pitch=.05,rev=.65,moon=3.4,hp=.12);D_(t,vel=(-1.5,-6,.3));FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(P+V((0,0,.7)))};FX['speed']=1
    def cm(t,u):P=onthread(q_(t),t,.3);return(P+d_*L3((5.6,0,0),(4.4,0,0),ss(u)).x+V((.7-.5*u,0,1.5-.5*u))+hh(t,1.5)+shk3(t,.03),P+V((0,0,1.7))-d_*2,-.05+.08*u)
    return show(c,[A],cm,ex)
@shot(42)
def _():
    S=arena('storm',lm=0);c=camera(60,1.6);tb=.82;n=60;K=3;YS=[[Yarn(n,.018,2.2,8) for _ in(0,1)] for _ in range(K)];g=np.random.default_rng(2);FZ=[curves(np.zeros((60,4,3)),np.array([.0022,.0020,.0016,.0010]),yarnG(2.2),None,'nomask_fz') for _ in(0,1)];rr=g.normal(size=(60,3));O=V((0,10,14));G_=Glit(420,7);dv=g.normal(size=(420,3));dv/=np.linalg.norm(dv,axis=1)[:,None];sv=g.uniform(.2,1,420);area((-1.6,8.6,15.2),40,'#ffd8a0',.7,O);area((1.8,9,13.4),26,'#90b0ff',.7,O);TB=[.30,.56,tb]
    def ex(t,u):
        x=np.linspace(0,1,n);strain=.10*ss(t/tb)
        for i in range(K):
            b=TB[i];e=t-b
            for sd in(0,1):
                q=-1 if sd==0 else 1;s=q*x*1.7;tw=.030*(1-.3*ss(t/tb));a=s*16+i*2.094+.6*t;off=np.stack([s,tw*np.cos(a),tw*np.sin(a)+.012*math.sin(t*50)*(t<tb)*np.exp(-s*s*3)],1)
                if e>0:
                    l=1.0 if i<2 else 0;cu=min(1,e*5)*np.exp(-(np.abs(s)/.35)**1.2);off[:,0]+=q*cu*(.16+.10*i);off[:,1]+=-cu*.10*math.cos(i*2.1+q);off[:,2]+=cu*(.17*math.sin(i*2.6+q)+.05*math.sin(e*25)*math.exp(-e*4))
                ee=t-tb
                if ee>0:off[:,0]+=q*(2.6*ee+3.0*ee*ee);off[:,2]+=.25*np.sin(np.abs(s)*7-ee*22)*min(1,ee*4)-1.2*ee*ee
                YS[i][sd](off+np.array(O),.0175)
                if i==2:
                    tip=off[0]+np.array(O);st=np.concatenate([tip+rr[:,:]*.010]);P_=np.stack([st,st+np.stack([-q*.02*np.ones(60),rr[:,1]*.012,rr[:,2]*.012],1)*(ee>0),st+np.stack([-q*.05*np.ones(60),rr[:,1]*.026,rr[:,2]*.026],1)*(ee>0),st+np.stack([-q*.075*np.ones(60),rr[:,1]*.044,rr[:,2]*.044-.01],1)*(ee>0)],1);setc(FZ[sd],P_)
        ee=max(0,t-tb);G_(np.array(O)+dv*(1.6*sv*(1-math.exp(-3*ee)))[:,None]-np.array((0,0,.6*ee*ee)),.006*sv*(ee>0)*max(0,1.2-ee));FX['pts']={'hit':tuple(O)};FX['th']=tb
    return show(c,[],lambda t,u:(O+L3((-.25,-2.0,.12),(.12,-1.7,.06),ss(u))+hh(t,.3)+shk3(t,.004+.010*(t<tb)*t),O,.05,1.85),ex)
@shot(43)
def _():
    S=arena('storm',lm=0);c=camera(24,0);p=mb(0);MO=Moth(20);mkey(.8,(0,34,24));Y1=Yarn(80,.05,4.0);Y2=Yarn(80,.05,4.0);l=light('POINT',(0,0,0),120,'#c8ecff',.4);D_=Dust(900,((-10,10),(-4,30),(2,24)),5,1.6,6);O=V((.2,9,14.5));area((-6,2,18),2200,'#ffd0a0',3,O);SL=.55
    def at(t):x=t*SL;return O+V((1.6-2.0*x,0,.6+1.0*x-2.0*x*x))
    A=Act(p).K(-1,'rest','shock',Rp=2.7,Re=.05,Ro=.05,Rf=.0,Lp=.6,Lo=.7,Le=.4,lean=.25,Ll=-.2,Rl=.3,Lk=.5,Rk=.9).K(.9,'rest','yell',Rp=2.85,Re=.0,Ro=.0,Rf=-.05,Lp=.4,Lo=.8,Le=.4,lean=.30,Ll=-.3,Rl=.2,Lk=.4,Rk=.8).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,yaw=-pi/2,pitch=.0,roll=-1.05-.10*t))(at(t)))
    def ex(t,u):
        x=np.linspace(0,1,80)[:,None];bpy.context.view_layer.update();h=np.array(onhand(p,1,(0,0,-.14)));tip=h+np.array((-.34-.85*t,-.05,.05+.20*t));P_=tip+np.concatenate([-7.5*x,2.0*x,2.6*x+.55*np.sin(x*9-t*5)*(1-x)*x*2],1);Y1(P_,.03+.03*x[:,0]);a=np.array(O)+np.array((2.6+1.6*t,-.5,-.5-1.1*t));Y2(a+np.concatenate([7*x,-2*x,-1.8*x+.5*np.sin(x*8+t*6)*x],1),.03+.03*x[:,0]);p.pw=1;l.location=at(t)+V((-.4,-1.6,1.4));p.blow(t,(.08,0,.12),2.5);MO((-5-9*t,36,25+4*t),t,flapw(.5,.1,1.0),rev=.55,moon=3.0,yaw=-.3,roll=.3);D_(t*.5,vel=(1,0,1.5));FX['aura']=[(p,.8*(1-.6*ss(u)))];FX['pts']={'m':tuple(at(t))}
    return show(c,[A],lambda t,u:(at(t)*.8+O*.2+L3((.1,-4.2,.2),(-.5,-3.5,.7),ss(u))+hh(t,1.0),at(t)*.9+O*.1+L3((-.55,0,.55),(-.75,0,.60),ss(u)),-.04+.05*u),ex)
@shot(44)
def _():
    S=arena('storm',lm=0);c=camera(52,1.6);p=mb(0);O=V((0,9,14));Y1=Yarn(80,.0085,4.0);D_=Dust(300,((-3,3),(8,16),(11,17)),5,.6,6);area((-1.2,7.6,15.2),30,'#ffd8a0',.6,O);area((1.6,8.2,13.4),20,'#90b0ff',.6,O);g=np.random.default_rng(3);rr=g.normal(size=(40,2));FZ=curves(np.zeros((40,4,3)),np.array([.0016,.0014,.0012,.0008]),yarnG(2.4),None,'nomask_fz');l=light('POINT',(0,0,0),1.2,'#ffc040',.03)
    A=Act(p,yaw=-pi/2).K(-1,'rest','shock',Rp=1.55,Re=.02,Ro=.0,Rf=.08).K(1.1,'rest','shock',Rp=1.55,Re=.0,Ro=.0,Rf=-.02).K(1.7,'rest','shock',Rp=1.50,Re=.05,Ro=.0,Rf=.55).go(lambda t,q:dict(x=.62+.02*t,y=9.0,z=13.12-.10*t*t*.5))
    def ex(t,u):
        bpy.context.view_layer.update();h=np.array(onhand(p,1,(0,0,-.165)));gap=.030+.030*math.sin(min(1,t/1.0)*pi)*-1+.30*max(0,t-.75)**1.5;gap=max(.014,gap);tip=h+np.array((-gap,0,.01+.10*max(0,t-.75)));x=np.linspace(0,1,80)[:,None];P_=tip+np.concatenate([-1.4*x,.12*np.sin(x*8+t*3)*x,.40*x+.10*np.sin(x*11-t*4)*x],1);Y1(P_);st=np.repeat(tip[None],40,0);z0=np.zeros(40);setc(FZ,np.stack([st]+[st+np.stack([k*np.ones(40),rr[:,0]*k*.45,rr[:,1]*k*.45],1) for k in(.012,.024,.036)],1));l.location=V(tip)+V((0,-.05,.05));D_(t*.4,vel=(-.4,0,.5));FX['pts']={}
    hh0=V((.05,9,14.08))
    return show(c,[A],lambda t,u:(hh0+L3((.18,-1.40,.02),(.06,-1.15,-.02),ss(u))+hh(t,.25),hh0+L3((.22,0,-.08),(.10,0,-.07),ss(u)),.02,1.15),ex)
# ------------------------------------------------------------------ the third cup
MX3=((-.66,1.10,.765),(-.05,1.32,.765),(.60,1.10,.765))
def kn(ghosts=1,warm=1.0,milo=0):
    S=kitchen();o=oldman8();J_=None
    if ghosts:
        p=mb() if milo else None;j=jg();J_=(p,j)
    area((.2,-1.8,2.5),24*warm,'#ffe0b0',.9,(0,1.1,.9));return S,o,J_
@shot(45)
def _():
    S,o,(p,j)=kn();c=camera(27,2.4);M_=[Mug(1.25) for _ in range(2)];T0=(.95,1.65);X=(MX3[0],MX3[1]);A=Act(o,**GPK).K(-1,'rest','tiredsmile',hp=.18)
    for i,a in enumerate(T0):A.K(a-.30,'rest','tiredsmile',Rp=1.25,Re=.75,Ro=.0,Rf=.8,hp=.10).K(a-.02,'rest','tiredsmile',Rp=1.02,Re=.18,Ro=(.30,.05)[i],Rf=.8,hp=.24,hy=(-.30,0)[i],lean=.10,side=(-.08,0)[i])
    A.K(2.2,'rest','tired',hp=.16,hy=.0).go();C_=jsit(j).K(-1,'rest','sad',**SITA,hy=.25).go();MT=Motes(24,2)
    def ex(t,u):
        S.t(t)
        for i,(m,a) in enumerate(zip(M_,T0)):q=seg(t,a-.30,a);h=onhand(o,1,(0,-.05,-.12));P_=V(X[i]);m(L3(h,P_,ss(q)) if q<1 else P_,t,(0,.05*spr(t-a,5,7),(-.5,.1)[i]));[setattr(x,'hide_render',t<a-.30) for x in m.g.children_recursive if x not in m.st]
        MT(t,[(1.1,1.1,.4,1.1)]);FX['pts']={}
    return show(c,[A,C_],lambda t,u:(L3((.05,-2.5,1.62),(.20,-2.1,1.55),ss(u))+hh(t,.4),(.18,1.25,.98),0,3.6),ex)
@shot(46)
def _():
    S,o,(p,j)=kn();c=camera(41,1.9);M_=[Mug(1.25) for _ in range(2)];o=speak(o,'G');tn,to=w('no.'),w('one');A=Act(o,**{**GPK,'yaw':-.10}).K(-1,'rest','tired',talk=1,hp=.22).K(tn-.05,'rest','worry',talk=1,Rp=1.45,Re=1.25,Ro=-.20,Rf=.15,hp=.25,gy=-1).K(tn+.75,'rest','worry',talk=1,Rp=1.55,Re=1.35,Ro=-.18,Rf=.35,hp=.20,hr=.10,gy=-1).K(to,'rest','calm',talk=1,Rp=1.45,Re=1.25,Ro=-.20,Rf=.15,hp=.10,hr=.06,bh=.4).go();C_=jsit(j).K(-1,'rest','sad',**SITA,hy=.1).K(1.6,'rest','shock',mo=0,**SITA,hy=.25).go();keyl(-1.2,-.8,2.1,32,'#ffd8a8',.8,(0,1.7,1.3));MT=Motes(20)
    return show(c,[A,C_],lambda t,u:(L3((-.55,-1.0,1.38),(-.38,-.55,1.34),ss(u))+hh(t,.4),(-.03,1.7,1.22),0,2.45-.3*ss(u)),lambda t,u:(S.t(t),[m(P_,t,(0,0,.1)) for m,P_ in zip(M_,MX3)],MT(t,[(1.1,1.1,.4,1.1)]),o.blow(t,None,.6)))
@shot(47)
def _():
    S,o,(p,j)=kn();c=camera(38,1.7);M_=[Mug(1.25) for _ in range(3)];td=1.05;A=Act(o,**GPK).K(-1,'rest','calm',Rp=1.25,Re=.75,Ro=-.10,Rf=.8,hp=.15).K(td-.03,'rest','calm',Rp=1.02,Re=.18,Ro=-.50,Rf=.8,hp=.26,hy=.30,lean=.12,side=.08).K(td+.45,'rest','calm',Rp=1.02,Re=.22,Ro=-.45,Rf=.25,hp=.22,hy=.30,lean=.10).go();C_=jsit(j).K(-1,'rest','shock',mo=0,**SITA,hy=.2,hp=.25,gy=-1).K(td+.3,'rest','tearsmile',**SITA,hy=.15,hp=.15).go();keyl(-.3,-1.3,2.0,28,'#ffd8a8',.8,(.5,1.1,.9));MT=Motes(20)
    def ex(t,u):S.t(t);[m(P_,t,(0,0,.1)) for m,P_ in zip(M_[:2],MX3)];q=ss(seg(t,.2,td));h=onhand(o,1,(0,-.05,-.12));M_[2](L3(h,MX3[2],q),t,(0,.05*spr(t-td,5,7),2.6));MT(t,[(1.1,1.1,.4,1.1)]);FX['pts']={}
    return show(c,[A,C_],lambda t,u:(L3((-.10,-1.05,1.30),(.10,-.75,1.16),ss(u))+hh(t,.35),L3((.35,1.2,.95),(.58,1.15,.88),ss(u)),0,2.1),ex)
@shot(48)
def _():
    S,o,(p,j)=kn();c=camera(40,2.0);o=speak(o,'G');M_=[Mug(1.25) for _ in range(3)];T_=None;A=Act(o,**{**GPK,'yaw':.62}).K(-1,'rest','worry',talk=1,hp=.02,hy=.12).K(1.2,'rest','sad',talk=1,hp=.06,hy=.12,hr=.08).go();C_=jsit(j).K(-1,'rest','sad',**SITA,hy=-.55).go();keyl(-1.0,-1.0,2.2,30,'#ffd8a8',.8,(0,1.7,1.3));MT=Motes(16)
    return show(c,[A,C_],lambda t,u:(L3((1.34,-.05,1.42),(1.22,.15,1.36),ss(u))+hh(t,.35),L3((.05,1.75,1.24),(.02,1.75,1.24),u),0,1.95),lambda t,u:(S.t(t),[m(P_,t,(0,0,.1)) for m,P_ in zip(M_,MX3)],MT(t,[(1.1,1.1,.4,1.1)]),o.blow(t,None,.5)))
@shot(49)
def _():
    S,o,(p,j)=kn();c=camera(46,1.5);M_=[Mug(1.25) for _ in range(3)];bw=uvloft(rings([0,.01,.05,.085,.08,.02],[.05,.07,.10,.115,.108,.06],[.05,.07,.10,.115,.108,.06],40,2),pbr('bowl','#5a8ab0',.3,Coat_Weight=.6),None);bw.location=(.12,1.00,.722);r=random.Random(3);[sugar((.12+r.uniform(-.05,.05),1.0+r.uniform(-.05,.05),.79+.02*(i%3))) for i in range(12)];SG=[sugar((0,0,-9)) for _ in range(3)];TD=(.52,.88,1.24);A=Act(o,**GPK).K(-1,'rest','calm',Rp=1.28,Re=.35,Ro=-.44,Rf=.75,hp=.25,hy=.3,lean=.14,side=.08)
    for a in TD:A.K(a-.10,'rest','smile',Rp=1.32,Re=.42,Ro=-.44,Rf=.75,hp=.25,hy=.3,lean=.14,side=.08).K(a,'rest','smile',Rp=1.28,Re=.36,Ro=-.46,Rf=.35,hp=.25,hy=.3,lean=.14,side=.08)
    A.go();C_=jsit(j).K(-1,'rest','tearsmile',**SITA,hy=.15,hp=.2).go();keyl(-.2,-.9,1.7,24,'#ffd8a8',.7,(.5,1.1,.85));MT=Motes(16)
    def ex(t,u):
        S.t(t);[m(P_,t,(0,0,(.1,.1,2.6)[i])) for i,(m,P_) in enumerate(zip(M_,MX3))]
        for i,(o_,a) in enumerate(zip(SG,TD)):e=t-a;z=1.06-4.0*max(0,e)**2-.0;o_.location=(MX3[2][0]+.012*(i-1),1.10,z) if -.18<e and z>.86 else (0,0,-9);o_.rotation_euler=(e*5,e*4,i)
        MT(t,[(1.1,1.1,.4,1.1)]);FX['pts']={}
    return show(c,[A,C_],lambda t,u:(L3((.20,-.05,1.22),(.34,.10,1.16),ss(u))+hh(t,.25),(.58,1.12,.90),0,1.15),ex)
def twoshot(show_j):
    S,o,J_=kn(show_j);c=camera(33,2.2);M_=[Mug(1.25) for _ in range(3)];A=Act(o,x=.32,y=1.92,z=sitz(o),yaw=.62).K(-1,'rest','worry',**SITA,hy=.38,hp=.02).K(.9,'rest','sad',**SITA,hy=.38,hp=.05).go();chair(5,(.32,1.98,0),pi+.62);AC_=[A];MT=Motes(22);keyl(-.6,-1.6,2.1,30,'#ffd8a8',.9,(.7,1.4,1.1))
    if show_j:AC_.append(jsit(J_[1]).K(-1,'rest','tearsmile',**SITA,hy=-.75,hp=-.04).K(.8,'rest','cry',**SITA,hy=-.75,hp=-.02).go());pass
    return show(c,AC_,lambda t,u:(L3((.55,-1.55,1.25),(.60,-1.30,1.22),ss(u))+hh(t,.35),(.74,1.45,1.05),0,2.9),lambda t,u:(S.t(t),[m(P_,t,(0,0,(.1,.1,2.6)[i])) for i,(m,P_) in enumerate(zip(M_,MX3))],MT(t,[(1.1,1.1,.4,1.1)]) if show_j else 0,o.blow(t,None,.5)))
@shot(50)
def _():return twoshot(1)
@shot(51)
def _():return twoshot(0)
def hathand(o,s=1.0):
    """his hat, in his hand"""
    m=cloth8('#f2c22a','leather');z,a=smoothz([(-.055,.440),(-.050,.455),(-.01,.345),(.02,.285),(.10,.27),(.20,.215),(.235,.12),(.24,.01)],22);g=empty();uvloft(rings(z,a,a*.95,56,2.3),m,g,name='hatb');g.scale=(s,)*3;return g
@shot(52)
def _():
    S,o,J_=kn(0);c=camera(37,2.0);o=speak(o,'G');M_=[Mug(1.25) for _ in range(3)];th=w('then');H=hathand(o,.80);A=Act(o,**{**GPK,'yaw':-.05}).K(-1,'rest','sad',talk=1,hy=.35,hp=.05).K(.25,'rest','calm',talk=1,hy=.10,ba=.3).K(.62,'rest','calm',talk=1,Rp=2.55,Re=1.15,Ro=-.05,Rf=.6,hy=.0,hp=.10).K(th+.30,'rest','calm',talk=1,Rp=1.15,Re=.85,Ro=.10,Rf=.7,hy=.05,hp=.0).K(1.7,'rest','tiredsmile',talk=1,Rp=.80,Re=.95,Ro=.05,Rf=.7,hy=.05,hp=.0).go();ho=[q for q in o.hc.children_recursive if q.name.startswith('hat')];keyl(-1.2,-.8,2.1,32,'#ffd8a8',.8,(0,1.7,1.3));toff=th-.06
    def ex(t,u):
        S.t(t);[m(P_,t,(0,0,(.1,.1,2.6)[i])) for i,(m,P_) in enumerate(zip(M_,MX3))];[setattr(q,'hide_render',t>toff) for q in ho];bpy.context.view_layer.update()
        if t>toff:h=o.hands[1].g.matrix_world;H.matrix_world=MX.Translation(onhand(o,1,(0,-.05,-.14)))@MX.Rotation(.5*ss((t-toff)/.4),4,'X')@MX.Scale(.66,4)
        else:H.location=(0,0,-20)
        o.blow(t,None,.6);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((-.45,-1.15,1.40),(-.28,-.70,1.36),ss(u))+hh(t,.4),(-.04,1.75,1.28),0,2.6),ex)
# ------------------------------------------------------------------ out into the gold
@shot(53)
def _():
    S=arena('eve',bnt=1);area((-7,-4,12),900,'#ffcf80',5,(0,3,1));c=camera(27,0);o=nohat(oldman8());D_=Dust(3000,((-7,7),(-6,22),(0,11)),6,1.25,6);nkey(.9,1,1.3,-4.5);box((1.15,.08,2.15),(-8.42,6.0,1.08),glow('#ffc060',3.2,'door13'),None,bev=0).rotation_euler=(0,0,pi/2);light('AREA',(-8.0,6.0,1.3),420,'#ffb850',1.2,look=(-2,4.0,.6));A=Act(o).K(-1,'rest','tiredsmile',hp=-.05).K(1.5,'rest','tiredsmile',hp=-.28).go(lambda t,q:dict(x=-4.3+1.45*t,y=5.0-.75*t,yaw=pi/2-.55,run=.40,ph=t*1.35));scatter(26,-6,6,9,24,8);chair(3,(1.6,2.0,0),-.4);chair(1,(2.5,2.6,0),.2)
    return show(c,[A],lambda t,u:(L3((.9,-2.6,1.6),(1.1,-1.6,1.35),ss(u))+hh(t,.9),L3((-3.2,5,1.45),(-.6,3.6,1.25),ss(u)),0),lambda t,u:(D_(t,vel=(.2,-.1,-.95)),o.blow(t,(.02,.03,0),1.2),FX.__setitem__('pts',{})))
@shot(54)
def _():
    S=arena('eve',bnt=1);area((-7,-4,12),900,'#ffcf80',5,(0,3,1));c=camera(33,2.4);o=nohat(oldman8());D_=Dust(1700,((-4,4),(-2.5,12),(0,7)),6,1.0,6);nkey(.95,0,1.2,-3.5);scatter(20,-6,6,4,24,8);T0=1.22;GO=Gone(o,13000);LL=light('POINT',(0,-1.0,1.6),0,'#ffc040',.5);A=Act(o,x=0,y=0,yaw=.10).K(-1,'rest','tiredsmile',hp=-.05).K(.45,'hugopen','peace',Lp=.75,Rp=.75,Lo=.8,Ro=.8,Le=.35,Re=.35,Lf=.05,Rf=.05,hp=-.20).K(1.1,'hugopen','peace',Lp=.85,Rp=.85,Lo=.85,Ro=.85,Le=.35,Re=.35,Lf=.05,Rf=.05,hp=-.28).go(lambda t,q:dict(blink=0) if t>T0 else {})
    def ex(t,u):
        D_(t,vel=(.15,-.1,-.85));LL.data.energy=22*pulse(t,T0-.3,T0+.8);GO(t-T0,wind=(1.4,.6,2.6),k=.0062);FX['pts']={'m':(0,-.1,1.2)}
        if t<T0:o.blow(t,(.02,.03,0),1.1)
    return show(c,[A],lambda t,u:(L3((.10,-3.1,1.25),(.0,-3.9,1.35),ss(u))+hh(t,.6),L3((0,0,1.18),(0,0,1.35),ss(u)),0,3.2),ex)
@shot(55)
def _():
    S=arena('eve',bnt=1);area((-7,-4,12),900,'#ffcf80',5,(0,3,1));c=camera(38,2.1);o=speak(ghost(nohat(oldman8())),'G');j=jg();D_=Dust(1100,((-3,3),(-1.6,9),(0,5)),6,.9,6);nkey(.95,0,1.2,-3.3);ti=.30;G_=Glit(1600,6);g=np.random.default_rng(4);q0=g.normal(size=(1600,3));A=Act(o,x=.36,y=.10,yaw=-.75).K(-1,'rest','shock',talk=1,mo=.2).K(.55,'rest','tearsmile',talk=1).K(1.2,'hugopen','tearjoy',talk=1,Lp=1.1,Rp=1.1,Lo=.45,Ro=.45,Le=.5,Re=.5,Lf=.1,Rf=.1).go();B=Act(j,x=-.45,y=-.05,yaw=.95).K(-1,'rest','cry',hy=.05).K(1.0,'cheeks','tearjoy').go();MT=Motes(26,2);scatter(20,-6,6,4,24,8)
    def ex(t,u):e=max(0,1-t/ti);k=ss(t/ti);G_(np.array((.36,.10,.85))+q0*np.array((.30,.24,.48))*(1+1.6*e),.012*e+1e-5);D_(t,vel=(.15,-.1,-.8));MT(t,[(.36,.1,.2,1.4),(-.45,-.05,.2,1.4)]);o.blow(t,(.02,.03,0),1.1);j.blow(t,(.02,.03,0),1.1);FX['pts']={}
    return show(c,[A,B],lambda t,u:(L3((-.15,-3.1,1.25),(.02,-2.6,1.22),ss(u))+hh(t,.5),(-.02,0,1.12),0,2.8),ex)
@shot(56)
def _():
    S=arena('eve',bnt=1);area((-7,-4,12),900,'#ffcf80',5,(0,3,1));c=camera(27,0);o=ghost(nohat(oldman8()));j=jg();p=mb();r_=rg();B=crowd(6);r=random.Random(5);E_=[];D_=Dust(2200,((-7,7),(-3,18),(0,9)),6,1.15,6);nkey(1.0,0,1.2,-4)
    for i,(x,y,a) in enumerate(crowdset(48,seed=3,y1=13,skip=lambda x,y:abs(x)<2.0 and y<2.8)):chair(i%8,(x,y,0),a);E_.append((r.choice(B).put((x,y,0),a),r.uniform(0,6)))
    AC_=[Act(o,x=.02,y=.35,yaw=-.05).K(-1,'hug','tearjoy',Lp=1.05,Rp=1.05,Lo=.30,Ro=.30,Le=.55,Re=.55,hp=.18).go(),Act(j,x=-.52,y=.12,yaw=pi/2+.35).K(-1,'hug','peace',hy=-.35,hr=.10,lean=.10).go(),Act(p,x=.56,y=.12,yaw=-pi/2-.35).K(-1,'hug','peace',hy=.35,hr=-.10,lean=.10).go(),Act(r_,x=1.75,y=.7,yaw=-.7).K(-1,'cheeks','tearjoy').go()]
    def ex(t,u):
        for e,f in E_:e.rotation_euler=(.03*math.sin(t*4+f),.05*math.sin(t*5+f),e.rotation_euler.z)
        for a in(o,j,p):a.root.rotation_euler.y=.035*math.sin(t*2.4)
        D_(t,vel=(.12,-.05,-.7));FX['pts']={}
    return show(c,AC_,lambda t,u:(L3((-.5,-3.2,1.25),(.35,-4.5,1.75),ss(u))+hh(t,.6),L3((0,.2,1.05),(0,1.2,1.25),ss(u)),0),ex)
# ------------------------------------------------------------------ the chairs go
@shot(57)
def _():
    S=arena('eve',bnt=1);area((-7,-4,12),700,'#ffcf80',5,(0,3,1));c=camera(23,0);p=mb();nkey(.8,0,1.2,-4);B=crowd(6);r=random.Random(5);O=[];T0=[];E_=[]
    L_=crowdset(66,seed=3,y1=17,skip=lambda x,y:abs(x)<1.0 and y<1.2)
    for i,(x,y,a) in enumerate(L_):
        o=chair(i%8,(x,y,0),a);t0=.12+1.35*(1-min(1,y/17))+r.uniform(-.12,.12);O.append(o);T0.append(t0);E_.append((r.choice(B).put((x,y,0),a),t0,r.uniform(0,6)))
    CG=ChairsGone(O,T0,220,2,.026,8);A=Act(p,x=0,y=-.2,yaw=pi-.1).K(-1,'rest','shock',hy=.2).K(1.0,'rest','shock',hy=-.35).go()
    def ex(t,u):
        CG(t)
        for e,t0,f in E_:q=ss((t-t0)/.35);e.location.z=-.42*q;e.rotation_euler=(.03*math.sin(t*4+f)-.10*q,.04*math.sin(t*5+f),e.rotation_euler.z)
        p.blow(t,(.02,0,.02),1.3);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((.9,-4.4,4.9),(.3,-4.0,3.4),ss(u))+hh(t),L3((0,6,.6),(0,4.5,.8),ss(u)),0),ex)
@shot(58)
def _():
    S=arena('eve',bnt=0);area((-7,-4,12),520,'#ffcf80',5,(0,3,1));c=camera(31,2.4);p=mb();j=jg();o=ghost(nohat(oldman8()));nkey(.95,0,1.1,-3.3);CC_=[chair(3,(0,0,0),0),chair(1,(-1.05,.35,0),.25),chair(5,(1.05,.35,0),-.25)];TV=[3.55,2.35,2.80];CG=ChairsGone(CC_,TV,900,3,.0075);D_=Dust(500,((-4,4),(-2,12),(0,6)),6,.8,6);G_=Glit(700,6);g=np.random.default_rng(5);r1=g.random((700,4));LL=light('POINT',(0,-1,1.2),0,'#ffc040',.5)
    A=Act(p,x=0,y=-.02,z=sitz(p)).K(-1,'rest','worry',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,hy=-.4).K(.8,'rest','worry',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,hy=.4).K(1.7,'rest','shock',**SIT,Lp=.55,Le=.35,Rp=1.15,Re=1.05,Ro=-.05,Rf=.05,hp=.25,gy=-1,mo=0).K(3.0,'rest','dead4',**SIT,Lp=.55,Le=.35,Rp=1.0,Re=1.0,Ro=-.05,Rf=.1,hp=.0).go()
    B=Act(j,x=-1.05,y=.33,z=sitz(j),yaw=.25).K(-1,'rest','worry',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,hy=.4).K(2.2,'rest','shock',**SIT,Lp=.9,Rp=.9,Lo=.3,Ro=.3,Le=.3,Re=.3,hp=.2,gy=-1).go(lambda t,q:dict(z=sitz(j)-.34*ss((t-TV[1])/.28)))
    C_=Act(o,x=1.05,y=.33,z=sitz(o),yaw=-.25).K(-1,'rest','worry',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,hy=-.4).K(2.65,'rest','shock',**SIT,Lp=.9,Rp=.9,Lo=.3,Ro=.3,Le=.3,Re=.3,hp=.2,gy=-1).go(lambda t,q:dict(z=sitz(o)-.34*ss((t-TV[2])/.28)))
    def ex(t,u):
        CG(t,(.8,.2,1.3));D_(t,vel=(.1,0,.4));bpy.context.view_layer.update();h=np.array(onhand(p,1,(0,-.02,-.08)));e=(t*.9+r1[:,0])%1;k=ss((t-1.5)/1.2);P_=h+np.stack([(r1[:,1]-.5)*.18+.25*e*(r1[:,3]-.2),(r1[:,2]-.5)*.14,.9*e**1.2-.03],1);G_(P_,.0052*k*(1-e)*(.5+r1[:,3]));LL.data.energy=16*k;p.blow(t,(.02,.03,.02*k),1.2);FX['pts']={}
    return show(c,[A,B,C_],lambda t,u:(L3((.10,-4.6,1.25),(.0,-2.9,1.10),ss(u*1.15))+hh(t,.5),L3((0,.1,.92),(0,0,1.02),ss(u)),0,3.0),ex)
