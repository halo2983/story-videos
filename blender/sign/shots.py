from kit9 import *
SHOTS.clear()
def spr(t,f=2.2,z=3.0):return math.exp(-z*max(0,t))*math.cos(2*pi*f*max(0,t))*(t>0)
def frz(t,t0,d=.22):
    """how far the rain has fallen, how streaky it is: it brakes and hangs"""
    v=7.5
    if t<t0:return v*t,1.0
    e=t-t0;u=min(1,e/d);return v*t0+v*d*(u-u*u+u**3/3)+.02*e,(1-u)**1.4
def deepv():
    sp=speak(type('q',(),{})(),'deep').vis;return lambda t:sp(t)[0]
def far_it(y=52,x=.4,k=1.0):I=It(k);I((x,y,.05),0,0,tilt=.35);return I
def parked(n=6,y0=6,dy=7.5,seed=2,x=2.75):
    r=random.Random(seed);L=[]
    for i in range(n):q=-1 if i%2 else 1;o=dup(carmesh(CARC[(i*3+seed)%7]),(q*x,y0+dy*i+r.uniform(-1,1),.01),(0 if q<0 else pi)+r.uniform(-.06,.06));L.append(o)
    return L
def milk(y=-1.6,z=2.2,x=-1.4,e=26,c='#ffd8b0',look=(0,0,1.1)):return keyl(x,y,z,e,c,1.1,look)
@shot(0)
def _():
    S=street9();c=camera(26,2.2);p=milo8();SG=Paddle(p);ts=.98;tq=1.62;RA=Rain(2400,((-3.2,3.2),(-9,8),(0,5.5)),glass=0);F_=Family(5);sp=[light('SPOT',(0,0,0),300,'#fff0d0',.12,spot=.9) for _ in(0,1)];keyl(-1.6,2.4,2.4,24,'#ffd8b0',1.0,(0,0,1.1))
    A=Act(p,x=0,y=0,z=0,yaw=pi).K(-1,'point','dead4',Rp=.35,Re=.45,Ro=.10,Rf=1,hy=.3).K(ts-.42,Rp=.15,Re=.75,hy=0,hp=.05).K(ts,'point','dead4',Rp=1.28,Re=.30,Ro=.02,Rf=1,hp=-.03,lean=-.03).go()
    dst=lambda t:2.35+13.5*(1-seg(t,0,tq))**1.75
    def ex(t,u):
        S.t(t);SG(yaw=pi,pitch=.10*spr(t-ts,3.2,5),roll=.10*math.sin(min(pi,max(0,t-ts+.2)*9)));RA(*frz(t,9));F_(-1.0,-1.1,t,1,.36);p.blow(t,(.02*math.sin(t*5),-.06*math.exp(-abs(t-tq)*3)-.01,.02),2)
        for q,l in zip((-1,1),sp):l.data.energy=34*(dst(t)+.4)**2;l.location=(q*.85,dst(t)+.4,.95);l.rotation_euler=(V((0,0,1.0))-V(l.location)).to_track_quat('-Z','Y').to_euler()
        FX['pts']={'m':(0,0,1.2)};FX['th']=tq
    def cm(t,u):
        e=t-tq;d=dst(t)+.10*spr(e,2.6,5);z=1.02-.10*seg(t,ts,tq)*math.exp(-max(0,e)*5);return(V((-.10,d,z))+shake(t,0,.05,.6)*(t<tq)+hh(t,.6),(-.17,0,L3((1.0,0,0),(1.08,0,0),ss((t-ts)/.6)).x),.02*math.sin(t*9)*(t<tq))
    return show(c,[A],cm,ex)

@shot(1)
def _():
    S=street9(y0=-34);c=camera(24,2.4);p=milo8();SG=Paddle(p);tq=.30;RA=Rain(1700,((-4,4),(-3,8.5),(0,5.5)));A=Act(p,x=0,y=0,z=0,yaw=pi).K(-1,'point','dead4',Rp=1.28,Re=.30,Ro=.02,Rf=1).go();milk(1.9,2.2,1.2,30);L=[(dup(carmesh('#c8323a'),(0,0,0)),-2.15,1.15,0),(dup(carmesh('#2a6ab0'),(0,0,0)),2.15,1.35,.03),(dup(carmesh('#e0a82a'),(0,0,0)),0.0,.55,.06)]
    q=light('SPOT',(0,2.2,1.2),260,'#fff0d0',.2,look=(0,0,.9),spot=1.2)
    def ex(t,u):
        S.t(t);SG(yaw=pi);RA(*frz(t,9))
        for o,x,y,d in L:
            e=(t-tq-d);k=(1-seg(t,0,tq+d))**1.6;o.location=(x,y+2.55+(5.5 if x==0 else 0)-(5.5 if x==0 else 0)+9*k,.01);o.rotation_euler=(-.045*spr(e,2.4,4.5)-.05*(e<0),0,.03*x*spr(e,2,5))
        p.blow(t,(0,-.07*math.exp(-abs(t-tq)*4),.02),2)
    return show(c,[A],lambda t,u:(V((.55,8.9-.5*u,2.7))+hh(t)+shake(t,tq,.05,6),(0,.2,1.05),.02),ex)
@shot(2)
def _():
    S=street9();c=camera(30,2.2);p=milo8();SG=Paddle(p);g=gran8();I=far_it(50,1.6);RA=Rain(1900,((-3,3),(-3.6,8),(0,4.5)));tq=.34;milk(-2.6,2.2,-1.6,46)
    A=Act(p,x=.55,y=0,z=0,yaw=-pi/2+.95).K(-1,'point','dead4',Rp=1.75,Re=.25,Ro=.55,Rf=1).go();x=lambda t:-3.2+2.72*(1-(1-seg(t,0,tq))**1.4)
    B=Act(g,yaw=pi/2-.55).K(-1,'fists','yell',Rp=1.2,Re=1.1,Lp=-.9,Le=1.2,lean=.30).K(tq,'point','shock',Rp=1.5,Re=.4,Lp=-1.0,Le=.5,Ll=1.15,Lk=1.0,Rl=-.35,Rk=.1,lean=.10,hp=-.1).go(lambda t,q:dict(x=x(t),y=0,z=.01,run=1.1*(t<tq),ph=t*3.6))
    def ex(t,u):S.t(t);SG(yaw=-pi/2+.95,roll=-.05);RA(*frz(t,9));e=t-tq;g.blow(t,(0,-.20*spr(e,1.8,4)*(e>0)+.10*(e<0),.02),2);p.blow(t,(.05*math.exp(-abs(e)*4),0,.01),1.5)
    return show(c,[A,B],lambda t,u:(V((.05,-3.7+.25*u,1.02))+hh(t),(.02,0,.98),0,3.6),ex)
@shot(3)
def _():
    S=street9();c=camera(22,2.0);p=milo8();SG=Paddle(p);t0=w('rain')+.12;RA=Rain(3400,((-2.4,2.4),(-2.9,6),(0,4.2)),seed=4,big=1.5,glass=1);milk(-2.2,1.4,-1.2,24);light('POINT',(1.4,.9,2.2),26,'#6ab8ff',.2)
    A=Act(p,x=0,y=0,z=0,yaw=.0).K(-1,'point','dead4',Rp=.35,Re=.5,Rf=1,hp=.05).K(t0-.24,'point','dead4',Rp=2.75,Re=.12,Ro=.06,Rf=1,hp=-.30).K(t0+.75,hp=-.12,hy=-.35,gx=-.7).go()
    def ex(t,u):f_,k=frz(t,t0,.26);S.t(min(t,t0+.12));SG(yaw=0,pitch=-.12+.10*spr(t-t0,3,5));RA(f_,k,near=.55);p.blow(t,(.02,.03,.03*math.exp(-abs(t-t0)*4)),1.0 if t<t0 else .3)
    return show(c,[A],lambda t,u:(V((.55-1.15*ss((t-t0)/1.5),-2.45-.15*u,.62))+hh(t,.5),(.10,0,1.38),0,2.35),ex)
@shot(4)
def _():
    S=street9(y0=-20,y1=70);c=camera(40,1.5);p=speak(milo8(),'M');SG=Paddle(p);RA=Rain(1300,((-1.6,1.6),(-2,6),(.2,3)));milk(-1.6,1.9,-1.1,17,look=(0,0,1.3));light('POINT',(1.1,.7,1.8),16,'#6ab8ff',.2)
    A=Act(p,x=-.20,y=0,z=0,yaw=.10).K(-1,'point','dead4',Rp=1.15,Re=1.05,Ro=.16,Rf=1,hp=-.02).K(.35,hr=.08).go()
    def ex(t,u):S.t(t);SG(yaw=.05,roll=.10);RA(t*7.5,1.0);p.blow(t,(.02,.02,.01),1.5)
    return show(c,[A],lambda t,u:(V((.08,-2.75+.2*u,1.28))+hh(t,.5),(.08,0,1.36),0,2.7),ex)
