from kit8 import *
SHOTS.clear()
PZ=.42
def spr(t,f=2.2,z=3.0):return math.exp(-z*max(0,t))*math.cos(2*pi*f*max(0,t))*(t>0)
def deepv():
    sp=speak(type('q',(),{})(),'deep').vis;return lambda t:sp(t)[0]
def pick(*a):return a
# ===================================================== 0..6 what comes down after sunset
@shot(0)
def _():
    S=scene8('sunset',cl=0);c=camera(30,2.0);p=milo8();A=Act(p,x=.05,y=4.45,z=PZ,yaw=pi-.95).K(-1,'point','dead4',Rp=.95,Re=.45,Rf=.95,Ro=.0,Lp=.25,Le=.9).go();R_=Rod(p);keyl(-3.0,1.8,2.6,60,'#ffd8b0',1.5,(0,4.4,1.2));D=dog8(.62);sun=nov(ball(7,(40,330,26),glow('#ffe0a8',16)));fl=empty();ball(.05,(0,0,0),pbr('float','#e8303a',.3,Coat_Weight=.8),fl,seg=18);ball(.047,(0,0,-.03),pbr('floatw','#ffffff',.3),fl,seg=16)
    def ex(t,u):
        z=.01+.012*math.sin(t*3.1);S.t(t,ring=((3.3,8.4,0),1.4,.22,9,10));fl.location=(3.3,8.4,z+.03);R_((.72,.60,.62),(3.3,8.4,z+.06),bend=.10,sag=.10,t=t);D((-.52,4.55,PZ),pi-.5,t,hx=.06*math.sin(t*3),jaw=.22+.08*math.sin(t*14),sit=1,hy=.35*ss((t-1.0)/.5))
    return show(c,[A],lambda t,u:(L3((-.50,-.1,1.62),(-.42,1.25,1.34),ss(u))+hh(t),L3((.55,6,1.10),(.62,6,1.45),ss(u)),0,L3((4.6,0,0),(3.4,0,0),ss(u)).x),ex)
@shot(1)
def _():
    S=scene8('dusk',pr=0,sh=0,wave=.10);c=camera(34,2.2);fl=empty();ball(.05,(0,0,0),pbr('float','#e8303a',.3,Coat_Weight=.8),fl,seg=26);ball(.047,(0,0,-.03),pbr('floatw','#ffffff',.3),fl,seg=20);cyl(.006,.006,.10,(0,0,.04),pbr('ivory','#fff2d4',.25),fl,seg=8);B=Bait(k=.70);tq=w('fishes')+.10;tb=w('back')+.05
    def ex(t,u):
        k=1-(1-seg(t,.35,tb+.15))**2.2;z=9-6.55*k+.05*math.sin(t*2);S.t(t,ring=((.4,4.6,0),max(.1,(t-tb)*2.0),.6 if t>tb else 0,15,13));fl.location=(-.28,.55,.03+.012*math.sin(t*3)-.13*max(0,math.sin((t-tb)*9))*math.exp(-max(0,t-tb)*3)*(t>tb));fl.rotation_euler=(.1*math.sin(t*2),.12*math.sin(t*2.7),0);B((.05,4.6,z-1.0),.05*math.sin(t*2.2),yaw=-.35+.25*t,top=40)
    return show(c,[],lambda t,u:(L3((-.15,-1.75,.20),(-.10,-1.45,.24),ss(u))+hh(t,.5),L3((-.1,2,.26),(.1,2,1.15),ss((t-.35)/1.0)),0,L3((2.3,0,0),(4.1,0,0),ss((t-tq)/.45)).x),ex)
@shot(2)
def _():
    S=scene8('dusk');c=camera(22);r=random.Random(5);B=[(Bait(k=q),x,y,r.uniform(0,.35),r.uniform(3.5,7),q) for x,y,q in((-2.6,9,1.6),(3.2,11,1.7),(-7,20,2.2),(8,24,2.3),(1,30,2.4),(-14,36,2.6),(15,40,2.6),(-4,48,2.8),(6,56,3))];p=milo8();A=Act(p,y=3.6,z=PZ,yaw=pi).K(-1,'rest','flat',hp=-.35).go()
    def ex(t,u):
        S.t(t);S.c()
        for b,x,y,d,z,k in B:
            q=max(0,t-d);h=z+2.6*k+26*math.exp(-q*3.2)+.5*spr(q-.6,1.3,2)*k*.4;b((x,y,h),.10*math.sin(t*2+x),yaw=x+t*.6,top=30)
    return show(c,[A],lambda t,u:(V((.0,-.4,1.0))+hh(t),L3((0,20,18),(0,20,7.2),ss((t+.05)/.75))),ex)
@shot(3)
def _():
    S=scene8('dusk',pr=0,grassn=20000);c=camera(40,1.8);a=Bait(donut8,.40,off=(.95,0,-2.62));b=Bait(lambda q:crown8(q,1.5),.40,off=(.62,0,-3.15));d=Bait(lambda p:sausage8(p,4,1.6),.40,off=(1.15,0,-2.5));keyl(-1,-5,3,150,'#ffd8c0',1.5,(0,0,1.6));L=(a,b,d)
    def ex(t,u):
        S.t(t)
        for i,q in enumerate(L):x=[-.88,.02,.92][i]-.36*ss(u)+.18;y=[.0,.7,.1][i];q((x-.32,y,2.75+.10*math.sin(t*2+i)+5*math.exp(-(t+.25-.08*i)*7)),.16*math.sin(t*3.2+i*1.7),yaw=.35*math.sin(t*2+i),top=22)
    return show(c,[],lambda t,u:(V((0,-4.6,1.35))+hh(t),(0,0,1.75),.05*math.sin(t*2),L3((4.8,0,0),(6.1,0,0),ss((t-.6)/.4)).x),ex)
def yank(t,ty,z0=0,k=34):e=max(0,t-ty);return -.22*math.sin(min(1,e/.10)*pi/2)*(e<.12)*(e>0)+(0 if e<.10 else k*(e-.10)**1.7)
@shot(4)
def _():
    S=scene8('dusk',pr=0,lake=1);c=camera(27,2.8);p=baker8();ty=w('cake',2)+.12;B=Bait(lambda q:cake8(q,1.0),1.0,off=(.95,0,-3.95));keyl(-2.4,-7.4,3,190,'#ffe2c8',2,(0,-3,1.2));hat=[o for o in p.hc.children_recursive if o.name.startswith(('band','puff'))]
    A=Act(p,x=-.85,y=-3.1,z=PZ,yaw=.55).K(-1,'up','shock',Rp=1.3,Lp=1.3).K(.35,'hugopen','laugh',lean=-.05).K(ty-.45,'hug','joy',lean=.14,Lf=.6,Rf=.6).K(ty+.06,'hug','shock',Lf=1,Rf=1,Ll=.5,Rl=-.4,Lk=.8,Rk=1.0).go(lambda t,q:dict(x=-.85+.42*ss((t-ty+.5)/.3),yaw=.55+.35*ss((t-ty+.5)/.3),z=PZ+.10*abs(math.sin(t*11))*(t<ty-.5)+yank(t,ty),roll=.35*seg(t,ty,ty+.25)))
    fr=empty();sp_=[o for o in hat]
    def ex(t,u):S.t(t,push=[(0,-3,1.4*math.exp(-max(0,t-ty-.1)*4)*(t>ty+.1),2.4)]);y=yank(t,ty);B((-.30,-3.35,4.30+y+3*math.exp(-(t+.2)*9)),.05*math.sin(t*3),yaw=0,top=24)
    return show(c,[A],lambda t,u:(V((.35,-8.3,1.25))+hh(t)+shake(t,ty+.10,.10,5),V((0,-3,1.75+.9*max(0,yank(t-.07,ty))**.72))),ex)
