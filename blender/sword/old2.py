from oldshots import *
SHOTS.clear()
GOLD='#ffc21a'
class Bell:
    """golden bell that drops in over a head and rings; value = ring time"""
    def __init__(s,k=1.0,word=1):
        s.k=k;s.g=empty();s.b=empty(s.g,(0,0,.30));m=mat(GOLD,.22,metal=.55,em=.22);d=mat('#e08a10',.3,metal=.5,em=.12);b=s.b
        cyl(.30,.17,.30,(0,0,-.42),m,b,bev=.03);ball(.172,(0,0,-.13),m,b,seg=28);torus(.30,.038,(0,0,-.41),m,b,n=40,k=12);torus(.235,.014,(0,0,-.27),d,b,n=36,k=8);ball(.075,(0,0,-.47),d,b,seg=18);torus(.055,.022,(0,0,.06),d,b,rot=(pi/2,0,0),n=20,k=8)
        r=D('#ff4d5a',.5)
        for q in(-1,1):box((.17,.07,.12),(q*.10,-.02,.03),r,b,bev=.03,rot=(0,q*.35,0))
        ball(.045,(0,-.05,.03),r,b,seg=12);s.R=[]
        for q in(-1,1):
            for j in(0,1):
                P=[(q*(.44+.13*j)*math.cos(a),-.05,-.02+(.44+.13*j)*math.sin(a)-.12) for a in np.linspace(-.42,.42,9)];o=tube([V(p) for p in P],.022,6,glow('#ffffff',1.0),s.g);s.R.append((o,j))
        s.t=None
        if word:
            s.t=empty(s.g,(0,-.10,.50));a=text('DING!',.26,(0,-.02,0),glow('#ffe14a',1.0),s.t,ext=.001);o=text('DING!',.26,(0,0,0),glow('#1a1020',1.0),s.t,ext=.001);o.data.offset=.024
        s.all=[o for o in s.g.children_recursive if o.type!='EMPTY']
        for o in s.all:o.visible_shadow=False;o.hide_render=True;o.visible_diffuse=False
    def __call__(s,pos,t0,cam,t,quiet=0,**kw):
        e=t-t0;h=e<-.16
        for o in s.all:o.hide_render=h
        if h:return
        d=cam-V(pos);yaw=math.atan2(d.x,-d.y);z=s.k*(min(1,(e+.16)/.14)*(1+.22*math.exp(-max(0,e)*7)*math.cos(e*20)))+.001;s.g.location=V(pos);s.g.scale=(z,z,z);s.g.rotation_euler=(-math.atan2(d.z,math.hypot(d.x,d.y)),0,yaw)
        s.b.rotation_euler=(0,(.62 if not quiet else .35)*math.exp(-max(0,e)*1.7)*math.sin(max(0,e)*17),0)
        for o,j in s.R:o.hide_render=not(0<e<.9 and math.sin(e*17+j*1.2)>-.2)
        if s.t:u=max(0,e);k=min(1,u*9)*(1+.25*math.exp(-u*9)) if e>0 else .001;s.t.scale=(k,k,k);s.t.rotation_euler=(0,-.10+.04*math.sin(e*14),0)
def bell(a,t0,k=.95,at=None,dz=.32,**kw):a.bat=(Bell(k,kw.pop('word',1)),lambda t:t0,dz,at,kw);return a
SK='#a8693f'
def dino(p,k=1.0):
    g=p.hc;W,Dp,H=p.W,p.D,p.H;m=P('#46c45e',r=.65);y=D('#ffd23f',.6)
    box((W*1.17,Dp*.92,.12),(0,Dp*.13,H/2+.035),m,g,bev=.05,seg=4);box((W*1.17,.11,H*1.12),(0,Dp/2+.035,.0),m,g,bev=.045,seg=4)
    for q in(-1,1):
        box((.085,Dp*.88,H*1.08),(q*(W/2+.035),Dp*.13,0),m,g,bev=.035,seg=4);e=(q*W*.30,-Dp*.14,H/2+.14);ball(.082,e,m,g,seg=18);ball(.060,(e[0],e[1]-.040,e[2]+.012),D('#ffffff',.3),g,seg=16);ball(.030,(e[0]+q*-.006,e[1]-.090,e[2]+.012),D('#1d1412',.3),g,seg=12)
        for j in(0,1):box((.050,.03,.060),(q*(.055+j*.12)*W/.6,-Dp*.36,H/2-.035),D('#ffffff',.4),g,bev=.012,rot=(0,pi/4,0))
    for i,(yy,zz,r) in enumerate([(-.02,H/2+.13,0),(.13,H/2+.12,.15),(Dp/2+.08,H/2-.04,.9),(Dp/2+.12,H/2-.22,1.4)]):box((.055,.13,.13),(0,yy,zz),y,g,bev=.02,rot=(pi/4+r,0,0))
    for i,x in enumerate(np.linspace(-.36,.36,5)):ball(.062,(x*W,-Dp/2-.005,H/2-.055-.012*(i%2)),D('#241a1c',.5),g,seg=12)
def belly(p,c='#b8f0a0'):box((p.tw*.60,.03,p.tor*.70),(0,-p.td/2-.002,p.tor*.42),D(c),p.bod,bev=.012);[box((p.tw*.50,.02,.016),(0,-p.td/2-.018,z),D('#7ad070'),p.bod,bev=0) for z in(.18,.30,.42)]
def boy(s=.70,head=1.24,**k):
    p=Person('boy',**{**dict(skin=SK,hair='#241a1c',top='#46c45e',cuff='#2fa048',pants='#3a5ad0',shoe='#ffffff',s=s,head=head,style=None,short=False),**k});dino(p);belly(p);return p
def man(**k):
    p=Person('man',**{**dict(skin=SK,hair='#241a1c',top='#46c45e',cuff='#2fa048',pants='#3a5ad0',shoe='#ffffff',s=1.03,style='curly',short=False),**k});belly(p);H=P('#46c45e',r=.65);box((.50,.20,.17),(0,p.td/2+.02,p.tor+.02),H,p.bod,bev=.06)
    for q in(-1,1):box((.02,.02,.20),(q*.085,-p.td/2-.025,.50),D('#ffffff'),p.bod,bev=.006)
    for z in(.10,.26,.42):box((.05,.12,.12),(0,p.td/2+.03,z),D('#ffd23f'),p.bod,bev=.02,rot=(pi/4,0,0))
    return p
def gramps(old=0,young=0,cap=1,**k):
    wh='#f4f2f6' if not young else '#2a1f22';p=Person('gramps',**{**dict(skin=SK,hair=wh,top='#e2483f' if not old else '#4a78d8',cuff='#fff4dc',pants='#7a5a48',shoe='#4a3428',style='bald',short=False,mz=-.128,brow=wh,bw=.012,s=1.0 if not old else .95),**k});g=p.hc
    for q in(-1,1):box((.150,.06,.066),(q*.068,-p.D/2-.024,-.078),D(wh,.7),g,bev=.028,rot=(0,q*.24,0))
    glasses(p,'#3a2c30',.066);b=p.bod;y=-p.td/2;meshobj([(-.10,y-.004,.60),(.10,y-.004,.60),(0,y-.004,.42)],[(0,2,1)],D('#fff4dc'),b,smooth=False)
    if not old:
        for i in range(3):
            for j in range(3):box((.085,.012,.085),(-.18+.18*j,y-.001,.09+.13*i),D('#ffb84a' if (i+j)%2 else '#c43830'),b,bev=0,rot=(0,pi/4,0))
    else:
        for z in(.34,.20,.08):ball(.022,(0,y-.012,z),D('#ffd23f'),b,seg=10)
    if cap:
        c=D('#6b5648' if not young else '#3f6a8a',.85);box((p.W*1.13,p.D*1.12,.13),(0,.015,p.H/2+.055),c,g,bev=.06,seg=4);box((p.W*.92,.17,.045),(0,-p.D/2-.085,p.H/2+.005),c,g,bev=.02,rot=(.18,0,0));ball(.03,(0,.01,p.H/2+.125),c,g,seg=10)
    return p