@shot(5)
def _():
    S=street9();c=camera(24,2.6);p=milo8();SG=Paddle(p);F_=Family(6);RA=Rain(1900,((-3,3),(-1.9,8),(0,4.5)));I=far_it(56,-1.2);milk(-1.9,1.7,-1.6,30,look=(0,.4,.6))
    A=Act(p,x=.42,y=1.25,z=0,yaw=-.2).K(-1,'point','dead4',Rp=1.25,Re=.35,Ro=.25,Rf=1,hp=.22,hy=-.2).K(.8,hy=.25).go()
    def ex(t,u):S.t(t);SG(yaw=-.2);RA(t*7.5,1.0);F_(.35,0,t,1,.62,lag=.10+.18*math.sin(t*3))
    return show(c,[A],lambda t,u:(V((-.35+.35*u,-1.95,.30))+hh(t,.6),(-.05+.25*u,.5,.70),0,2.3),ex)
@shot(6)
def _():
    S=street9(y1=74);c=camera(38,1.5);p=milo8();SG=Paddle(p);RA=Rain(1200,((-1.6,1.6),(-1.5,7),(.2,3)));tn=w('never');milk(-1.7,1.7,-1.1,9,'#ffd0a0',look=(0,0,1.3));lg=light('POINT',(.42,.30,1.42),0,'#4aff9a',.12);sw=lambda t:ss((t-tn+.05)/.75)*(1-ss((t-tn-.95)/.10))
    A=Act(p,x=-.12,y=0,z=0,yaw=.12).K(-1,'point','dead4',Rp=1.25,Re=1.0,Ro=.12,Rf=1,hp=.10).K(1.0,hp=.02,hy=.10,gx=.5).K(tn,hy=.42,gx=.95,eyes='dot').K(tn+.98,hy=.0,gx=0,eyes='tired',hp=.08).go()
    def ex(t,u):q=sw(t);S.t(t);SG(yaw=.05,roll=.06,turn=1.25*q,back=.4*q,off=(0,-.02,0));RA(t*7.5,1);lg.data.energy=26*q*(.8+.2*math.sin(t*31));S.dark(99,flick=1-.75*q*(math.sin(t*41)>-.3));p.blow(t,(.02,.03,.01),1.2)
    return show(c,[A],lambda t,u:(V((.10,-2.55+.75*ss(u),1.22))+hh(t,.5),(.08,0,1.36),.05*ss(u),2.5-.75*ss(u)),ex)
@shot(7)
def _():
    S=street9(y1=74);c=camera(20,2.4);p=milo8();SG=Paddle(p);TH_=[.34,.98,1.60];P_=parked(6,8);RA=Rain(1900,((-3,3),(-1.4,9),(0,4.5)));milk(-1.6,1.4,-1.4,14,look=(.3,0,.5))
    A=Act(p,x=.50,y=.35,z=0,yaw=pi+.12).K(-1,'point','flat',Rp=.45,Re=.4,Ro=.12,Rf=1).go()
    def ex(t,u):
        last=max([a for a in TH_ if a<=t] or [-9]);e=t-last;am=1.6*math.exp(-e*2.2)*(1+.4*TH_.index(last) if last>0 else 0);S.t(t,((-.6,.3),.15+3.2*e,am));SG(yaw=pi+.1);RA(t*7.5,1);j=.05*math.sin(min(pi,e*11))*(e<.30);S.dark(74 if t<1.60 else 50)
        for i,o in enumerate(P_):o.location.z=.01+j*1.6;o.rotation_euler.x=.02*math.sin(e*20+i)*math.exp(-e*4)
        A.p.root.location.z+=j*.4
    return show(c,[A],lambda t,u:(V((-.30,-1.45+.1*u,.20))+hh(t,.5)+sum((shake(t,a,.018,8) for a in TH_),V((0,0,0))),(.05,4,.80+.35*ss(u)),0,2.3),ex)
@shot(8)
def _():
    S=type('S',(),{})();dusk(k=.50,fill=0,front=0,stars=.9,sun=(0,1,-1),c=('#050a24','#142a5c','#5a86a8'),cl=('#5a7a98','#142040'),warm='#000000');light('SUN',(0,0,0),3.0,'#bcd8ff',.03,look=(.10,-.90,-.40));light('SUN',(0,0,0),.6,'#8a9cff',.4,look=(.3,.8,-.5));grade(hd=190,hs=30,hmax=.50,haze=(.12,.20,.34),bloom=.17,ev=1.05,sat=.96)
    c=camera(40);D=Beast(13);n=150;q=fbm(n,6,5,0,3);X,Y=np.meshgrid(np.linspace(-150,150,n),np.linspace(-60,210,n));rd=lambda x,y:6*np.sin(x*.03+1)*np.exp(-((y-70)/60)**2);Z=(q-.5)*7*np.clip(np.abs(Y-60)/26,0,1)+rd(X,Y)-26*np.clip((Y-84)/60,0,1);meshobj(np.stack([X,Y,Z],2).reshape(-1,3),gridfaces(n,n,closed=False,cap=False),mat('#070b0c',1,bump=.8,bs=2));Grass(26000,-34,34,8,64,h=(.4,1.1),c=('#1e2c24','#4a5c46'),hf=lambda x,y:rd(x,y),r=.018,wind=1.5);nov(ball(46,(18,330,66),glow('#f4f0da',1.7)));r=random.Random(4);PN=[(pine8(x,y,float(rd(x,y))-.3,s_,i),x) for i,(x,y,s_) in enumerate([(r.uniform(-60,60),r.uniform(66,96) if i%4 else r.uniform(36,48),r.uniform(.7,1.5)) for i in range(26)])]
    sp=[Splash(50,70+i,(.35,1.3),'#3a4440') for i in range(3)];I=It(2.1);I((-1.5,62,float(rd(-1.5,62))-.6),0,0,tilt=.0)
    def ex(t,u):
        x=-36+34*t;I((-1.5,62,float(rd(-1.5,62))-.6),0,t,tilt=.55*ss((t-1.95)/.35));I.hide(t<1.0);D((x,60,float(rd(x,60))),pi/2,t,run=1,ph=t*1.9,jaw=.15,lid=.1,z=.02)
        for i,s_ in enumerate(sp):e=(t+.21*i)%.63;t0=t-e;x0=-36+34*t0;s_(e,(x0-2,59,float(rd(x0,60))),7,9,14,1.5,(-6,0,0))
    return show(c,[],lambda t,u:(V((-4,-30+2*u,3.4))+hh(t,5)+V((0,0,.12*math.sin(t*24)))*math.exp(-((t-1.0)/.5)**2),(1.2,60,15.0),.0),ex)
@shot(9)
def _():
    S=street9(y1=88);c=camera(26,0);D=Beast(13);P_=parked(8,5,8);RA=Rain(2100,((-4,4),(-4,12),(0,8)));p=milo8();SG=Paddle(p);A=Act(p,x=.5,y=0,z=0,yaw=pi).K(-1,'point','flat',Rp=.5,Re=.4,Rf=1).go();yb=lambda t:112-27*t;l=light('POINT',(0,90,16),0,'#ff9a30',2)
    def ex(t,u):
        y=yb(t);D((0,y,0),0,t,run=.9,ph=t*1.45,jaw=.25,lid=.1,look=(0,-.6));S.t(t);SG(yaw=pi);RA(t*7.5,1,wind=.18);l.location=(0,y-16,13);l.data.energy=9000;S.dark(y-9);h=(t*2.9)%1
        for i,o in enumerate(P_):o.location.z=.01+.16*max(0,math.sin(h*pi*1.6))*min(1,.3+t*.4)*(.6+.4*(i%3))
    return show(c,[A],lambda t,u:(V((-.35,-3.6,1.05))+hh(t)+V((0,0,.035*math.sin(t*36)*u)),L3((.1,20,4.2),(.1,20,6.0),ss(t/.9)),.02,None),ex)