@shot(5)
def _():
    S=scene8('dusk',pr=0);c=camera(30,2.8);p=teacher8();ty=w('off',2)+.10;B=Bait(lambda q:sign8('NO SCHOOL\nTODAY',q,1.75,.80,1.0,.27),.8,off=(.75,-.1,-2.75));keyl(-2.0,-7.0,2.6,150,'#ffe2c8',2,(0,-3,1.2));bk=[box((.30,.22,.06),(0,0,0),pbr('bk%d'%i,c_,.6),None,bev=.012) for i,c_ in enumerate(('#d8483a','#3a8ad8','#e8b83a'))]
    A=Act(p,x=.0,y=-3.25,z=PZ,yaw=.0).K(-1,'carry','tiredsmile' if 0 else 'worry',Lp=1.0,Rp=1.0,hp=-.2).K(.55,'hugopen','laugh',Lp=2.2,Rp=2.2,hp=-.3).K(ty-.30,'up','joy',Lp=2.55,Rp=2.55,Lo=.18,Ro=.18,Le=.1,Re=.1,Lf=.95,Rf=.95).K(ty+.05,'up','shock',Lp=2.8,Rp=2.8,Lo=.15,Ro=.15,Lf=1,Rf=1,Ll=.6,Rl=.2,Lk=.9,Rk=.5).go(lambda t,q:dict(z=PZ+.12*abs(math.sin(t*10))*(.5<t<ty-.25)+yank(t,ty)))
    def ex(t,u):
        S.t(t,push=[(0,-3.2,1.4*math.exp(-max(0,t-ty-.1)*4)*(t>ty+.1),2.2)]);B((-.60,-3.10,5.02+yank(t,ty)+3*math.exp(-(t+.2)*9)),.04*math.sin(t*3),top=24)
        for i,b in enumerate(bk):e=max(0,t-.50-.03*i);z=1.05+.08*i-4.9*e*e;b.location=(.10*i-.10+(.5*i-.5)*e,-3.55-.4*e,max(PZ+.05+.05*i,z));b.rotation_euler=(e*7*(z>PZ),e*4*(z>PZ),.3*i)
    return show(c,[A],lambda t,u:(V((-.3,-8.6,1.3))+hh(t)+shake(t,ty+.10,.10,5),V((0,-3,1.85+.9*max(0,yank(t-.07,ty))**.72))),ex)
@shot(6)
def _():
    S=scene8('dusk');c=camera(26,2.4);ty=w('dog',2)+.02;D=dog8(.70);B=Bait(lambda q:sausage8(q,5,1.15),.62,off=(1.05,0,-2.5));p=milo8();keyl(-2.8,-3.4,2.4,60,'#ffe2c8',1.6,(0,1,1))
    A=Act(p,x=-.30,y=3.6,z=PZ,yaw=pi-.3).K(-1,'rest','dead4').K(ty+.10,'rest','shock',yaw=.35,hy=.1).K(ty+.30,'point','yell' if 0 else 'shock',Rp=2.0,Ro=.1,Re=.05,Rf=-.05,yaw=.1,lean=.16,Ll=.5,Rl=-.4).go(lambda t,q:dict(y=3.6-1.1*ss((t-ty-.2)/.45),run=.7*seg(t,ty+.2,ty+.3)*(t<ty+.7),ph=t*2.6))
    def ex(t,u):
        S.t(t);y=yank(t,ty);j=ty-.42;q=seg(t,j,ty);D((.32,.85-.12*(1-q),PZ+.42*math.sin(q*pi/2) if t<ty else PZ+.42+y),.62 if t<ty else .62+2.2*(t-ty),t,hx=-.35-.35*q,jaw=.7 if .1<q<.95 else .15,run=1 if t<j else .4,pitch=-.75*q,wag=1.6);B((-.02,.66,2.84+(y if t>ty else 0)+2.5*math.exp(-(t+.2)*9)),.05*math.sin(t*3),top=24)
    return show(c,[A],lambda t,u:(V((.55,-2.3,1.05))+hh(t)+shake(t,ty+.10,.10,5),L3((.15,1.6,1.05),(-.05,2.4,1.35),ss((t-ty-.15)/.3))+V((0,0,.25*max(0,yank(t-.05,ty))**.6*(1-ss((t-ty-.3)/.25)))),0,L3((3.3,0,0),(5.2,0,0),ss((t-ty-.15)/.25)).x),ex)
# ===================================================== 7..14 the rod
@shot(7)
def _():
    S=scene8('dusk',lake=0,sh=0,cl=0,pr=0,far=0);S2=pier();c=camera(48,1.5);p=speak(milo8(),'kid');A=Act(p,y=2.6,z=PZ,yaw=.05).K(-1,'rest','shock',hp=-.35,talk=1).K(.30,'rest','flat',hp=-.10,talk=1).K(w('no')-.12,'rest','angry',hp=.10,talk=1,ba=1.0).go();keyl(-1.3,.3,2.1,42,'#ffe2c8',1.3,(0,2.6,1.7));keyl(1.6,1.2,1.6,24,'#8fa8ff',1.2,(0,2.6,1.6))
    def ex(t,u):p.wind=(0,0,0);p.blow(t,(.05+.02*math.sin(t*5),.02,.012),2.2)
    return show(c,[A],lambda t,u:(V((.03,.10+.35*ss(u),1.70))+hh(t,.6),(0,2.6,1.76),0,2.2-.35*ss(u)),ex)
@shot(8)
def _():
    S=scene8('dusk',cl=0,lake=1);c=camera(30,2.4);p=milo8();R_=Rod(p,1.75);tg=w('rod')-.55;g=empty();[box((.9,.07,.17),(0,0,.12+.20*i),woodmat(),g,bev=.012) for i in range(5)];g.location=(.9,-2.2,PZ);keyl(-2.0,-6.4,2.4,90,'#ffe2c8',1.6,(0,-2.6,1.2))
    A=Act(p,x=-.0,y=-2.7,z=PZ,yaw=.9).K(-1,'point','flat',Rp=1.1,Ro=.35,Re=.1,Rf=.2,lean=.25).K(tg,'point','flat',Rp=.8,Ro=.55,Re=.5,Rf=1,yaw=1.2,lean=.05,hy=-.3).K(tg+.16,'point','cool',Rp=2.7,Ro=.25,Re=.1,Rf=1,yaw=.2,lean=-.10).K(tg+.42,'point','cool',Rp=1.15,Ro=.12,Re=.45,Rf=1,yaw=.1,lean=.10).go()
    def ex(t,u):
        S.t(t);k=p.arms[1][3].matrix_world.to_3x3();d=(k@V((0,-1,.12))).normalized();e=max(0,t-tg);R_(d,tuple(V(p.hands[1].g.matrix_world.translation)+d*1.2+V((0,0,-.5))),bend=-.35*math.sin(min(pi,max(0,e-.05)*14))+.25*spr(e-.45,3.4,4),sag=.02,t=t,spin=e*9)
    return show(c,[A],lambda t,u:(V((-.35,-6.0,1.15))+hh(t),L3((.10,-2.7,1.0),(0,-2.7,1.25),ss((t-tg)/.3)),-.10*math.sin(min(pi,max(0,t-tg)*6)),3.5),ex)
