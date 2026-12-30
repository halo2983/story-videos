from base import *
WALK=dict(run=.62)
def walker(p,x,y0,v,b,face='smile',yaw=0,k=.80,f=1.7,**kw):
    a=Act(p,x=x,yaw=yaw).K(-1,'rest',face,**kw).B(b,k,free=1);ph=p.seed*.13
    return a.go(lambda t,q:dict(y=y0-v*t*math.cos(yaw),x=q['x']+v*t*math.sin(yaw),run=.62,ph=ph+t*f))
@shot(0)
def _():
    day();street();c=camera(34);k=kid();a=Act(k).K(-1,'rest','smile').K(w('battery')-.10,'point','grin',Rp=2.95,Ro=.12,Re=.0,hp=-.16,gy=.8,Lp=.1).B(100,1.0)
    a.go(lambda t,q:dict(y=-.55*t,run=.55*(1-ss((t-w('battery')+.2)/.3)),ph=t*1.9))
    L=[walker(folk(0),-.92,1.7,.75,71,'smile'),walker(folk(1),.90,1.5,.72,38,'calm'),walker(folk(2),.42,2.7,.70,9,'tired'),walker(folk(5),-.55,3.6,.74,86,'joy'),walker(mayor(),1.45,3.4,.66,100,'laugh'),walker(folk(4),-1.65,3.4,.72,54,'calm'),walker(folk(3),.75,5.0,.7,23,'flat')]
    return show(c,[a]+L,lambda t,u:((.10,-3.85-.52*t+.35*(1-ss(t/.5)),1.35),(.05,-.1-.5*t,1.42)))
@shot(1)
def _():
    day();street(seed=2);c=camera(38);t0=.52;h=hearts(8);pl=Plus(8,size=.2)
    a=Act(folk(1),x=-1.05,yaw=.80).K(-1,'hugopen','joy').K(t0,'hug',side=0,hr=.10,x=-.31).B(cnt(12,100,t0+.05,w('hug',2)),.95,at=lambda t:(a.q['x']-.18,0,2.15));b=Act(folk(0),x=1.05,yaw=-.80).K(-1,'hugopen','laugh').K(t0,'hug','joy',hr=-.10,x=.31,lean=.05).B(cnt(8,100,t0+.05,w('hug',2)),.95,at=lambda t:(b.q['x']+.18,0,2.15))
    sq=lambda t:1-.10*math.sin(min(1,max(0,(t-t0)/.3))*pi)
    ap=lambda t:.31+.85*max(0,1-t/(t0+.02))
    a.go(lambda t,q:dict(x=-ap(t),run=1*(1-ss((t-t0+.12)/.15)),ph=t*3.2,sq=sq(t)));b.go(lambda t,q:dict(x=ap(t),run=1*(1-ss((t-t0+.12)/.15)),ph=t*3.2+.4,sq=sq(t)))
    def ex(t,u):h(t,(0,.55,1.5),c,t>t0,.9,1.2,1.1);pl(max(0,t-t0),(0,.25,2.0),c.location,9,t>t0+.05,.75,.7)
    return show(c,[a,b],((0,-4.7,1.55),(0,0,1.42),(0,-3.7,1.5),(0,0,1.45)),ex)
def cone(par,loc):
    g=empty(par,loc);cyl(.012,.075,.24,(0,0,0),D('#e0a050'),g,seg=16);s=empty(g,(0,0,.29));ball(.10,(0,0,0),D('#ff8fb8',.5),s,seg=20);return g,s
def pigeon():
    g=empty();m=D('#8f9ac0');box((.17,.30,.17),(0,0,.17),m,g,bev=.06,seg=4);h=empty(g,(0,-.14,.32));box((.13,.14,.14),(0,0,0),D('#6a78a8'),h,bev=.045,seg=4);box((.04,.08,.03),(0,-.09,-.01),D('#ffb030'),h,bev=.01)
    for q in(-1,1):ball(.016,(q*.066,-.03,.02),D('#1a1414'),h,seg=8);box((.02,.02,.09),(q*.04,0,.045),D('#ff8a5a'),g,bev=0)
    W=[]
    for q in(-1,1):e=empty(g,(q*.08,0,.22));box((.26,.18,.03),(q*.13,0,0),D('#7a86b0'),e,bev=.01);W.append((q,e))
    return g,h,W
@shot(2)
def _():
    day();street(seed=1);c=camera(40);p=folk(3);z=w('zero')+.08;a=Act(p,yaw=.12).K(-1,'rest','joy',Rp=1.35,Ro=-.10,Re=1.25,hp=.05).K(z,'off',hp=.30,hr=.08,lean=.06,Lp=0,blink=0).B(lambda t:1 if t<z else 0,1.05,at=lambda t:(0,-.02,2.42)).go()
    g,s=cone(p.arms[1][3],(0,-.10,-.30));g.rotation_euler=(1.5,0,0);pg,ph,W=pigeon();ld=w('wherever')+.10
    def ex(t,u):
        v=max(0,t-z-.25);s.location=(0,0,.29) if v<=0 else (0,0,.29);M=g.matrix_world
        if v>0:q=M.inverted()@(M@V((0,0,.29))+V((0,-.08*min(v,.4),-4.5*v*v)));s.location=q
        e=ss((t-ld+.45)/.45);T_=p.top();pg.location=V((1.6*(1-e)+T_.x,T_.y+.02,T_.z+.02+1.3*(1-e)**1.5+.0));pg.rotation_euler=(0,0,.5-.3*e);ph.rotation_euler=(.0,.35*math.sin(t*5)*(e>=1),.5*math.sin(t*3.1)*(e>=1))
        for q,o in W:o.rotation_euler=(0,q*(-1.0*math.sin(t*38) if e<1 else 1.45),0)
        x=t-z;
    return show(c,[a],((.25,-3.6,1.55),(0,0,1.40),(.1,-2.75,1.60),(0,0,1.50)),ex)
@shot(3)
def _():
    day();street(seed=3);c=camera(33);t0=w('hugs')-.05;h=hearts(8);m=Act(mayor(),y=-.45).K(-1,'hugopen','laugh',Lp=1.6,Rp=1.6,Lo=1.0,Ro=1.0).K(t0,Lo=.35,Ro=.35,Le=.8,Re=.8,lean=.05).B(100,1.05,at=lambda t:(0,-.4,2.78))
    L=[m.go(lambda t,q:dict(y=-.10-.35*ss(t/t0),run=.7*(1-ss(t/t0)),ph=t*2.4))]
    for i,(j,x0,x1,y,v) in enumerate([(0,-1.35,-.72,.05,31),(1,-.62,-.44,.55,44),(2,.62,.44,.55,12),(4,1.35,.72,.05,57)]):
        a=Act(folk(j),x=x0,y=y,yaw=-x0*.12).K(-1,'rest','calm').K(t0,'rest',['shock','joy','shock','laugh'][i],x=x1,Lp=.2,Rp=.2,Lo=.0,Ro=.0,hr=-x0*.13).B(cnt(v,100,t0,w('town',2)),.72,at=(lambda t,x1=x1,i=i:(x1*(1.0 if abs(x1)>.6 else 1.0),y-.1,2.02+.42*(i in(1,2)))));L.append(a.go(lambda t,q,i=i:dict(sq=1+.05*math.sin(max(0,t-t0)*24+i)*math.exp(-max(0,t-t0)*3)*(t>t0),z=.05*max(0,math.sin((t-t0)*5+i)) if t>t0 else 0)))
    return show(c,L,((0,-5.0,1.7),(0,0,1.62),(0,-4.2,1.6),(0,0,1.66)),lambda t,u:h(t,(0,-.6,1.4),c,t>t0,1.1,1.6,.9))