@shot(10)
def _():
    S=street9(y1=88);c=camera(24,2.2);D=Beast(13);L=[(baker8(),-1.5,0,2.7),(teacher8(),.5,.8,3.1),(folk8(1),1.55,-.6,2.9),(folk8(2),-.6,2.0,3.2),(folk8(4),1.9,2.4,3.3),(gran8(),-.35,-1.25,3.5)];A=[];RA=Rain(1600,((-3,3),(-12,6),(0,4.5)));v=5.2;kl=milk(-4,2.4,-1.8,70,look=(0,0,1))
    for i,(q,x,y,f_) in enumerate(L):A.append(Act(q,yaw=.05*(-1)**i).K(-1,'up' if i%2 else 'pyell',['yell','shock','yell','worry','yell','yell'][i],lean=.22).go(lambda t,z,x=x,y=y,f_=f_,i=i:dict(x=x,y=y-v*(1+.05*(i%3))*t,z=.01,run=1.15,ph=t*f_+i*.3)))
    def ex(t,u):S.t(t);RA(t*7.5,1,wind=.2);D((0,74-16*t,0),0,t,run=.9,ph=t*1.45+.3,jaw=.3);S.dark(60-14*t);kl.location=(-1.8,-4-v*t,2.4)
    return show(c,A,lambda t,u:(V((.1,-4.3-v*t*.96,.95))+hh(t,3)+V((0,0,.03*math.sin(t*31))),(.1,2-v*t,1.75),.03*math.sin(t*9),4.0),ex)
@shot(11)
def _():
    S=street9(y0=-60,y1=60);c=camera(30,2.0);p=milo8();SG=Paddle(p);F_=Family(5,1.0,1);tf=1.05;RA=Rain(1900,((-3,3),(-7,1.7),(0,4.5)));milk(1.5,1.5,1.5,22,'#ffb070',look=(0,-.5,.8));l=light('POINT',(0,5,4),60,'#ff8a30',.6)
    A=Act(p,x=.38,y=-.95,z=0,yaw=pi).K(-1,'point','flat',Rp=.45,Re=.75,Ro=.75,Rf=1,hp=-.12).K(.70,hp=.42,hy=.30,gy=-.6).go()
    def ex(t,u):
        S.t(t);SG(yaw=pi);RA(t*7.5,1,wind=-.2);X=.25-.42*t;F_.m((X-.62,0,0),-pi/2,t)
        for i,d in enumerate(F_.b):
            lst=i==4;xx=X+.40*i-.10 if not lst else max(X+.40*4-.10,.62-.0*t)+(0 if t<tf+.6 else 0);d((xx,.03*math.sin(i*2.3),0),-pi/2+(.9*ss((t-tf)/.3) if lst else 0),t,walk=1 if not lst or t<tf else 0,fr=5.6,hx=-.25*ss((t-tf)/.3)*lst,flap=.35*lst*(t>tf+.45),q_=lst*(t>tf+.45)*max(0,math.sin((t-tf-.45)*16)))
        l.data.energy=40+30*math.sin(t*13);p.blow(t,(.02,-.05-.02*math.sin(t*9),.02),2.5)
    return show(c,[A],lambda t,u:(V((.18,1.95-.1*u,.36))+hh(t,.7),L3((.0,-.6,.78),(.20,-.5,.62),ss((t-.9)/.5)),0,1.95),ex)
@shot(12)
def _():
    S=street9(y0=-70,y1=120,lamps=((-1,-20),(1,-6),(-1,8),(1,22),(-1,36),(1,50)),e=260);c=camera(18,0);D=Beast(13);r=random.Random(7);P_=[(o,o.location.copy(),r.uniform(-3,3),r.uniform(5,9),r.uniform(-1,1)) for o in parked(14,-34,6.2,3,2.6)];RA=Rain(1500,((-5,5),(-9,9),(0,8)));yb=lambda t:58-27*t;sp=[Splash(70,20+i,(.10,.42)) for i in range(4)];l=light('POINT',(0,0,0),1900,'#ff9a3a',1.5);k2=light('AREA',(0,0,0),5200,'#a8d0ff',6)
    def ex(t,u):
        y=yb(t);D((0,y,0),0,t,run=1.1,ph=t*1.75,jaw=.35+.15*math.sin(t*11),lid=0,look=(0,-.8),z=.0);S.t(t,((0,y-6),2+7*((t*3.5)%1),1.2));RA.b=np.array(((-5,5),(y-32,y-12),(0,9)));RA(t*7.5,1,wind=.3);S.dark(y-7);l.location=(0,y-16.5,12);k2.location=(-5,y-26,3);k2.rotation_euler=(V((0,y-8,9))-V(k2.location)).to_track_quat('-Z','Y').to_euler()
        for o,p0,sx,vz,rx in P_:
            e=(p0.y+6-y)/27;e=t-(58-p0.y-6)/27
            if e<=0:o.location=p0+V((0,0,.25*max(0,math.sin(t*22))*math.exp(e*4)));o.rotation_euler=(0,0,o.rotation_euler.z)
            else:o.location=p0+V((sx*e*(1.2),-9*e,vz*e*1.5-9*e*e));o.rotation_euler=(rx*5*e,sx*1.8*e,p0.x*e);o.location.z=max(.3,o.location.z)
        for i,s_ in enumerate(sp):e=(t+i*.143)%.571;t0=t-e;s_(e,((-1)**i*2.6,yb(t0)-5,0),6,11,13,.8,(0,-8,0))
    def cm(t,u):y=yb(t);d=29-9*ss(u);return(V((1.6*math.sin(t*1.7),y-d,1.0+.5*u))+V((.06*math.sin(t*39),0,.08*math.sin(t*31)))*(1+u)+hh(t,3),(0,y-7,7.6-1.2*u),.05*math.sin(t*3.1))
    return show(c,[],cm,ex)
@shot(13)
def _():
    S=street9(y0=-60,y1=20);c=camera(50,1.5);p=speak(milo8(),'M');SG=Paddle(p);RA=Rain(1500,((-1.6,1.6),(-6,1.4),(.2,3)));l=light('POINT',(.2,3.2,3.0),50,'#ff8a28',.4);milk(1.5,1.7,1.1,10,look=(0,0,1.3))
    A=Act(p,x=0,y=0,z=0,yaw=pi).K(-1,'point','dead4',Rp=.15,Re=.35,Ro=.70,Rf=1,hp=-.22,talk=1).go()
    def ex(t,u):S.t(t);SG(yaw=pi,roll=.80,off=(0,-.05,-.12));RA(t*7.5,1,wind=-.35);l.data.energy=40+150*u;p.blow(t,(.03*math.sin(t*17),.10+.03*math.sin(t*23),.05),3)
    return show(c,[A],lambda t,u:(V((-.05,2.05-.2*u,1.12))+hh(t,.5)+V((0,0,.012*math.sin(t*45))),(0,0,1.30),0,1.85-.2*u),ex)
@shot(14)
def _():
    S=street9(y0=-40,y1=80);c=camera(19,0);D=Beast(13);p=milo8();SG=Paddle(p);tq=.70;F_=Family(5,1,1);RA=Rain(3000,((-5.2,5.2),(-4.5,14),(0,9)),big=1.5);P_=parked(4,12,6,5);sp=[Splash(130,40+i,(.08,.36)) for i in range(2)];Y0=15.05;yb=lambda t:Y0+34*(1-seg(t,0,tq))**1.8;light('AREA',(-5.2,-3,5.5),900,'#ffd0a0',3,look=(0,2,2.2));l=light('POINT',(.3,2.4,3.0),0,'#ff9a30',.6);light('AREA',(5,4,8),900,'#9ac8ff',4,look=(0,6,4))
    A=Act(p,x=0,y=0,z=0,yaw=pi).K(-1,'point','dead4',Rp=.9,Re=.5,Rf=1).K(.12,'point','dead4',Rp=1.42,Re=.10,Ro=.0,Rf=1,Lf=.8,lean=-.02).go(lambda t,q:dict(lean=q['lean']-.10*math.exp(-abs(t-tq)*7)))
    def ex(t,u):
        y=yb(t);e=t-tq;b=ss((t-.12)/(tq-.10));D((0,y+.35*spr(e,2.0,4),0),0,t,run=.9*(1-ss((t-.05)/.3)),ph=t*1.7+.2,bow=b,jaw=.30*(1-.7*ss(e/.4)),lid=.05,look=(0,-.7),hx=.05*spr(e,2.4,4),fringe=.9*spr(e-.02,1.3,2.6)+.5*(e<0),squash=.10*math.exp(-abs(e)*8));S.t(min(t,tq+.2),((0,1),1+16*max(0,e),1.6*math.exp(-max(0,e)*2) if e>0 else 0));SG(yaw=pi,pitch=.06*spr(e,4,5));f_,k=frz(t,tq,.16);RA(f_,k,wind=.35*k+.05,push=((0,.9,1.5),1.2+9*min(1,max(0,e)*1.2),.55*math.exp(-max(0,e-.4)*0)*ss(e/.5)) if e>0 else None)
        l.data.energy=260;F_(-.9,-1.3,t,1,.35);p.blow(t,(0,-.28*math.exp(-abs(e-.06)*4)-.02,.05*math.exp(-abs(e)*4)),2)
        for i,s_ in enumerate(sp):s_(t-.16-.12*i,((-1)**i*2.6,yb(max(.16,t-.2))-9,0),4,10,13,.8,(0,-7,0))
    return show(c,[A],lambda t,u:(L3((-4.7,-4.6,1.0),(-4.0,-2.9,.95),ss((t-tq-.1)/1.6))+hh(t)+shake(t,tq,.14,3.5)+V((0,0,.05*math.sin(t*41)))*(t<tq),L3(L3((.8,9,4.6),(.55,3.0,3.0),ss(t/tq)),(.35,1.6,2.0),ss((t-tq-.1)/1.5)),.03),ex)