@shot(9)
def _():
    S=scene8('dusk',lake=1,cl=0,pr=0);c=camera(36,2.0);p=speak(oldman8(),'old');q=folk8(3);A=Act(p,x=.1,y=-3.0,z=PZ,yaw=-.12).K(-1,'cheeks','shock',talk=1).K(.30,'pyell','yell',talk=1,Rp=1.5,Re=.2,Ro=.1,Rf=.0,lean=.12).K(w('goldfish')-.05,'shrug','worry',talk=1,Lp=1.1,Rp=1.1,Lo=.18,Ro=.18,Le=.75,Re=.75,Lf=.15,Rf=.15,lean=.02).go(lambda t,q:dict(hz=.02*abs(math.sin(t*12))));B_=Act(q,x=-1.05,y=-2.2,z=PZ,yaw=.25).K(-1,'cheeks','worry').go();keyl(-1.8,-6.2,2.3,95,'#ffe2c8',1.6,(0,-3,1.4));lt=light('POINT',(1.6,-4,2.2),30,'#ffb45a',.2)
    return show(c,[A,B_],lambda t,u:(V((.25,-6.2+.3*u,1.35))+hh(t),(.02,-3,1.42),0,3.2-.3*u),lambda t,u:S.t(t))
@shot(10)
def _():
    S=scene8('dusk',cl=0,lake=0,far=0,grassn=26000);c=camera(38,1.8);p=speak(milo8(),'kid');R_=Rod(p,1.75);A=Act(p,y=.9,z=PZ,yaw=.0).K(-1,'point','cool',Rp=.55,Re=1.75,Ro=.25,Rf=1,talk=1,run=.45,swing=.3).go(lambda t,q:dict(y=.9-1.0*t,ph=t*1.6,Rp=.55,Re=1.75));keyl(-1.8,-3.6,2.2,60,'#ffe2c8',1.5,(0,0,1.3));lt=light('POINT',(-.6,2.6,1.4),40,'#ffb45a',.15)
    def ex(t,u):S.t(t);R_((.30,.62,.72),tuple(V(p.hands[1].g.matrix_world.translation)+V((.7,1.2,.35))),bend=.12+.04*math.sin(t*10),sag=.06,t=t)
    return show(c,[A],lambda t,u:(V((-.15,-2.75-.6*t,1.20))+hh(t),(.0,.9-1.0*t,1.36),0,3.55-.4*t),ex)
@shot(11)
def _():
    S=scene8('dusk');c=camera(25,3.2);p=milo8();R_=Rod(p,1.75);A=Act(p,y=2.9,z=PZ,yaw=pi).K(-1,'point','flat',Rp=.45,Re=.5,Ro=.15,Rf=1).K(.6,hp=-.28).go();B=Bait(None,1.5,r=.095);col=torus(.34,.045,(0,0,0),pbr('collar','#e8303a',.45),B.h,rot=(1.1,.3,0),n=48,k=12);col.location=(.62,0,-2.72);ball(.085,(.62,-.36,-2.98),GD(),B.h,seg=20,scale=(1,.35,1));l=light('POINT',(0,4.6,4.0),60,'#ffd890',.3)
    def ex(t,u):S.t(t,ring=((0,6.0,0),2.5,.25,8,7));z=5.35+22*math.exp(-(t+.05)*4.2);B((-.9,5.6,z),.06*math.sin(t*2.4)+.20*spr(t-.45,1.2,2),yaw=.12*math.sin(t*1.7),top=26);R_((.15,.75,.55),tuple(V(p.hands[1].g.matrix_world.translation)+V((.2,1.0,-.35))),bend=.08,sag=.02,t=t)
    return show(c,[A],lambda t,u:(V((.35,-1.1+.3*u,1.25))+hh(t),(0,5,2.05+.5*ss(1-t/.6)*0)),ex)
@shot(12)
def _():
    S=scene8('dusk',pr=0,sh=0,wave=.10);c=camera(52,1.6);B=Bait(None,1.0,r=.085);col=torus(.36,.052,(.62,0,-2.72),pbr('collar','#e8303a',.45),B.h,rot=(1.1,.3,0),n=64,k=16);tg=empty(B.h,(.62,-.37,-2.93));ball(.125,(0,0,-.05),GD(),tg,seg=30,scale=(1,.16,1));text('BISCUIT',.060,(0,-.026,-.066),pbr('eng','#5a3408',.6),tg,ext=.003);keyl(-1.0,1.2,2.6,45,'#ffe0b0',1.0,(0,4,2))
    def ex(t,u):S.t(t);B((-.62,4.0,4.55),.09*math.sin(t*2.6),yaw=.30*math.sin(t*1.9+.4),top=24);tg.rotation_euler=(.10*math.sin(t*5),.25*math.sin(t*4),0)
    return show(c,[],lambda t,u:(L3((.10,.95,1.95),(.05,1.45,1.85),ss(u))+hh(t,.5),(.02,4,1.78),0,3.0-.45*ss(u)),ex)
@shot(13)
def _():
    S=scene8('dusk',lake=0,sh=0,cl=0,pr=0,far=0);c=camera(62,1.4);p=milo8();A=Act(p,y=2.6,z=PZ,yaw=.0).K(-1,'rest','dead4',hp=.08).K(w('idea')-.1,'rest','angry',hp=.14,ba=1.1,ms=-.2).go();keyl(-1.3,.3,2.1,30,'#ffe2c8',1.3,(0,2.6,1.7));keyl(1.5,1.4,1.6,30,'#7fd8ff',1.0,(0,2.6,1.6))
    def ex(t,u):p.pw=.30*ss((t-w('idea'))/.3);p.blow(t,(.03+.02*math.sin(t*6),.02,.03*u),2.5)
    return show(c,[A],lambda t,u:(V((.0,.55+.25*ss(u),1.80))+hh(t,.4),(0,2.6,1.83),0,1.75-.25*ss(u)),ex)
@shot(14)
def _():
    S=scene8('storm');c=camera(28,2.8);p=milo8();R_=Rod(p,1.75);TH=w('water',1)+.42;l=light('POINT',(0,2.6,1.5),0,'#c8ecff',.4);l2=light('POINT',(0,4.6,.9),0,'#9ae4ff',.4);keyl(-1.5,.4,2.1,34,'#ffe2c8',1.4,(0,3.4,1.5));sp=Splash(150,4,(.012,.040));fl=[(o,r_) for o,r_ in ((x[0],x) for x in sp.L)]
    A=Act(p,y=3.4,z=PZ,yaw=.0).K(-1,'point','dead4',Rp=.75,Re=.55,Ro=.12,Rf=1,hp=.18,eyes='shut').K(TH-1.0,eyes='tired',hp=.10).K(TH-.02,'point','angry',Rp=1.35,Re=.35,Ro=.30,Rf=1,Lp=-.35,Lo=.45,Le=.3,Lf=.9,hp=-.04,lean=-.04,Ls=.08).go(lambda t,q:dict(z=PZ+.10*ss((t-TH)/.8)))
    def ex(t,u):
        e=t-TH;on=e>=0;a=ss((t-TH+1.0)/.9)*.30;p.pw=1 if on else a;S.t(t,ring=((0,3.4,0),.3+16*max(0,e)**.8,1.1*math.exp(-max(0,e)*.8) if on else 0,20,3.0),push=[(0,3.4,1.3 if on else 0,7+5*max(0,e))] if on else None);p.blow(t,(.02*math.sin(t*7),.03,(.10+.03*math.sin(t*11))*(1 if on else .15*a)),3 if on else 1)
        l.data.energy=(60+190*math.exp(-e*7)) if on else 10*a;l2.data.energy=(160+420*math.exp(-e*4)) if on else 0
        for i,(o,q) in enumerate(fl):
            x=(e-q[5]);o.scale=(q[1],q[1],q[1]*1.5) if on and x>0 else (.0001,)*3;an=q[2]+.25*e;rr=1.3+4.2*q[3];o.location=(math.cos(an)*rr,3.4+math.sin(an)*rr,.05+(.25+1.9*q[4])*(1-math.exp(-max(0,x)*1.7))+.05*math.sin(e*3+i))
        k=p.arms[1][3].matrix_world.to_3x3();d=(k@V((0,-1,.25))).normalized();R_(d,tuple(V(p.hands[1].g.matrix_world.translation)+d*1.0+V((.0,0,-.45))),bend=.06+.18*spr(e,4,4),sag=.02,t=t)
        FX['aura']=[(p,1.0 if on else a*.5)];FX['pts']={'hit':(0,3.4,1.0),'eye':tuple(p.hc.matrix_world@V((0,-p.D/2,0)))};FX['th']=TH
    def cm(t,u):
        if t<TH:q=t/TH;return(V((.02,.75+.35*q,1.62))+hh(t,.5),(0,3.4,1.68),0,2.45-.35*q)
        e=t-TH;k=back(e/.55,.8);return(V((-.45*k,1.1-1.75*k-.10*e,1.62-.78*k))+shake(t,TH,.12,3)+hh(t),(0,3.4,1.68+.10*k),.03*k,2.1+3.4*k)
    return show(c,[A],cm,ex)
