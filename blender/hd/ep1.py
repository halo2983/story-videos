from kit2 import *
OR=['#ff8420']
def cu(p,lens=50,f=1.0):return camera(lens,f)
MC=dict(ms=0,mw=.7,eyes='tired',bh=-.05)
FACE['dead']={**E0,**MC};FACE['aah']={**E0,**dict(eyes='squeeze',mo=.75,ms=-.45,mw=.8,bh=.6,ba=-.5)};FACE['aah2']={**E0,**dict(eyes='squeeze',mo=1.2,ms=-.45,mw=1.0,bh=.9,ba=-.6)}
FACE['shock']['ms']=-.55;FACE['puff']={**E0,**dict(eyes='squeeze',ms=-.5,mw=.7,ba=.5)};FACE['glee']={**E0,**dict(eyes='happy',mo=1.25,ms=1,mw=1.5,bh=.6)};FACE['brag']={**E0,**dict(mo=.9,ms=.6,mw=1.35,ba=1.0,bh=.1)}
GI=dict(gx=0,gy=-.7)
def nosehold(a,t=-1,**k):return a.K(t,'rest','puff',Rp=1.62,Ro=-.42,Re=1.30,Lp=1.62,Lo=-.42,Le=1.30,**k)
def tremble(k=1.0,f=1.0):
    def g(t,q):e=k*(.4+.6*min(1,t/.8));return dict(hx=.012*e*math.sin(t*61*f),hr=.05*e*math.sin(t*47*f),sq=1+.03*e*math.sin(t*39),side=.03*e*math.sin(t*33))
    return g
def baker(**k):
    p=Person('baker',**{**dict(skin='#8a5534',hair='#241a1c',top='#ffffff',pants='#c43a48',shoe='#3a2a2a',style='side',wid=1.18,short=False,cuff='#ffe2c0'),**k});w=mat('#ffffff',.85,bump=.5,bs=20);cyl(.26,.25,.20,(0,.02,p.H/2+.02),w,p.hc);[ball(.15,(math.cos(a)*.15,.02+math.sin(a)*.14,p.H/2+.27),w,p.hc,seg=18) for a in np.linspace(0,2*pi,6)[:-1]];box((p.tw*.70,.03,p.tor*.86),(0,-p.td/2-.012,p.tor*.40),D('#ff8a9a',.8),p.bod,bev=.01);return p
def steam(n=8,seed=2):
    r=random.Random(seed);m=mat('#ffffff',1,em=.5);L=[(ball(1,(0,0,-50),m,seg=14),i/n,r.uniform(.7,1.2)) for i in range(n)]
    for o,*_ in L:o.visible_shadow=False
    def f(t,pos,k=1.0,out=.34):
        for i,(o,p,v) in enumerate(L):q=1 if i%2 else -1;u=(t*1.9*v+p)%1;o.location=(pos[0]+q*(out+.55*u),pos[1]-.05,pos[2]+.25*u*u);z=.085*k*math.sin(pi*min(1,u*1.15+.05))+.001;o.scale=(z*1.2,z,z)
    return f
@shot(0)
def _():
    dtown(1);c=camera(34,1.6);L=[];S=[]
    for i,(p,x,y) in enumerate([(folk(2),0,-.55),(folk(1),-1.02,.35),(folk(0),1.05,.30),(finch(),-.62,1.75),(folk(4),.70,1.9),(folk(3),-1.75,1.6),(teacher(),1.75,1.75)]):a=nosehold(Act(p,x=x,y=y,yaw=-x*.18));a.go(tremble(1.0+.35*(i==0),1+.06*i));L.append(a);S.append((steam(6,i+2),a)) if i<3 else None
    return show(c,L,((.0,-5.0,1.55),(0,0,1.38),(.0,-3.5,1.50),(0,0,1.45)),lambda t,u:[s_(t,a.p.hc.matrix_world.translation) for s_,a in S])
def shop(roof=1):
    r=day();street(seed=2,houses=0);g=empty(None,(0,2.2,0));w=mat('#ffe2b0',.8,bump=.3);t=D('#fff8ec',.6);dk=D('#c43a48',.7);box((4.2,2.6,2.7),(0,1.3,1.35),w,g,bev=.05);box((4.4,2.8,.14),(0,1.3,2.70),t,g,bev=.03);wn=glow('#ffd070',1.3)
    box((1.6,.08,1.15),(-.95,-.02,1.35),t,g,bev=.02);box((1.42,.08,.98),(-.95,-.05,1.35),wn,g,bev=.01);box((1.0,.08,2.0),(1.05,-.02,1.0),t,g,bev=.02);box((.84,.08,1.86),(1.05,-.05,.95),D('#2f8f8a',.5),g,bev=.02)
    for i in range(4):ball(.12,(-1.45+.33*i,-.12,1.02),D('#d08a48'),g,scale=(1.4,1,.8),seg=14)
    for i in range(8):box((.54,.75,.06),(-1.9+.545*i,-.32,2.20),D('#ff5a6a' if i%2 else '#ffffff',.7),g,bev=.02,rot=(.45,0,0))
    rf=empty(g,(0,0,0))
    for q in(-1,1):box((2.75,3.2,.20),(q*1.13,1.3,3.45),dk,rf,rot=(0,q*.60,0),bev=.05);[box((.07,3.24,.08),(q*(.25+.42*k_),1.3,4.15-.285*k_),dk,rf,rot=(0,q*.60,0),bev=.02) for k_ in range(5)]
    meshobj([(-2.05,.02,2.75),(2.05,.02,2.75),(0,.02,4.1),(-2.05,2.58,2.75),(2.05,2.58,2.75),(0,2.58,4.1)],[(0,1,2),(4,3,5)],w,rf,smooth=False);box((1.9,.10,.50),(0,-.08,3.12),D('#8a4a28'),rf,bev=.04);text('BAKERY',.36,(0,-.15,3.12),D('#fff2d0'),rf,ext=.004)
    for q in(-1,1):dup(hs(2 if q<0 else 5),(q*5.0,2.6,0))
    return rf
@shot(1)
def _():
    rf=shop();c=camera(34);a=nosehold(Act(baker(),y=-.1)).go(tremble(2.0,1.2));s_=steam(8)
    def ex(t,u):s_(t,a.p.hc.matrix_world.translation,1.5);rf.rotation_euler=(0,.02*math.sin(t*50)*u,0);rf.location=(0,0,.05*abs(math.sin(t*38))*u)
    return show(c,[a],((.0,-5.6,1.7),(0,0,2.05),(.0,-4.9,1.65),(0,0,2.0)),ex)
@shot(2)
def _():
    rf=shop();c=camera(30);a=Act(baker(),y=-.1).K(-1,'rest','aah2',lean=.5,hp=.2,Lp=-.4,Rp=-.4,Lo=.6,Ro=.6).K(.16,'rest','shock',hp=-.25,gy=1,lean=-.05).K(.7,'shrug','worry',hp=-.3).go();pf=puffs(22,'#ffffff',3,.5);st_=streaks(30,seed=4,w=.02);B=[ball(.11,(0,0,-9),D('#d08a48'),scale=(1.4,1,.8),seg=12) for _ in range(12)]
    def ex(t,u):
        e=max(0,t-.02);rf.location=(.8*e*e,.3*e,7.5*e**.8);rf.rotation_euler=(.4*e,.9*e,.5*e);pf(e+.10,(0,3.2,2.7),2.2,.75,1.4,1.4)
        for i,o in enumerate(B):v=(math.sin(i*2.1)*1.6,-.8-.3*(i%3),4.0+.9*(i%4));o.location=(v[0]*e,3+v[1]*e*2,2.8+v[2]*e-3.6*e*e);o.rotation_euler=(e*7+i,e*5,0)
        st_(t,(0,3.4,2.8),(0,.1,1),1.6,6,1.5,out=1)
    return show(c,[a],lambda t,u:(V((0,-6.0,1.5))+shake(t,0,.14),(0,0,2.35+.9*ss(u))),ex)