@shot(15)
def _():
    S=street9(y0=-30,y1=80);c=camera(22,0);D=Beast(13);p=milo8();SG=Paddle(p);v=deepv();RA=Rain(2200,((-4,4),(-3.6,11),(0,7)),big=1.5);sp=Splash(90,51,(.04,.13));light('AREA',(-4.8,-3.5,3.2),700,'#ffc890',2.6,look=(0,3,2.6));light('AREA',(4.5,-1,7),700,'#8ac0ff',3,look=(0,3,3));l=light('POINT',(0,3.0,1.4),50,'#ff5a30',.3)
    A=Act(p,x=.35,y=-.45,z=0,yaw=pi).K(-1,'point','dead4',Rp=1.42,Re=.10,Rf=1,Lf=.8,lean=-.02).go(lambda t,q:dict(lean=-.16*v(t),Rl=-.1*v(t)))
    def ex(t,u):j=v(t);D((0,16.0-.55*u-.35*j,0),.03*math.sin(t*7),t,bow=.93,jaw=.12+1.15*j,hx=-.30*j,lid=0,look=(.1,-.7),hr=.05*math.sin(t*9)*j,fringe=.35*j,ear=.5*j);S.t(0);SG(yaw=pi,pitch=.10*j+.03*math.sin(t*37)*j);RA(5.3,0,push=((0,1.6,1.8),2+4*j,.35*j));p.blow(t,(.03*math.sin(t*29)*j,-.30*j,.06*j),2.5);sp((t*1.4)%1.0,(0,2.2,1.6),2.2,2.2,7,.6,(0,-7,0));l.data.energy=80*j
    return show(c,[A],lambda t,u:(V((-.75,-3.7+.3*u,1.05))+hh(t)+V((.03*math.sin(t*43),0,.03*math.sin(t*51)))*v(t),(.02,2.5,2.55),-.03),ex)
@shot(16)
def _():
    S=street9(y0=-30,y1=70);c=camera(24,2.6);D=Beast(13);F_=Family(5,1.25,1);ts=.44;sp=Splash(230,61,(.05,.24));s2=Splash(120,62,(.02,.08));cr=Crown(4);milk(-3.4,2.4,-2.2,70,look=(0,0,.6));light('AREA',(4,-1,6),260,'#8ac0ff',2,look=(0,2,1));RA=Rain(1500,((-3,3),(-2.6,8),(0,4)),big=1.5)
    def ex(t,u):
        e=t-ts;q=ss(t/.26)*(1-seg(t,ts-.12,ts)**2);D((2.6,16.8,0),0,t,bow=.7,feet=[(-.02,.30*q),None,None,None],lid=0,jaw=.1);S.t(max(0,e),((0,2.2),.3+10*max(0,e),2.2*math.exp(-max(0,e)*2) if e>0 else 0));RA(5.3,0);lk=ss((t-.05)/.2);F_(.55,-.15,t,1,.05,walk=0 if t>.1 else 1,hx=-.55*lk*(e<.1),flap=.6*(e>.05),q_=(e>.05)*.8);sp(e,(0,2.0,0),4.5,7.5,13,.9,(0,-6,0));s2(e-.04,(0,1.2,0),3,5,12,.8,(0,-5.5,0));cr(e,(0,2.0,0),1.0,2.8,3.4,.8)
    return show(c,[],lambda t,u:(V((-.25,-3.1,.42))+hh(t)+shake(t,ts,.09,5),L3((.1,1.2,1.25),(.05,.4,.72),ss((t-ts+.1)/.25)),.02),ex)
@shot(17)
def _():
    S=street9(y0=-30,y1=60);c=camera(34,2.0);F_=Family(5,1.25,0);F_.m=duck9(1.4);dr=[Splash(26,80+i,(.012,.035)) for i in range(3)];milk(-2.4,1.3,-1.3,26,look=(0,0,.35));light('POINT',(1.2,.9,1.2),18,'#6ab8ff',.2);RA=Rain(1200,((-2,2),(-1.6,7),(0,3)),big=1.4);p=milo8();A=Act(p,x=1.05,y=.75,z=0,yaw=.2).K(-1,'rest','flat').go();r=random.Random(3);X=[-.72,-.36,.02,.36,.66]
    def ex(t,u):
        S.t(2+.3*t,((0,.2),.6+1.2*t,.5));RA(5.3,0);F_.m((-1.08,.42,0),.45,t,walk=0,hx=.28,hy=.1)
        for i,d in enumerate(F_.b):sh=(i==3)*(.55<t<.95);d((X[i],.03*(-1)**i,0),.12*(-1)**i-.05*i+.25*sh*math.sin(t*60),t,walk=0,hx=.30-.35*ss((t-.75-.08*i)/.25),hr_=.12*(-1)**i,q_=(i==4)*(t>1.05)*max(0,math.sin((t-1.05)*14)),flap=.15*sh)
        for i,s_ in enumerate(dr):s_((t+.2*i)%.6,(X[1+i],0,.42),.35,.35,5,.02)
    return show(c,[A],lambda t,u:(V((-.06,-3.35+.35*u,.52))+hh(t,.5),(-.08,0,.40),0,2.95),ex)
@shot(18)
def _():
    S=street9(y0=-60,y1=30);c=camera(28,2.4);p=speak(milo8(),'M');SG=Paddle(p);TH=w('polite',2)+.12;RA=Rain(3400,((-3.4,3.4),(-9,3.2),(0,5.5)),seed=9,big=1.6);l=light('POINT',(0,.9,1.4),0,'#c8ecff',.4);l2=light('POINT',(0,-1.0,.9),0,'#9ae4ff',.4);k1=milk(2.0,2.0,1.4,13,'#ff9a50',look=(0,0,1.3));sp=Splash(150,4,(.012,.040));F_=Family(5,1,1)
    A=Act(p,x=0,y=0,z=0,yaw=pi).K(-1,'point','dead4',Rp=.15,Re=.45,Ro=.75,Rf=1,hp=.20,eyes='shut',talk=1).K(.75,eyes='tired',hp=.12,talk=1).K(TH-.02,'point','angry',Rp=.95,Re=.9,Ro=.22,Rf=1,Lp=-.35,Lo=.45,Le=.3,Lf=.9,hp=-.04,lean=-.04,Ls=.08).go(lambda t,q:dict(z=.12*ss((t-TH)/.8)))
    def ex(t,u):
        e=t-TH;on=e>=0;a=ss((t-TH+1.0)/.9)*.30;p.pw=1 if on else a;S.t(t if on else 0,((0,0),.3+12*max(0,e)**.8,2.4*math.exp(-max(0,e)*.8) if on else 0));p.blow(t,(.02*math.sin(t*7),.03,(.10+.03*math.sin(t*11))*(1 if on else .15*a)),3 if on else 1);l.data.energy=(60+170*math.exp(-e*7)) if on else 10*a;l2.data.energy=(150+400*math.exp(-e*4)) if on else 0;SG(yaw=pi,roll=.12,pitch=.05*spr(e,3,4))
        RA(5.3-1.6*max(0,e)**1.2,0,push=((0,0,1.0),.6+4.2*(1-math.exp(-max(0,e)*3)),.75) if on else None);sp(e,(0,0,.1),2.6,4.6,3.0,.5);F_(.9,-1.9,t,-1,.0,walk=0,hx=-.2);S.dark(99,flick=1 if not on else .25+.35*(math.sin(t*47)>0)+.4*ss(e/1.2))
        FX['aura']=[(p,1.0 if on else a*.5)];FX['pts']={'hit':(0,0,.9),'eye':tuple(p.hc.matrix_world@V((0,-p.D/2,0)))};FX['th']=TH
    def cm(t,u):
        if t<TH:q=t/TH;return(V((-.03,2.55-.35*q,1.26))+hh(t,.5),(0,0,1.30),0,2.35-.35*q)
        e=t-TH;k=back(e/.55,.8);return(V((.45*k,2.2+1.75*k+.10*e,1.26-.78*k))+shake(t,TH,.12,3)+hh(t),(0,0,1.30+.12*k),.03*k,2.0+2.0*k)
    return show(c,[A],cm,ex)