@shot(4)
def _():
    room('#8fdcc0','#d89858',lower='#5ab898');inday();c=camera(38);box((2.7,.10,1.45),(-.9,2.52,2.15),D('#b8703a'),bev=.03);box((2.5,.06,1.25),(-.9,2.47,2.15),D('#2f7a5a',.9),bev=0);text('HUGS = 100%',.27,(-.9,2.42,2.35),D('#ffffff'),ext=.001);text('CACTUS = ?',.27,(-.9,2.42,1.98),D('#ffe27a'),ext=.001)
    g=empty(None,(.42,0,0));cyl(.30,.38,.52,(0,0,0),D('#e8643a'),g);cyl(.42,.42,.12,(0,0,.46),D('#e8643a'),g);m=D('#4fb04a');K_=[((.36,.36,1.35),(0,0,1.15)),((.42,.20,.20),(.30,0,1.10)),((.20,.20,.48),(.48,0,1.30))]
    for s_,l in K_:box(s_,l,m,g,bev=.09,seg=4)
    r=random.Random(2);nd=D('#fffbe0')
    for i in range(46):a=r.uniform(0,6.28);z=r.uniform(.65,1.75);cyl(.010,.002,.085,(math.cos(a)*.17,math.sin(a)*.17,z),nd,g,seg=5,rot=(math.sin(a)*-1.5,math.cos(a)*1.5,0))
    box((.20,.20,.14),(0,0,1.88),D('#ff5a9a'),g,bev=.05);t0=.55;t1=w('one')+.05
    a=Act(teacher(),x=-.55,yaw=.72).K(-1,'hugopen','peace').K(t0,'hug','strain',x=-.16,Le=.35,Re=.35,hr=.0,lean=.06).K(t1,eyes='dot',ms=.9,ba=-.6,bh=.6,mo=0).B(lambda t:0 if t<t1 else 1,1.0,low=False,at=lambda t:(a.q['x']-.05,-.1,2.40)).go(lambda t,q:dict(z=0,hr=.05*math.sin(t*45)*(t0<t<t1)));pl=Plus(3,size=.30)
    return show(c,[a],((.1,-4.0,1.55),(.05,0,1.42),(.05,-3.1,1.6),(.0,0,1.56)),lambda t,u:(g.__setattr__('rotation_euler',(0,.09*math.exp(-max(0,t-t0)*5)*math.sin((t-t0)*18)*(t>t0),0)),pl(max(0,t-t1),(.20,-.4,1.9),c.location,3,t1<t<t1+.7,.25,.4)))
def armchair(x,y,c='#ff6a5a'):
    g=empty(None,(x,y,0));m=D(c,.85);box((1.5,1.0,.42),(0,.05,.30),m,g,bev=.12,seg=4);box((1.5,.36,1.25),(0,.52,.80),m,g,bev=.14,seg=4)
    for q in(-1,1):box((.30,1.05,.72),(q*.70,.0,.46),m,g,bev=.12,seg=4)
    return g
@shot(5)
def _():
    room('#c8a8f0','#c88850',lower='#a888d8');inday();window(1.45,2.15,cur='#ffd23f');frame(-1.3,2.3);rug(0,-.3,1.7,1.2);c=camera(40);armchair(0,.35);p=finch();ct=cat(s=.74);t0=w('tired')
    a=Act(p,y=.10,hz=-.10).K(-1,'hold','peace',Ll=1.45,Rl=1.45,Lk=1.4,Rk=1.4,Lp=.95,Rp=.95,Lo=-.28,Ro=-.28,Le=.95,Re=.95).K(.9,'joy').B(100,1.0,dz=.30).go();b=Battery(.85);ct['g'].location=(0,-.44,.60);ct['g'].rotation_euler=(0,0,.25)
    def ex(t,u):
        k=1-.04*math.sin(t*9);ct['g'].scale=(.74*(2-k),.74,.74*k);ct['h'].rotation_euler=(.35*ss((t-t0)/.3)+.05*math.sin(t*3),.10,0);ct['eyes'](0 if t>t0 else .0);ct['g'].location=(.05,-.42,.55+.012*math.sin(t*9));b((.50,-.80,.66),3,c.location,t)
    return show(c,[a],((.35,-3.9,1.75),(.05,0,1.28),(.25,-2.9,1.45),(.08,0,1.15)),ex)