def dstage():
    day();street(seed=3);box((3.6,1.5,.36),(0,.9,.18),mat('#b8703a',.7,bump=.4,bs=14),bev=.03);[box((.42,.02,.30),(-1.5+i*.5,.12,.19),D(['#ff4d5a','#ffffff'][i%2]),bev=0) for i in range(7)]
    for q in(-1,1):cyl(.06,.05,3.3,(q*1.75,1.4,.3),D('#e8d8b8'));box((.55,.04,1.0),(q*1.45,1.38,2.9),D('#5a3fb0'),bev=.01)
def tophat(par):
    g=empty(par);h=D('#2c2450',.4);box((.70,.66,.045),(0,0,0),h,g,bev=.02);box((.47,.44,.36),(0,0,.195),h,g,bev=.05);box((.485,.455,.08),(0,0,.06),D('#ffd23f'),g,bev=.02);return g
@shot(3)
def _():
    dstage();c=camera(38);p=mayor();a=nosehold(Act(p,y=.75,z=.36));tr=tremble(2.6,1.3);a.go(lambda t,q:{**tr(t,q),'z':.36+.05*abs(math.sin(t*37))*min(1,t),'y':.75});s_=steam(10);L=[a]
    for i,x in enumerate((-.92,2,.94)):L.append(Act(folk([0,1,5][i]),x=x,y=-1.0,yaw=pi,z=-.62).K(-1,'rest','flat').K(.5+.1*i,'cheeks',lean=-.10).go())
    return show(c,L,((.15,-4.6,1.95),(0,0,1.68),(.05,-3.8,1.9),(0,0,1.80)),lambda t,u:s_(t,p.hc.matrix_world.translation,1.8,.36))
@shot(4)
def _():
    dstage();c=camera(38);h=tophat(None);pf=puffs(16,'#e8e0f0',4,.3);sh=D('#22202c',.3);[box((.30,.42,.14),(q*.17,.70,.43),sh,bev=.05,rot=(0,0,-q*.15)) for q in(-1,1)];s_=steam(6,5);tl=w('mayor')-.06;L=[]
    for i,x in enumerate((-.92,2,.94)):L.append(Act(folk([0,1,5][i]),x=x,y=-1.0,yaw=pi,z=-.62).K(-1,'rest','flat',hp=-.55).K(tl+.05+.05*i,hp=.05).K(tl+.45,hy=(.6,0,-.6)[i]).go())
    def ex(t,u):
        e=min(1,t/tl);b=max(0,t-tl);z=.52+5.2*(1-e*e)+.18*abs(math.sin(min(b*14,pi)))*(b>0);h.location=(.35*(1-e)*math.sin(t*5),.72,z);h.rotation_euler=(.25*(1-e)*math.sin(t*9),.3*(1-e)*math.cos(t*8),t*3*(1-e));pf(t+.45,(0,.7,.5),1.0,.30,.5,1.3)
        for q,o in((-1,0),(1,1)):s_(t*.7,(0,.7,.55),.8,.10)
    return show(c,L,((.05,-4.0,1.75),(0,0,1.45),(.0,-3.2,1.55),(0,.2,.98)),ex)
def mcu(seed=6,lens=50,f=.9,pin=1,red=0,**k):
    dtown(seed,sun=(-.45,-.95,-.30));return camera(lens,f),milo(pin,red=red,**k)
@shot(5)
def _():
    dtown(6);c=camera(30);p=milo();a=Act(p).K(-1,'rest','dead',hp=-.03).go(lambda t,q:dict(side=.015*math.sin(t*3)));st_=streaks(26,'#ffd9a8',.8,3,.008,.5)
    return show(c,[a],((.9,-2.7,.28),(0,0,.98),(.45,-2.1,.34),(0,0,.98)),lambda t,u:st_(t*.5,(0,6,1.6),(0,-1,0),3.0,9,.7,out=1))
@shot(6)
def _():
    c,p=mcu();a=Act(p,yaw=.10).K(-1,'rest','dead').K(w('nine')-.05,hr=.07,bh=.25).K(w('years')+.1,hr=0,bh=0).go();return show(c,[a],((-.35,-2.15,1.08),(0,0,1.10),(-.10,-1.45,1.10),(0,0,1.10)))
def duster(par,loc,rot=(0,0,0)):
    g=empty(par,loc);g.rotation_euler=rot;cyl(.02,.02,.42,(0,0,-.1),D('#8a5a38'),g);m=mat('#ff7ab8',.8,bump=.8,bs=30);[ball(.085-.012*i,(0,0,.34+.10*i),m,g,seg=14,scale=(1,1,.9)) for i in range(4)];return g
@shot(7)
def _():
    dtown(1);c=camera(34);A1=folk(5);A2=folk(0);A3=mum();L=[];duster(A1.arms[1][3],(0,-.10,-.30),(1.3,0,0));duster(A2.arms[1][3],(0,-.10,-.30),(1.3,0,0));m=A3.arms[1][3];cyl(.02,.02,1.5,(0,-.1,-.9),D('#ffd23f'),m);ct=cat(s=.95);ct['g'].location=(.85,-.45,0);ct['g'].rotation_euler=(0,0,.5)
    L.append(Act(A1,x=.80,y=.25,yaw=-.35).K(-1,'rest','strain' if 0 else 'worry',lean=.38,Rp=.75,Re=.25).go(lambda t,q:dict(Ro=.35*math.sin(t*26),lean=.38+.03*math.sin(t*26))))
    L.append(Act(A2,x=-1.35,y=.6,yaw=2.6).K(-1,'rest','smile',Rp=2.6,Re=.2).go(lambda t,q:dict(Ro=.35*math.sin(t*24),z=.05*abs(math.sin(t*12)))))
    L.append(Act(A3,x=-.35,y=-.25,yaw=.5).K(-1,'rest','angry',lean=.25,Rp=.9,Re=.3,Lp=.8,Le=.4).go(lambda t,q:dict(x=-.95+.14*math.sin(t*13),Rp=.9+.25*math.sin(t*13))))
    L.append(Act(milo(),x=.02,y=2.0).K(-1,'rest','dead').go())
    def ex(t,u):ct['eyes'](1);ct['h'].rotation_euler=(0,.05*math.sin(t*26),.1);ct['g'].location=(.45+.02*math.sin(t*26),-.55,0)
    return show(c,L,((.1,-4.9,1.6),(0,0,1.02),(.0,-4.2,1.5),(0,0,1.05)),ex)
@shot(8)
def _():
    dtown(4);c=camera(36);T_=[w('no')-.03,w('no',c=1)-.03,w('no',c=2)-.03];S=[plate(s,(-.10,-.12,1.95-.42*i),.20,'#e2303a',w=1.42,h=.37) for i,s in enumerate(['NO PEPPER','NO PILLOWS','NO CATS'])];box((.09,.06,2.2),(-.10,-.05,1.1),D('#8a5a38'),bev=.01)
    ct=cat(s=1.05);g=ct['g'];sc_=empty(None);box((.46,.18,.32),(0,0,.20),D('#a8562a',.6),sc_,bev=.04);box((.47,.05,.33),(0,0,.20),D('#ffd23f'),sc_,bev=.02);torus(.07,.016,(0,0,.38),D('#5a3420'),sc_,rot=(pi/2,0,0),n=18,k=6);a=Act(milo(),x=-1.0,y=1.9).K(-1,'rest','dead',hy=.3).K(T_[2]+.1,'rest','dead',Rp=2.7,Ro=.3,Re=.3).go()
    def ex(t,u):
        for i,g_ in enumerate(S):e=t-T_[i];z=.001 if e<0 else min(1,e*10)*(1+.25*math.exp(-e*9)*math.cos(e*22));g_.scale=(z,z,z);g_.rotation_euler=(0,(-.04,.03,-.05)[i],0)
        e=max(0,t-T_[2]+.15);x=.75+.85*e;g.location=(x,-.75,.05*abs(math.sin(t*11))*(e>0));g.rotation_euler=(0,.05*math.sin(t*11),pi/2-.35 if e>0 else .1);ct['eyes'](1);ct['h'].rotation_euler=(.12,0,-.9 if t<T_[2]+.5 else 0);sc_.location=(x-.45,-1.0,.03+.05*abs(math.sin(t*11+1))*(e>0));sc_.rotation_euler=(0,.10*math.sin(t*11),-.1)
    return show(c,[a],((.1,-4.9,1.35),(.02,0,1.15),(.1,-4.6,1.3),(.02,0,1.12)),ex)