def yaw_(a,b):d=V(b)-V(a);return math.atan2(d.x,-d.y)
@shot(19)
def _():
    S=street9(y0=-20,y1=90);c=camera(21,0);D=Beast(13);p=milo8();SG=Paddle(p);p.pw=1;th=.42;C=[(dup(carmesh(CARC[i]),(0,0,0)),x,y,d,(tx,ty,tz),r_) for i,(x,y,d,(tx,ty,tz),r_) in enumerate([(-2.6,11.5,0,(-3.2,-9,4.5),(5,2,3)),(-.6,12.2,.05,(-1.0,-7,7.0),(-4,3,2)),(1.5,11.6,.10,(1.2,-9,3.6),(6,-2,-3)),(2.9,12.6,.15,(3.4,-8,6.5),(3,5,1)),(.6,14.2,.12,(.2,-9,10),(-5,2,4)),(-2.4,14.6,.08,(-2.6,-8,9),(4,-4,2))])];light('AREA',(-5,1,7),3200,'#ffc080',4,look=(0,9,8));light('AREA',(5,2,16),2600,'#8ac0ff',4,look=(0,10,9));RA=Rain(1900,((-4,4),(-4,10),(0,8)));sp=Splash(160,91,(.08,.32));l=light('POINT',(0,.8,1.4),50,'#c8ecff',.3)
    A=Act(p,x=.2,y=0,z=0,yaw=pi).K(-1,'point','angry',Rp=.6,Re=.6,Rf=1,Lf=.8,Ls=.1).go()
    def ex(t,u):
        q=ss(t/.28);k=back(seg(t,th-.10,th+.22),1.2);D((0,23.5,0),0,t,bow=.55,hy=-.75*q+1.5*k,hr=.45*q-1.0*k,jaw=.25+.5*k,lid=0,nx=.1*q-.25*k,look=(0,-.5),fringe=.6*math.exp(-abs(t-th)*5),feet=[(-.05,0),(.05,0),None,None]);S.t(t,((0,12),1+18*max(0,t-th),2 if t>th else 0));SG(yaw=pi);RA(t*7.5,1);sp(t-th,(0,11,0),7,9,13,3,(0,-9,0));p.blow(t,(.02,-.08-.12*seg(t,th,th+.3),.05),3)
        for i,(o,x,y,d,P1,r_) in enumerate(C):
            e=max(0,t-th-d*.8)/1.0;v=(V(P1)-V((x,y,0)))/.95;o.location=V((x,y,.01))+V((v.x*e,v.y*e,(v.z+7)*e-7*e*e/.95 if e>0 else 0));o.rotation_euler=(r_[0]*e*1.1,r_[1]*e*1.1,(i%2)*.4+r_[2]*e)
        FX['aura']=[(p,.8)];FX['pts']={'hit':(0,11,2)};FX['th']=th
    return show(c,[A],lambda t,u:(V((-.55,-4.1+.4*u,.95))+hh(t)+shake(t,th,.14,3.5),L3((.1,10,5.6),(.1,10,6.8),ss(t/.8)),.03),ex)
FRZ=[(-1.55,1.35,2.55,(.35,-.5,.5),0),(1.85,.9,1.35,(-.5,.35,-.6),1),(.35,-1.3,3.75,(.9,.3,1.4),2),(1.9,-3.2,3.6,(.3,.9,.2),3),(-2.1,-2.4,1.5,(-.3,-.5,2.6),4),(-.7,-6.5,4.6,(1.2,.3,.8),5)]
@shot(20)
def _():
    S=street9(y0=-70,y1=14);c=camera(22,2.6);p=milo8();p.pw=1;SG=Paddle(p);tq=.40;C=[dup(carmesh(CARC[j]),(0,0,0)) for *_,j in FRZ];RA=Rain(3000,((-3.6,3.6),(-9,4.2),(0,7)),seed=12,big=1.6);l=light('POINT',(.3,1.2,1.6),60,'#c8ecff',.3);milk(-1.8,2.6,-1.2,26,look=(0,0,1.2));light('AREA',(4,3,6),500,'#8ac0ff',2,look=(0,0,2));sh=[Splash(24,100+i,(.02,.07)) for i in range(2)]
    A=Act(p,x=0,y=0,z=0,yaw=pi).K(-1,'point','angry',Rp=.6,Re=.6,Ro=.2,Rf=1,Lf=.9).K(tq-.16,'point','angry',Rp=2.05,Re=.05,Ro=.25,Rf=1,Lf=.9,Lp=-.4,Lo=.5,lean=-.05,Ls=.14,hp=-.05).K(tq+.55,'point','flat',hy=.35,gx=.7,hp=-.18).go()
    def ex(t,u):
        f_,k=frz(t,tq,.18);RA(f_,k,wind=.2*k);S.t(min(t,tq+.1),((0,0),1+14*max(0,t-tq),1.8*math.exp(-max(0,t-tq)*2) if t>tq else 0));SG(yaw=pi,pitch=.12*spr(t-tq,4,5));p.blow(t,(.03,-.10*math.exp(-abs(t-tq)*4),.10),3)
        for (x,y,z,r_,j),o in zip(FRZ,C):
            q=1-seg(t,-.10*(j%3),tq+.02*(j%2));b=.05*spr(t-tq,3+.4*j,4);o.location=V((x+(-1)**j*.8*q,y+11*q,z+2.6*q-1.5*q*q));o.rotation_euler=(r_[0]+3.2*q+b,r_[1]-2.4*q,r_[2]+2.0*q-b)
        for i,s_ in enumerate(sh):e=t-tq;s_(.05+.05*seg(e,0,.3) if e>0 else -1,((-1.4,1.6)[i],1.6,2.2),6,3,2,.6)
        FX['aura']=[(p,1.0)];FX['pts']={'hit':(0,.5,1.7)};FX['th']=tq
    return show(c,[A],lambda t,u:(L3((-.30,4.5,.95),(.35,3.9,.75),ss((t-tq)/1.2))+hh(t)+shake(t,tq,.09,4),(.02,0,1.75),-.04,None),ex)