# ===================================================== 15..21 the fight
@shot(15)
def _():
    S=scene8('storm',cl=2);c=camera(24,0);p=milo8();p.pw=1;R_=Rod(p,1.75);tc=.62;ts=1.22;D=None;l=light('POINT',(-.6,2.6,1.9),90,'#c8ecff',.3);keyl(-2.0,.0,2.1,40,'#ffe2c8',1.4,(0,3.4,1.5))
    A=Act(p,x=0,y=4.2,z=PZ,yaw=pi-.55).K(-1,'point','angry',Rp=1.3,Re=.3,Rf=1).K(.10,'point','angry',Rp=2.95,Re=.75,Ro=.1,Rf=1,Lp=2.4,Lo=-.2,Le=.6,Lf=1,lean=-.30,twist=-.35,Ll=-.3,Rl=.35).K(tc,'point','yell',Rp=1.45,Re=.0,Ro=-.05,Rf=1,Lp=1.35,Lo=-.25,Le=.1,Lf=1,lean=.32,twist=.25,Ll=.55,Rl=-.35).K(ts,'point','angry',Rp=1.9,Re=.5,Ro=-.05,Rf=1,Lp=1.7,Lo=-.25,Le=.6,Lf=1,lean=-.34,Ll=.55,Rl=.10,Lk=.25,Rk=.5).go(lambda t,q:dict(x=.02*math.sin(t*60)*(t>ts)))
    def ex(t,u):
        k=p.arms[1][3].matrix_world.to_3x3();h=V(p.hands[1].g.matrix_world.translation);d=(k@V((0,-1,.35))).normalized();e=seg(t,tc+.03,ts);far=V((3.5,24,24));tg=h+d*1.4+V((0,0,-.4)) if t<tc+.03 else L3(h+d*1.8,far,e**.8)+V((0,0,5*math.sin(e*pi)));R_(d,tuple(tg),bend=(-.55*math.sin(seg(t,tc-.10,tc+.12)*pi) if t<ts else .95+.10*math.sin(t*55)),sag=.0,wob=.05*(t>ts),t=t,spin=-(t-ts)*30*(t>ts));S.t(t,ring=((0,4.2,0),1+8*max(0,t-ts),.8 if t>ts else 0,18,5));S.c(bulge=(3.5,30,9,7*back(seg(t,ts,ts+.35)) if t>ts else 0));p.blow(t,(0,.05*(t>ts),.08),3);FX['aura']=[(p,.8)];FX['pts']={'tip':tuple(R_.tip),'hit':tuple(tg)};FX['th']=ts
    def cm(t,u):
        e=ss((t-tc)/.35);f=ss((t-ts)/.25);return(L3((-.35,-1.0+1.5*t,1.35),(-.30,.9+.25*t,.80),e)+hh(t)+shake(t,ts,.12,4),L3(L3((.2,4.4,1.5),(1.2,12,8),e),(.9,8,4.0),f),.10*e)
    return show(c,[A],cm,ex)
@shot(16)
def _():
    S=scene8('storm',cl=2);c=camera(22);p=milo8();p.pw=1;R_=Rod(p,1.75);D=Deep(4.4);tt=.85;ti=2.05;sp=Splash(230,8,(.10,.42));cr=Crown(3);l=light('POINT',(-.6,2.6,1.9),60,'#c8ecff',.3)
    A=Act(p,x=-.15,y=3.9,z=PZ,yaw=pi).K(-1,'point','angry',Rp=1.9,Re=.5,Rf=1,Lp=1.7,Lo=-.25,Le=.6,Lf=1,lean=-.34,Ll=.5,Rk=.4).K(.55,'point','yell',Rp=2.6,Re=.7,Rf=1,Lp=2.4,Lo=-.25,Le=.7,Lf=1,lean=-.52,Ll=.6,Rl=.2,Rk=.6).K(tt+.3,'point','flat',Rp=1.3,Re=.5,Rf=1,lean=-.05,hp=-.4).go()
    def ex(t,u):
        e=max(0,t-tt);z=30-.5*42*e*e if e>0 else 95;q=max(0,t-ti);z=max(z,-6.0+3*ss((q-.25)/.6)) if t>ti-.4 else z;D((2,38,z),t,yaw=.12,pitch=(-1.05+.5*seg(e,0,1.0)) if t<ti else -.45+.35*ss(q/.6),roll=.5*(1-seg(e,0,1.1)),jaw=.75*(1-.6*ss(q/.5)),sway=.7,w=9,flap=1.0,look=(0,-.4));S.c(bulge=(2,38,10,12*back(seg(t,0,tt)) if t<tt else 0),hole=(2,38,15*back(seg(t,tt-.03,tt+.45),1.2),5) if t>=tt-.03 else None);sp(q,(2,33,0),20,24,18,5);cr(q,(2,37,0),8,8,6,1.5)
        S.t(t,ring=((2,36,0),2+34*q,1.6 if q>0 else 0,16,.9),wave=.16+.35*seg(q,0,.3));k=p.arms[1][3].matrix_world.to_3x3();d=(k@V((0,-1,.35))).normalized();R_(d,tuple(D.P((0,-2.6,0))) if t>tt else (2,38,24),bend=.8*(1-ss(q/.3))+.1,sag=0,t=t);p.blow(t,(0,-.03-.05*math.exp(-abs(q-.35)*5),.05),3);FX['aura']=[(p,.7)];FX['pts']={'hole':(2,38,26),'hit':(2,36,0)};FX['th']=ti;FX['tt']=tt
    return show(c,[A],lambda t,u:(V((.55,-.3,.95))+hh(t)+shake(t,tt,.10,3)+shake(t,ti,.30,2.4),V((0,20,L3((13,0,0),(6.2,0,0),ss((t-tt-.25)/.85)).x))),ex)
@shot(17)
def _():
    S=scene8('storm',pr=0,sh=0,wave=.35);c=camera(27,0);D=Deep(4.4);v=deepv();sp=Splash(120,5,(.06,.22));light('AREA',(-16,-18,16),15000,'#cfeaff',8,look=(0,0,5))
    def ex(t,u):k=ss(t/.35);D((0,4,-2.2+5.2*back(t/.5,1.0)),t,pitch=-.12+.04*math.sin(t*2),jaw=.12+.62*v(t),lid=.22,look=(0,-1.0),sway=.2,w=3,light_=.6,lure=.2*math.sin(t*1.5));S.t(t,ring=((0,2,0),6+9*t,1.2,14,1.0));sp(t+.12,(0,-1,0),9,9,12,7)
    return show(c,[],lambda t,u:(V((-3.5+1.2*u,-27+2.0*u,2.4))+hh(t,3),(0,0,6.4),.03),ex)