def showdown(front=1,arm=1,seed=6,gs=5.2,gy=11,k=1.0):
    r=dusk(sun=(-.35,-.95,-.22));field();street(seed=seed,lit=1,n=2,ln=0) if front else None;return r
@shot(9)
def _():
    dusk(sun=(-.35,-.95,-.20));field();c=camera(24);g=giant(6.6);A_=army(9,26,13,1.45,ban=3,clear=0);a=Act(g,y=16).K(-1,'hips','angry',**GI).go(lambda t,q:dict(z=.35*abs(math.sin(t*5.2)),y=16-1.6*t,run=.55,ph=t*.85,side=.05*math.sin(t*5.2)));L=[a]
    for q in(-1,1):
        for j in(0,1):dup(hs((j+q)%6,1),(q*(6.4),-1+4.6*j,0),pi/2*(1 if q<0 else -1))
    for i,(p,x,y) in enumerate([(milo(),0,-1.0),(folk(0),-1.25,-.6),(folk(1),1.2,-.7),(mum(),-2.1,-.1),(finch(),2.1,.0)]):L.append(Act(p,x=x,y=y,yaw=pi).K(-1,'rest','shock',hp=-.35).go(lambda t,q,i=i:dict(hx=.012*math.sin(t*50+i)*(i>0),z=.03*abs(math.sin(t*5.2)))))
    def ex(t,u):
        for o,x,y,p_ in A_:o.location.z=.14*abs(math.sin(t*10.4+p_*.9))
    return show(c,L,lambda t,u:(V((.1,-5.8+.5*u,1.75))+V((0,0,.06*abs(math.sin(t*10.4)))),(0,3,3.35+.3*u)),ex)
def gcu(arm=1,gs=1.0,lens=40,f=0,sun=(-.45,-.95,-.25),feather=1,ay=5.5,rows=6):
    r=dusk(sun=sun);field();A_=army(rows,14,ay,.62*1.0,ban=4) if arm else []
    for o,x,y,p_ in A_:o.scale=(.42,)*3
    return camera(lens,f),giant(gs),A_
@shot(10)
def _():
    c,g,A_=gcu();speak(g,'giant');a=Act(g).K(-1,'hips','brag',talk=1,**GI).K(w('strongest'),'pyell','brag',talk=1,Rp=2.6,Ro=.4,Re=.35,lean=.12,**GI).K(w('fighter'),'point','brag',talk=1,lean=.22,hp=.05,**GI).go(lambda t,q:dict(fs=.35*math.sin(t*6)));return show(c,[a],((.25,-3.3,.40),(0,0,1.42),(.1,-2.7,.45),(0,0,1.48)),lambda t,u:[setattr(o.location,'z',.05*abs(math.sin(t*10+p_*2))) for o,x,y,p_ in A_])
@shot(11)
def _():
    dusk(sun=(-.45,-.95,-.25));field();c=camera(36);g=speak(giant(1.0),'giant');ts=w('sit')-.10;a=Act(g,yaw=.0,y=.1).K(-1,'hips','brag',talk=1,**GI).K(ts-.15,'hips','smug',talk=1,hz=-.20,lean=.35,Ll=1.0,Rl=1.0,Lk=1.35,Rk=1.35,Ls=.35,hp=-.2).K(ts+.12,'hips','glee',talk=1,hz=-.235,lean=.42,hp=-.3,Ll=1.05,Rl=1.05,Lk=1.45,Rk=1.45,Ls=.35).go(lambda t,q:dict(z=0,twist=.10*math.sin(t*9)*(t>ts),fs=.3*math.sin(t*6)))
    H_=[]
    for i,(x,y) in enumerate([(-.50,-.55),(-.0,-.62),(.52,-.55),(-.95,-.35),(.98,-.35),(-.72,-.95),(.72,-.98),(1.4,-.7),(-1.4,-.7)]):o=dup(hs(i%6,1),(x,y,0),0,.105);H_.append((o,x,y))
    for i in range(14):dup(tree(i%3),(-1.5+.23*i,-.98-.10*(i%2),0),i,.10)
    def ex(t,u):
        for i,(o,x,y) in enumerate(H_):o.location.x=x+.006*math.sin(t*55+i)*(t>ts)
    return show(c,[a],((.2,-3.9,.75),(0,0,.98),(.1,-3.2,.62),(0,0,.86)),ex)
@shot(12)
def _():
    dtown(6);c=camera(34);ts=w('step')-.05;L=[Act(milo(),y=.0).K(-1,'rest','dead').K(ts+.5,hy=.5).K(ts+.85,hy=-.3).go()]
    for i,(p,x) in enumerate([(folk(0),-.88),(folk(1),.88),(finch(),-1.85),(teacher(),1.85),(baker(),-2.8),(folk(2),2.8)]):L.append(Act(p,x=x).K(-1,'rest',['worry','shock'][i%2]).K(ts+.02*i,'straps' if 0 else 'rest','grin',lean=-.08).K(ts+.5,'hips' if i%2 else 'rest','smile',hy=.0,gx=0).go(lambda t,q,i=i:dict(y=1.35*ss((t-ts-.02*i)/.30)+.02,run=.7*(ts<t<ts+.32),ph=t*3)))
    return show(c,L,((0,-5.2,1.5),(0,0,1.12),(0,-3.9,1.35),(0,0,1.08)))
@shot(13)
def _():
    c,p=mcu();speak(p,'kid');a=Act(p).K(-1,'rest','dead',hy=.35,talk=1).K(w('great')-.1,'dead',hy=0,hp=.05,talk=1,gy=-.4).go();return show(c,[a],((.1,-1.9,1.10),(0,0,1.09),(.05,-1.6,1.10),(0,0,1.09)))
@shot(14)
def _():
    dusk(sun=(-.35,-.95,-.22));field();c=camera(30);g=speak(giant(4.2),'giant');A_=army(6,16,8,1.2,ban=4);k=milo();a=Act(g,y=4.6).K(-1,'point','brag',talk=1,lean=.30,hp=.25,**GI).K(w('baby')-.12,'hips','glee',talk=1,lean=.12,hp=.12).go(lambda t,q:dict(z=.12*abs(math.sin(t*16))*(t>w('baby')),fs=.3*math.sin(t*7)));b=Act(k,x=-.15,y=-1.3,yaw=pi).K(-1,'rest','dead',hp=-.35).go();return show(c,[a,b],((.55,-3.9,.45),(0,0,2.6),(.45,-3.6,.42),(0,0,2.75)),lambda t,u:[setattr(o.location,'z',.10*abs(math.sin(t*14+p_*3))*(t>w('baby'))) for o,x,y,p_ in A_])
def dangle(F_,t,x=.0,y=-.5,z=1.0,sw=.10,top=(.25,-.2,2.6)):
    s_=sw*math.sin(t*5.2);F_.set([top,(top[0]*.8+s_*.2,y*.6,z+1.0),(x+.12+s_*.6,y*.9,z+.55),(x+.04+s_,y,z+.22),(x-.04+s_*1.3,y-.02,z-.02)],curl=.25)
@shot(15)
def _():
    c,p=mcu(lens=46,f=.0);speak(p,'kid');F_=Feather(None,.17);a=Act(p,yaw=.0).K(-1,'rest','dead',talk=1,gx=.6,gy=.6).K(w('please')-.03,'rest','dead',talk=1,hp=.02,gx=.0).K(w('feather')-.08,'dead',talk=1,hr=-.12,hy=-.18,gx=.7,bh=.4).go();return show(c,[a],((-.25,-2.7,1.15),(.05,0,1.16),(-.15,-2.2,1.12),(.04,0,1.13)),lambda t,u:dangle(F_,t,.13,-.44,1.02,.06))
@shot(16)
def _():
    c,g,A_=gcu(lens=46);speak(g,'giant');a=Act(g).K(-1,'rest','shock',talk=1,Rp=1.3,Re=1.6,Ro=.2,fs=.2).K(w('what'),'rest','sad',talk=1,Rp=2.3,Lp=2.3,Re=1.25,Le=1.25,Ro=.05,Lo=.05,hp=.12,ba=-1.1).K(w('feather',c=1),'worry',talk=1,hr=.14).go(lambda t,q:dict(fs=.4*math.sin(t*4)));return show(c,[a],((.2,-2.9,1.35),(0,0,1.55),(.1,-2.3,1.40),(0,0,1.52)))