STAIR=[(1.25*(-1)**j*(1 if j<7 else .3),1.1+1.05*j,.10+1.52*j) for j in range(8)]
@shot(21)
def _():
    S=street9(y0=-40,y1=90);c=camera(20,0);D=Beast(13);p=milo8();p.pw=1;SG=Paddle(p);C=[dup(carmesh(CARC[(j*2+1)%7]),(0,0,0)) for j in range(8)];RA=Rain(4200,((-5,5),(-5,13),(0,17)),seed=15,big=2.0);l=light('POINT',(0,0,0),70,'#c8ecff',.3);light('AREA',(-5,-3,9),1700,'#ffc890',4,look=(0,10,11));light('AREA',(5,-2,18),1700,'#8ac0ff',4,look=(0,10,9));T=[.26+.33*j for j in range(8)];TL=[0]+T+[3.12];PT=[V((0,-1.3,0))]+[V((x,y-.05,z+1.50)) for x,y,z in STAIR]+[V((.1,9.0,16.6))]
    def at(t):
        i=max(0,min(8,sum(t>=x for x in TL)-1));a,b=TL[i],TL[i+1];q=min(1,max(0,(t-a)/(b-a)));h=(.55 if i<8 else 1.2);hold=.16;u=ss(max(0,(q-hold)/(1-hold)))*.35+max(0,(q-hold)/(1-hold))*.65;P=L3(PT[i],PT[i+1],u);P.z+=h*4*u*(1-u);return P,i,q
    A=Act(p).K(-1,'point','angry',Rp=-.6,Re=.4,Ro=.5,Rf=1,Lp=.8,Le=.8,Lf=.9,lean=.35).go(lambda t,z:(lambda P,i,q:dict(x=P.x,y=P.y,z=P.z,yaw=yaw_(PT[i],PT[i+1]) if i<8 else pi,Ll=(1.15 if i%2 else -.55)*math.sin(q*pi)+.35*(q<.18),Rl=(-.55 if i%2 else 1.15)*math.sin(q*pi)+.35*(q<.18),Lk=(1.1 if i%2 else .5)*math.sin(q*pi)+.6*(q<.18),Rk=(.5 if i%2 else 1.1)*math.sin(q*pi)+.6*(q<.18),lean=.30+.18*(q<.2),Rp=-.7+(3.3*ss((t-2.72)/.2) if t>2.7 else .3*math.sin(t*9)),Lp=.9+.7*math.sin(q*pi)))(*at(t)))
    def ex(t,u):
        P,i,q=at(t);D((0,26,0),.02,t*.3,jaw=.55+.06*math.sin(t*3),lid=.0,look=(.1,-.8+1.2*u),hx=.10-.10*u,nx=.16-.16*u,fringe=.25);S.t(0);RA(5.3-.05*t,0,push=(tuple(P+V((0,0,.6))),1.1,.8));SG(yaw=pi,pitch=-.7+.4*math.sin(t*9)*.3,roll=.3,em=.55);p.blow(t,(.02*math.sin(t*9),.12,-.05),3.5);l.location=P+V((-.9,-1.2,1.7))
        for j,o in enumerate(C):x,y,z=STAIR[j];e=t-T[j];o.location=(x,y,z-.28*max(0,math.sin(min(pi,e*6.5)))*(e>0)*math.exp(-e*1.5)-(0 if e<1.3 else 0));o.rotation_euler=(.10*(-1)**j+.10*spr(e,1.6,3),.12*(-1)**j-.16*spr(e,1.4,2.5)*(-1)**j,.35*j+1.1*(-1)**j)
        FX['aura']=[(p,.9)];FX['pts']={'m':tuple(P+V((0,0,.7))),'sg':tuple(SG.tip())};FX['speed']=1
    def cm(t,u):
        P=at(t)[0];Q=(at(max(0,t-.12))[0]+at(t)[0]+at(min(3.1,t+.12))[0])/3;k=ss(t/3.0);o=crom([(-2.0,-4.6,.5),(-3.9,-3.0,1.6),(-3.6,-3.6,2.4),(2.2,-4.9,-.2),(2.6,-4.8,-2.0)],60)[min(59,int(k*59))];tg=Q+V((0,L3((1.2,0,0),(3.2,0,0),k).x,L3((.9,0,0),(1.0,0,0),k).x));cp=Q+V(tuple(o));cp.x=max(-5.0,min(5.0,cp.x));cp.z=max(.4,cp.z);return(cp+hh(t,2),tg,.10*math.sin(t*2.2))
    return show(c,[A],cm,ex)
def nosetop(D):return D.P((0,-.285,.088))
@shot(22)
def _():
    S=street9(y0=-40,y1=70);c=camera(24,0);D=Beast(13);p=speak(milo8(),'M');p.pw=1;SG=Paddle(p);tt=1.66;RA=Rain(3600,((-5,4),(-8,7),(9.5,20)),seed=17,big=2.0);l=light('POINT',(-1.2,-2.2,15.0),80,'#c8ecff',.4);light('AREA',(-5,-6,12),1200,'#ffc890',3,look=(0,1,13.5));light('AREA',(4,-3,20),1300,'#8ac0ff',4,look=(0,1,14));wd=lambda t:seg(t,.0,tt-.18)
    A=Act(p,yaw=pi).K(-1,'up','flat',Rp=2.7,Re=.8,Ro=.10,Rf=1,Lp=1.0,Lo=.5,Le=.4,Lf=.8,lean=-.22,Ll=.8,Lk=1.2,Rl=-.35,Rk=.9,talk=1).K(tt-.22,Rp=3.0,Re=1.0,lean=-.34).K(tt-.06,'point','yell',Rp=1.25,Re=.0,Ro=-.05,Rf=1,Lp=-.6,Lo=.5,lean=.42,Ll=.3,Lk=.9,Rl=-.7,Rk=.5).K(tt+.5,'point','flat',Rp=1.3,Re=.2,lean=.1).go(lambda t,q:dict(x=-.25*(1-wd(t)),y=-3.1+.95*ss(wd(t))+1.02*seg(t,tt-.18,tt)-.35*ss((t-tt)/.6),z=12.75+.55*math.sin(min(1,wd(t))*pi*.62)-.42*seg(t,tt-.18,tt)-.10*ss((t-tt)/.7)))
    def ex(t,u):
        e=t-tt;D((0,15.72+.55*spr(e,1.5,3)*(e>0)*0+.35*ss(e/.12)*math.exp(-max(0,e)*2),0),0,t*.25,jaw=.55-.35*ss(e/.2)+.03*math.sin(t*4),lid=0,look=(-.35*(1-wd(t)),-.1),hx=-.16*ss(e/.10)*math.exp(-max(0,e)*2.2),fringe=.9*ss(e/.08)*math.exp(-max(0,e)*1.6),ear=.8*ss(e/.1),squash=.03*ss(e/.1)*math.exp(-max(0,e)*3));S.t(0);SG(yaw=pi,pitch=L3((-.55,0,0),(1.20,0,0),seg(t,tt-.20,tt)).x-.35*ss(e/.4),em=.55+1.2*math.exp(-abs(e)*6));RA(5.3-.02*t,0,push=((0,-.3,13.6),1.2+11*max(0,e)**.8,.8*math.exp(-max(0,e)*.6)) if e>0 else ((float(A.q['x']) if hasattr(A,'q') else 0,-2.4,13.4),1.0,.8));p.blow(t,(.02,.05+.10*(e>0)*math.exp(-max(0,e)*2),.06),2.5);l.data.energy=80+300*math.exp(-abs(e)*7)
        FX['aura']=[(p,1.0)];FX['pts']={'hit':(0,-.05,13.55)};FX['th']=tt
    def cm(t,u):
        e=t-tt;k=ss((t-tt+.25)/.25);return(L3(L3((-4.9,-4.1,13.1),(-4.2,-3.4,13.4),ss(t/(tt-.2))),(-5.0,-4.8,14.2),back(seg(e,0,.45),.9))+hh(t)+shake(t,tt,.22,3),L3((-.1,-1.75,13.85),(.0,-.55,13.85),ss(t/tt)**1.5),-.05+.08*k)
    return show(c,[A],cm,ex)
@shot(23)
def _():
    S=street9(y0=-20,y1=80);c=camera(27,0);D=Beast(13);p=milo8();SG=Paddle(p);tq=.55;RA=Rain(2000,((-5,5),(-5,5),(10,20)),seed=19,big=2.0);light('AREA',(-4.5,-5,13.5),900,'#ffc890',3,look=(0,2,14.5));light('AREA',(4.5,-3,19),900,'#8ac0ff',3,look=(0,2,14.5));N_=V((0,0,0))
    A=Act(p,yaw=pi).K(-1,'point','flat',Rp=.4,Re=.4,Rf=1).go(lambda t,q:dict(x=NT[0],y=NT[1],z=NT[2]))
    def pose_(t):on=t<tq and not(.30<t<.36 or .43<t<.50);D.mood(on,.72);D((0,15.7,0),0,t*.4,jaw=.20*(1-ss((t-tq)/.3)),lid=(.0 if t<1.02 else .95*math.sin(min(pi,(t-1.02)/.20*pi))),look=(0,.25),fringe=.30,ear=-.3*ss((t-tq)/.4))
    pose_(0);bpy.context.view_layer.update();NT=tuple(nosetop(D))
    def ex(t,u):pose_(t);S.t(0);SG(yaw=pi);RA(5.3,0);p.pw=.6*(1-ss((t-tq)/.4))
    return show(c,[A],lambda t,u:(V((.9,-5.6+.5*u,16.3))+hh(t),(.0,2.6,15.25),.0),ex)