@shot(18)
def _():
    S=scene8('storm',cl=1);c=camera(40,1.8);p=speak(milo8(),'kid');p.pw=.8;R_=Rod(p,1.75);A=Act(p,y=3.4,z=PZ,yaw=.12).K(-1,'point','dead4',Rp=1.2,Re=.5,Ro=.1,Rf=1,talk=1,hp=-.22).K(w('yet')-.05,hr=.10,ba=.3).go();keyl(-1.4,1.0,2.0,30,'#ffe2c8',1.3,(0,3.4,1.6));l=light('POINT',(.9,2.4,1.4),22,'#c8ecff',.3)
    def ex(t,u):S.t(t);p.blow(t,(.03*math.sin(t*5),.03,.05),3);k=p.arms[1][3].matrix_world.to_3x3();d=(k@V((0,-1,.25))).normalized();R_(d,(-3,-14,4),bend=.30+.03*math.sin(t*40),t=t);FX['aura']=[(p,.45)]
    return show(c,[A],lambda t,u:(V((.05,.35+.15*u,1.42))+hh(t),(0,3.4,1.56),0,2.9),ex)
@shot(19)
def _():
    S=scene8('storm',pr=0,sh=0,wave=.30);c=camera(24);D=Deep(3.0,hooks=0);p=milo8();p.pw=1;R_=Rod(p,1.75);sp=[Splash(70,20+i,(.03,.12)) for i in range(4)];sd=Splash(110,31,(.10,.34));l=light('POINT',(0,0,0),70,'#c8ecff',.3);bz=nov(meshobj(np.zeros((2*24,3)),gridfaces(2,24,closed=False,cap=False),foam('wakef',(2.4,.5,1.6),.47,.68,.62)));W_=19.0
    path=lambda q:V((5.5*math.sin(q*1.25),q*W_,0));dr=lambda q:(path(q+.02)-path(q-.02)).normalized()
    A=Act(p).K(-1,'point','shock',Rp=1.5,Re=.1,Ro=-.02,Rf=1,Lp=1.5,Lo=-.12,Le=.1,Lf=1,lean=-.20,Ll=.55,Rl=.30,Lk=.2,Rk=.5).K(.55,'point','flat',Rp=1.55,Re=.25,Ro=-.02,Rf=1,Lp=1.5,Lo=-.12,Le=.3,Lf=1,lean=-.42,Ll=.70,Rl=.45,Lk=.25,Rk=.45).K(1.6,'point','cool',Rp=1.6,Re=.3,Ro=-.02,Rf=1,Lf=.2,lean=-.40,Ll=.75,Rl=.35,Lk=.35,Rk=.35).go(lambda t,q:dict(x=path(t).x,y=path(t).y,z=.05+.55*max(0,math.sin((t-1.15)/.55*pi))*(1.15<t<1.70)+.03*math.sin(t*23),yaw=math.atan2(dr(t).x,-dr(t).y),roll=-.30*math.sin(t*1.25+.3)))
    def ex(t,u):
        a=t+.72;b=path(a);D((b.x,b.y,-1.9+.35*math.sin(t*5)),t,yaw=math.atan2(dr(a).x,-dr(a).y),pitch=-.06,jaw=.3,sway=.9,w=13,flap=.8,light_=.5);S.t(t,ring=(tuple(b),9,.9,26,2.2),wave=.34);h=V(p.hands[1].g.matrix_world.translation);d=(dr(t)*1.0+V((0,0,.62))).normalized();R_(d,tuple(D.P((0,3.0,1.6))),bend=.75+.06*math.sin(t*37),sag=0,wob=.03,t=t);l.location=path(t)+V((-1.6,-1.6,2.3));p.blow(t,(0,.085,.02),4)
        for i,s_ in enumerate(sp):
            e=(t+i*.075)%.30;t0=t-e;s_(e+.02,tuple(path(t0)+V((0,-.1,.02))),1.4,3.0,10,.15,tuple(dr(t0)*-2.0+V((1.2*(-1)**i,0,0)))) if not 1.2<t0<1.62 else s_(-1,(0,0,0))
        e=t%.9;t0=t-e+.72;sd(e+.03,tuple(path(t0)+V((0,0,.1))),6,9,14,2.2);x=np.linspace(0,1,24);Q=np.array([path(t-q*.55) for q in x]);wd=.12+1.1*x;zz=.05+.35*np.sin(np.pi*np.clip(x*2.2,0,1));setv(bz,np.concatenate([Q+np.stack([-wd,0*x,zz],1),Q+np.stack([wd,0*x,zz],1)]) if not 1.15<t<1.70 else np.zeros((48,3))-99);FX['aura']=[(p,.8)];FX['pts']={'m':tuple(path(t)+V((0,0,.8)))};FX['speed']=1
    def cm(t,u):
        q=path(t);s_=ss((t-1.55)/.8);cp=L3(q+V((-1.25,-4.1,.95)),q+V((1.2,-5.4,1.6)),s_);return(cp+hh(t,3)+V((0,0,.05*math.sin(t*31))),q+L3((.05,3.6,1.60),(0,7,1.5),s_),-.10*math.sin(t*1.25))
    return show(c,[A],cm,ex)
@shot(20)
def _():
    S=scene8('storm',pr=0,sh=0,wave=.30);c=camera(22);p=milo8();p.pw=1;R_=Rod(p,1.75);D=Deep(3.0,hooks=0);ts=.95;W1=[];l=light('POINT',(-.8,-1.4,1.5),45,'#c8ecff',.3);wm=foam('wallf',(3.4,3.4,1.2),.36,.56,.92);n=40
    for q in(-1,1):W1.append((q,meshobj(np.zeros((14*n,3)),gridfaces(14,n,closed=False,cap=False),wm)))
    sp=Splash(230,9,(.03,.16));g_=np.random.default_rng(3).uniform(.7,1.2,n)
    A=Act(p,yaw=pi*0).K(-1,'point','flat',Rp=1.6,Re=.3,Ro=-.02,Rf=1,Lp=1.5,Lo=-.12,Le=.3,Lf=1,lean=-.40,Ll=.7,Rl=.4,Lk=.3,Rk=.4).K(.15,'point','yell',Rp=1.75,Re=.75,Ro=.02,Rf=1,Lp=1.7,Lo=-.14,Le=.8,Lf=1,lean=-.62,Ll=1.05,Rl=.85,Lk=.10,Rk=.25,hp=.25).K(ts,'point','angry',Rp=1.7,Re=.9,Ro=.02,Rf=1,Lp=1.65,Lo=-.14,Le=.95,Lf=1,lean=-.45,Ll=.85,Rl=.6,Lk=.5,Rk=.7,hp=.15).go(lambda t,q:dict(yaw=pi,y=yp(t),x=.03*math.sin(t*70)*(t<ts),z=.02))
    yp=lambda t:-6.5*(1-seg(t,0,ts))**2.0
    def ex(t,u):
        v=(1-seg(t,0,ts));y=yp(t);D((1.5,31+y*.4+1.2*spr(t-ts,2.2,2.5),-1.2+1.6*seg(t,ts-.1,ts+.1)*math.exp(-max(0,t-ts)*2)),t,yaw=pi+.1,pitch=.12-.45*seg(t,ts-.05,ts+.12)*math.exp(-max(0,t-ts)*2),jaw=.4+.5*(t>ts),sway=1.0,w=15,flap=1.0,light_=.6);S.t(t,ring=((0,y,0),3+10*max(0,t-ts),1.2,20,2.4),wave=.30)
        for q,o in W1:
            u_=np.linspace(0,1,14)[:,None];x=np.linspace(0,1,n)[None];H=(3.4*v**.6*np.sin(np.pi*np.clip(x*1.15+.04,0,1))**.7*g_[None]+.02)*(t<ts+.5)*math.exp(-max(0,t-ts)*7)*(.10 if q<0 else 1.15);X=q*(.35+.9*x*1.6+H*.42*u_**1.5);Y=y-.3-5.0*x+0*u_;Z=H*u_*(1-.12*u_);setv(o,np.stack([X+0*Z,Y,Z],2).reshape(-1,3))
        sp(t if t<ts else t,(0,y+.3,0),3.4,7,11,.4,(0,5*v,0));h=V(p.hands[1].g.matrix_world.translation);R_((0,.80,.62),tuple(D.P((0,7.6,.2))),bend=1.05+.08*math.sin(t*60)-.2*(t>ts),sag=0,wob=.05,t=t,spin=-t*30);p.blow(t,(0,-.07*v,.03),4);l.location=(-.9,y-1.7,2.6);FX['aura']=[(p,1.0)];FX['pts']={'hit':(0,y,.1),'m':(0,y,.8)};FX['th']=ts
    return show(c,[A],lambda t,u:(V((-1.9+.5*u,yp(t)-3.6,.62))+hh(t,2)+shake(t,ts,.16,3),V((.35,yp(t)+3.0,1.5)),.08*(1-seg(t,0,ts))),ex)