def cane(p,side=1):cyl(.022,.022,.86,(0,-.05,-.98),D('#8a5a38'),p.arms[side][3]);torus(.06,.022,(0,-.11,-.13),D('#8a5a38'),p.arms[side][3],rot=(0,pi/2,0),n=20,k=8)
def bob(q):return q['run']*(.045*abs(math.cos(q['ph']*2*pi))-.02)
def ride(a,b,extra=None):
    """b sits on a's shoulders (a must be listed before b)"""
    A,B_=a.p,b.p;dz=A.c['s']*(A.leg+A.tor)+.27-B_.c['s']*B_.leg
    def f(t,q):
        k=a.q;d=dict(x=k['x']+.02*math.sin(t*5),y=k['y']+.17,z=k['z']+dz+k['hz']+bob(k),yaw=k['yaw'],side=.05*math.sin(t*6.2));d.update(extra(t,q) if extra else {});return d
    return f
SIT=dict(Ll=1.42,Rl=1.42,Lk=1.25,Rk=1.25,Ls=.72)
HOLDL=both(1.35,.10,1.55)
def note_mesh(c):
    g=empty();m=glow(c,1.0);o=[ball(.055,(q*.09,0,0),m,g,scale=(1.25,.35,.9),seg=14) for q in(-1,1)]+[box((.024,.02,.24),(q*.09+.05,0,.12),m,g,bev=0) for q in(-1,1)]+[box((.205,.02,.055),(.05,0,.235),m,g,bev=0,rot=(0,-.12,0))]
    for x in o:x.visible_shadow=False
    return g
def notes(n=8):
    L=[(note_mesh(['#ffffff','#ffe14a','#ff8ab0','#8ae0ff'][i%4]),i) for i in range(n)]
    def f(t,pos,cam,on=True,sp=.75,rise=.9):
        for g,i in L:
            u=(t*.95+i/n)%1.0
            for o in g.children:o.hide_render=not on
            q=1 if i%2 else -1;g.location=V(pos)+V((q*(.35+sp*u),-.1,u*rise+.10*math.sin(u*9+i)));z=1.05*min(1,u*7)*(1-max(0,u-.75)*4)+.001;g.scale=(z,z,z);g.rotation_euler=(0,.35*math.sin(t*7+i),0)
    return f
def confetti(n=60,seed=3):
    r=random.Random(seed);L=[(box((.06,.012,.09),(0,0,0),glow(['#ff4d6a','#ffd23f','#4ac0ff','#6ad86a','#b06af0'][i%5],.9),None,bev=0),r.uniform(-1.5,1.5),r.uniform(-1.6,1.0),r.random(),r.uniform(.6,1.1)) for i in range(n)]
    def f(t,top=3.0):
        for i,(o,x,y,p,v) in enumerate(L):u=(t*v*.6+p)%1;o.location=(x+.12*math.sin(u*12+i),y,top*(1-u));o.rotation_euler=(u*14+i,u*9,i)
    return f
def fish(par=None,loc=(0,0,0),rot=(0,0,0),s=1):
    g=empty(par,loc);g.rotation_euler=rot;g.scale=(s,s,s);m=mat('#5a9ae0',.25,coat=.5);box((.52,.13,.22),(0,0,0),m,g,bev=.06,seg=4);box((.44,.135,.10),(0,0,-.055),D('#e8f2ff',.3),g,bev=.045);[box((.20,.05,.10),(.33,0,q*.06),m,g,bev=.02,rot=(0,-q*.6,0)) for q in(-1,1)];box((.14,.04,.12),(.02,0,.13),m,g,bev=.02,rot=(0,.5,0))
    for q in(-1,1):ball(.032,(-.17,q*.062,.04),D('#ffffff'),g,seg=12);ball(.017,(-.175,q*.085,.04),D('#111111'),g,seg=8)
    return g
def sitk(p,face,x,y,**k):return Act(p,x=x,y=y).K(-1,'rest',face,**k)
def cafe():
    day();street(seed=1);wd=D('#ffffff',.6);cyl(.78,.78,.07,(0,-.25,.86),D('#ffffff',.5));cyl(.06,.06,.86,(0,-.25,0),D('#3a4460'));cyl(.32,.32,.03,(0,-.35,.93),D('#ffd8e0',.4))
@shot(0)
def _():
    day();street();c=camera(33);t0=w('rings')-.02;f=folk(2);a=Act(f).K(-1,'rest','joy').K(t0-.12,'smile').K(t0+.05,'cheeks','shock',hp=-.16,gy=1).K(w('last'),'shrug','worry',hp=-.05,gy=0);bell(a,t0,1.15)
    a.go(lambda t,q:dict(y=.25-.65*min(t,t0),run=.62*(1-ss((t-t0+.15)/.2)),ph=t*1.8));L=[a]
    for i,(p,x,y,yw,v) in enumerate([(folk(0),-.95,1.1,.35,.5),(folk(1),.98,1.0,-.35,.5),(folk(4),-.55,2.3,.2,.5),(folk(5),.60,2.4,-.2,.5),(gramps(),1.35,3.4,-.2,.5),(boy(),-1.35,3.0,.2,.5)]):
        L.append(Act(p,x=x,yaw=0).K(-1,'rest',['smile','calm','grin'][i%3]).K(t0+.10+.03*i,'rest','shock',yaw=yw,hy=yw*.5,hp=-.10).go(lambda t,q,y=y,v=v,i=i:dict(y=y-.5*min(t,t0+.1),run=.55*(1-ss((t-t0)/.2)),ph=t*1.7+i*.31)))
    return show(c,L,lambda t,u:((.12,-4.0-.25*(1-u),1.55),(0,-.2,1.62)))
@shot(1)
def _():
    cafe();c=camera(38);t0=w('tuna',2)+.04;tb=w('took');a=Act(finch(),y=.30).K(-1,'hold','grin',Lp=1.1,Rp=1.1,Le=.5,Re=.5).K(tb-.05,lean=.42,hp=.10,mo=1.1).K(w('bite'),'joy',lean=.10,mo=0).K(t0+.08,'shock',lean=-.04,hp=-.16,gy=1);bell(a,t0,1.05);a.go(lambda t,q:dict(ms=1.1+.35*math.sin(t*24)*(w('bite')<t<t0)) if w('bite')<t<t0 else {});g=fish(None,(0,-.38,1.03),(0,0,.12),1.0)
    def ex(t,u):k=ss((t-tb)/.2)*(1-ss((t-w('bite'))/.15));g.location=(.0,-.38+.12*k,1.03+.10*k);g.rotation_euler=(0,-.25*k,.12)
    return show(c,[a],((.25,-3.8,1.7),(0,0,1.45),(.12,-3.1,1.6),(0,0,1.52)),ex)