def bedroom(kind='night',lamp=1,b=(0,.9),rot=pi/2,q=1):
    """kid's room; bed along the back wall, pillow on the left by default"""
    room('#6f9cf0' if kind!='day' else '#7fb0ff','#c88850',lower='#4a74d0');window(1.15,2.25,1.25,1.35,kind=kind,cur='#ffb030');frame(-1.55,2.55,.75,.95,c='#ff7a5a');rug(.2,-1.0,1.7,1.0,'#ff8a5a')
    g=bed(b[0],b[1],rot);g.scale=(1,1,.65);box((.70,.60,.62),(-2.1,1.55,.31),D('#b8703a'),bev=.05);cyl(.05,.05,.30,(-2.1,1.6,.62),D('#fff4dc'));cyl(.24,.15,.26,(-2.1,1.6,.88),mat('#ffe0a0',.8,em=1.3 if lamp else .15),bev=.01)
    for i in range(3):box((.30,.30,.30),(2.35-.17*(i==2),1.9,.15+.30*(i//2)) if i!=1 else (2.72,1.9,.15),D(['#ff5a6a','#ffd23f','#58c4c0'][i]),bev=.04)
    return g
def sheet(loc,s_,c='#ff8560',par=None):
    q=box(s_,loc,D(c,.85),par,bev=.10,seg=4)
    return q
@shot(6)
def _():
    bedroom('dawn',0);world('#ffd8c0','#fff0e0',.6);light('AREA',(2.6,.2,3.4),150,'#ffd09a',1.4,look=(-.4,.8,.8));light('AREA',(-2.4,-3.2,2.6),85,'#dfe4ff',2.2,look=(0,.8,.9));c=camera(38);t0=w('woke')+.05
    a=Act(kid(1),x=.0,y=.85,z=.02).K(-1,'limp','sleep',Ll=1.5,Rl=1.5,hz=-.02,lean=-.45,hp=.10).K(t0,'up','laugh',lean=-.06,hp=-.14).K(t0+.75,'rest','smile',Lp=.4,Rp=.4,Lo=.35,Ro=.35).B(100,1.2,dz=.30).go(lambda t,q:dict(z=.10+.07*max(0,math.sin((t-t0)*9))*(t>t0)));sheet((0,.38,.50),(1.9,.98,.34));light('AREA',(.4,-3.0,2.8),70,'#fff0e0',1.8,look=(0,.8,1))
    return show(c,[a],((.15,-3.2,1.55),(0,.7,1.20),(.05,-2.35,1.45),(0,.7,1.26)))
@shot(7)
def _():
    day();street(seed=4);c=camera(33);box((3.4,.12,.62),(0,2.9,3.0),D('#3f7ae0'),bev=.04);text('SCHOOL',.42,(0,2.82,3.0),D('#ffffff'),ext=.005)
    for q in(-1,1):box((.2,.2,3.3),(q*1.62,2.95,1.65),D('#ffffff'),bev=.03)
    a=Act(kid(),y=-.35).K(-1,'rest','calm').K(w('ever')-.05,'sad',hp=.20,Lp=.05,Rp=.05,lean=.05).B(97,1.1).go();L=[a];h=hearts(8)
    for q,(i,s_,j) in zip((-1,1),((1,.70,2),(3,.66,5))):
        x=q*1.02;P=folk(j);C=Person('ch%d'%i,**{**FOLK[i],'s':s_,'head':1.2});L.append(Act(P,x=x+q*.12,y=.75,yaw=q*.5*-1).K(-1,'hug','joy',lean=.32,hz=-.10,Ll=.35,Rl=.35,Lk=.7,Rk=.7,Lp=1.15,Rp=1.15,hp=-.05).B(100,.72,dz=.32).go(lambda t,q_:dict(side=.05*math.sin(t*7))));L.append(Act(C,x=x-q*.10,y=.28,yaw=pi-q*.5*-1+q*.25).K(-1,'hug','joy').go())
    return show(c,L,((0,-3.9,1.45),(0,0,1.35),(0,-3.2,1.25),(0,0,1.25)),lambda t,u:(h(t,(0,1.0,1.9),c,True,1.5,1.0,.9)))
def pack(p,c='#3f7ae0'):box((.42,.20,.46),(0,p.td/2+.10,.33),D(c),p.bod,bev=.07);box((.30,.08,.20),(0,p.td/2+.22,.22),D('#ffd23f'),p.bod,bev=.03);[box((.07,.34,.05),(q*.17,0,.605),D(c),p.bod,bev=.01) or box((.07,.02,.42),(q*.17,-p.td/2-.012,.40),D(c),p.bod,bev=.005) for q in(-1,1)]
@shot(8)
def _():
    day();street(0,houses=0,road=0,ln=0);dup(hs(0),(0,2.2,0));dup(hs(3),(-5.0,2.8,0));dup(hs(4),(5.0,2.8,0));meshobj([(-1.6,-9,.005),(-.35,-9,.005),(-.35,2.3,.005),(-1.6,2.3,.005)],[(0,1,2,3)],D('#e4dccb'));box((12,1.6,.06),(0,-1.4,.01),D('#e4dccb'),bev=.02);c=camera(33);k=kid();pack(k);tl=w('left');th=w('home')
    a=Act(k,x=-1.3,y=-1.4,yaw=.9).K(-1,'rest','smile').K(.55,'wave','joy',yaw=1.2).K(tl+.55,'rest','worry',yaw=.75,hy=.25).B(62,.95).go(lambda t,q:dict(x=-1.25+.72*ss(t/1.0),run=.7*(1-ss((t-.8)/.2)),ph=t*2.4));m=mum();B_=box((.40,.16,.30),(.0,-.02,-.40),D('#8a4a2a'),m.arms[1][3],bev=.05)
    b=Act(m,x=-.1,y=.6,yaw=.45).K(-1,'rest','tired').K(.45,'tiredsmile','wave',hy=-.45,Rp=.1,Ro=.1,Re=.1,Lp=2.6,Lo=.35).K(tl+.35,'rest','tired',hy=0,yaw=1.25,hp=.12).B(8,.95).go(lambda t,q:dict(x=.05+.72*ss((t-tl)/1.3)+.10*t,y=.6-1.3*ss(t/1.0),run=.6,ph=t*1.8))
    return show(c,[a,b],((0,-5.0,1.65),(0,0,1.32),(.05,-4.5,1.5),(.05,0,1.26)))
@shot(9)
def _():
    room('#ffd890','#e0a060',lower='#ffb850');inday(1.0);fridge(.25,1.6);c=camera(42);n=plate("dinner's in here\nlove you\nmum x",(.36,.96,1.64),.115,'#3a4ab8',w=.92,h=.66,tilt=-.05);box((.12,.05,.12),(-.02,-.03,.28),D('#ff4d5a'),n,bev=.03);H=heart_mesh('#ff4d6a',.05,n);H.location=(.33,-.03,-.13)
    a=Act(kid(),x=.10,y=.30,yaw=pi).K(-1,'rest','worry',hp=-.12).K(.35,Rp=1.75,Ro=-.15).K(w('fridge')-.25,'sad',yaw=pi-2.5,hy=-.3,hp=.10,Rp=.1,Ro=.06).go()
    return show(c,[a],((.30,-2.6,1.55),(.30,.8,1.32),(.30,-2.2,1.55),(.30,.8,1.32)))
@shot(10)
def _():
    room('#ff8a6a','#e0a060');inday();c=camera(48);t0=w('really')
    a=Act(kid()).K(-1,'rest','sad').K(t0-.15,'fists','angry',hp=.12,lean=.05).K(w('mad')-.03,hp=-.02,ba=1.5,ms=-1.1).B(55,1.05).go(lambda t,q:dict(hx=.012*math.sin(t*60)*(t>t0),sq=1+.02*math.sin(t*50)*(t>t0)))
    return show(c,[a],((0,-2.5,1.25),(0,0,1.17),(0,-1.85,1.14),(0,0,1.16)))
def kitchen():room('#ffd890','#e0a060',lower='#ffb850');inday();fridge(-1.5,2.0);window(1.5,2.3,1.3,1.4,cur='#4fae8e');box((2.6,.7,1.0),(1.6,2.2,.5),D('#ffffff'),bev=.04);box((2.7,.78,.10),(1.6,2.18,1.05),D('#b8703a'),bev=.03)
@shot(11)
def _():
    kitchen();c=camera(36);k=speak(kid(),'kid');t1=w('you');a=Act(k,x=-.52,y=-.05,yaw=.62).K(-1,'pyell','yell',talk=1,lean=.10,hp=-.18).K(w('mum'),Rp=1.5,Ro=.05,Re=.05).K(w('hugs'),Rp=.5,Ro=.7,Re=.7).K(t1-.03,Rp=1.5,Ro=-.25,Re=.0,Lp=-.3,lean=.20,hp=-.24).K(w('do',2)+.05,'angry',tr=.6,talk=0).B(55,.9).go(lambda t,q:dict(z=.06*max(0,math.sin(t*14))*(t>t1)))
    b=Act(mum(),x=.55,y=.45,yaw=-.62).K(-1,'rest','tired',hy=-.15,hp=.12).K(t1,'worry',hp=.20,lean=-.05).B(4,.95).go()
    return show(c,[a,b],((.0,-4.3,1.55),(.02,0,1.38),(0,-3.5,1.42),(0,0,1.34)))
@shot(12)
def _():
    kitchen();c=camera(48);t1=w('sorry');m=speak(mum(),'mum');a=Act(m,yaw=-.22).K(-1,'rest','worry',hp=.15,gx=-.3,gy=-.5).K(w('four')-.1,'tired',hp=.12,ba=-1).K(t1-.15,'tiredsmile',talk=1,hr=.10,ba=-1.0,hp=.08).K(w('bug',2)+.1,'tiredsmile',talk=0,tr=.5).B(4,1.15,sc_=lambda t:1+.22*math.exp(-abs(t-w('four')-.12)*7)).go()
    return show(c,[a],((-.10,-3.1,1.80),(0,0,1.72),(-.05,-2.15,1.72),(0,0,1.70)))
def dusk():
    world('#4a4ac0','#ff9a7a',.62,mid=.40);light('SUN',(0,0,0),1.7,'#ff9a6a',.04,look=(.95,-.15,-.42));light('SUN',(0,0,0),1.5,'#a0a0ff',.1,look=(-.2,.8,-.8));hills(0)
    for i,(x,y,z,s) in enumerate([(-14,60,26,3.6),(12,64,31,4.6),(26,58,22,3.0)]):cloud(x,y,z,s,'#ffb8a8',seed=i,em=.35)
@shot(13)
def _():
    dusk();street(1,1);c=camera(36);m=mum();box((.40,.16,.30),(.0,-.02,-.40),D('#8a4a2a'),m.arms[1][3],bev=.05)
    a=Act(m,x=.1,y=1.2,yaw=pi).K(-1,'rest','tired',hp=.24,lean=.08).B(4,1.0).go(lambda t,q:dict(y=1.0+.9*t,run=.5,ph=t*1.5))
    return show(c,[a],((-.35,-3.2,1.9),(.05,2,1.62),(-.35,-3.35,2.1),(.05,2,1.72)))
def torch(p):
    a=p.arms[1][3];cyl(.05,.05,.24,(0,-.02,-.30),D('#ff4d5a'),a,rot=(pi/2,0,0));cyl(.05,.09,.10,(0,-.26,-.30),D('#ffd23f'),a,rot=(pi/2,0,0));cyl(.075,.075,.015,(0,-.36,-.30),glow('#fff6c8',2.0),a,rot=(pi/2,0,0))
@shot(14)
def _():
    bedroom('night');innight(1.25);c=camera(38);k=kid(1);torch(k);box((.68,.66,.10),(0,0,k.H/2+.03),D('#c0c8d4',.3),k.hc,bev=.04);cyl(.33,.22,.22,(0,.0,k.H/2+.06),mat('#c8d0dc',.25,metal=.7),k.hc);t0=w('decided')
    a=Act(k,y=.10).K(-1,'rest','smug',yaw=.5).K(t0-.1,'hips','angry',yaw=0,Rp=1.12,Ro=.45,Re=.05,ms=.3,lean=-.04).K(w('charging')-.05,hp=.08,ba=1.5,Rp=1.22).B(14,1.0,at=lambda t:(-.22,0,1.86)).go();l=light('SPOT',(0,0,0),150,'#fff0c0',.05,spot=.9);cn=cyl(.08,.55,1.6,(0,0,0),mat('#fff4c0',1,em=.5,alpha=.10),seg=24,bev=.001);cn.visible_shadow=False;sheet((0,1.0,.5),(2.6,1.2,.3))
    def ex(t,u):
        M=k.arms[1][3].matrix_world;p=M@V((0,-.38,-.30));d=(M.to_3x3()@V((0,-1,0))).normalized();l.location=p;q=d.to_track_quat('-Z','Y');l.rotation_euler=q.to_euler();cn.location=p;cn.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    return show(c,[a],((.35,-3.6,1.15),(0,0,1.10),(.2,-2.8,1.05),(0,0,1.12)),ex)
def mug(x,y,z,c):
    g=empty(None,(x,y,z));cyl(.115,.125,.24,(0,0,0),D(c,.4),g,bev=.02);torus(.07,.022,(.145,0,.12),D(c,.4),g,rot=(pi/2,0,0),n=20,k=8);cyl(.10,.10,.012,(0,0,.236),D('#5a3018',.3),g)
    for a,b in((-.03,.02),(.035,-.02)):box((.06,.06,.05),(a,b,.26),D('#ffffff'),g,bev=.015)
    return g
def inbed(p,face='sleep',x=.45,y=-.18,z=.60,pit=-1.20,hp=.42,**k):return Act(p,x=x,y=y,z=z).K(-1,'psleep',face,hp=hp,**k)
def bedset(kind='night',lamp=1,k=1.0):
    """bed pointing away from the wall: pillow at +y, floor on the right side"""
    room('#5f8cf0','#c88850',lower='#3f68c8',left=0,back=2.9);window(-1.0,2.35,1.25,1.35,back=2.9,kind=kind,cur='#ffb030');frame(1.35,2.45,.75,.95,back=2.9,c='#ff7a5a')
    g=bed(0,.55);g.scale=(1,1,.65);box((.66,.60,.62),(2.7,2.35,.31),D('#b8703a'),bev=.05);cyl(.05,.05,.30,(2.7,2.4,.62),D('#fff4dc'));cyl(.24,.15,.26,(2.7,2.4,.88),mat('#ffe0a0',.8,em=1.3 if lamp else .15),bev=.01);sheet((0,.05,.49),(1.84,1.66,.42));box((1.86,.26,.43),(0,.86,.495),D('#fff4dc',.85),bev=.10,seg=4)
    if kind=='night':innight(k,(1.85,2.2,1.25),22 if lamp else 0)
    return g
@shot(15)
def _():
    bedset();c=camera(38);k=kid(1);G3=[mug(0,0,0,q) for i,q in enumerate(['#ff5a6a','#ffd23f','#58c4c0'])];t0=w('three');t1=w('eyes');t2=w('waited')
    a=inbed(k,'smile',x=0,y=.0).K(t1-.05,'strain').K(t2-.05,'peek').B(12,1.0,at=lambda t:(0,1.05,1.75)).go(lambda t,q:dict(pitch=-1.05));box((.9,.6,.10),(-.02,-.62,.74),D('#b8703a'),bev=.03)
    def ex(t,u):
        for i,g in enumerate(G3):
            v=t-(t0+i*.16);e=min(1,max(0,v/.16));g.location=(-.32+i*.29,-.62,.79+1.6*(1-e)**2);z=1+.22*math.exp(-max(0,v-.16)*12)*math.sin(max(0,v-.16)*40);g.scale=(2-z,2-z,z)
    return show(c,[a],((.10,-3.1,2.05),(.0,.4,1.02),(.05,-2.6,2.0),(.0,.4,1.02)),ex)
@shot(16)
def _():
    bedset(k=.85);c=camera(40);k=kid(1);t1=w('three');g=empty(None,(.02,-.60,.86));box((1.02,.34,.46),(0,0,.0),D('#ff5a6a',.4),g,bev=.10,seg=4);box((.86,.02,.32),(0,-.172,0),D('#1a1c2a',.3),g,bev=.02);X=[text(s_,.30,(0,-.19,0),glow('#ffd23f',1.2),g,ext=.001) for s_ in('12:00','3:00')];box((1.4,.7,.10),(.02,-.55,.57),D('#b8703a'),bev=.03)
    a=inbed(k,'shock',x=-.05,y=.0,eo=1.0).K(w('nothing')-.02,'flat',gx=.5).K(t1,'tired').K(w('nothing',c=1),'off',hr=.18).K(w('nothing',2,1)-.05,'shock').B(cnt(11,10,0,1),.95,at=lambda t:(-.1,1.05,1.80)).go(lambda t,q:dict(pitch=-1.02))
    def ex(t,u):X[0].hide_render=t>=t1;X[1].hide_render=t<t1;e=t-t1 if t>=t1 else t;s_=1+.18*math.exp(-e*9);g.scale=(s_,s_,s_)
    return show(c,[a],((.06,-3.2,1.75),(.0,.3,1.10),(.04,-2.9,1.72),(.0,.3,1.10)),ex)
def doorroom(op0,op1,t0,t1,hole=0):
    if hole:
        room('#4a72d8','#a87048',back=4.4);wm,lm,tm=D('#4a72d8',.9),D('#3458b0',.8),D('#ffffff',.6)
        for q in(-1,1):box((3.5,.10,4.2),(q*2.43,2.65,2.1),wm,bev=0);box((3.44,.04,1.25),(q*2.46,2.58,.62),lm,bev=0);box((3.44,.09,.09),(q*2.46,2.56,1.27),tm,bev=.02);box((3.44,.08,.22),(q*2.46,2.56,.11),tm,bev=.02)
        box((1.359,.10,1.45),(0,2.65,3.475),wm,bev=0)
    else:room('#4a72d8','#a87048',lower='#3458b0',back=2.6)
    world('#3a4cb0','#7a86d8',.42);light('AREA',(-2.4,-2.6,3.0),80,'#a0b0ff',1.6,look=(0,1.5,1));g,dk=door(0,2.6,'#e8ecff',0,'#ffd890')
    if hole:
        dk.location.y+=1.75;dk.scale=(3,1,1.6)
        for o in list(sc.objects):
            if o.type=='MESH' and abs(o.location.y-2.57)<.001 and abs(o.location.z-1.465)<.01:
                bpy.data.objects.remove(o)
        for q in(-1,1):box((.17,.16,2.75),(q*.76,2.56,1.375),D('#ffffff',.5),bev=.03)
        box((1.69,.16,.17),(0,2.56,2.835),D('#ffffff',.5),bev=.03)
    l=light('AREA',(0,2.9 if hole else 2.25,2.2 if hole else 1.5),0,'#ffc070',1.1,look=(0,-2,.3));frame(-1.6,2.3);box((1.1,.5,1.0),(1.9,2.3,.5),D('#b8703a'),bev=.04)
    def f(t):e=ss((t-t0)/(t1-t0));g.rotation_euler=(0,0,-(op0+(op1-op0)*e));l.data.energy=95*min(1,(op0+(op1-op0)*e)/1.0)
    return f
@shot(17)
def _():
    t0=w('door')-.05;f=doorroom(0,1.75,t0,t0+.75,1);c=camera(32);a=Act(mum(),y=2.05).K(-1,'rest','tired',lean=.02).go(lambda t,q:dict(x=.0,y=3.75-1.45*ss((t-t0-.10)/1.05),run=.4*(t0+.1<t<t0+1.1),ph=t*1.6));k=quilt_fg()
    a0=a.p
    def ex(t,u):
        f(t);h=t<t0+.02
        if h!=getattr(a0,'hidden',None):a0.hide(h)
    return show(c,[a],((-.25,-2.4,1.05),(0,2,1.25),(-.2,-1.9,1.1),(0,2,1.30)),ex)
def quilt_fg():
    sheet((-.1,-1.5,.28),(2.6,.9,.55));return 0
@shot(18)
def _():
    f=doorroom(1.75,1.75,0,1);c=camera(46);light('AREA',(-1.0,-.6,2.2),62,'#ffe4c8',.9,look=(0,1.6,1.6));f(1);a=Act(mum(),y=1.6).K(-1,'rest','tired',hp=.10).K(w('mum')-.05,'tiredsmile',hr=.09,hp=.14,ba=-.9).go(lambda t,q:dict(y=1.75-.18*t,run=.25,ph=t*1.2))
    return show(c,[a],((-.12,-1.35,1.70),(0,1.6,1.68),(-.08,-.75,1.68),(0,1.6,1.68)))
@shot(19)
def _():
    room('#c8f0e8','#b8d8e0',lower='#8fd8cc',planks=0,h=6);inday(1.05);window(-1.5,2.3,cur='#ff8aa0');box((.62,.05,.62),(1.5,2.55,2.5),D('#ffffff'),bev=.03);box((.44,.05,.14),(1.5,2.51,2.5),D('#ff4d5a'),bev=0);box((.14,.05,.44),(1.5,2.505,2.5),D('#ff4d5a'),bev=0);c=camera(34);h=hearts(9);t0=.22;pl=Plus(8,size=.2)
    a=Act(mum()).K(-1,'hugopen','tiredsmile').K(t0,'hug','laugh',Lo=.30,Ro=.30,Le=.7,Re=.7,Lp=1.2,Rp=1.2).B(cnt(41,90,.15,w('goodbye',2)-.1),1.1,at=lambda t:(0,-.1,2.40)).go();L=[a]
    for i,(j,x,y,yw) in enumerate([(0,-.78,-.10,1.0),(3,.80,-.05,-1.0),(5,-.62,.55,.75),(2,.66,.55,-.75)]):
        d={**FOLK[j],'top':'#dff0ff','pants':'#dff0ff','shoe':'#ffffff','cuff':'#8fc0f0'};p=Person('pt%d'%j,**d)
        if j in(0,3):box((p.W*1.04,p.D*1.04,.10),(0,0,.075),D('#ffffff',.9),p.hc,bev=.03)
        L.append(Act(p,x=x*1.6,y=y,yaw=yw).K(-1,'hugopen','joy').K(t0,'hug',['joy','laugh','peace','joy'][i],x=x,hr=(.10 if x<0 else -.10)).go(lambda t,q,i=i:dict(z=.04*max(0,math.sin(t*8+i*1.7)))))
    return show(c,L,((0,-4.6,1.65),(0,0,1.50),(0,-3.8,1.55),(0,0,1.52)),lambda t,u:(h(t,(0,-.6,1.5),c,t>t0,1.0,1.3,1.0),pl(max(0,t-t0),(0,-.5,2.1),c.location,9,t>t0,.7,.6)))
@shot(20)
def _():
    f=doorroom(1.75,1.75,0,1);f(1);light('AREA',(-1.2,-1.6,2.0),46,'#ffd8b0',1.0,look=(0,.6,1.2));c=camera(36);a=Act(mum()).K(-1,'rest','tiredsmile',hp=.10).B(90,1.05).go(lambda t,q:dict(y=1.5-.75*t,run=.42,ph=.1+t*1.25))
    def cam(t,u):e=ss((t-.25)/(w('ninety')-.1));y=1.5-.75*t;return (-.35,y-3.0+.3*e,.35+1.15*e),(0,y,.20+1.55*e)
    return show(c,[a],cam)
def hugbed(k1,m1,kface,mface,lean=.58,bk=None,bm=None,kk=1.0,lamp=1,kind='night',bt=lambda t:(.20,.95,1.62),mt=lambda t:(1.02,.15,1.78)):
    bedset(kind,lamp,kk);kd=kid(1);m=mum()
    a=inbed(kd,kface,x=.36,y=-.02,z=.60,Lp=.3,Rp=.3)
    if bk is not None:a.B(bk,.92,at=bt)
    b=Act(m,x=1.42,y=.42,yaw=-pi/2,hz=-.26).K(-1,'hug',mface,Lk=1.55,Rk=1.55,Ll=0,Rl=0,lean=lean,Lp=1.55,Rp=1.55,Lo=-.05,Ro=-.05,Le=.45,Re=.45,hp=-.42,hy=.42)
    if bm is not None:b.B(bm,.92,at=mt)
    return a,b
KP=lambda t,q:dict(pitch=-1.05)
@shot(21)
def _():
    a,b=hugbed(0,0,'peek','tiredsmile',lean=.0,bk=10,bm=90,mt=lambda t:tuple(b.p.top()+V((0,0,.28))));t0=w('floor')+.05;t1=w('hugged')-.05
    b.k.k=[];b.K(-1,'rest','tiredsmile',hz=0,lean=.10,hp=.15).K(.30,hz=-.26,Lk=1.55,Rk=1.55,lean=.10).K(t1,'hug','peace',Lk=1.55,Rk=1.55,hz=-.26,lean=.58,Lp=1.55,Rp=1.55,Lo=-.05,Ro=-.05,Le=.45,Re=.45,hp=-.42,hy=.42);a.K(t1-.25,'sleep').K(t1+.25,'peek').K(t1+.45,'shock',hp=.36);a.go(KP);b.go();c=camera(35)
    return show(c,[a,b],((-2.2,-2.5,1.95),(.70,.55,1.10),(-1.45,-1.75,1.75),(.68,.55,.98)))
@shot(22)
def _():
    d=dur();a,b=hugbed(0,0,'shock','peace',bk=cnt(10,66,.05,d),bm=None);a.k.k[0][1].update(gy=.9);a.bat=(Battery(1.25),)+a.bat[1:3]+((lambda t:(.20,.95,1.66)),dict(charge=1));a.go(KP);b.go();c=camera(46);pl=Plus(9,size=.2)
    return show(c,[a,b],((-1.0,-1.9,1.75),(.36,.8,1.22),(-.75,-1.4,1.65),(.34,.8,1.25)),lambda t,u:pl(t+.6,(.24,.85,1.45),c.location,10,True,.5,.6))
@shot(23)
def _():
    d=dur();a,b=hugbed(0,0,'worry','peace',bm=cnt(54,21,0,d),mt=lambda t:tuple(b.p.top()+V((0,0,.30))));b.K(-1,ms=.6).K(d*.5,eyes='tired',ms=.3);b.bat=(Battery(1.15),)+b.bat[1:];a.go(KP);b.go();c=camera(46)
    return show(c,[a,b],((-1.5,-1.6,1.45),(.80,.35,1.22),(-1.05,-1.25,1.38),(.82,.33,1.22)))
@shot(24)
def _():
    room('#ffb8a0','#c88850',lower='#ff9a88',back=2.9);innight(1.2,(1.7,2.2,1.4),30);window(-1.0,2.35,1.25,1.35,back=2.9,kind='night',cur='#ffffff');c=camera(40);wd=D('#ffffff')
    for y in(-.62,.62):
        for i in range(9):box((.07,.07,.78),(-.95+i*.2375,y,.62),wd,bev=.02)
        box((2.05,.10,.10),(0,y,1.03),wd,bev=.03)
    for x in(-1.0,1.0):box((.10,1.34,1.05),(x,0,.60),wd,bev=.04)
    box((1.9,1.2,.22),(0,0,.42),D('#ffe27a'),bev=.08);k=Person('todd',**{**dict(skin='#f2b58c',hair='#4a2c1a',top='#ffd23f',pants='#ffd23f',shoe='#f2b58c',s=.52,head=1.40,style='kid',freck=1,short=False)});d=dur()
    a=Act(k,x=-.10,y=-.05,z=.50).K(-1,'hold','sleep',Ll=1.4,Rl=1.4,hz=-.40,hr=.20).B(cnt(12,100,0,d),.95,at=lambda t:(-.42,-.2,1.86)).go();b=Act(mum(top='#ff8aa8',cuff='#e06a8a',pants='#4a5ad0'),x=.35,y=1.05,yaw=-.35).K(-1,'hug','peace',lean=.55,Lp=1.25,Rp=1.25,Lo=-.15,Ro=.0,Le=.4,Re=.4,hp=.05).B(cnt(88,6,0,d),.95,at=lambda t:(.42,.3,2.12)).go();pl=Plus(6,size=.17)
    return show(c,[a,b],((-.3,-3.9,1.75),(0,.1,1.30),(-.2,-3.2,1.7),(0,.1,1.32)),lambda t,u:pl(t+.6,(-.4,-.3,1.5),c.location,8,True,.4,.6))
@shot(25)
def _():
    room('#c8e8f0','#b8d8e0',lower='#98c8d8',back=2.9,planks=0);innight(1.25,(1.5,2.0,1.6),40);window(-1.1,2.35,1.25,1.35,back=2.9,kind='night',cur='#ff8aa0');c=camera(44);d=dur();g=bed(0,.9,0);m=mum(top='#e8f4ff',cuff='#a8d0f0',pants='#e8f4ff',shoe='#ffffff');b=Act(m,y=.35,z=.10,hz=.02).K(-1,'hold','tearjoy',Ll=1.5,Rl=1.5,Lk=.0,Rk=.0,hp=.34,Lp=.72,Rp=.72,Lo=-.30,Ro=-.30,Le=1.25,Re=1.25,lean=-.05).B(cnt(100,3,0,d),1.0,at=lambda t:(.18,.2,2.18)).go()
    q=empty(m.bod,(.02,-.40,.30));q.rotation_euler=(.25,-1.15,.0);box((.30,.26,.58),(0,0,-.05),D('#ffe27a',.9),q,bev=.11,seg=4);h=empty(q,(0,-.05,.33));fc=Person('nb',s=.01,style=None);sk=fc.sk;box((.30,.26,.28),(0,0,0),sk,h,bev=.09,seg=5);box((.33,.20,.32),(0,.06,.01),D('#ffe27a',.9),h,bev=.10,seg=4);F_=Face(h,.30,.26,.28,dict(hair='#4a2c1a',fk=.72,ex=.085));fc.hide(True);box((.05,.05,.09),(.01,-.06,.17),D('#4a2c1a'),h,bev=.02,rot=(0,.4,0));bb=Battery(.85)
    def ex(t,u):F_({**BASE,**FACE['sleep'],'gx':0,'gy':0,'ms':.7},t,0,1);q.rotation_euler=(.25,-1.15+.05*math.sin(t*3),0);bb((-.16,-.80,.90),cnt(0,100,0,d)(t),c.location,t,charge=1)
    return show(c,[b],((-.15,-3.4,1.95),(0,0,1.45),(-.1,-2.6,1.85),(0,0,1.42)),ex)
@shot(26)
def _():
    d=dur();a,b=hugbed(0,0,'cry','peace',bk=None,bm=cnt(20,3,0,d),mt=lambda t:tuple(b.p.top()+V((0,0,.28))));b.K(.35,'tiredsmile',tr=.5).K(d*.62,'peace',ms=.7);b.bat=(Battery(1.0),)+b.bat[1:];a.go(KP);b.go();c=camera(44)
    return show(c,[a,b],((-1.8,-1.9,1.55),(.62,.45,1.15),(-1.35,-1.6,1.45),(.64,.42,1.15)))
@shot(27)
def _():
    z=w('zero')+.10;a,b=hugbed(0,0,'worry','tiredsmile',bm=lambda t:1 if t<z else 0,mt=lambda t:tuple(b.p.top()+V((0,0,.36))));b.K(-1,blink=0).K(z,'off',hp=.05,hy=.42,hr=.20,Lp=.9,Rp=.6,Le=.15,Re=.15,lean=.74);a.K(z+.12,'shock');b.bat=(Battery(1.30),)+b.bat[1:];a.go(KP);b.go();c=camera(46);L=[o for o in sc.objects if o.type=='LIGHT'];E=[o.data.energy for o in L];wn=sc.world.node_tree.nodes['Background'].inputs[1];w0=wn.default_value
    def ex(t,u):
        k=1 if t<z else .42+.58*math.exp(-(t-z)*7)
        for o,e in zip(L,E):o.data.energy=e*k
        wn.default_value=w0*k
    return show(c,[a,b],((-1.15,-1.5,1.45),(.80,.33,1.22),(-.90,-1.25,1.40),(.82,.30,1.24)),ex)
def floorset(kind='night',k=1.9):
    room('#5f8cf0','#c88850',lower='#3f68c8',back=2.2);window(1.15,2.35,1.25,1.35,back=2.2,kind=kind,cur='#ffb030');frame(-1.5,2.45,.75,.95,back=2.2,c='#ff7a5a');rug(0,-.55,1.9,1.15,'#ff8a5a');g=bed(0,1.15,pi/2);g.scale=(1,1,.65);sheet((.5,1.12,.49),(1.9,1.80,.40));K=[]
    world('#3a4cb0','#7a86d8',.36*k);L=[(light('AREA',(-2.2,-2.6,3.0),66*k,'#aebcff',1.6,look=(0,0,.7)),66*k),(light('AREA',(2.4,-2.4,1.8),20*k,'#b8a0ff',1.8,look=(0,0,.7)),20*k),(lamp_l((-1.8,.9,1.6),16*k),16*k)];D_=light('AREA',(2.6,-1.5,3.0),0,'#ffd8a8',1.5,look=(0,0,.7));D2=light('AREA',(-2.0,-3.2,2.2),0,'#fff0e4',2.2,look=(0,0,.7));B=sc.world.node_tree.nodes;cr=[n for n in B if n.type=='VALTORGB'][0].color_ramp.elements
    c0=[tuple(e.color) for e in cr];c1=[(*lin('#fff0e4'),1),(*lin('#ffe2d4'),1)]
    def dawnf(u):
        for l,e in L:l.data.energy=e*(1-.85*u)
        D_.data.energy=170*u;D2.data.energy=75*u;B['Background'].inputs[1].default_value=.36*k+(.50-.36*k)*u
        for e,a,b in zip(cr,c0,c1):e.color=[p+(q-p)*u for p,q in zip(a,b)]
    return dawnf
def slump(p,face='off',x=.22,**k):return Act(p,x=x,y=.05,hz=-.40).K(-1,'limp',face,Ll=1.45,Rl=1.45,Lk=-.0,Rk=-.0,lean=-.10,hp=.38,hr=-.14,blink=0,Lo=.15,Ro=.15,Lp=.25,Rp=.25,**k)
def kneel(p,face,x=-.42,y=-.12,yaw=.95,**k):return Act(p,x=x,y=y,yaw=yaw,hz=-.26).K(-1,'rest',face,Lk=1.55,Rk=1.55,**k)
def zz(e,a,b):return e
@shot(28)
def _():
    floorset();c=camera(38);k=speak(kid(1),'kid');t1=w('mum',c=1)-.05;a=kneel(k,'worry',x=-.62,y=-.22,talk=1,Lp=1.35,Rp=1.35,Lo=-.1,Ro=-.1,Le=.2,Re=.2).K(t1,'wail',talk=1,lean=.12).B(100,.66,at=lambda t:(-.62,-.2,1.46)).go(lambda t,q:dict(lean=q['lean']+.10*math.sin(t*20)));b=slump(mum()).B(0,.70,at=lambda t:(.30,.05,1.62)).go(lambda t,q:dict(side=.05*math.sin(t*20-.5),hr=-.14+.06*math.sin(t*20-1)))
    return show(c,[a,b],((-.05,-3.3,1.35),(-.12,0,.98),(-.08,-2.75,1.25),(-.14,0,1.0)))
@shot(29)
def _():
    floorset();c=camera(40);t0=w('hugged')-.05;a=kneel(kid(1),'cry',x=-.62,y=-.22).K(t0,'hug',x=-.36,yaw=1.05,hr=.12,Lp=1.35,Rp=1.35,Lo=-.05,Ro=-.05).K(w('nothing'),'wail',hp=-.10).B(100,.62,at=lambda t:(-.55,-.2,1.46)).go();b=slump(mum()).B(0,.70,at=lambda t:(.32,.05,1.62),sc_=lambda t:1+.2*math.exp(-abs(t-w('nothing')-.1)*8)).go()
    return show(c,[a,b],((-.1,-2.9,1.3),(-.08,0,1.02),(-.1,-2.5,1.25),(-.06,0,1.05)))
def pair(kf,mf,mum_hug=0,kx=-.34,bk=100,bm=0,talk=0):
    k=kid(1);m=mum();a=kneel(k,kf,x=kx,y=-.20,yaw=1.0).K(-1,'hug',kf,Lk=1.55,Rk=1.55,hr=.16,Lp=1.40,Rp=1.40,Lo=-.12,Ro=-.12,Le=.6,Re=.6,lean=.06).B(bk,.62,at=lambda t:(-.52,-.2,1.46));b=slump(m,mf).B(bm,.64,at=lambda t:(.32,.05,1.64));return a,b
@shot(30)
def _():
    dw=floorset();c=camera(42);a,b=pair('cry','off');a.K(w('always'),'cry',eyes='shut',ms=-.6,sq=1.0,lean=.10,Le=.75,Re=.75);a.go(lambda t,q:dict(hx=.006*math.sin(t*19)));b.go()
    def cam(t,u):e=ss(u);an=-.42+.62*e;r=3.0-.65*e;return (math.sin(an)*r-.05,-math.cos(an)*r,1.40-.12*e),(-.08,0,1.05)
    return show(c,[a,b],cam,lambda t,u:dw(.45*ss((t-1.1)/1.8)))
HUGM=dict(Lp=.30,Lo=.42,Le=.75,Rp=.88,Ro=-.62,Re=.95)
@shot(31)
def _():
    dw=floorset();c=camera(42);a,b=pair('cry','off',bm=None);T_=[(0,0),(w('ten'),0),(w('ten')+.22,10),(w('fifty')+.05,14),(w('fifty')+.30,50),(w('hundred')+.05,56),(w('hundred')+.40,100)];v=lambda t:float(np.interp(t,[x for x,_ in T_],[y for _,y in T_]));b.bat=(Battery(.80),v,.3,lambda t:(.26,.0,1.70),dict(charge=lambda t:float(v(t)<100),low=False));a.K(w('ten')+.1,'shock',tr=.8,gy=.8,hp=-.15,gx=.6).K(w('hundred')+.15,'tearjoy');b.K(w('fifty'),hp=.20,hr=-.05).K(w('hundred')+.10,'tired',hp=.05,ms=.3);a.go();b.go();h=hearts(10,s_=.055);pl=Plus(9,size=.2)
    return show(c,[a,b],((.0,-2.95,1.35),(-.06,0,1.16),(-.02,-2.6,1.36),(-.06,0,1.20)),lambda t,u:(dw(.45+.35*u),h(t,(.05,-.1,1.2),c,t>w('ten')+.1,.85,1.0,1.1),pl(max(0,t-w('ten')),(.05,-.1,1.35),c.location,10,t>w('ten'),.62,.6)))
@shot(32)
def _():
    dw=floorset('dawn');c=camera(42);a,b=pair('tearjoy','tearsmile',bk=100,bm=100);b.K(-1,'hold','tired',Ll=1.45,Rl=1.45,hp=.05,hr=-.10,**HUGM).K(.35,'tearsmile',hy=-.35);a.K(-1,'shock',tr=.8,hp=-.20,gy=.9).K(w('never'),'tearjoy');a.bat=(Battery(.66),lambda t:100,.3,lambda t:(-.52,-.25,1.46),dict(sc_=lambda t:1+.2*math.exp(-abs(t-w('never')-.05)*7)));a.go();b.go()
    return show(c,[a,b],((-.35,-2.85,1.45),(-.10,0,1.20),(-.25,-2.45,1.42),(-.10,0,1.20)),lambda t,u:dw(.85))
@shot(33)
def _():
    dw=floorset('dawn');c=camera(38);a,b=pair('peace','peace',bk=100,bm=100);b.K(-1,'hold','peace',Ll=1.45,Rl=1.45,hp=.10,hr=-.16,hy=-.35,**HUGM).K(w('just'),'tearjoy',eyes='shut',mo=0,ms=1,Re=1.15);a.K(-1,'joy',tr=.7);a.go(lambda t,q:dict(side=.045*math.sin(t*2.6)));b.go(lambda t,q:dict(side=.045*math.sin(t*2.6)));h=hearts(12,s_=.055)
    def cam(t,u):e=ss(u);an=.30-.52*e;r=2.65+.95*e;return (math.sin(an)*r,-math.cos(an)*r,1.30+.35*e),(-.05,0,1.05+.12*e)
    return show(c,[a,b],cam,lambda t,u:(dw(1),h(t,(0,.1,1.1),c,True,1.0,1.3,.7)))
@shot(34)
def _():
    dw=floorset('dawn');c=camera(46);a,b=pair('tearjoy','tearsmile',bk=100,bm=100);speak(b.p,'mum');b.K(-1,'hold','tearsmile',Ll=1.45,Rl=1.45,hp=.16,hr=-.10,hy=-.55,talk=1,**HUGM).K(w('asleep',2),'tearjoy',talk=0,hr=-.18);a.K(-1,'tearsmile',yaw=.80,hp=-.20,hy=.10).K(w("you're"),'worry',ms=.9,tr=.6).K(w('asleep',2)+.02,'laugh',tr=.7,hp=-.05,yaw=.55);a.go();b.go()
    return show(c,[a,b],((-.45,-3.0,1.45),(-.10,0,1.20),(-.30,-2.6,1.38),(-.10,0,1.20)),lambda t,u:dw(1))
@shot(35)
def _():
    day();street(0,houses=0,road=0,ln=0);dup(hs(0),(0,2.4,0));dup(hs(3),(-5.0,2.8,0));dup(hs(4),(5.0,2.8,0));meshobj([(-1.6,-9,.005),(.8,-9,.005),(.8,2.3,.005),(-1.6,2.3,.005)],[(0,1,2,3)],D('#e4dccb'));c=camera(34);k=kid();pack(k);h=hearts(8);t1=w('yep')
    a=Act(k,x=-.62).K(-1,'rest','laugh',Rp=.35,Ro=.30,Re=.0).K(t1-.05,'joy',hy=.4).K(t1+.35,'laugh',hy=0).B(100,.98).go(lambda t,q:dict(y=1.2-.95*t,run=.75,ph=t*2.2,z=.10*abs(math.sin(t*7)),swing=.4));b=Act(mum(1,top='#ffd23f',cuff='#ffb030',pants='#3f7ae0'),x=.28).K(-1,'rest','smile',Lp=.10,Lo=.32,Le=.0).K(t1,'joy',hy=-.35).K(t1+.4,'laugh',hy=0).B(100,.98).go(lambda t,q:dict(y=1.2-.95*t,run=.6,ph=t*1.75,swing=.3))
    return show(c,[a,b],lambda t,u:((.0,-3.3-.75*t,1.50),(-.12,1.0-.95*t,1.42)),lambda t,u:h(t,(-.1,.9-.95*t,1.3),c,True,.9,1.2,.8))
@shot(36)
def _():
    day();street(seed=2);c=camera(40);k=kid();t1=w("she's")-.05;a=Act(k,x=-.34).K(-1,'point','grin',Rp=1.52,Ro=-.12,lean=.10,hp=.05).K(w('hug')+.0,'hugopen','laugh').K(t1,'rest','smug',blink=0,yaw=.18,hy=.35,hp=-.10,gy=.7,gx=.6,Rp=1.9,Ro=.15,Re=.2).K(w('four'),'worry',ms=.6).go();b=Act(mum(1,top='#ffd23f',cuff='#ffb030',pants='#3f7ae0'),x=.62,y=.55).K(-1,'wave','smile',Lp=.1,Lo=.06).K(t1,'rest','tiredsmile',eyes='dot',hy=-.2,hp=-.05).go();B=Battery(1.75)
    def ex(t,u):
        e=t-t1;y=0 if e<0 else math.exp(-e*7)*math.cos(e*17);B((.10,-.75,2.02+(3.0 if e<0 else y*1.2)),4,c.location,t,show=e>-.02,low=False)
    return show(c,[a,b],((.05,-4.0,1.45),(.08,0,1.35),(.05,-3.5,1.45),(.08,0,1.42)),ex)