@shot(17)
def _():
    dtown(1);c=camera(34);L=[];Q=[];t0=w('put')-.05;cs=['#c8d0dc','#e2483f','#4a78d8','#d8803a','#5ab8a0','#8a8f9c','#ffd23f']
    for i,(p,x,y) in enumerate([(folk(2),0,-.55),(folk(1),-1.02,.35),(folk(0),1.05,.30),(finch(),-.62,1.75),(folk(4),.70,1.9),(folk(3),-1.75,1.6),(teacher(),1.75,1.75)]):
        g=pot(p.hc,p,cs[i]);ti=t0+.07*((i*3)%7);Q.append((g,p,ti));L.append(Act(p,x=x,y=y,yaw=-x*.18).K(-1,'up','flat',Lp=2.9,Rp=2.9,Lo=.12,Ro=.12,Le=.35,Re=.35).K(ti,'flat',Lp=2.45,Rp=2.45,Le=.75,Re=.75,sq=.94).K(ti+.28,'rest','flat',sq=1).go())
    ct=cat(s=1.0);ct['g'].location=(.60,-1.0,0);cp=empty(ct['h'],(0,0,.16));m=mat('#e2483f',.25,metal=.5);cyl(.25,.26,.20,(0,0,.0),m,cp);ct['eyes'](1)
    def ex(t,u):
        for g,p,ti in Q:e=ss((t-ti+.12)/.12);g.location=(0,0,p.H/2+.50*(1-e))
        e=ss((t-t0-.45)/.12);cp.location=(0,0,.17+1.8*(1-e))
    return show(c,L,((.0,-4.4,1.45),(0,0,1.30),(.0,-3.9,1.40),(0,0,1.26)),ex)
@shot(18)
def _():
    c,g,A_=gcu(lens=40);speak(g,'giant');a=Act(g).K(-1,'rest','worry',talk=1,hy=.35,**GI).K(w('everyone')-.05,'worry',talk=1,hy=-.35,bh=.8).K(w('pots')-.06,'shrug','shock',talk=1,hy=0,mo=.5).go(lambda t,q:dict(fs=.3*math.sin(t*5)));P_=[]
    for i,x in enumerate((-.62,-.20,.24,.66)):p=folk(i);p.root.scale=(.34,)*3;pot(p.hc,p,['#c8d0dc','#e2483f','#4a78d8','#ffd23f'][i]);P_.append(Act(p,x=x,y=-1.55,z=.42,yaw=pi).K(-1,'rest','flat',hp=-.3).go())
    return show(c,[a]+P_,((.1,-3.3,1.10),(0,0,1.38),(.05,-3.0,1.10),(0,0,1.36)))
@shot(19)
def _():
    c,p=mcu(lens=44,f=0);F_=Feather(None,.17);st_=streaks(46,'#fff2d8',1.1,5,.010,.5);t0=.18;a=Act(p).K(-1,'rest','dead').K(t0,'aah',hp=-.32,lean=-.12,Lp=-.2,Rp=-.2,Lo=.5,Ro=.5).go(lambda t,q:dict(hx=.006*math.sin(t*60)));return show(c,[a],((-.1,-2.3,1.02),(.02,0,1.12),(-.05,-1.6,1.02),(.0,0,1.13)),lambda t,u:(dangle(F_,t*2,.19,-.42,1.04,.07),st_(t,(0,-.35,1.12),(0,-1,.15),1.6,3.2,1.6,t>t0)))
@shot(20)
def _():
    r=dtown(1);c=camera(24);k=milo();a=Act(k,y=.4,yaw=0).K(-1,'rest','aah',hp=-.32,lean=-.10,Lo=.5,Ro=.5).go();CL=[];rr=random.Random(3)
    for i in range(16):o=cloud(0,0,-60,rr.uniform(1.0,2.0),['#ffb8a0','#ff9cae','#ffd2b0'][i%3],seed=i,em=.35);CL.append((o,rr.uniform(-13,13),rr.random(),rr.uniform(5,9)))
    st_=streaks(50,'#ffe8d8',.9,7,.025,1.5)
    def ex(t,u):
        leanall(-.10-.10*ss(u*2)+.03*math.sin(t*22),'X')
        for o,x,p_,z in CL:q=(p_+t*.55)%1;o.location=(x*(.25+.75*(q)),2+46*q,4.6+z*q*1.4);o.scale=(1.2,2.4,.8)
        for o,x,p_,z in CL:q=1-((p_+t*.55)%1);o.location=(x*(.12+.88*q),1.2+44*q,2.4+(z+3)*q)
        st_(t,(0,.0,1.15),(0,1,.35),6,16,1.1)
    return show(c,[a],((0,-4.4,.50),(0,2,2.75),(0,-4.1,.45),(0,2,2.9)),ex)
@shot(21)
def _():
    dusk(sun=(-.35,-.95,-.22));field();c=camera(32);A_=army(9,14,0,1.0,ban=3);pf=[puffs(12,'#d8b890',i+1,.1) for i in range(3)];st_=streaks(40,'#fff0dc',.9,5,.02,1.2)
    def ex(t,u):
        for o,x,y,p_ in A_:v=2.6*t+1.3*t*t;o.location=(x*(1-.05*t),y+4.6-v*.85+.10*math.sin(t*20+p_*9),.03*abs(math.sin(t*30+p_*9)));o.rotation_euler=(.42+.10*math.sin(t*17+p_*7),0,o.rotation_euler.z)
        for i,f in enumerate(pf):f((t*1.1+i*.33)%1.0,(-2+2*i,1.6-1.5*t,0),1.2,.30,.5,1.0)
        st_(t,(0,-6,.9),(0,1,.1),4,18,1.4)
    return show(c,[],((.3,-5.2,1.35),(0,2,1.05),(.2,-5.4,1.25),(0,2,1.05)),ex)
@shot(22)
def _():
    r=dusk(sun=(-.35,-.95,-.22),c=('#231c5e','#a04a9c','#ffb27a'));c=camera(28);sd=mat('#caa06a',.35,bump=.5,bs=3,coat=.5);meshobj([(-60,-20,0),(60,-20,0),(60,90,0),(-60,90,0)],[(0,1,2,3)],sd);wt=mat('#1f8fb8',.15,coat=.7,bump=.5,bs=2);n=40;Wv=meshobj(np.zeros((n*8,3)),gridfaces(8,n,closed=False,cap=False),wt);fm=[ball(.5,(0,0,0),mat('#ffffff',1,em=.35),seg=12) for _ in range(40)]
    b=empty(None,(1.05,2.8,.30));wd=mat('#b8562e',.6,bump=.4,bs=12);box((1.0,2.5,.55),(0,0,.30),wd,b,bev=.22,seg=4);box((1.12,2.6,.10),(0,0,.56),D('#ffffff'),b,bev=.03);cyl(.05,.04,2.3,(0,0,.5),D('#8a5a38'),b);meshobj([(0,-.05,.95),(0,-.05,2.7),(0,1.1,.95)],[(0,1,2)],D('#ffffff',.8),b,smooth=False);b.rotation_euler=(0,.42,.5)
    Fs=[fish(None,(0,0,0),(0,0,0),s_) for s_ in(1.5,.9,1.1,.8,1.0)];XY=[(-.55,-.9),(.75,-.5),(-1.5,.6),(.2,1.0),(-.6,2.2)];st5=[(cyl(.0,.0,.01,(0,0,-9),sd))];wh=glow('#ffffff',1)
    for x,y,cc in((-1.3,-.6,'#ff7a5a'),(1.25,.3,'#ffb84a')):
        for k_ in range(5):a=k_*2*pi/5;box((.34,.13,.08),(x+.15*math.cos(a),y+.15*math.sin(a),.04),D(cc),bev=.03,rot=(0,0,a))
    def ex(t,u):
        y0=5+16*ss(t/1.0);X=np.linspace(-26,26,n);V_=[]
        for i,(dy,z) in enumerate([(9,2.7),(4,2.8),(1.6,2.75),(.4,2.55),(-.35,2.05),(-.25,1.3),(.15,.6),(-.5,0)]):V_+=[(x,y0+dy+.5*math.sin(x*.7+t*4),1.9*z*(1+.12*math.sin(x*.9+t*5))) for x in X]
        setv(Wv,V_)
        for i,o in enumerate(fm):x=-13+26*i/40;o.location=(x,y0-.25+.5*math.sin(x*.7+t*4),4.4*(1+.12*math.sin(x*.9+t*5))*(1 if i%2 else .97)*(1 if i%3 else .03));o.scale=(.9,.6,.45)
        for i,(f,(x,y)) in enumerate(zip(Fs,XY)):k_=abs(math.sin(t*13+i*1.7));f.location=(x,y,.13+.42*k_);f.rotation_euler=(0,.6*math.sin(t*26+i),(0,pi,0,pi,0)[i]+.35*math.sin(t*13+i))
    return show(c,[],((-.1,-4.6,1.5),(0,2,1.65),(0,-4.3,1.4),(0,2,1.6)),ex)