@shot(2)
def _():
    day();street(seed=1);c=camera(34);ct=cat(s=1.05);g=fish(ct['h'],(0,-.24,-.17),(0,0,.0),.85);a=Act(finch(),x=.52).K(-1,'hugopen','wail',Lp=1.7,Rp=1.7).go(lambda t,q:dict(y=2.9-2.0*t,run=1.1,ph=t*3.2,swing=0,hr=.12*math.sin(t*18)))
    def ex(t,u):
        k=abs(math.sin(t*15));ct['g'].location=(-.30+.05*math.sin(t*9),.75-2.1*t,.16*k);ct['g'].rotation_euler=(.16*math.sin(t*15),0,.08*math.sin(t*9));ct['eyes'](1)
    return show(c,[a],lambda t,u:((-.25,-2.7-1.7*t,.85),(.02,.7-1.9*t,.95)),ex)
def stage():
    day();street(seed=3);box((3.6,1.5,.36),(0,.9,.18),D('#b8703a'),bev=.03);[box((.42,.02,.30),(-1.5+i*.5,.12,.19),D(['#ff4d5a','#ffffff'][i%2]),bev=0) for i in range(7)]
def mic(x,y,z=.36):cyl(.018,.018,.98,(x,y,z),D('#2a2a38',.4));cyl(.14,.14,.03,(x,y,z),D('#2a2a38',.4));ball(.062,(x,y-.02,z+1.02),D('#3a3a4c',.4),seg=16)
@shot(3)
def _():
    stage();mic(0,.35);c=camera(38);t0=w('joke',2)+.04;a=Act(mayor(),y=.75,z=.36).K(-1,'shrug','laugh').K(.35,'point','grin',hp=-.05).K(w('favourite'),'shrug','laugh',hp=-.12).K(t0+.08,'rest','shock',hp=-.12,gy=1).K(t0+.40,'sad',hp=.10);bell(a,t0,.9,dz=.80);a.go(lambda t,q:dict(side=.05*math.sin(t*12)*(t<t0)));L=[a]
    for i,x in enumerate((-.75,.0,.78)):L.append(Act(folk([0,3,5][i]),x=x,y=-1.15,yaw=pi,z=-.30).K(-1,'rest','flat').go())
    return show(c,L,((.2,-4.6,1.95),(0,0,1.62),(.1,-3.9,1.9),(0,0,1.75)))
@shot(4)
def _():
    stage();c=camera(34);cf=confetti();L=[Act(mayor(),y=1.0,z=.36).K(-1,'rest','sad',hp=.16).go()]
    for i,(j,x,y) in enumerate([(0,-.95,-.35),(1,-.33,-.60),(2,.35,-.55),(4,.98,-.30),(3,-.70,.0),(5,.72,.05)]):L.append(Act(folk(j),x=x,y=y,yaw=-x*.15).K(-1,'up',['laugh','joy','laugh','laugh','joy','laugh'][i]).go(lambda t,q,i=i:dict(Lo=.85,Ro=.85,z=.20*abs(math.sin(t*8.5+i*1.1)),Lp=2.7+.25*math.sin(t*17+i),side=.07*math.sin(t*8+i))))
    return show(c,L,((0,-5.0,1.7),(0,0,1.40),(0,-4.5,1.65),(0,0,1.45)),lambda t,u:cf(t))
def klass():
    room('#8fdcc0','#d89858',lower='#5ab898');inday();box((2.9,.10,1.45),(0,2.52,2.15),D('#b8703a'),bev=.03);box((2.7,.06,1.25),(0,2.47,2.15),D('#2f7a5a',.9),bev=0);box((1.9,.75,.09),(0,-.30,.80),D('#d08a48'),bev=.03);box((1.7,.6,.76),(0,-.25,.38),D('#b8703a'),bev=.03)
    for i,cc in enumerate(['#ff4d5a','#4a78d8','#ffd23f']):box((.34,.26,.07),(.62,-.32,.88+.07*i),D(cc),bev=.015,rot=(0,0,.2*i))
    ball(.075,(-.62,-.38,.92),D('#ff3b40',.3),seg=16)
@shot(5)
def _():
    klass();text('NO TALKING',.30,(0,2.42,2.15),D('#ffffff'),ext=.001);c=camera(38);t0=w('quiet',2)+.04;ty=w('yelled')-.05;a=Act(teacher(),y=.35).K(-1,'rest','angry').K(ty,'pyell','yell',lean=.18,hp=-.14,mo=1.2).K(t0+.04,'shock',hp=-.12,gy=1,lean=0,Lp=.3,Rp=.3).K(t0+.38,'grin',gy=0);bell(a,t0,1.0);a.go(lambda t,q:dict(hx=.010*math.sin(t*70)*(ty<t<t0)));P_=[box((.20,.27,.006),(0,0,0),D('#ffffff'),bev=0) for _ in range(6)]
    def ex(t,u):
        for i,o in enumerate(P_):e=max(0,t-ty-.02*i);o.location=(-.55+.22*i,-.35-.9*e,.92+(.9*e-.9*e*e)*(1+.2*(i%3)));o.rotation_euler=(e*5+i,e*4,i)
    return show(c,[a],((-.15,-3.7,1.6),(0,0,1.42),(-.05,-2.9,1.6),(0,0,1.52)),ex)
@shot(6)
def _():
    day(4.3);sand=D('#ffe0a0');meshobj([(-60,-20,0),(60,-20,0),(60,4,0),(-60,4,0)],[(0,1,2,3)],sand);meshobj([(-90,4,-.02),(90,4,-.02),(90,80,-.02),(-90,80,-.02)],[(0,1,2,3)],mat('#2fb8e0',.15));box((60,.5,.04),(0,4.0,0),D('#ffffff'),bev=.01);c=camera(36)
    for x,y,r in((-1.7,1.6,.15),(1.9,2.3,-.12)):
        cyl(.13,.09,2.7,(x,y,0),D('#b8804a'),seg=12,rot=(0,r,0));tx=x+2.7*math.sin(r)
        for k in range(7):a=k*2*pi/7;box((.95,.24,.05),(tx+.42*math.cos(a),y+.42*math.sin(a),2.68),D('#3fae4a'),bev=.02,rot=(0,.42,a))
    P0=D('#ff5a78');cyl(.035,.035,2.2,(.95,.55,0),D('#ffffff'));u_=cyl(1.05,.05,.42,(.95,.55,2.0),P0,seg=8,bev=.004);box((.75,1.5,.10),(0,.05,.36),D('#ffd23f'),bev=.04,rot=(.12,0,0));box((.62,1.3,.32),(0,.05,.15),D('#ffffff'),bev=.03);box((.75,.12,.95),(0,.72,.86),D('#ffd23f'),bev=.04,rot=(-.35,0,0))
    p=teacher();[box((.155,.03,.10),(q*.094,-p.D/2-.03,.006),D('#15131c',.12),p.hc,bev=.03) for q in(-1,1)];cyl(.44,.44,.03,(0,0,p.H/2+.04),D('#ffe8a8'),p.hc);cyl(.25,.22,.17,(0,0,p.H/2+.05),D('#ffe8a8'),p.hc);co=empty(p.arms[1][3],(0,-.12,-.30));ball(.12,(0,0,0),D('#7a4a28'),co,seg=16);cyl(.012,.012,.22,(.03,0,.05),D('#ff5a78'),co,rot=(0,.3,0))
    a=Act(p,y=.32,hz=-.10).K(-1,'rest','joy',Ll=1.4,Rl=1.4,Lk=.05,Rk=.05,lean=-.22,hp=.10,Rp=1.0,Ro=.1,Re=1.0,Lp=2.6,Lo=.5,Le=1.9).K(w('seconds')-.1,'laugh',hr=.10);drop=lambda t:max(0,1-t/.22)
    a.go(lambda t,q:dict(z=2.6*drop(t)**2,sq=1-.16*math.exp(-max(0,t-.22)*9)*math.cos((t-.22)*24)*(t>.22)));return show(c,[a],((-.35,-4.0,1.5),(.05,0,1.12),(-.2,-3.3,1.4),(.02,0,1.15)))