@shot(21)
def _():
    S=scene8('storm',pr=0,sh=0,wave=.24);c=camera(18);p=milo8();p.pw=1;R_=Rod(p,1.75);D=Deep(3.6,hooks=0);t0=.55;ti=2.02;sp=Splash(260,12,(.10,.46));s0=Splash(120,13,(.06,.26));cr=Crown(6);l=light('POINT',(-1.2,-1.6,1.5),110,'#c8ecff',.3)
    A=Act(p,yaw=pi/2).K(-1,'point','angry',Rp=1.5,Re=.5,Rf=1,Lp=1.45,Lo=-.12,Le=.6,Lf=1,lean=-.20,Ll=.6,Rk=.3).K(.18,'point','angry',Rp=.85,Re=.2,Rf=1,Lp=.85,Lo=-.12,Le=.2,Lf=1,lean=.42,Ll=.7,Lk=.8,Rl=-.35,hp=.1).K(t0,'up','yell',Rp=2.7,Re=.25,Ro=.0,Rf=1,Lp=2.7,Lo=-.05,Le=.3,Lf=1,lean=-.30,Ll=.3,Rl=-.2).K(ti-.50,'point','yell',Rp=1.5,Re=.05,Ro=-.02,Rf=1,Lp=1.5,Lo=-.12,Le=.1,Lf=1,lean=.45,Ll=.8,Rl=-.5,Lk=.8).go(lambda t,q:dict(yaw=pi/2-pi*ss((t-t0-.15)/.75),z=.02))
    def ex(t,u):
        k=seg(t,t0,ti);k2=k*k*(3-2*k)*.55+k*.45;a=pi*k2;R0=17.5;R1=13.0;cx,cy=0,5;X=math.cos(a)*(R0 if a<pi/2 else R1);Z=math.sin(a)*21;pos=V((X,cy+7*math.sin(a),Z-1.0)) if t<ti else V((-R1,cy,-1.0-4*ss((t-ti)/.25)+3.2*ss((t-ti-.35)/.5)));D(tuple(pos),t,yaw=pi/2,pitch=(-a*1.0+.2) if t<ti else -2.75+2.55*ss((t-ti-.2)/.6),jaw=.85 if t<ti else .5,sway=.8,w=8,flap=1.2,eye=.75 if t<ti else 1,light_=1.0);q=t-ti;sp(q,(-R1+3,cy,0),14,22,17,4);cr(q,(-R1+2,cy+3,0),6,9,3,1.4);s0(t-t0,(R0,cy,0),7,13,14,3)
        S.t(t,ring=((-R1,cy,0),2+32*max(0,q),1.8,16,.9) if q>0 else ((R0,cy,0),2+14*max(0,t-t0),1.0 if t>t0 else 0,14,1.4),wave=.24+.3*seg(q,0,.3));S.c(hole=(0,20,16,4));an=min(a,pi*.98);d=V((math.cos(an)*.75,.15,.35+math.sin(an)*.8));R_(d,tuple(D.P((0,7.4,.2))),bend=.9*(1-.5*seg(q,0,.2)),sag=0,wob=.05,t=t);p.blow(t,(0,.04,.06),4);FX['aura']=[(p,1.0)];FX['pts']={'hit':(-R1+3,cy,0),'top':(0,cy+7,20),'m':(0,0,.8)};FX['th']=ti;FX['t0']=t0
    return show(c,[A],lambda t,u:(V((.6-1.2*u,-9.0+.6*u,.75))+hh(t,2)+shake(t,t0,.10,4)+shake(t,ti,.42,2.2),L3(L3((3.0,4,3.2),(0,4,8.0),ss((t-t0)/.5)),(-4.8,4,3.4),ss((t-ti+.50)/.50)),.05*math.sin(u*3)),ex)
# ===================================================== 22..27 the ruler
@shot(22)
def _():
    S=scene8('storm',wave=.22);c=camera(25,3.2);p=milo8();p.pw=.4;R=[(baker8(),-2.2,9.5,.15,1),(teacher8(),2.4,10.5,.35,-1),(folk8(1),-4.4,14,.5,1),(folk8(4),4.6,13,.05,-1),(folk8(2),.4,16,.7,1)];D=dog8(.70);td=w('out',2)+.42;sp=[Splash(60,40+i,(.03,.12)) for i in range(5)];keyl(-2.2,.4,2.4,60,'#ffe2c8',1.6,(0,3.4,1.2))
    A=[Act(p,x=0,y=3.2,z=PZ,yaw=.0).K(-1,'rest','flat',hp=-.45).K(td-.45,'carry','flat',Lp=1.25,Rp=1.25,Lo=-.02,Ro=-.02,Le=.55,Re=.55,hp=-.5,Lf=.2,Rf=.2).K(td,'carry','smile',Lp=.95,Rp=.95,Lo=-.08,Ro=-.08,Le=1.05,Re=1.05,hp=.10,Lf=.5,Rf=.5,hy=.2).go(lambda t,q:dict(hz=-.10*math.exp(-abs(t-td-.05)*9)*(t>td-.02)))]
    T0=[d+.62 for _,_,_,d,_ in R]
    for (q,x,y,d,sg),ti in zip(R,T0):A.append(Act(q).K(-1,'up','yell',Ls=.2).go(lambda t,z,x=x,y=y,ti=ti,sg=sg:dict(x=x,y=y,z=max(-2.2,.5*11*max(0,ti-t)*(ti-t)+13*max(0,ti-t)-.9*seg(t,ti,ti+.12)+(.35*ss((t-ti-.25)/.35) if t>ti else 0)),pitch=2.2*max(0,ti-t)*sg,roll=1.8*max(0,ti-t)*sg,Lp=2.5+.4*math.sin(t*19),Rp=2.5-.4*math.sin(t*17),yaw=.4*sg)))
    def ex(t,u):
        S.t(t);e=td-t;D((.0,2.84,PZ+.62+max(0,e*7+4*e*abs(e))),.5+2.2*max(0,e),t,pitch=-.2+1.5*max(0,e),jaw=.5,wag=1.7,ear=1.0*seg(e,0,.2),run=.8*(e>0));
        for s_,(q,x,y,d,sg),ti in zip(sp,R,T0):s_(t-ti,(x,y,0),2.6,6.5,11,.4)
    return show(c,A,lambda t,u:(V((.35,-1.4+.5*u,1.35))+hh(t)+shake(t,td,.03,6),L3((0,6,3.4),(0,3.2,1.45),ss((t-td+.55)/.45)),0,L3((9,0,0),(4.2,0,0),ss((t-td+.55)/.45)).x),ex)