@shot(23)
def _():
    c,p=mcu(lens=34,f=0);F_=Feather(None,.17);st_=streaks(80,'#fff2d8',1.2,5,.014,.7);a=Act(p).K(-1,'rest','aah',hp=-.30,lean=-.12,Lo=.6,Ro=.6,Lp=-.2,Rp=-.2).K(.12,'aah2',hp=-.42,lean=-.22,Lo=.95,Ro=.95).go(lambda t,q:dict(hx=.012*math.sin(t*66),z=.05+.04*math.sin(t*8)))
    def ex(t,u):leanall(-.16+.03*math.sin(t*23),'X');dangle(F_,t*3,.22,-.38,1.10,.10);st_(t,(0,-.32,1.18),(0,-.3,.2),2.0,3.0,2.2)
    return show(c,[a],lambda t,u:(V((-.1,-2.1+.75*ss(u),.80))+.5*shake(t,0,.05,0),(0,0,1.20),.05*math.sin(t*9)),ex)
@shot(24)
def _():
    c,g,A_=gcu(lens=36,rows=5);speak(g,'giant');st_=streaks(50,'#fff0dc',1.0,6,.014,.8);a=Act(g).K(-1,'up','shock',talk=1,Lp=2.6,Rp=2.6,Le=.7,Re=.7,Lo=.05,Ro=.05,ez=1.2,lean=.18,hp=.05,fd=1.2).go(lambda t,q:dict(hx=.02*math.sin(t*48),fs=.5*math.sin(t*15),fd=1.4+.3*math.sin(t*19),y=-.25*t,hy=.25*math.sin(t*6)))
    def ex(t,u):
        for o,x,y,p_ in A_:o.location=(x,y-2.2*t,.2*abs(math.sin(t*13+p_*7))+.5*p_*t);o.rotation_euler=(.4+.5*math.sin(t*9+p_*9),.4*math.sin(t*8+p_*5),0)
        st_(t,(0,-3.4,.9),(0,1,.1),2.6,8,1.6)
    return show(c,[a],((.15,-3.3,1.10),(0,0,1.42),(.05,-3.0,1.05),(0,0,1.45)),ex)
@shot(25)
def _():
    c,p=mcu();speak(p,'kid');a=Act(p).K(-1,'rest','aah',hp=-.25).K(.10,'rest','dead',hp=.03,talk=1).K(w('alarm')+.25,'dead',hp=0).go();return show(c,[a],((.2,-2.2,1.12),(0,0,1.08),(.12,-1.8,1.11),(0,0,1.09)))
@shot(26)
def _():
    c,g,A_=gcu(lens=38);speak(g,'giant');tk=w('i')-.05;a=Act(g).K(-1,'hips','glee',lean=-.18,hp=-.25).K(tk,'point','grin',talk=1,lean=.15,Rp=1.7).go(lambda t,q:dict(z=.05*abs(math.sin(t*21))*(t<tk),sq=1+.03*math.sin(t*42)*(t<tk),fs=.4*math.sin(t*9)));return show(c,[a],((.15,-3.1,.85),(0,0,1.45),(.05,-2.7,.9),(0,0,1.48)),lambda t,u:[setattr(o.location,'z',.12*abs(math.sin(t*13+p_*4))) for o,x,y,p_ in A_])
def fingers(par=None):
    """giant's finger and thumb; pinch point at origin, hand up and to the right"""
    g=empty(par);sk=mat('#e89a78',.5);t=mat(TE,.65,bump=.4,bs=12);fur=mat('#f2e6cc',.95,bump=1.0,bs=10,sheen=.5);A_=empty(g);B_=empty(g)
    for e,z,q in((A_,.035,1),(B_,-.035,-1)):box((.62,.26,.22),(.33,0,z+q*.10),sk,e,bev=.09,seg=5,rot=(0,q*-.12,0));box((.13,.20,.05),(.09,-.03,z+q*.205),mat('#f7c4a8',.4),e,bev=.02,rot=(0,q*-.12,0)) if q>0 else 0
    box((.62,.50,.60),(.86,.02,.04),sk,g,bev=.14,seg=5);[box((.40,.20,.17),(.62,-.10+.0*i,-.22-.0*i),sk,g,bev=.07,seg=4) for i in range(1)];box((.24,.70,.78),(1.24,.02,.04),fur,g,bev=.10,seg=5);box((1.4,.60,.68),(1.95,.02,.04),t,g,bev=.08);return g,A_,B_
@shot(27)
def _():
    c,p=mcu(lens=46,f=0);tg=w('thing')-.10;ti=w('silly')-.05;g,A_,B_=fingers();a=Act(p).K(-1,'rest','dead',gx=.8,gy=.2).K(ti,'worry',gx=.7,hr=-.04).K(tg,'shock',mo=.0,ms=0,hp=-.02,hr=.05).go(lambda t,q:dict(hx=.010*math.sin(t*42)*(t>ti)))
    def ex(t,u):
        q=p.pin.matrix_world@V((.15,0,0));e=ss((t-.15)/.6);j=.03*math.sin(t*16)*(ti<t<tg);g.location=(q.x+.95*(1-e)+.02+abs(j),q.y,q.z+.45*(1-e)+j);g.rotation_euler=(0,-.32,0);o=.28*(1-ss((t-tg)/.12));A_.rotation_euler=(0,-o,0);B_.rotation_euler=(0,o,0)
    return show(c,[a],((.05,-2.7,1.14),(.16,0,1.10),(.03,-2.0,1.12),(.13,0,1.10)),ex)
@shot(28)
def _():
    dtown(6);c=camera(38);g,A_,B_=fingers();pn=clothespin(None,(0,0,0),1.9);L=[]
    for i,(p,x,y) in enumerate([(folk(1),-.72,1.5),(folk(2),.05,1.9),(folk(0),.80,1.55),(finch(),-1.35,2.4),(baker(),1.45,2.5)]):pot(p.hc,p,['#c8d0dc','#e2483f','#4a78d8','#d8803a','#8a8f9c'][i]);L.append(Act(p,x=x,y=y).K(-1,'rest','shock',hp=-.05).K(w('touched')-.1,'cheeks','shock',hp=-.18,gy=.8,ez=1.25).go(lambda t,q,i=i:dict(hx=.006*math.sin(t*50+i))))
    def ex(t,u):z=1.22+.42*ss(u*1.2);pn.location=(-.24,-1.0,z);pn.rotation_euler=(0,.25*math.sin(t*4)-.1,0);g.location=(-.24+.27,-1.0,z);g.rotation_euler=(0,-.25,0)
    return show(c,L,((0,-3.9,1.45),(.02,0,1.38),(0,-3.5,1.45),(.02,0,1.42)),ex)
@shot(29)
def _():
    c,p=mcu(pin=0,red=1,lens=50,f=.9);a=Act(p).K(-1,'rest','shock',mo=0,ms=0,mw=.5,ez=1.1,bh=.8).K(w('milo')+.05,'worry',hp=.03).go(lambda t,q:dict(hr=.05*math.sin(t*40)*(math.sin(t*7)>.55),hx=.004*math.sin(t*50)))
    def ex(t,u):k=1+.35*max(0,math.sin(t*11))+.5*u;p.nose.scale=(1.05*k,.9*k,.9*k)
    return show(c,[a],((-.05,-1.95,1.10),(0,0,1.10),(-.02,-1.10,1.08),(0,0,1.08)),ex)