def teddy(par,loc,s=1):
    g=empty(par,loc);g.scale=(s,s,s);m=D('#c88a4a');n=D('#f0d0a0');ball(.17,(0,0,.17),m,g,seg=18);ball(.10,(0,-.09,.17),n,g,seg=14,scale=(1,.8,1.1));ball(.145,(0,-.01,.42),m,g,seg=18);ball(.06,(0,-.13,.39),n,g,seg=12)
    for q in(-1,1):ball(.055,(q*.11,0,.53),m,g,seg=12);ball(.07,(q*.17,-.05,.24),m,g,seg=12);ball(.075,(q*.10,-.13,.06),m,g,seg=12);ball(.018,(q*.05,-.135,.45),D('#1a1212'),g,seg=8)
    ball(.018,(0,-.185,.41),D('#1a1212'),g,seg=8);return g
@shot(7)
def _():
    room('#ffc0d0','#d89858',lower='#ff9ab8');inday();window(1.35,2.2,cur='#ffffff');frame(-1.3,2.3);rug(0,-.4,1.6,1.1,'#ffffff','#ffe0ea');c=camera(40);k=Person('girl',**{**FOLK[4],'s':.66,'head':1.24});cb=D('#c89058')
    for x,y,s_ in((0,-.92,(.9,.04,.42)),(0,-.38,(.9,.04,.42)),(-.45,-.65,(.04,.58,.42)),(.45,-.65,(.04,.58,.42))):box(s_,(x,y,.21),cb,bev=.01)
    text('OLD TOYS',.15,(0,-.945,.21),D('#6a3a18'),ext=.001);t0=w('small')+.02;a=Act(k,y=.02).K(-1,'hold','worry',hp=.12).K(t0-.35,'sad',lean=.22,Lp=.9,Rp=.9,Le=.4,Re=.4).K(t0+.12,'rest','sad',lean=.05,hp=.25,tr=.7);bell(a,t0,.72);a.go();td=teddy(None,(0,0,0),.80)
    def ex(t,u):e=ss((t-t0+.35)/.32);td.location=(0,-.36-.29*e,.40-.22*e+.10*math.sin(e*pi));td.rotation_euler=(.15*e,0,0)
    return show(c,[a],((.25,-3.6,1.55),(0,0,.98),(.15,-2.9,1.5),(0,-.1,.98)),ex)
def story(cam,shut=1):
    bedset('night');c=camera(40);k=Person('nk',**{**FOLK[3],'s':.62,'head':1.28,'top':'#ffe27a','pants':'#ffe27a','cuff':'#ffffff'});m=folk(5);return c,k,m
def book(par):
    g=empty(par);L=[]
    for q in(-1,1):e=empty(g);box((.26,.025,.34),(q*.13,0,0),D('#e8485a'),e,bev=.01);box((.235,.03,.31),(q*.125,-.012,0),D('#fff8e0'),e,bev=.005);L.append((q,e))
    return g,L
@shot(8)
def _():
    c,k,m=story(0);t1=w('story')+.02;tn=w('nap');t0=w('story',2)+.02;a=Act(k,x=-.10,y=.0,z=.60).K(-1,'psleep','tired',hp=.35,hr=.05).K(tn+.25,'zz' if 0 else 'peace',hr=.22).go(lambda t,q:dict(pitch=-1.05));b=Act(m,x=.92,y=.30,yaw=-.55,hz=-.22).K(-1,'hold','smile',Ll=1.35,Rl=1.35,Lk=1.35,Rk=1.35,hp=.18,hy=.1,Lp=.95,Rp=.95).K(t1,hp=.05,hy=-.45,ms=.8).K(t0+.10,'worry',hp=-.14,gy=1,hy=0);bell(b,t0,.72,at=lambda t:(.72,.1,1.92));b.go();g,L=book(None)
    def ex(t,u):
        g.location=(.70,-.26,.98);g.rotation_euler=(-.55,0,-.45);e=ss((t-t1)/.22)
        for q,o in L:o.rotation_euler=(0,0,q*(.25+1.25*e))
    return show(c,[a,b],((.05,-3.5,1.95),(.42,.3,1.22),(.10,-3.1,1.9),(.44,.3,1.28)),ex)
@shot(9)
def _():
    c,k,m=story(0);a=Act(k,x=-.10,y=.0,z=.60).K(-1,'psleep','peace',hp=.35,hr=.22).go(lambda t,q:dict(pitch=-1.05));b=Act(m,x=.55,y=-.10,yaw=-.15,hz=-.05).K(-1,'rest','worry',hp=-.12,gy=.8).K(w('see'),'tearsmile',hp=.10,hy=-.35,gy=0).go()
    c.data.lens=46;return show(c,[a,b],((.10,-2.7,1.65),(.42,.0,1.45),(.15,-2.15,1.6),(.46,.0,1.46)))
def gate(word,col):
    day();street(seed=4);box((3.4,.12,.62),(0,2.9,3.0),D(col),bev=.04);text(word,.42,(0,2.82,3.0),D('#ffffff'),ext=.005);[box((.2,.2,3.3),(q*1.62,2.95,1.65),D('#ffffff'),bev=.03) for q in(-1,1)]
def meet(a,b,ta):
    """a waits with open arms (back 3/4), b runs to him"""
    pass
@shot(10)
def _():
    gate('SCHOOL','#3f7ae0');c=camera(33);k=boy();pack(k,'#ff8a3a');a=Act(gramps(),x=.52,y=-.25,yaw=-.38).K(-1,'wave','grin').K(.65,'hugopen','laugh',lean=.22,hz=-.08,Ll=.3,Rl=.3,Lk=.6,Rk=.6).go(lambda t,q:dict(side=.05*math.sin(t*9)));b=Act(k,yaw=.12).K(-1,'hugopen','laugh',Lp=1.9,Rp=1.9).go(lambda t,q:dict(x=-.62+.14*t,y=2.4-1.35*t,run=1.0,ph=t*2.9,swing=0,z=.03));L=[a,b]
    for i,(j,x,y) in enumerate([(1,1.3,2.4),(2,-1.45,2.7)]):L.append(Act(Person('sc%d'%i,**{**FOLK[j],'s':.68,'head':1.22}),x=x).K(-1,'rest','smile').go(lambda t,q,y=y,i=i:dict(y=y-.4*t,run=.6,ph=t*2+i*.4)))
    return show(c,L,((0,-4.5,1.45),(0,0,1.28),(0,-4.0,1.35),(0,0,1.22)))