@shot(24)
def _():
    S=street9(y0=-90,y1=12);c=camera(34,1.6);D=Beast(13);p=speak(milo8(),'M');SG=Paddle(p);RA=Rain(1800,((-3,3),(-14,2.5),(12,20)),seed=21,big=1.8);D.mood(0);D((0,15.7,0),0,0,lid=0);bpy.context.view_layer.update();NT=tuple(nosetop(D));milk(NT[0]+.6,NT[1]+2.3,NT[2]+2.4,30,look=(NT[0],NT[1],NT[2]+1.1));light('POINT',(NT[0]+1.0,NT[1]-1.4,NT[2]+1.8),30,'#8ad8ff',.2)
    A=Act(p,x=NT[0],y=NT[1],z=NT[2],yaw=math.atan2(2.3,-1.5)).K(-1,'point','dead4',Rp=.15,Re=.4,Ro=.45,Rf=1,talk=1,hp=-.04).K(.9,hr=.14,talk=1).go()
    def ex(t,u):D((0,15.7,0),0,t*.4,lid=0,fringe=.12);S.t(0);SG(yaw=math.atan2(2.3,-1.5),roll=-.2);RA(5.3-.12*t,0);p.blow(t,(.03,.02,.01),1.5);p.pw=0
    return show(c,[A],lambda t,u:(V((NT[0]+2.35-.15*u,NT[1]+1.35,NT[2]+1.02))+hh(t,.6),(NT[0],NT[1],NT[2]+1.0),0,2.6),ex)
@shot(25)
def _():
    S=street9(y0=-10,y1=90);c=camera(26,0);D=Beast(13);p=milo8();SG=Paddle(p);v=deepv();RA=Rain(1700,((-5,5),(-5,5),(10,20)),seed=23,big=1.6);light('AREA',(-4.5,-5,13.5),620,'#ffc890',3,look=(0,2,14.5));light('AREA',(4.5,-3,19),620,'#8ac0ff',3,look=(0,2,14.5));tb=w('behind')-.05;D.mood(0,.55);D((0,15.7,0),0,0);bpy.context.view_layer.update();NT=tuple(nosetop(D))
    A=Act(p,x=NT[0],y=NT[1],z=NT[2],yaw=pi).K(-1,'point','flat',Rp=.25,Re=.4,Ro=.25,Rf=1).go()
    def ex(t,u):j=v(t);D.mood(0,.62-.20*ss((t-tb)/.3));D((0,15.7,0),.008*math.sin(t*31),t,jaw=.06+.22*j,lid=.0,look=(1.0*ss((t-tb)/.25),.15),fringe=.28,ear=-.5,hx=.02*math.sin(t*27)*.4);S.t(t*.2);SG(yaw=pi);RA(5.3+.5*t,.15,wind=.05);S.dark(99,flick=1 if t<tb+.5 else .35+.65*(math.sin(t*33)>0))
    return show(c,[A],lambda t,u:(L3((.5,-5.4,16.0),(1.6,-3.3,15.6),ss(u))+hh(t),L3((.0,2.6,14.9),(1.3,2.8,15.1),ss(u)),.0),ex)
@shot(26)
def _():
    S=street9(y0=-10,y1=100,lamps=((-1,8),(1,16),(-1,25),(1,36),(-1,48),(1,62)),e=170);c=camera(24,0);RA=Rain(2200,((-4,4),(-3.6,14),(0,8)),seed=25);P_=parked(6,9,8,4);D_=[(0,99),(.42,60),(.78,44),(1.10,33),(1.40,25),(1.67,18.5),(1.92,13),(2.14,8.5),(2.34,4)];p=milo8();A=Act(p,x=-.55,y=0,z=0,yaw=pi).K(-1,'point','flat',Rp=.2,Re=.4,Ro=.2,Rf=1).K(1.6,hy=-.25).go();SG=Paddle(p);lk=light('POINT',(-1.4,-1.6,2.6),16,'#ffb45a',.3)
    def ex(t,u):S.t(t);SG(yaw=pi,roll=.1);RA(t*7.5,1);S.dark([y for a,y in D_ if a<=t][-1]);S.mn.hide_render=t>1.10
    return show(c,[A],lambda t,u:(V((.05,-3.3-.5*u,1.35))+hh(t,.5),(.05,20,5.2-1.0*ss(u))),ex)
@shot(27)
def _():
    S=street9(y0=-80,y1=8,e=170);c=camera(24,2.6);D=Beast(13,junk=1);p=speak(milo8(),'M');SG=Paddle(p);tq=.78;RA=Rain(2400,((-3.2,3.2),(-9,2.6),(0,6)),seed=27,big=1.6);D.mood(0,.55);milk(1.8,2.6,1.4,24,look=(0,0,1.2));light('AREA',(-4.6,1,4.5),420,'#ffc890',2.5,look=(0,-4,3));light('AREA',(4.6,-1,7),420,'#8ac0ff',2.5,look=(0,-5,4));F_=[duck9(.62*1.1,1,i+1) for i in range(5)]
    A=Act(p,x=.0,y=0,z=0,yaw=pi).K(-1,'point','dead4',Rp=.4,Re=.6,Ro=.3,Rf=1,hp=-.05).K(tq-.24,'point','flat',Rp=1.95,Re=.05,Ro=.30,Rf=1,Lp=-.35,Lo=.5,Lf=.8,Ls=.10,eyes='dot').go()
    def ex(t,u):f_,k=frz(t,tq,.2);S.t(min(t,tq+.1));SG(yaw=pi,pitch=.1*spr(t-tq,4,5),em=.45);RA(f_,k);D((.2,-17.9,0),pi+.006*math.sin(t*37),t,bow=1.0,lid=.0,look=(.0,.4),fringe=.34,ear=-.6,jaw=.04,hx=-.03);[d((-.62+.31*i,-.75-.05*(i%2),0),pi+.1*(i-2),t,walk=0,hx=-.2+.02*math.sin(t*40+i)) for i,d in enumerate(F_)];p.blow(t,(.02,-.05,.02),1.5)
    return show(c,[A],lambda t,u:(V((-.55+.2*u,3.5-.2*u,.95))+hh(t,.6),(.02,-1.0,1.75),0,3.4),ex)
@shot(28)
def _():
    S=street9(y0=-6,y1=70,wires=1,moon=0);c=camera(31,0);S.dark(-50);I=It(1.0);L=[]
    for q,y in((-1,31),(1,19.5),(-1,9.8)):o=dup(lamp9(0),(q*3.95,y,.1),q*-pi/2);L.append((o,light('SPOT',(q*2.9,y,4.3),2600,'#d8e4ff' if y<12 else '#ffd8a0',.12,look=(0,y-.3,0),spot=1.5),light('POINT',(q*2.9,y+.3,4.1),130,'#ffd8a0',.15)))
    RA=Rain(3600,((-4.2,4.2),(-1.8,30),(0,6)),seed=29,big=1.7);TM=[(.20,.68),(1.02,1.50),(1.88,3.12)];P=[(.2,31,.0,((.0,.02,0),(.0,.02,0))),(-.5,20.2,.35,((.10,.05,.1),(-.05,.03,0))),(-.15,9.9,.62,((.30,.14,.25),(.22,.12,.35)))];light('AREA',(0,-3,7),70,'#6a90c0',5,look=(0,8,0))
    def ex(t,u):
        S.t(0);i=next((k for k,(a,b) in enumerate(TM) if a<=t<b),None)
        for k,(o,l,l2) in enumerate(L):
            f=0
            if k==i:e=t-TM[k][0];f=1 if e>.16 or int(e*24)%2==0 else .12;f*=1 if TM[k][1]-t>.10 else .3
            o.hide_render=f<.5;l.data.energy=(16000,11000,5200)[k]*f;l2.data.energy=(900,600,260)[k]*f
        I.hide(i is None);j=i if i is not None else 0;x,y,ti,ar=P[j];e=t-TM[2][0];I((x,y-(.9*ss(e/1.2) if j==2 else 0),0),.05*(j-1),t,tilt=ti*(1 if j<2 else ss((e-.25)/.7)),arms=ar,curl=.10+.14*(j==2));RA(5.3,0,push=((x,y,2.6),1.0,.9) if i is not None else None)
    return show(c,[],lambda t,u:(V((.05,-1.6+.5*u,1.35))+hh(t,.5),(0,20,3.9+.0*u)),ex)