@shot(30)
def _():
    dtown(1,n=7);c=camera(26);k=speak(milo(pin=0,red=1),'kid');g=giant(3.6);tb=w('achoo',2)-.02;t0=w('achoo');a=Act(k,x=0,y=.0,yaw=pi*.80).K(-1,'rest','aah2',hp=-.3,lean=-.2).K(t0+.08,'rest','strain',hp=.35,lean=.55,Lp=-.6,Rp=-.6,Lo=.7,Ro=.7,mo=.5).go(lambda t,q:dict(y=-.0-.0*t));b=Act(g,y=6.2,x=.4).K(-1,'hips','smug',**GI).K(t0+.15,'worry').K(tb,'up','shock',Lo=.8,Ro=.8,Ll=.7,Rl=.7,ez=1.2,Lp=1.7,Rp=1.7).go(lambda t,q:dict(z=max(0,t-tb)*9+4*max(0,t-tb)**2,y=6.2+30*max(0,t-tb)**1.1,pitch=-.9*max(0,t-tb),roll=.8*max(0,t-tb)))
    st_=streaks(120,'#ffffff',1.6,8,.03,1.6);R_=[torus(1,.05,(0,0,0),glow('#fff6e0',1.4),n=48,k=8) for _ in range(4)];pf=[puffs(18,'#ffe6d0',i+3,.35) for i in range(3)];ld=light('POINT',(0,1.0,1.0),0,'#fff0d0',.3)
    for o in R_:o.visible_shadow=False
    def ex(t,u):
        e=t-tb;leanall(-.18*max(0,1-t/.25) if e<0 else .30*math.exp(-e*1.0)*(1+.25*math.sin(t*40)),'X');st_(t,(0,.3,.9),(0,1,.12),6,24,2.4,e>0,out=1);ld.data.energy=0 if e<0 else 1400*math.exp(-e*3)
        for i,o in enumerate(R_):q=max(0,e-.09*i);o.hide_render=q<=0;z=.2+9*q**.7;o.scale=(z,z,z);o.location=(0,.4+17*q,1.0+1.5*q);o.rotation_euler=(pi/2,0,0)
        for i,f in enumerate(pf):f(max(0,e)*1.0,(0,4.6+3.2*i,.1),2.6,.8,.9,1.6)
    return show(c,[a,b],lambda t,u:(V((-.75,-3.5-.8*max(0,t-tb),1.0))+shake(t,tb,.30,2.2),(.15,3,1.9+.5*max(0,t-tb))),ex)
def fly(s,**k):
    g=giant(s);return Act(g).K(-1,'up','shock',Lp=1.6,Rp=1.6,Lo=1.0,Ro=1.0,Ll=.6,Rl=-.3,Lk=.7,Rk=.9,ez=1.25,mo=1.2,mw=.9,**k)
@shot(31)
def _():
    dusk(sun=(-.35,-.95,-.24));field();c=camera(28);st=mat('#8f8aa0',.9,bump=.8,bs=4,var=.12);box((30,1.3,3.6),(0,4,1.8),st,bev=.06);[box((.9,1.4,.6),(-13+1.7*i,4,3.85),st,bev=.05) for i in range(17)]
    for q in(-1,1):cyl(1.5,1.4,5.6,(q*5.2,4,0),st,seg=28);cyl(1.75,.02,2.2,(q*5.2,4,5.6),mat('#c4502e',.7),seg=28);dup(banner(),(q*2.4,3.6,3.5),0,.9)
    G_=[folk(0),folk(3)];L=[Act(p,x=x,y=3.75,z=3.6).K(-1,'rest','calm').K(.22,'up','shock',hp=-.45,hy=y).go() for p,x,y in zip(G_,(-1.1,1.1),(-.3,.3))]
    a=fly(2.2).go(lambda t,q:dict(x=-7+15*t/1.0*1.0,y=5.5-1.5*t,z=5.2+3.4*math.sin(min(1,t/1.0)*pi*.8),pitch=.3,roll=5*t,yaw=.4));S=[(dup(soldier(),(0,0,0)),random.Random(i).random(),random.Random(i+50).random(),random.Random(i+90).random()) for i in range(46)];st_=streaks(36,'#fff0dc',1.0,4,.03,2.2)
    def ex(t,u):
        for o,p_,q,r_ in S:x=-13+19*t+7*p_-3.5;o.location=(x,4.5+4*q,4.4+3.8*r_+2.2*math.sin(min(1.2,t)*2.4));o.rotation_euler=(t*9*q+p_*6,t*8*r_+q*6,p_*6);o.scale=(.95,)*3
        st_(t,(-10,6,6),(1,0,.1),4,22,1.6,out=1)
    return show(c,L+[a],((.0,-6.6,3.6),(0,3,5.5),(0,-6.4,3.6),(.2,3,5.7)),ex)
def camel(s=1,c_='#d8a060'):
    g=empty();g.scale=(s,)*3;m=mat(c_,.8,bump=.5,bs=14);box((.62,1.3,.62),(0,0,1.25),m,g,bev=.15,seg=4);[ball(.27,(0,y,1.62),m,g,scale=(1,1,1.15),seg=18) for y in(-.25,.33)];n_=box((.26,.28,.85),(0,-.80,1.65),m,g,bev=.10,seg=4,rot=(-.35,0,0));h=empty(g,(0,-.98,2.15));box((.34,.62,.32),(0,-.16,0),m,h,bev=.09,seg=4);box((.30,.22,.22),(0,-.48,-.05),mat('#f0d0a0',.7),h,bev=.07,seg=4)
    for q in(-1,1):
        ball(.075,(q*.14,-.22,.17),D('#ffffff',.3),h,seg=14);ball(.04,(q*.15,-.28,.18),D('#1a1212',.3),h,seg=10);box((.07,.06,.14),(q*.17,.10,.18),m,h,bev=.02,rot=(0,q*.4,0));[box((.17,.17,1.0),(q*.20,y,.5),m,g,bev=.05) for y in(-.46,.46)]
    return g,h
@shot(32)
def _():
    dusk(sun=(-.35,-.95,-.20),c=('#3a2470','#d0609a','#ffc06a'));c=camera(28);sd=mat('#e8a85a',1,bump=.7,bs=2.2,var=.10);n=70;X=np.linspace(-40,40,n);Y=np.linspace(-8,70,n);meshobj([(x,y,1.3*math.sin(x*.22+y*.16)+.7*math.sin(x*.11-y*.27)-1.2+.02*y) for y in Y for x in X],gridfaces(n,n,closed=False,cap=False),sd)
    for x,y,s_ in((-9,34,8),(7,42,11),(20,50,7)):meshobj([(x-s_,y-s_,0),(x+s_,y-s_,0),(x+s_,y+s_,0),(x-s_,y+s_,0),(x,y,s_*1.25)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],mat('#d8924a',1,bump=.6,bs=1.5),smooth=False)
    o=ball(5,(-3,68,9),glow('#fff0c0',1.5),seg=40);o.visible_diffuse=False;C_=[camel(1.0),camel(.85,'#c88a50'),camel(.6,'#e0b070')];pos=[(-1.15,.6,-.75),(.75,1.4,-.65),(1.75,.2,-.85)]
    for (g,h),(x,y,z) in zip(C_,pos):g.location=(x,y,z);g.rotation_euler=(0,0,-x*.25)
    a=fly(1.5).go(lambda t,q:dict(x=-6.5+13.5*t/1.05,y=4,z=3.5+1.3*math.sin(t*3),pitch=.2,roll=-6*t,yaw=.5));st_=streaks(30,'#fff0dc',1.1,4,.03,2.0);pf=puffs(16,'#f0c080',4,.15)
    def ex(t,u):
        k=ss((t-.15)/.6)
        for i,(g,h) in enumerate(C_):h.rotation_euler=(-.45,0,(.75-1.5*k)*-1*(1 if 1 else 0))
        st_(t,(-9,5,3.5),(1,0,.0),2.5,18,1.8,out=1);pf(t,(-4+8*u,4,-.6),3,.6,.6,1.2)
    return show(c,[a],((0,-5.2,.9),(0,2,1.75),(0,-4.9,.9),(0,2,1.8)),ex)