def lift(a,b,t1,la='laugh'):
    A,B_=a.p.c['s'],b.p.c['s'];top=1.72*A-.56*B_
    a.K(-1,'hold',la,Lp=.9,Rp=.9,Le=.5,Re=.5,lean=.18).K(t1,Lp=3.0,Rp=3.0,Lo=.10,Ro=.10,Le=.0,Re=.0,lean=-.05,hp=-.28);b.K(-1,'hugopen','laugh',Lp=1.5,Rp=1.5,Lo=1.0,Ro=1.0).K(t1+.05,'laugh',Ll=-.5,Rl=-.5,Lk=.8,Rk=.8,hp=.12)
    a.go(lambda t,q:dict(yaw=.35*math.sin(t*2.2)))
    def f(t,q):e=ss((t-t1+.05)/.30);o=.08*math.exp(-max(0,t-t1-.25)*6)*math.sin(max(0,t-t1-.25)*16);return dict(z=.45+(top-.45)*e+o,y=-.42*(1-e)+.26*e,side=.08*math.sin(t*7),yaw=.35*math.sin(t*2.2),x=0)
    b.go(f)
@shot(11)
def _():
    day();street(seed=4);c=camera(33);a=Act(gramps());b=Act(boy());lift(a,b,w('mean')-.05);h=hearts(9)
    return show(c,[a,b],((.35,-3.6,.75),(0,0,1.35),(.1,-3.7,.60),(0,0,1.62)),lambda t,u:h(t,(0,.5,1.9),c,t>w('mean')+.2,1.1,1.2,.9))
def walkride(a,b,sd=2):
    a.K(-1,'laugh',**HOLDL);b.K(-1,'up','laugh',Lp=2.6,Rp=2.6,**SIT);v=lambda t:ENVV(t)
    a.go(lambda t,q:dict(y=1.2-.80*t,run=.55,ph=t*1.7,mo=.25+.75*abs(math.sin(t*8.5)),side=.07*math.sin(t*5.3),hr=.10*math.sin(t*5.3)));b.go(ride(a,b,lambda t,q:dict(mo=.25+.75*abs(math.sin(t*8.5+1)),Lp=2.6+.3*math.sin(t*10.6),Rp=2.6-.3*math.sin(t*10.6),hr=-.12*math.sin(t*5.3))))
def ENVV(t):return 0
def singing(A,B_,sd):
    day();street(seed=sd);c=camera(33);a=Act(A);b=Act(B_);walkride(a,b);n=notes(8);ts=w('terrible')-.05;L=[a,b]
    for j,x,y,q in((0,-1.12,.30,1),(1,1.15,.10,-1)):L.append(Act(folk(j),x=x,y=y,yaw=q*.25).K(-1,'rest','calm',hy=q*.4).K(ts,'cheeks','strain',Lp=1.95,Rp=1.95,Lo=.42,Ro=.42,Le=1.75,Re=1.75,lean=.05).go(lambda t,q_:dict(hr=.03*math.sin(t*50)*(t>ts))))
    
    def ex(t,u):
        n(t,(0,a.q['y']-.1,1.9),c);return
        g.location=(.62+1.2*e,.2,3.0+1.0*e if t>ts else 3.0) if 0 else (-.9-1.0*e,1.4,3.35+.8*e) if t>ts else (-.95,1.4,3.98-.62)
        g.hide_render=False
        for q,o in W:o.rotation_euler=(0,q*(-1.0*math.sin(t*38) if t>ts else 1.45),0)
    return show(c,L,lambda t,u:((.0,-4.35-.55*t,1.75),(0,1.0-.80*t,1.72)),ex)
@shot(12)
def _():return singing(gramps(),boy(),5)
def sunset():
    world('#6a5ae0','#ffb07a',.72,mid=.42);light('SUN',(0,0,0),3.1,'#ffb070',.03,look=(-.95,.55,-.42));light('SUN',(0,0,0),2.1,'#ffd0c0',.15,look=(.35,.9,-.55));hills(0)
    for i,(x,y,z,s) in enumerate([(-14,60,26,3.6),(12,64,31,4.6),(26,58,22,3.0),(1,70,41,4.4)]):cloud(x,y,z,s,'#ffc8a8',seed=i,em=.45)
def putdown(A,B_,ring=1,tl=None):
    """carrier A sets B_ down beside him at sunset"""
    sunset();street(seed=6,lit=1);c=camera(38);t1=tl;tb=t1+.32;a=Act(A,x=.46,y=.14,yaw=-1.0);b=Act(B_,x=-.26,y=-.24,yaw=.20)
    a.K(-1,'smile',Lp=1.50,Rp=1.50,Lo=.02,Ro=.02,Le=.05,Re=.05,lean=.10,hy=.35).K(t1-.22,Lp=.95,Rp=.95,lean=.30,hz=-.05).K(t1+.18,'rest','smile',lean=.02,hz=0,yaw=-.45,hy=0).K(t1+.2,x=.52);b.K(t1+.05,x=-.36);b.K(-1,'rest','joy',Ll=.45,Rl=.3,Lk=.6,Rk=.5,Lp=.6,Rp=.6,Lo=.3,Ro=.3).K(t1-.08,'rest','smile')
    b.go(lambda t,q:dict(z=.62*(1-ss((t-t1+.45)/.42)),sq=1-.09*math.exp(-max(0,t-t1)*10)*math.sin(max(0,t-t1)*24)));return c,a,b,tb
@shot(13)
def _():
    c,a,b,tb=putdown(gramps(),boy(),1,w('down')+.10);b.f0=b.f;a.K(tb+.05,'shock',hp=-.18,gy=1).K(tb+.55,'worry',hp=-.10);b.K(tb+.08,'shock',hp=-.28,gy=1);bell(a,tb,1.15,at=lambda t:(.02,0,2.12));a.go();b.go(b.f0)
    return show(c,[a,b],((-.05,-4.2,1.45),(0,0,1.32),(-.02,-3.5,1.45),(0,0,1.50)))
@shot(14)
def _():
    sunset();street(seed=6,lit=1);c=camera(48);a=Act(gramps(),yaw=-.18).K(-1,'rest','worry',hp=-.10,gy=.8).K(w('really'),'sad',hp=.14,gy=-.5,ba=-1.1).go();return show(c,[a],((-.12,-3.0,1.62),(0,0,1.50),(-.06,-2.4,1.60),(0,0,1.50)))
@shot(15)
def _():
    sunset();street(seed=6,lit=1);c=camera(48);a=Act(boy(),yaw=.12).K(-1,'rest','shock',hp=-.16,gy=.9).K(w('exactly'),'worry',hp=-.12,tr=.4).K(w('meant'),'cry',hp=-.02).go();return show(c,[a],((.05,-2.6,1.12),(0,0,1.10),(.02,-1.7,1.10),(0,0,1.06)))
def home(k=1.0):
    room('#ffcf8a','#c88850',lower='#f0a850');inday(k);window(1.4,2.25,cur='#e2483f');frame(-1.35,2.4,.75,.95,c='#8a5a38')
@shot(16)
def _():
    home();rug(0,-.2,1.7,1.2,'#e2483f');c=camera(36);k=boy();a=Act(gramps()).K(-1,'rest','smile').K(w('glued')-.1,'shrug','flat',Lp=.4,Rp=.4).go(lambda t,q:dict(y=1.3-.62*t,run=.42,ph=t*1.25,x=.10));b=Act(k,x=-.30,yaw=.85,hz=-.30).K(-1,'hug','strain',Ll=1.5,Rl=1.5,Lk=.5,Rk=.5,Lp=1.35,Rp=1.35,Lo=-.25,Ro=-.25,Le=.9,Re=.9,hr=.18)
    b.go(lambda t,q:dict(y=a.q['y']-.22,x=-.27+.03*math.sin(t*7.8),yaw=.75+.12*math.sin(t*7.8),z=.02+.03*abs(math.sin(t*3.9))));return show(c,[a,b],lambda t,u:((.1,-3.0-.35*t,1.45),(-.05,.9-.6*t,.98)))