def ruler8(par,L_=.62):
    g=empty(par);box((.075,.010,L_),(0,0,L_/2-.06),pbr('ruler','#f2c464',.4,Coat_Weight=.4),g,bev=.003);bl=pbr('ink8','#2a1a10',.6)
    for i in range(25):box((.030 if i%5==0 else .016,.002,.0035),(-.036+(.015 if i%5==0 else .008),-.0062,-.05+i*(L_-.03)/24),bl,g,bev=0)
    return g
@shot(23)
def _():
    S=scene8('storm',grassn=20000);c=camera(24);D=Deep(4.4);p=milo8();g=ruler8(None,1.45);keyl(-2.8,.6,2.6,60,'#ffe2c8',1.6,(0,4.6,1.2));light('AREA',(-9,-3,9),2400,'#cfeaff',5,look=(2,12,4));A=Act(p,x=-.10,y=4.75,z=PZ,yaw=pi-.25).K(-1,'point','flat',Rp=1.5,Re=.3,Ro=.0,Rf=1).K(.25,'point','flat',Rp=1.35,Re=.15,Ro=.80,Rf=1,hp=-.35,lean=.05).K(w('him')+.0,hr=.15).go()
    def ex(t,u):S.t(t);D((3.0,22,2.3+.10*math.sin(t*2)),t,yaw=.10,jaw=.10,lid=.10,look=(-.6,-1),light_=.35,sway=.2,w=2);h=p.hands[1].g.matrix_world@V((0,0,-.07));g.location=h;g.rotation_euler=(-.12,.03*math.sin(t*4),pi-.25)
    return show(c,[A],lambda t,u:(V((-.25,.9+.5*u,1.10))+hh(t),(.55,9,2.75),0,3.7),ex)
@shot(24)
def _():
    S=scene8('storm',grassn=20000,cl=0);c=camera(44,1.6);p=speak(milo8(),'kid');g=ruler8(None);keyl(-1.4,1.0,2.0,36,'#ffe2c8',1.3,(0,3.4,1.6));light('POINT',(1.0,2.2,1.6),20,'#c8ecff',.3);A=Act(p,y=3.4,z=PZ,yaw=.10).K(-1,'point','flat',Rp=1.15,Re=.95,Ro=.18,Rf=1,talk=1,gx=.7,hy=.18,hp=.05).K(w('small')-.05,gx=0,hy=0,eyes='tired',talk=1,hr=.06).go()
    def ex(t,u):S.t(t);h=p.hands[1].g.matrix_world@V((0,0,-.07));g.location=h;g.rotation_euler=(.05,.10,.15)
    return show(c,[A],lambda t,u:(V((.08,.75,1.55))+hh(t,.6),(.08,3.4,1.62),0,2.45),ex)
@shot(25)
def _():
    S=scene8('storm',pr=0,sh=0,wave=.22,far=0);c=camera(34);D=Deep(4.4);v=deepv();light('AREA',(-16,-18,16),13000,'#cfeaff',8,look=(0,0,5))
    def ex(t,u):k=ss((t-w('what'))/.12);D((0,4,2.6+.3*k),t,pitch=-.05-.06*k,jaw=.08+.60*v(t),lid=0,eye=1-.45*k,look=(0,-.9),sway=.15,w=2,light_=.5,lure=.5*k);S.t(t)
    return show(c,[],lambda t,u:(V((2.6,-23+1.4*u,4.6))+hh(t,2),(0,0,6.6),-.05),ex)
@shot(26)
def _():
    S=scene8('storm',grassn=20000);c=camera(34,2.2);p=speak(milo8(),'kid');p.pw=0;D=Deep(4.4);tg=w('go')-.05;ln=curves(np.zeros((1,24,3)),np.full(24,.018),pbr('line','#fff0c8',.5,Emission_Color='#fff0c8',Emission_Strength=.5),None,'line');keyl(-1.7,.6,2.2,50,'#ffe2c8',1.4,(0,3.6,1.5));light('AREA',(-9,-3,9),2000,'#cfeaff',5,look=(2,14,4))
    A=Act(p,y=3.7,z=PZ,yaw=.0).K(-1,'point','flat',Rp=.9,Ro=.3,Re=1.1,Rf=.0,talk=1).K(.75,'rest','flat',talk=1,hr=.06).K(tg-.25,'point','flat',talk=1,Rp=1.15,Ro=.05,Re=.55,Lp=1.1,Lo=.05,Le=.55,Lf=1,Rf=1).K(tg+.12,'point','cool',talk=1,Rp=1.05,Ro=.10,Re=1.0,Lp=1.05,Lo=.10,Le=1.0,Lf=1,Rf=1,lean=-.10).go()
    def ex(t,u):
        S.t(t);D((1.5,20,1.8+.10*math.sin(t*2)),t,yaw=.08,jaw=.06+.10*seg(t,tg,tg+.2),lid=0,eye=.6,look=(-.2,-1),light_=.35,sway=.2,w=2);p.pw=ss((t-tg)/.3);a=V(p.hands[0].g.matrix_world.translation);b=V(p.hands[1].g.matrix_world.translation);setline(ln,tuple(b+V((.02,-.05,-.05))),tuple(D.P((0,-2.7,-.5))),sag=.30*(1-ss((t-tg)/.15))) if t>tg-.12 else setline(ln,(0,0,-60),(0,0,-61));FX['aura']=[(p,.8*ss((t-tg)/.3))]
    return show(c,[A],lambda t,u:(V((-.45,.15+.3*u,1.30))+hh(t),(.12,3.7,1.50),0,3.5-.3*u),ex)