@shot(29)
def _():
    S=street9(y0=-10,y1=60,moon=0);c=camera(34,1.7);S.dark(-3);p=speak(milo8(),'M');SG=Paddle(p);I=It(1.0);tr=w('rule',2)+.02;RA=Rain(1900,((-2,2),(-1.7,10),(0,4.5)),seed=31,big=1.6);k1=milk(-1.7,1.9,-1.4,15,'#ffd0a0',look=(0,0,1.2));lg=light('POINT',(.35,-.55,1.55),0,'#3aff8a',.25);rm=light('SPOT',(-1.2,9.5,4.6),900,'#a8c4ff',.2,look=(0,6,0),spot=1.5)
    A=Act(p,x=-.14,y=0,z=0,yaw=.10).K(-1,'point','flat',Rp=1.05,Re=1.0,Ro=.15,Rf=1,hp=.30,talk=1,eyes='tired',gy=-.5).K(.75,hp=.08,gy=0,talk=1).K(tr-.05,'point','flat',Rp=1.45,Re=.65,Ro=.12,Rf=1,hp=-.02,eyes='dot').go()
    def ex(t,u):q=ss((t-tr)/.28);S.t(0);SG.show_go=1 if t>tr else 0;SG(yaw=.04,turn=pi*q,back=.30*q+.6*math.exp(-abs(t-tr-.3)*7)*(t>tr));lg.data.energy=60*q;RA(5.3-.05*t,0);I((.75,7.4-1.5*u,0),0,t,tilt=.5,arms=((.15,.08,.15),(.12,.08,.2)));p.blow(t,(.02,.02,.01),1.0);rm.data.energy=900*(.6+.4*(math.sin(t*29)>-.4))
    return show(c,[A],lambda t,u:(L3((.10,-2.75,1.22),(.12,-2.05,1.36),ss((t-tr+.15)/.35))+hh(t,.5),L3((.06,0,1.36),(.10,0,1.50),ss((t-tr+.15)/.35)),0,L3((2.7,0,0),(2.1,0,0),ss((t-tr)/.3)).x),ex)
@shot(30)
def _():
    S=street9(far=0,y0=-110,y1=6,lamps=((-1,-5),(1,-16),(-1,-30),(1,-46)),e=200,moon=0);c=camera(24,0);D=Beast(13);D.mood(0,.7);p=milo8();SG=Paddle(p);SG.show_go=1;RA=Rain(1900,((-3.5,3.5),(-13,2.8),(0,7)),seed=33,big=1.5);F_=[duck9(1.25*(.62 if i else 1.1),1 if i else 0,i) for i in range(6)];tg=.62;lg=light('POINT',(.5,-.7,1.6),50,'#3aff8a',.3);milk(-1.5,1.8,1.6,10,look=(0,0,1.0));light('AREA',(-4.5,-6,7),700,'#ffc890',3,look=(0,-14,8));yb=lambda t:-16-(0 if t<tg else 30*(t-tg)**1.35)
    A=Act(p,x=.35,y=0,z=0,yaw=0).K(-1,'point','flat',Rp=1.75,Re=.1,Ro=.15,Rf=1).K(1.7,'point','flat',Rp=.3,Re=.3,Ro=.2,Rf=1,hp=.08).go()
    def ex(t,u):
        b=ss((t-.2)/.35);D((0,yb(t),0),0,t,run=.95*ss((t-tg+.05)/.25),ph=t*1.8,bow=.55*(1-b)*0,jaw=.1,z=-.06*math.exp(-abs(t-tg)*9));S.t(0 if t<.3 else t-.3,((0,yb(t)),4*((t*3)%1),1.0));RA(5.3+7.5*max(0,t-.3),min(1,max(0,t-.3)*3));SG(yaw=0,turn=pi,back=.32*(1-ss((t-1.7)/.4))+.04);lg.data.energy=50*(1-ss((t-1.6)/.5));bpy.context.view_layer.update()
        for i,d in enumerate(F_):q=D.P((-.15+.06*i,.22+.03*(i%2),.40),'hp');d(tuple(q+V((0,0,.12*abs(math.sin(t*9+i))))),pi+.2*math.sin(i*2+t*3),t,walk=0,flap=.4*(t>tg))
    return show(c,[A],lambda t,u:(V((-.35,3.6+.3*u,1.15))+hh(t)+shake(t,tg,.05,3),L3((.05,-12,5.6),(.10,-14,3.0),ss((t-tg)/1.4))),ex)
@shot(31)
def _():
    S=street9(y0=-6,y1=50,moon=0);c=camera(33,1.8);S.dark(-3);p=milo8();SG=Paddle(p);SG.show_go=1;I=It(1.0);RA=Rain(1300,((-2.2,2.2),(-2.2,7),(0,4.5)),seed=35);sp=light('SPOT',(-.3,-.5,4.2),620,'#ffd8a0',.10,look=(0,0,0),spot=1.1);fl=light('AREA',(-1.6,-2.6,1.9),12,'#8ab0e0',1.4,look=(0,0,1.1));to=2.36
    A=Act(p,x=0,y=0,z=0,yaw=0).K(-1,'point','flat',Rp=.25,Re=.55,Ro=.70,Rf=1,hp=.03).K(.75,hy=.0,gx=.9,eyes='dot').K(1.25,gx=.0,eyes='tired',hp=.10).K(1.75,eyes='shut',hp=.14).go()
    def ex(t,u):
        q=ss(t/2.1);f=1 if t<to and not(1.02<t<1.08 or 1.62<t<1.66 or 2.10<t<2.16) else .0;S.t(t);SG(yaw=0,turn=pi,roll=.12,back=.03);RA(t*7.5,1);sp.data.energy=620*f;fl.data.energy=12*f+.0;I((.03,2.9-2.0*q,0),0,t,tilt=.3,lean=.0,arms=((.10+.27*q,.13,.03),(.10+.31*q,.10,.03)),curl=.50-.38*q+.45*ss((t-1.95)/.3));p.blow(t,(.01,.02,.0),.8);FX['blk']=0 if f else 1
    return show(c,[A],lambda t,u:(V((.0,-3.05+.35*ss(u),1.18))+hh(t,.4),(.0,0,1.25),0,3.0-.35*ss(u)),ex)
@shot(32)
def _():
    S=street9('fog',rain=.0,y0=-20,y1=60,wires=1);c=camera(30,1.5);F_=[duck9(1.15 if i==0 else .66,1 if i else 0,i) for i in range(6)];pn=clothespin(None,(.05,-.95,.03),1.05);pn.rotation_euler=(pi/2-.15,.1,.7);X=[-1.05,-.62,-.32,-.02,.28,.58]
    def ex(t,u):
        S.t(0)
        for i,d in enumerate(F_):d((X[i]-.05,1.15+.05*(-1)**i,0),.10*math.sin(i*2.1)+(.5 if i==0 else 0)*0,t,walk=0,hx=-.22+.10*math.sin(t*.8+i),hr_=.14*math.sin(t*.6+i*1.7),hy=(.5*ss((t-1.7)/.25) if i==5 else 0),q_=0)
    return show(c,[],lambda t,u:(V((.0,-2.35+.35*u,.40))+hh(t,.4),(-.05,.8,.50),0,L3((1.5,0,0),(3.3,0,0),ss((t-.55)/.6)).x),ex)
@shot(33)
def _():
    S=street9(y0=-70,y1=30);c=camera(26,2.6);S.dark(-34);p=milo8();SG=Paddle(p);[setattr(o,'hide_render',True) for o in p.root.children_recursive];I=It(1.0);pn=clothespin(I.hd,(-.10,-.585,.10),.62);pn.rotation_euler=(0,-.95,.1);ts=w('stops')+.05;te=4.62;RA=Rain(3000,((-3.2,3.2),(-9,8),(0,6.5)),seed=37,big=1.6);F_=Family(5,1.0,1);bk=light('SPOT',(-.6,-4.2,5.2),2600,'#cfe0ff',.15,look=(0,-1.5,0),spot=1.9);fr=light('AREA',(-1.8,5.0,2.2),26,'#a8c4ff',1.6,look=(0,0,2.0));rs=light('POINT',(.2,2.6,1.9),0,'#ff3030',.2)
    def ex(t,u):
        t=min(t,te);f_,k=frz(t,ts,.25);RA(f_,k);S.t(min(t,ts+.1));q=ss((t-ts+.55)/.55);I((0,-.35,0),pi,0,tilt=.55*ss((t-3.0)/1.3),arms=((.0,.03,.03),(.10+.58*q,.02-.06*q,.10+.20*q)),curl=.10+.75*0,lean=.05,nod=-.10,lit=0 if t<.62 else (1 if t>1.05 or int(t*24)%3==0 else .15));bpy.context.view_layer.update();h=I.a[1][3].matrix_world@V((0,-.05,-.22));SG(yaw=pi,at=h,pitch=.06*spr(t-ts,2.5,4),em=.30+.25*q);F_(.85,.75,min(t,ts),-1,.34,walk=1 if t<ts else 1);rs.location=h+V((0,.5,.6));rs.data.energy=9*q
    def cm(t,u):t=min(t,te);k=ss(t/te);return(L3((.10,12.5,1.0),(.10,5.3,1.25),k)+hh(t,.5),L3((0,0,1.9),(0,0,2.55),ss((t-.4)/2.4)),.0)
    return show(c,[],cm,ex)