@shot(17)
def _():
    room('#5f7ad0','#8a5a48',lower='#4a62b8');innight(1.1,(1.9,1.9,1.35),40);window(-1.35,2.25,kind='night',cur='#e2483f');rug(0,-.3,1.8,1.2,'#e2483f');c=camera(38);armchair(.12,.40,'#3f9a8a');k=boy();torch(k);t0=w('ten');a=Act(gramps(),x=.12,y=.12,hz=-.10).K(-1,'psleep','peace',Ll=1.45,Rl=1.45,Lk=1.4,Rk=1.4,lean=-.12,hp=.20,hr=.10,mo=.5,Lp=.6,Rp=.6,Le=.9,Re=.9).K(t0+.12,'shock',hp=0,hr=0,Lp=1.6,Rp=1.6,Lo=.5,Ro=.5,lean=-.2).go()
    b=Act(k,x=-1.5,y=-.35,yaw=.95).K(-1,'rest','worry').K(.28,x=-.62,Rp=1.45,Ro=.0,Re=.1).K(t0-.08,'strain' if 0 else 'worry',lean=.12,x=-.56,ez=1.15).go(lambda t,q:dict(run=.6*(1-ss((t-.3)/.2)),ph=t*3));l=light('SPOT',(0,0,0),170,'#fff0c0',.05,spot=.8);cn=cyl(.07,.36,.95,(0,0,0),mat('#fff4c0',1,em=.5,alpha=.12),seg=24,bev=.001);cn.visible_shadow=False
    def ex(t,u):
        M=k.arms[1][3].matrix_world;p=M@V((0,-.38,-.30));d=(V((.12,.0,1.28))-p).normalized();l.location=p;l.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cn.location=p;cn.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    return show(c,[a,b],((-.25,-3.6,1.5),(-.12,0,1.10),(-.2,-3.0,1.42),(-.10,0,1.12)),ex)
def helmet(p):
    box((p.W*1.2,p.D*1.18,.11),(0,0,p.H/2+.10),D('#c0c8d4',.3),p.hc,bev=.05);ball(.30,(0,0,p.H/2+.11),mat('#c8d0dc',.25,metal=.7),p.hc,scale=(1.0,.95,.75),seg=24);[box((.05,.02,.10),(q*.24,-p.D/2-.02,-.18),D('#5a4030'),p.hc,bev=.005) for q in()]
    pl=D('#ffffff',.9);box((p.tw*1.05,.20,.44),(0,-p.td/2-.08,.32),pl,p.bod,bev=.09,seg=4);box((p.tw*1.08,p.td*1.9,.05),(0,0,.32),D('#4a78d8'),p.bod,bev=.01)
@shot(18)
def _():
    home();c=camera(36);T_=[w('stairs')-.05,w('soup')-.05,w('pigeons')-.05];S=[plate(s,(.46,-.12,1.62-.30*i),.140,'#e2303a',w=.94,h=.27) for i,s in enumerate(['NO STAIRS','NO SOUP','NO PIGEONS'])];box((.07,.05,1.8),(.46,-.06,.9),D('#8a5a38'),bev=.01);g=gramps(cap=0);helmet(g)
    a=Act(g,x=-.46,y=.80).K(-1,'rest','flat').K(T_[1],'worry').K(T_[2],'tired').go();b=Act(boy(),x=-.46,y=-.25,yaw=.25).K(-1,'hips','angry')
    for i,z in enumerate(T_):b.K(z,'point','yell',Rp=2.0-.30*i,Ro=.10,mo=.8,lean=.06).K(z+.22,'angry')
    b.go();pg,ph,W=pigeon()
    def ex(t,u):
        for i,g_ in enumerate(S):e=t-T_[i];z=.001 if e<0 else min(1,e*10)*(1+.25*math.exp(-e*9)*math.cos(e*22));g_.scale=(z,z,z);g_.rotation_euler=(0,(-.04,.03,-.03)[i],0)
        e=max(0,t-T_[2]-.15);pg.location=(.46+1.6*e,-.12+.3*e,1.80+1.7*e);ph.rotation_euler=(0,.3*math.sin(t*5),.7*math.sin(t*3.3))
        for q,o in W:o.rotation_euler=(0,q*(-1.0*math.sin(t*38) if e>0 else 1.45),0)
    return show(c,[a,b],((.05,-4.3,1.85),(.02,0,1.18),(.05,-4.0,1.85),(.02,0,1.18)),ex)
def dine():
    home();cyl(.95,.95,.07,(0,-.35,.80),D('#ffffff',.5));cyl(.07,.07,.8,(0,-.35,0),D('#b8703a'))
@shot(19)
def _():
    dine();c=camera(40);g=speak(gramps(cap=0),'gp');helmet(g);cyl(.13,.25,.12,(0,-.62,.87),D('#4a78d8',.3));cyl(.20,.20,.01,(0,-.62,.985),D('#e8f0ff'));sp=empty(g.arms[1][3],(0,-.05,-.32));cyl(.015,.015,.30,(0,0,0),mat('#d8dde8',.2,metal=.8),sp,rot=(.9,0,0));ball(.05,(0,-.02,.0),mat('#d8dde8',.2,metal=.8),sp,scale=(1,1,.4))
    a=Act(g,y=.28).K(-1,'rest','worry',talk=1,Rp=1.15,Re=.75,Ro=.05,Lp=.9,Le=.8,hp=.10).K(w('why'),'shrug','worry',talk=1,Rp=.9,hr=.10,hp=-.02).K(w('soup'),'sad',talk=1,hp=.18,hr=-.06).go();return show(c,[a],((.2,-3.5,1.65),(0,0,1.32),(.1,-2.9,1.6),(0,0,1.38)))
@shot(20)
def _():
    home();c=camera(46);k=speak(boy(),'kid');pt=empty(None);cyl(.26,.26,.30,(0,0,0),mat('#e2483f',.3,coat=.4),pt);cyl(.23,.23,.01,(0,0,.29),D('#ffb84a'),pt);[torus(.06,.018,(q*.30,0,.20),D('#3a2c30'),pt,n=18,k=8) for q in(-1,1)];tb=w('bell')
    a=Act(k,yaw=.0).K(-1,'hug','worry',talk=1,Lp=.95,Rp=.95,Lo=-.10,Ro=-.10,Le=.85,Re=.85,tr=.5).K(w('heard'),'cry',talk=1,hp=-.10).K(tb-.04,'wail',talk=1,hp=-.16,lean=.06).K(w('bell',2)+.05,'cry',talk=0).go(lambda t,q:dict(hx=.008*math.sin(t*46)*(t>tb)));return show(c,[a],((.05,-2.9,1.2),(0,0,1.02),(.02,-2.2,1.18),(0,0,1.02)),lambda t,u:setattr(pt,'location',(0,-.36,.50)))