@shot(27)
def _():
    S=scene8('storm',pr=0,sh=0,wave=.24);c=camera(20);p=milo8();p.pw=1;D=Deep(2.0,hooks=0);tr=1.62;ln=curves(np.zeros((1,24,3)),np.full(24,.016),pbr('line','#fff0c8',.5,Emission_Color='#fff0c8',Emission_Strength=.5),None,'line');sp=[Splash(60,60+i,(.05,.20)) for i in range(3)];l=light('POINT',(0,-1.6,1.6),110,'#c8ecff',.3);st=nov(ball(1,(0,0,-99),glow('#e8fbff',30)));W0=lambda t:-1.2+ (5.2*t*t if t<tr else 0);TA=W0(tr)
    A=Act(p).K(-1,'point','angry',Rp=1.5,Re=.1,Ro=-.05,Rf=1,Lp=1.5,Lo=-.12,Le=.1,Lf=1,lean=-.25,Ls=.12,Ll=.2,Rl=.1).K(.5,lean=-.42,mo=.8).K(tr,'up','yell',Rp=2.3,Re=0,Ro=.1,Lp=2.3,Lo=.1,Le=0,lean=.25,Ll=.7,Rl=-.5,Lk=.5,Lf=.1,Rf=.1).K(tr+.65,'rest','dead4').go(lambda t,q:dict(yaw=(W0(t) if t<tr else TA+.35*seg(t,tr,tr+.3)-.0*t),z=.02))
    fin=lambda a:V((math.sin(a),-math.cos(a),0))
    def ex(t,u):
        if t<tr:a=W0(t);R0=7.5;pos=fin(a)*R0+V((0,0,3.6+2.2*ss(t/tr)));D(tuple(pos),t,yaw=a+pi/2,roll=-.25,pitch=.05,jaw=.6,sway=.9,w=10,flap=1,eye=.7,light_=.7);h=V(p.hands[1].g.matrix_world.translation);setline(ln,tuple(h),tuple(D.P((0,-2.6,-.2))),0,.04,t);st.location=(0,0,-99)
        else:
            e=t-tr;s0=V((-1.5,8,3));P1=V((14,330,92));k=1-(1-seg(e,0,.95))**1.35;pos=L3(s0,P1,k)+V((0,0,26*math.sin(k*pi)*.5));s_=1.0;D(tuple(pos),t,yaw=t*7,pitch=t*9,roll=1,jaw=.8,sway=.9,w=10,flap=1,eye=.6,light_=.6);setline(ln,(0,0,-60),(0,0,-61));z=seg(e,.92,1.0)*(1-seg(e,1.05,1.40));st.location=tuple(P1+V((0,0,0)));st.scale=(.01+2.2*z,)*3
            for o in s_h:o.hide_render=e>.96
        S.t(t,ring=((0,0,0),2+7*min(1,t),1.5,26,2.2) if t<tr else ((0,0,0),3+20*(t-tr),1.4*math.exp(-(t-tr)*1.5),20,1.6));S.c(hole=(6,120,34*seg(t,tr+.55,tr+.9),5) if t>tr+.55 else None)
        for i,s2 in enumerate(sp):e=(t+i*.1)%.30;a=W0(max(0,t-e));s2(e+.02 if t<tr else -1,tuple(fin(a)*7.5),3.5,5.5,11,1.0)
        p.blow(t,(.05*math.sin(t*9),.05,.06),4);FX['aura']=[(p,1.0 if t<tr+.7 else .4)];FX['pts']={'star':(14,330,92),'m':(0,0,.8),'hit':(0,0,.1)};FX['th']=tr;FX['ts']=tr+.95;FX['spin']=1
    s_h=[o for o in D.root.children_recursive if o.type in('MESH','CURVES')]
    def cm(t,u):
        if t<tr:q=W0(t)*.0;return(V((1.2,-12.2+.8*t,.75))+hh(t,3)+V((0,0,.05*math.sin(t*40)*t)),(0,0,3.1))
        e=t-tr;k=back(e/.30,.7);return(L3((1.2,-10.9,.75),(.9,-5.2,.80),k)+hh(t)+shake(t,tr,.20,3),L3((0,0,3.1),(1.2,20,6.2),k))
    return show(c,[A],cm,ex)
# ===================================================== 28..30 the next evening
@shot(28)
def _():
    S=scene8('pink',cl=0);c=camera(25,3.0);r=random.Random(5);B=[(Bait(k=q),x,y,d) for x,y,q,d in((-3.0,10,1.5,0),(3.6,13,1.7,.2),(-8,24,2.3,.3),(9,28,2.4,.1),(.8,34,2.4,.35))];p=milo8();R_=Rod(p,1.75);D=dog8(.62);A=Act(p,x=.25,y=4.4,z=PZ,yaw=pi+.35).K(-1,'point','dead4',Rp=.95,Re=.45,Rf=.95).go();keyl(-2.6,1.2,2.6,60,'#ffe0c8',1.5,(0,4.4,1.2))
    def ex(t,u):
        S.t(t)
        for b,x,y,d in B:b((x,y,3.4+2.6*1.6+14*math.exp(-(t+.15-d*.5)*1.6)),.05*math.sin(t*1.5+x),yaw=x+t*.3,top=30)
        R_((-.45,.80,.60),(-2.4,9.0,.05),bend=.10,sag=.10,t=t);D((-.36,4.5,PZ),pi+.2,t,hx=-.25,sit=1,jaw=.2)
    return show(c,[A],lambda t,u:(L3((.75,.2,1.35),(.55,.8,1.35),ss(u))+hh(t),L3((0,8,3.0),(0,8,2.2),ss(u)),0,4.2),ex)
@shot(29)
def _():
    S=scene8('pink',cl=0,pr=0);c=camera(29,2.6);B=Bait(lambda q:sign8('SORRY',q,1.55,.62,1.0,.38),.8,off=(.75,-.1,-2.60));ts=w('sorry')-.25;L=[Act(baker8(),x=-1.35,y=-2.9,z=PZ,yaw=.55).K(-1,'rest','flat',hp=-.25).K(ts+.35,'carry','smile',Lp=1.0,Rp=1.0,Le=.5,Re=.5,hp=-.1).go(),Act(teacher8(),x=1.35,y=-2.9,z=PZ,yaw=-.5).K(-1,'hips','flat',hp=-.25).K(ts+.45,'hips','smile',hr=.12).go(),Act(oldman8(),x=.75,y=-1.9,z=PZ,yaw=-.2).K(-1,'rest','flat',hp=-.3).K(ts+.5,'rest','laugh').go(),Act(folk8(0),x=-.65,y=-1.8,z=PZ,yaw=.2).K(-1,'rest','flat',hp=-.3).K(ts+.4,'wave','smile').go(lambda t,q:dict(Ro=.45+.25*math.sin(t*12)) if t>ts+.6 else {})];keyl(-1.8,-7.4,2.8,170,'#ffe6d0',2,(0,-2.9,1.2))
    def ex(t,u):S.t(t);z=4.95+7*math.exp(-(t+.10)*3.4)+.12*spr(t-.8,1.2,2);B((-.60,-3.3,z),.05*math.sin(t*2.0),top=24)
    return show(c,L,lambda t,u:(V((.0,-8.7+.5*ss(u),1.35))+hh(t),(0,-2.9,1.95),0,5.3-.5*ss(u)),ex)
@shot(30)
def _():
    S=scene8('pink',cl=0);c=camera(34,1.7);p=speak(milo8(),'kid');R_=Rod(p,1.75);D=dog8(.70);B=Bait(lambda q:sausage8(q,4,1.05),.60,off=(1.05,0,-2.5));td=w("don't",2)+.05;keyl(-1.8,.2,2.3,60,'#ffe6d0',1.5,(0,3,1.1))
    A=Act(p,x=-.52,y=3.2,z=PZ,yaw=.35).K(-1,'point','dead4',Rp=.7,Re=.75,Ro=.22,Rf=.95,talk=1,hy=.15,gx=.2).K(.02,hy=.55,gx=.9,hp=.12,talk=1).K(td+.55,hy=.1,gx=0,hp=0).K(td+1.35,hy=.55,gx=.9,hp=.12).go()
    def ex(t,u):
        S.t(t);a=ss((t-td+.05)/.16)*(1-ss((t-td-.75)/.22));dn=max(0,t-td-1.0);D((.24,2.85,PZ),.55-.0*a,t,hx=-.52*(1-a)-.05*a,hy=-.95*a+.10*(1-a),hr=.18*a,jaw=.25*(1-a)+.45*seg(dn,.55,.8),sit=1,wag=1.6 if a<.5 else .15,ear=.7*a,pitch=-.10*seg(dn,.4,.75));B((1.12,2.34,2.72+3*math.exp(-(t+.25)*6)-.10*ss(dn/.6)),.05*math.sin(t*2.3)+.10*math.sin(dn*9)*(dn>0)*math.exp(-dn*1.5),yaw=pi,top=24);R_((.10,.62,.66),(.9,8.5,.05),bend=.10,sag=.10,t=t)
    return show(c,[A],lambda t,u:(V((.05,-.55+.25*u,1.02))+hh(t,.7),(-.04,3.0,1.10),0,3.45-.25*u),ex)