@shot(33)
def _():
    dusk(sun=(-.45,-.95,-.26));field();c=camera(34);fl=['#ff7ab8','#ffffff','#ffd23f','#ff9a7a'];r=random.Random(2)
    for i in range(44):a=pi*i/43;ball(.13+.05*r.random(),(1.45*math.cos(a),.9+r.uniform(-.08,.08),.4+2.35*math.sin(a)**.8),D(fl[i%4],.8),seg=12)
    [cyl(.06,.06,1.3,(q*1.45,.9,0),D('#ffffff')) for q in(-1,1)];box((1.4,8,.02),(0,-1,.01),D('#ff5a78',.95),bev=0);b=Person('bride',skin='#8a5534',hair='#241a1c',top='#ffffff',pants='#ffffff',skirt=.42,sock='#8a5534',shoe='#ffffff',style='bun',lash=1);gr=Person('groom',skin='#f2b58c',hair='#8a4a24',top='#22263a',pants='#22263a',shoe='#15151c',style='side',short=False);box((.16,.03,.10),(0,-gr.td/2-.01,.52),D('#ff5a78'),gr.bod,bev=.02);n=9;vl=meshobj(np.zeros((n*7,3)),gridfaces(7,n,closed=False,cap=False),mat('#ffffff',.9,em=.15,alpha=.85));bq=empty(b.arms[1][3],(0,-.10,-.34));[ball(.075,(.07*math.cos(a),-.02,.07*math.sin(a)),D(fl[i%4]),bq,seg=12) for i,a in enumerate(np.linspace(0,2*pi,7)[:-1])];tp=w('wedding')-.35
    L=[Act(b,x=-.42,yaw=.45).K(-1,'hold','smile',Lp=.9,Rp=.9).K(tp+.08,'shock',hp=-.4,hy=.1).go(),Act(gr,x=.42,yaw=-.45).K(-1,'hold','smile').K(tp+.10,'shock',hp=-.4,hy=-.1).go(),fly(1.5).go(lambda t,q:dict(x=-5+11*(t-tp)/.95 if t>tp-.3 else -30,y=2.2,z=4.3-.3*math.sin(t*4),roll=-7*t,yaw=.4,pitch=.3))];S=streaks(40,'#ffffff',1.1,4,.025,1.8);pt=[(box((.07,.02,.07),(0,0,-9),D(fl[i%4]),bev=.01),r.uniform(-2,2),r.uniform(0,2.6),r.random()) for i in range(50)]
    def ex(t,u):
        k=ss((t-tp)/.2);M=b.hc.matrix_world;P_=[]
        for i in range(7):
            v=i/6
            for j in range(n):x=(j/(n-1)-.5)*.5*(1+.5*v);q=M@V((x,.16+.05*v,.24-.0*v));P_.append((q.x+k*1.35*v+.10*k*math.sin(t*22+v*5),q.y+.12*v,q.z-(1-k)*1.05*v+k*(.45*v+.14*math.sin(t*24+v*6+j*.5))))
        setv(vl,P_);S(t,(-8,3,3.6),(1,0,0),2.6,17,1.8,t>tp-.2,out=1)
        for o,x,z,p_ in pt:e=max(0,t-tp+p_*.15);o.location=(x+6*e*(.5+p_),.5+p_-.6,z+1.3*e*p_+.1*math.sin(t*9+p_*9));o.rotation_euler=(t*9*p_,t*7,0);o.hide_render=e<=0
    return show(c,L,((0,-5.4,1.3),(0,0,2.15),(0,-5.1,1.3),(0,0,2.3)),ex)
@shot(34)
def _():
    W_,mp,cr=dusk(sun=(-.35,-.6,-.5));c=camera(30);CL=[];r=random.Random(9)
    for i in range(26):o=cloud(0,0,-60,1,'#f4ecff',seed=i,em=.12);CL.append((o,r.uniform(-1,1),r.random(),r.uniform(-1,1)))
    sn=ball(1.5,(0,30,0),glow('#fff4c0',1.8),seg=36);sn.visible_diffuse=False;a=fly(1.0).go(lambda t,q:dict(x=.15*math.sin(t*4),y=0,z=.1*math.sin(t*5),pitch=.75+.12*math.sin(t*3),roll=.35*math.sin(t*2.6),yaw=.25*math.sin(t*2),Lo=1.0+.2*math.sin(t*22),Ro=1.0+.2*math.cos(t*24),fs=1.2*math.sin(t*13),fd=-1.5));st_=streaks(70,'#ffffff',1.2,4,.016,1.3)
    day_=[lin('#2f9aff'),lin('#8fd0ff'),lin('#e8f6ff')];dk=[lin('#231c5e'),lin('#a04a9c'),lin('#ff9a62')];tw=w('yesterday')-.30
    def ex(t,u):
        k=ss((t-tw)/.45);e=cr.color_ramp.elements;D_=lambda i:(*[p_+(q-p_)*k for p_,q in zip(dk[i],day_[i])],1);e[0].color=D_(2);e[1].color=D_(1);e[2].color=D_(0)
        A=3.6-4.4*u;sn.location=(9*math.cos(A),30,4+9*math.sin(A))
        for o,x,p_,z in CL:q=(p_+t*1.1)%1;k_=1.0*min(1,(1-q)*5)+.001;o.location=(x*9*(1-.2*q)+(3.6 if x>0 else -3.6),24-23*q,z*8-1.0);o.scale=(1.3*k_,1.0*k_,.9*k_)
        st_(t,(0,14,1),(0,-1,0),4.5,20,1.9,out=1)
    return show(c,[a],lambda t,u:((.1+.2*math.sin(t*2),-4.3,.4),(0,0,1.0),.18*math.sin(t*2.4)),ex)
MCAM=((.35,-4.6,1.25),(0,0,.95))
@shot(35)
def _():
    moonworld();c=camera(28);E_=earth((-5.5,30,12.5),4.2);tl=w('moon')-.08;a=fly(1.35).go(lambda t,q:(lambda e:dict(x=.45-3.5*(1-e),y=.6+9*(1-e),z=1.62+11*(1-e)**1.2,pitch=(3.0 if e>=1 else 3.0+7*(1-e)),roll=.12,Ll=.6+.4*math.sin(t*20)*(e>=1),Rl=-.3+.4*math.cos(t*20)*(e>=1)))(min(1,t/tl)));pf=[puffs(20,'#c8c4d4',i+2,.1) for i in range(2)];R_=[(ball(.10,(0,0,-9),mat('#a8a4b8',1,bump=.6),seg=8,scale=(1,.8,.7)),random.Random(i).uniform(0,6.28),random.Random(i+9).uniform(.6,1.8)) for i in range(18)]
    def ex(t,u):
        e=t-tl;[f((e+.16)*(e>0)*(.8 if i else 1),(.45,.5,.05),2.5,.36,.8,1.5) for i,f in enumerate(pf)]
        for o,an,v in R_:q=max(0,e);o.hide_render=e<=0;o.location=(.45+math.cos(an)*v*1.7*q,.5+math.sin(an)*v*1.2*q,.1+v*2.2*q-1.1*q*q);o.rotation_euler=(q*6,q*4,an)
        E_.rotation_euler=(0,0,.3*t)
    return show(c,[a],lambda t,u:(V((.3,-5.6,1.4))+shake(t,tl,.22,3.5),(-.1,0,1.75)),ex)
def deck(par):
    s=D('#ff5a78',.85);w_=D('#fff4e0',.85);wd=D('#b8703a')
    for i in range(6):box((.118,1.05,.05),(-.295+i*.118,.25,.60),[s,w_][i%2],par,bev=.01,rot=(.95,0,0));box((.118,.62,.05),(-.295+i*.118,-.42,.30),[s,w_][i%2],par,bev=.01,rot=(.10,0,0))
    for q in(-1,1):box((.05,1.5,.05),(q*.39,.05,.46),wd,par,bev=.01,rot=(.85,0,0));box((.05,1.2,.05),(q*.39,-.10,.30),wd,par,bev=.01,rot=(-.55,0,0))