@shot(21)
def _():
    home();c=camera(38);g=gramps(cap=0);helmet(g);t0=w('laughing')-.25;a=Act(g,x=.36,y=.15,yaw=-.30).K(-1,'rest','shock').K(.28,'joy').K(t0,'hips','laugh',hp=-.25,lean=-.12).go(lambda t,q:dict(z=.03*abs(math.sin(t*15))*(t>t0),sq=1+.03*math.sin(t*30)*(t>t0)));b=Act(boy(),x=-.48,y=-.10,yaw=.70).K(-1,'rest','cry',hp=-.15).K(t0+.1,'worry',hr=.18,tr=.7,hp=-.2).go();return show(c,[a,b],((-.05,-3.8,1.45),(0,0,1.22),(0,-3.3,1.4),(0,0,1.25)))
def gk(p,face,x=.50,y=.10,yaw=-.72,**k):return Act(p,x=x,y=y,yaw=yaw,hz=-.27).K(-1,'rest',face,Lk=1.5,Rk=1.5,**k)
@shot(22)
def _():
    home();c=camera(44);g=speak(gramps(cap=1),'gp');a=gk(g,'smile',talk=1,Lp=.75,Rp=.95,Lo=.02,Ro=-.25,Le=.35,Re=.6,hp=.02).K(w('it'),'tearsmile',talk=1,tr=0,hr=.08).K(w('me'),'grin',talk=1,hr=-.06).go();b=Act(boy(),x=-.48,y=-.10,yaw=.50).K(-1,'rest','cry',hp=-.02,tr=.8).K(w("didn't"),'worry',tr=.5,hr=.10).K(w('me')+.1,'shock').go();return show(c,[a,b],((-.05,-3.4,1.25),(0,0,1.02),(0,-3.0,1.2),(0,0,1.02)))
@shot(23)
def _():
    home();c=camera(38);g=speak(gramps(),'gp');tl=w('lift')-.12;a=Act(g,y=.34,x=.32).K(-1,'rest','smile',talk=1).K(.35,'smile',talk=1,lean=.26,Lp=.62,Rp=.62,Lo=-.02,Ro=-.02,Le=.10,Re=.10,hz=-.04,Ll=.3,Rl=.3,Lk=.55,Rk=.55,hp=-.10).K(tl,'strain',talk=1,mo=.3).K(w('anymore'),'tiredsmile',talk=1,lean=.20,hr=.08,hp=-.02).go(lambda t,q:dict(hr=q['hr']+.05*math.sin(t*42)*(tl<t<w('anymore'))))
    b=Act(boy(),y=-.24,x=-.20).K(-1,'rest','worry',tr=.3).K(tl,'shock',Lp=.7,Rp=.7,Lo=.9,Ro=.9).K(w('anymore')+.1,'worry',Lp=.05,Rp=.05,Lo=.06,Ro=.06,hp=-.15,gy=.8).go(lambda t,q:dict(z=(.05+.025*math.sin(t*34))*ss((t-tl)/.12)*(1-ss((t-w('anymore'))/.12)),side=.05*math.sin(t*20)*(tl<t<w('anymore'))));return show(c,[a,b],((.1,-3.6,1.85),(.03,0,1.12),(.05,-3.0,1.85),(.03,0,1.15)))
def rain(n=70):
    r=random.Random(4);m=glow('#bfe0ff',.9);L=[(box((.012,.012,.30),(0,0,0),m,bev=0),r.uniform(-2.2,2.2),r.uniform(-2.2,3),r.random()) for _ in range(n)]
    for o,*_ in L:o.visible_shadow=False
    def f(t,y0=0):
        for o,x,y,p in L:u=(t*2.6+p)%1;o.location=(x-.3*u,y+y0,4.0*(1-u))
    return f
@shot(24)
def _():
    world('#4a5a90','#a8b8d8',.9,mid=.4);light('SUN',(0,0,0),1.2,'#c8d8ff',.3,look=(-.4,.9,-.9));light('AREA',(-1.5,-5,3),160,'#ffe8c8',2.5,look=(0,.5,1.2));hills(0);[cloud(x,y,z,s,'#8a96b8',seed=i,em=.2) for i,(x,y,z,s) in enumerate([(-10,50,22,5),(8,52,24,6),(24,56,20,5)])];street(seed=7,lit=1);c=camera(34);k=boy(.58,1.34);u_=empty(k.arms[1][3],(0,-.02,-.30));cyl(.018,.018,1.0,(0,0,0),D('#ffffff'),u_);cyl(1.0,.05,.36,(0,0,.92),D('#ffd23f'),u_,seg=10,bev=.004)
    a=Act(gramps());b=Act(k);walkride(a,b);b.K(-.5,Rp=1.6,Re=1.55,Ro=.05);b.go(ride(a,b,lambda t,q:dict(Lp=2.5+.2*math.sin(t*9),Rp=1.6,Re=1.55,Ro=.05)));rn=rain()
    def ex(t,u):
        rn(t,a.q['y'])
        M=k.arms[1][3].matrix_world.to_3x3();u_.rotation_euler=(M.inverted().normalized()).to_euler()
    return show(c,[a,b],lambda t,u:((.1,-3.6-.6*t,1.55),(.03,1.0-.80*t,1.78)),ex)
@shot(25)
def _():
    day();street(seed=2);c=camera(42);k=boy(.33,1.60,short=False);g=gramps(young=1);a=Act(g).K(-1,'rest','joy',Rp=1.55,Ro=.25,Re=.55,Lp=.6,Le=1.0,Lo=.1,hy=.25).K(w('this'),'laugh').go(lambda t,q:dict(side=.04*math.sin(t*5)));b=Act(k,x=.50,y=-.42,yaw=-.20,hz=-.30*.0).K(-1,'hugopen','grin',Ll=1.45,Rl=1.45,Ls=.25,hz=-.44).K(w('this'),'up','laugh')
    def f(t,q):M=g.arms[1][3].matrix_world@V((0,-.02,-.36));return dict(x=M.x,y=M.y-.02,z=M.z+.10-.12*.33+.02*math.sin(t*9),side=.10*math.sin(t*7))
    b.go(f);sp=[]
    return show(c,[a,b],((.15,-3.7,1.55),(.24,0,1.42),(.18,-3.2,1.52),(.27,0,1.44)))
@shot(26)
def _():
    room('#ffcf8a','#c88850',lower=None);inday();c=camera(40);H_=[.58,.72,.85,.97,1.08];wd=D('#ffffff');box((1.15,.06,2.9),(-.30,2.56,1.45),wd,bev=.02);kd=boy();top=1.40
    for i,z in enumerate(H_+[top]):box((.95,.02,.022),(-.36,2.51,z),D('#e2483f' if i==5 else '#4a78d8'),bev=0);text(str(i+4),.12,(.05,2.505,z+.025),D('#e2483f' if i==5 else '#4a78d8'),ext=.001)
    b=Act(kd,x=-.52,y=2.20).K(-1,'rest','worry',hp=-.05,gy=.8).K(w('last'),'sad',hp=.02,gy=0,tr=.6).go();a=Act(gramps(),x=.74,y=1.80,yaw=-.45).K(-1,'rest','smile',Lp=1.75,Lo=.10,Le=.3).K(w('last'),'tearsmile',hp=.10).go();return show(c,[b,a],((.06,-2.5,1.5),(.06,2,1.2),(.06,-2.0,1.48),(.06,2,1.2)))