def moonset():
    moonworld();E_=earth((-6.0,30,11.5),4.4);d_=empty(None,(-.62,.35,0));d_.rotation_euler=(0,0,.35);deck(d_);m=mayor();cu_=empty(m.arms[1][3],(0,-.10,-.42));cu_.rotation_euler=(1.75,0,0);cyl(.07,.09,.11,(0,0,0),D('#ffffff',.3),cu_);torus(.04,.012,(.10,0,.055),D('#ffffff',.3),cu_,rot=(pi/2,0,0),n=16,k=6);cyl(.14,.14,.02,(0,0,-.02),D('#ffffff',.3),cu_)
    sg=empty(None,(-1.55,.9,0));cyl(.03,.03,1.5,(0,0,0),D('#8a5a38'),sg);b=Act(m,x=-.60,y=.12,yaw=.35,hz=-.20,z=.12).K(-1,'rest','smile',Ll=1.35,Rl=1.35,Lk=.7,Rk=.7,lean=-.20,hp=.10,Rp=1.0,Re=1.05,Ro=.0,Lp=.4,Le=.5);return E_,m,b,cu_
@shot(36)
def _():
    E_,m,b,cu_=moonset();speak(m,'mayor');c=camera(40);tk=w('first')-.05;b.K(tk,'smile',talk=1,Rp=.85,Re=.75,hy=-.35,bh=.5).K(w('time')+.35,'peace',Rp=.95,Re=.85,hy=0).go();st_=steam(4,3);return show(c,[b],((-.1,-3.4,1.15),(-.42,0,1.12),(-.2,-2.8,1.15),(-.48,0,1.14)),lambda t,u:(st_(t*.4,cu_.matrix_world.translation+V((0,0,.15)),.5,.02),setattr(E_,'rotation_euler',(0,0,.3*t))))
@shot(37)
def _():
    E_,m,b,cu_=moonset();b.K(.3,'smug',hy=-.5).go();g=speak(giant(.95),'giant');c=camera(36);a=Act(g,x=.72,y=.0).K(-1,'rest','worry',talk=1,Lo=1.2,Ro=1.2,Lp=.3,Rp=.3,Ll=.5,Rl=-.2,Lk=.7,Rk=.9).go(lambda t,q:dict(z=1.78,pitch=pi,yaw=0,roll=0,Ll=.4+.35*math.sin(t*6),Rl=.1-.35*math.sin(t*6),hy=.25*math.sin(t*3),x=.72))
    a.go(lambda t,q:dict(z=1.62,pitch=0,roll=pi,x=.98,y=.25,Ll=.4+.35*math.sin(t*6),Rl=.1-.35*math.sin(t*6),hy=.25*math.sin(t*3)));return show(c,[b,a],((.15,-4.9,1.1),(.20,0,1.0),(.15,-4.5,1.05),(.20,0,.98)),lambda t,u:setattr(E_,'rotation_euler',(0,0,.3*t)))
def after(seed=1,k=.16):
    dtown(seed,sun=(-.45,-.95,-.32));bpy.context.view_layer.update()
    for i,o in enumerate(list(bpy.data.objects)):
        if o.name.startswith('dup'):o.rotation_euler=(MX.Rotation(k*(1+.3*math.sin(i*2.3)),3,'X')@MX.Rotation(.05*math.sin(i*1.7),3,'Y')@MX.Rotation(o.rotation_euler.z,3,'Z')).to_euler()
def swept(p):
    """hair blown straight back/up"""
    if p.hair:p.hair.scale=(1.0,1.15,1.35);p.hair.rotation_euler=(-.35,0,0)
@shot(38)
def _():
    after();c=camera(34);f=speak(finch(),'gp');ps=[(f,-.78,.15,.45),(milo(pin=0,red=1),.25,-.30,0),(folk(1),1.15,.75,-.3),(baker(),-1.45,1.5,.3),(folk(0),.62,1.9,-.1)];L=[]
    for i,(p,x,y,yw) in enumerate(ps):
        swept(p) if i!=1 else 0;a=Act(p,x=x,y=y,yaw=yw).K(-1,'rest',['smile','dead','shock','flat','shock'][i],hr=.0)
        if i==0:a.K(-.5,'smile',talk=1).K(w('bless')-.05,'smile',talk=1,hy=.35,hp=.12,Rp=1.2,Ro=.0,Re=.2)
        L.append(a.go())
    q_=pot(None,f);h=[pot(None,f,c_) for c_ in('#e2483f','#4a78d8')]
    def ex(t,u):
        for i,(g,x,y) in enumerate(((q_,-1.7,-.9),(h[0],1.3,-.8),(h[1],1.8,.6))):g.location=(x,y,.14);g.rotation_euler=(2.9*(i%2),.3,t*9*max(0,1-t)+i)
    return show(c,L,((.05,-4.9,1.4),(-.05,0,1.16),(.03,-4.3,1.35),(-.05,0,1.16)),ex)
@shot(39)
def _():
    after(6);c=camera(50,.9);p=speak(milo(pin=0,red=1),'kid');a=Act(p,yaw=-.15).K(-1,'rest','dead',talk=1,hy=-.3).K(w('you'),'dead',talk=1,hp=.14,ms=.5).K(w('you',2)+.1,'dead',hp=0,ms=.4).go();return show(c,[a],((.0,-2.0,1.10),(0,0,1.09),(.0,-1.75,1.10),(0,0,1.09)))
@shot(40)
def _():
    after(6);c=camera(42);p=speak(milo(pin=0,red=1),'kid');tl=w('left')-.05;L=[Act(p).K(-1,'rest','dead',talk=1).K(tl-.1,'dead',talk=1,Rp=1.85,Ro=-.22,Re=1.15,hr=.06,bh=.5).K(w('nostril',2)+.15,'worry',Rp=1.85,Ro=-.22,Re=1.15,gx=.3).go(lambda t,q:dict(hr=q['hr']+.05*math.sin(t*44)*(t>w('nostril',2)+.25)))]
    for i,(q,x,y) in enumerate([(folk(1),-.75,1.7),(folk(0),.78,1.8),(finch(),-1.45,2.6),(baker(),1.5,2.7)]):swept(q);L.append(Act(q,x=x,y=y).K(-1,'rest','smile').K(w('nostril',2)+.05+.03*i,'cheeks','shock',ez=1.3).go())
    return show(c,L,((.05,-2.9,1.25),(0,0,1.15),(.0,-2.2,1.18),(0,0,1.12)))
@shot(41)
def _():
    after(1);c=camera(30);p=milo(pin=0,red=1);a=Act(p,y=-.4).K(-1,'rest','worry').K(.10,'aah2',hp=-.35,lean=-.18,Lo=.8,Ro=.8).go(lambda t,q:dict(hx=.01*math.sin(t*60)));st_=streaks(70,'#fff2d8',1.2,5,.016,.8);L=[a];Q=[]
    for i,(q,x,y) in enumerate([(folk(1),-.95,1.2),(folk(0),1.0,1.2),(finch(),-1.7,2.4),(baker(),1.8,2.5),(folk(2),.1,3.0)]):L.append(Act(q,x=x,yaw=0).K(-1,'up','wail',tr=0,yaw=pi if i%2 else pi).go(lambda t,q_,y=y,i=i:dict(y=y+3.2*t,run=1.2,ph=t*3.4+i*.3,swing=0,z=.05)));Q.append(q)
    def ex(t,u):st_(t,(0,-.75,1.15),(0,-.4,.3),2.4,4,2.0);leanall2(t)
    return show(c,L,lambda t,u:(V((0,-3.4+.6*ss(u),.85))+shake(t,0,.02,0),(0,0,1.22)),ex)
def leanall2(t):
    for i,o in enumerate(bpy.data.objects):
        if o.name.startswith('dup') and not o.hide_render:
            if 'e0' not in o:o['e0']=list(o.rotation_euler)
            e=list(o['e0']);e[0 if abs(e[2])<.3 else 0]+=.02*math.sin(t*30+i);o.rotation_euler=e