@shot(27)
def _():
    sunset();street(seed=6,lit=1);c=camera(34);a=Act(gramps(),x=.34,yaw=pi).K(-1,'rest','sad',Rp=.10,Ro=.05,Lp=.10,Lo=.30,hp=.10).go(lambda t,q:dict(y=.2+.62*t,run=.45,ph=t*1.25,swing=.4));b=Act(boy(),x=-.36,yaw=pi).K(-1,'rest','sad',Rp=.45,Ro=.45,hp=.16).K(w('again')-.1,hy=-.7,hp=-.1).go(lambda t,q:dict(y=.2+.62*t,run=.50,ph=t*1.6,swing=.4))
    return show(c,[a,b],lambda t,u:((0,-3.0+.15*t,1.25+.9*ss(u)),(0,2+.5*t,1.15+.35*ss(u))))
@shot(28)
def _():
    day();street(seed=6);c=camera(36);K_=boy();M_=man();t0=w('twenty')+.02;a=Act(K_).K(-1,'rest','smile').go(lambda t,q:dict(y=.8-.6*t,run=.6,ph=t*2.0));b=Act(M_).K(-1,'rest','shock').K(t0+.18,'grin').go(lambda t,q:dict(y=.8-.6*t,run=.6,ph=t*1.8,sq=1+.16*math.exp(-max(0,t-t0)*8)*math.cos((t-t0)*22)));pf=[(cyl(.13,.13,.03,(0,0,0),glow(['#ffe14a','#ffffff','#7af08a'][i%3],1.0),seg=10,bev=.001),i) for i in range(18)]
    for o,i in pf:
        me=o.data;n=len(me.vertices)
        for v in me.vertices:
            ag=math.atan2(v.co.y,v.co.x);kk=1.25 if int(round((ag+pi)/(2*pi)*10))%2 else .55;v.co.x*=kk;v.co.y*=kk
        o.visible_shadow=False;o.visible_diffuse=False
    def ex(t,u):
        e=(t-t0)/.35;K_.hide(t>=t0);M_.hide(t<t0)
        if t<t0:g=ss((t-t0+.22)/.22);K_.root.scale=(.70+.33*g,)*3
        for o,i in pf:q=e*.8;o.hide_render=not(0<=q<1);an=i*pi/9+.2*(i%2);rr=.45+(.55+.25*(i%3))*max(0,q)**.5;o.location=(math.cos(an)*rr*.95,.8-.6*t-.5,1.0+math.sin(an)*rr*1.15);z=(1.0-.25*(i%2))*(1-max(0,q))+.001;o.scale=(z,z,z);o.rotation_euler=(pi/2,q*3+i,0)
        bpy.context.view_layer.update()
    return show(c,[a,b],lambda t,u:((.05,-3.0-.6*t,1.5),(0,.8-.6*t,1.22)),ex)
@shot(29)
def _():
    day();street(seed=4);c=camera(38);wd=D('#b8703a')
    for i in range(3):box((1.7,.13,.05),(0,.05+.16*i,.46),wd,bev=.015);box((1.7,.05,.13),(0,.50,.66+.17*i),wd,bev=.015)
    [box((.09,.5,.46),(q*.72,.2,.23),D('#3a4460'),bev=.01) for q in(-1,1)];g=gramps(old=1);cane(g);t0=.30;t1=w("don't") if 0 else w('really')-.05;a=Act(g,y=.02,hz=-.10).K(-1,'rest','smile',Ll=1.45,Rl=1.45,Lk=1.4,Rk=1.4,Rp=.75,Re=.3).K(t0,'strain',hz=-.03,Ll=.6,Rl=.6,Lk=.8,Rk=.8,lean=.25).K(t1+.05,'shock',hz=-.10,Ll=1.45,Rl=1.45,Lk=1.4,Rk=1.4,lean=-.12).K(t1+.35,'tiredsmile',lean=0,hr=.08).go(lambda t,q:dict(hx=.018*math.sin(t*44)*(t0+.05<t<t1)));return show(c,[a],((.25,-3.7,1.35),(0,0,1.05),(.15,-3.2,1.3),(0,0,1.02)))
@shot(30)
def _():
    gate('DOCTOR','#e2483f');c=camera(33);g=gramps(old=1);cane(g);a=Act(g,yaw=.12,x=-.62,y=1.15).K(-1,'rest','smile',Rp=.35,Re=.1).K(.6,'laugh',Lp=2.7,Lo=.4).go(lambda t,q:dict(y=1.15-.25*t,run=.22,ph=t*1.2,swing=0));b=Act(man(),x=.52,yaw=-.38).K(-1,'wave','grin').K(.7,'hugopen','laugh',lean=.12).go(lambda t,q:dict(y=-.25,side=.05*math.sin(t*9)));L=[a,b,Act(folk(5,top='#ffffff',pants='#8fd8e0'),x=1.3,y=2.5).K(-1,'wave','smile').go()]
    return show(c,L,((0,-4.5,1.5),(0,0,1.32),(0,-4.0,1.45),(0,0,1.30)))
@shot(31)
def _():
    day();street(seed=4);c=camera(31);a=Act(man());b=Act(gramps(old=1));lift(a,b,w('mean')-.05);b.K(w('mean')+.35,'laugh');h=hearts(9);return show(c,[a,b],((.35,-3.9,.75),(0,0,1.45),(.1,-4.1,.60),(0,0,1.80)),lambda t,u:h(t,(0,.5,2.1),c,t>w('mean')+.2,1.1,1.2,.9))
@shot(32)
def _():return singing(man(),gramps(old=1),5)
@shot(33)
def _():
    t1=w('down')+.12;c,a,b,tb=putdown(man(),gramps(old=1),0,t1);h=w('breath');a.K(t1+.30,'rest','worry',hp=-.12,gy=.9).K(h,'strain',eyes='dot',ms=0,mw=.4,hp=-.20,gy=1,bh=.8);b.K(t1+.40,'worry',ms=.3,hp=-.16,gy=.9).K(h+.35,'peek',hp=-.18,gy=.8);a.go(lambda t,q:dict(sq=1+.05*ss((t-h)/.4)));b.go(b.f);return show(c,[a,b],((-.05,-4.2,1.45),(0,0,1.35),(-.02,-3.3,1.50),(0,0,1.58)))
@shot(34)
def _():
    sunset();street(seed=6,lit=1);c=camera(46);a=Act(man(),yaw=-.12).K(-1,'rest','worry',hp=-.18,gy=1,sq=1.05).K(.18,'tearsmile',hp=.10,gy=0,sq=.95,lean=.05).go();return show(c,[a],((-.08,-3.0,1.70),(0,0,1.58),(-.04,-2.5,1.66),(0,0,1.56)))
@shot(35)
def _():
    sunset();street(seed=6,lit=1);c=camera(42);g=speak(gramps(old=1),'gp');a=Act(g,x=-.36,y=-.05,yaw=.42).K(-1,'rest','smile',talk=1,hy=.15).K(w('next'),'grin',talk=1,hr=.10,ba=.2).K(w('week',2)+.02,'joy',talk=0,Rp=1.2,Ro=-.2,Re=.7,hr=.14).go();b=Act(man(),x=.38,y=.05,yaw=-.55).K(-1,'rest','tearsmile',hy=-.1).K(w('week',2),'hug','tearjoy',x=.32,hr=-.12,Lp=.85,Rp=.95,Lo=-.05,Ro=-.35,lean=.04).go();h=hearts(7,s_=.06)
    return show(c,[a,b],((-.05,-3.4,1.55),(0,0,1.40),(0,-2.7,1.55),(0,0,1.44)),lambda t,u:h(t,(0,.35,1.8),c,t>w('week',2)+.15,.8,1.0,1.0))
