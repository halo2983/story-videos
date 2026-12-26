from world import *
import json,soundfile as sf
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];WD=T['words'];FPS=24
_a,_sr=sf.read('voice.wav');_h=_sr//FPS;ENV=np.array([np.sqrt((_a[i:i+_h]**2).mean()) for i in range(0,len(_a),_h)]);ENV=np.minimum(1.1,(ENV/np.percentile(ENV[ENV>.01],80)))
class S:pass
G=S();G.i=0
def dur(i=None):i=G.i if i is None else i;return F[i+1]-F[i]
def w(s,e=1,c=0):
    q=[x for x in WD if F[G.i]-.02<=x[1]<F[G.i+1] and x[0].lower().startswith(s)];return q[c][e]-F[G.i]
def viseme(who):
    ws=[x for x in WD if x[4]==who]
    def f(t):
        t=t+F[G.i];x=next((x for x in ws if x[1]-.02<=t<=x[2]+.02),None)
        if not x:return 0,0,0
        n=x[0].lower().strip('.,!?');u=min(.999,max(0,(t-x[1])/(x[2]-x[1]+1e-6)));ch=n[int(u*len(n))] if n else 'a';e=ENV[min(len(ENV)-1,int(t*FPS))]
        o,r,wd={'a':(1,.1,.3),'e':(.6,0,.8),'i':(.55,0,.8),'o':(.85,.75,0),'u':(.55,.85,0),'w':(.35,.9,0),'m':(0,0,0),'b':(0,0,0),'p':(0,0,0),'f':(.15,0,.2),'v':(.15,0,.2),'l':(.5,.1,.3),'t':(.35,0,.4),'s':(.25,0,.6),'n':(.35,0,.3)}.get(ch,(.45,.15,.2));return o*(.25+.95*e),r,wd
    return f
class Act:
    """a person with keyed acting. K(t, pose, expression, params...)"""
    def __init__(s,p,**base):
        s.p=p;s.k=Keys({**BASE,**base});s.f=None
    def K(s,t,*n,**kw):
        d={}
        for q in n:
            if q in POSE:d.update({**{k:BASE[k] for k in('Lx','Ly','Lz','Lr','Lb','Rx','Ry','Rz','Rr','Rb','Lh','Rh')},**POSE[q]})
            else:d.update(expr(q))
        d.update(kw);s.k.at(t,**d);return s
    def go(s,over=None,ahead=0):s.f=over;s.o=s.k.run(dur()+.4+ahead);return s
    def __call__(s,t):
        i=max(0,min(len(s.o)-1,int(round(t*FPS))));q=dict(s.o[i])
        if s.f:q.update(s.f(t,q) or {})
        s.p.apply(q,t);return q
def speak(p,who,a=None):p.vis=viseme(who);return p
def ss(x):x=min(1,max(0,x));return x*x*(3-2*x)
def mixv(a,b,u):return tuple(p+(q-p)*u for p,q in zip(a,b))
def shake(t,a,f=1):return (a*(math.sin(t*37*f)+.6*math.sin(t*61*f+1)),a*.4*math.sin(t*43*f),a*(math.sin(t*47*f+2)+.5*math.sin(t*71*f)))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
# ---- light
def night(warm=520,fill=2600,rim=9000,moony=(5.5,30,15)):
    world('#0b1740','#41609f',.60,stars=3);light('SUN',(0,0,0),2.4,'#9ab8ff',.05,look=(-3,-5,-6))
    if warm:light('AREA',(-3,-5,5),warm,'#ffdcb8',3,look=(0,0,1))
    if rim:light('AREA',(-9,20,14),rim,'#8fb4ff',5,look=(0,13,8))
    if fill:light('AREA',(9,2,9),fill,'#a8b8ff',6,look=(1,13,9))
    if moony:moon(moony,2.4,5)
def trio(p,k=60,r=110,f=22,s=1,warm='#ffe0c0',cool='#8fb4ff',side=-1):
    x,y,z=p;light('AREA',(x+side*1.6*s,y-2.0*s,z+1.2*s),k*s*s,warm,1.1*s,look=p);light('AREA',(x-side*1.5*s,y+1.6*s,z+1.2*s),r*s*s,cool,.9*s,look=p);light('AREA',(x-side*2.0*s,y-1.8*s,z+.1*s),f*s*s,'#c8b8ff',1.6*s,look=p)
def indoor(k=170,c='#ffd8a8'):
    world('#5a4a6a','#a88a80',.45);light('AREA',(-1.6,-2.6,3.2),k,c,1.6,look=(0,.2,.9));light('AREA',(2.6,.6,2.6),k*.55,'#ffb070',1.0,look=(0,.2,.9));light('AREA',(1.6,-3.5,1.4),k*.22,'#a8b8ff',2.5,look=(0,.3,.8))
def unhide(b):
    if b.__dict__.get('_h',1):
        b.hide(False);wrapbaby(b);b._h=0
class BigHand:
    def __init__(s,k=11,q=1):
        s.k=k;s.q=q;s.sk=mat('#4a5f9a',.42,.28,bump=.05,bs=6);s.H={}
        for h in('open','relax','fist','point','grip'):
            o=bpy.data.objects.new('hand',hand_mesh(h));link(o);o.material_slots[0].link='OBJECT';o.material_slots[0].material=s.sk;s.H[h]=o
        s.arm=meshobj(np.zeros((14*28,3)),gridfaces(14,28),mat('#3d4f86',.85,sheen=.45,bump=.4,bs=8,var=.1));s.cf=meshobj(np.zeros((6*28,3)),gridfaces(6,28),mat('#33457a',.85,sheen=.3,bump=.4,bs=8))
    def __call__(s,pos,d,palm,shape,back=None):
        d=nrm(np.array(d,float));pal=np.array(palm,float);pal=nrm(pal-d*pal.dot(d));Y=-pal;X=np.cross(Y,d)*s.q;M=MX.Identity(4);p=np.array(pos,float)
        for i in range(3):M[i][0],M[i][1],M[i][2],M[i][3]=X[i]*s.k,Y[i]*s.k,d[i]*s.k,p[i]
        for n,o in s.H.items():o.hide_render=n!=shape;o.matrix_world=M
        b=p-d*s.k*.03;e=b-d*s.k*.55 if back is None else np.array(back,float);C=bez([b,b-d*s.k*.3,e],14);setv(s.arm,tube_v(C,np.linspace(.040,.060,14)*s.k,28));setv(s.cf,tube_v(b+d*np.linspace(-.012,.030,6)[:,None]*s.k,np.array([.040,.048,.050,.050,.048,.039])*s.k,28))
    def tip(s,pos,d,palm):   # wrist position that puts the index fingertip at pos
        d=nrm(np.array(d,float));pal=np.array(palm,float);pal=nrm(pal-d*pal.dot(d));X=np.cross(-pal,d)*s.q;return np.array(pos)-d*s.k*.222+X*s.k*.040
def arms_baby(m,baby,x=.02,fl=1):
    """mum holds the wrapped baby"""
    g=empty(m.root,(x,-.245,.70));g.rotation_euler=(-.35,-.95*fl,.15*fl);baby.root.parent=g;baby.root.location=(0,0,-.10);bm=mat('#ffe0b0',.9,bump=.3,bs=40,sheen=.4)
    ball(.105,(0,0,.0),bm,g,scale=(1.0,.92,1.45),seg=30);torus(.070,.026,(0,-.004,.095),mat('#ffc88a',.9,bump=.3,bs=40,sheen=.4),g);return g
def wrapbaby(b):
    for q,l,cu,f in b.legs:
        l.hide_render=cu.hide_render=True
        for o in f.children_recursive:o.hide_render=True
def crowd(xs,y=2.2,**k):
    A=[]
    for i,(x,yy,j) in enumerate(xs):A.append(Act(folk(j),x=x,y=yy,yaw=-x*.10,**k))
    return A
def dust(n=14,c='#b8b0c8',s=1):
    m=mat(c,1,alpha=.35);L=[]
    for i in range(n):
        o=ball(1,(0,0,-9),m,seg=16);o.visible_shadow=False;L.append(o)
    def f(t,at,p,k=1):
        for i,o in enumerate(L):
            u=(t-at)/.9;a=i*2.4;
            if u<=0 or u>=1:o.hide_render=True;continue
            o.hide_render=False;r=(.5+(i%5)*.13)*k*(1-(1-u)**3)*2.0;o.location=(p[0]+math.cos(a)*r,p[1]+math.sin(a)*r*.8,p[2]+.1*k+u*.35*k*(1+i%3));z=(.16+.10*(i%4))*k*math.sin(pi*min(1,u*1.0+.12))*s;o.scale=(z,z,z*.8)
    return f
SHOTS={}
def shot(n):
    def d(f):SHOTS[n]=f;return f
    return d
# ------------------------------------------------------------------ the shots: build, then return a function of time
@shot(0)
def s0():
    night();town();lamp(-1.75,1.6);lamp(1.9,2.4);sign('100',(-.78,.4,0));k=Act(KID(),x=.62,y=-.3,yaw=-.15).K(-1,'rest','smile',hy=-.4,gx=-.6).K(.25,'shrug','smug',hy=.0,gx=0).K(w('one'),'pointL','smile',hy=-.35,yaw=-.35,gx=-.5,Lx=.95,Ly=.35,Lz=.12).K(w('people')+.1,'rest','fear',hy=.55,yaw=.1,gx=.8,gy=.5,hp=-.15).go()
    c=Act(COUNTER(7.5),x=.9,y=13.5,Lx=.7,Ly=.3,Lz=-.5,Rx=.7,Ry=.5,Rz=-.1).K(-1,'flat',z=-6.5,up=.02).K(w('one')-.1,z=0).K(w('hundred')-.05,'flat',up=.95,ms=-.35,gy=-.45,ps=.7).go();cam=camera(34)
    def f(t,u):k(t);c(t);e=ss(t/1.5);aim(cam,mixv((-.10,-4.0,1.25),(0,-5.9,1.15),e),mixv((-.10,0,1.20),(0,0,2.05),e),roll=.02*math.sin(t))
    return f
@shot(1)
def s1():
    night(fill=3600);town();lamp(-2.0,.2);lamp(2.2,2.0)
    c=Act(COUNTER(9),x=-.4,y=26,run=.75,runlean=.3).K(-1,'flat',ps=.7,ms=-.4,gy=-.4).go(lambda t,q:dict(ph=t*.95+.2,y=26-t*4.6))
    v=Act(folk(1),x=1.3,y=.3,yaw=2.6,run=1).K(-1,'scream').go(lambda t,q:dict(ph=t*2.9,x=1.3+t*.35,y=-.2+t*1.7));v2=Act(folk(0),x=-1.2,y=.8,yaw=.3).K(-1,'fear','rest',hp=-.3,hy=.2).K(.9,'scream','cheeks',yaw=.0,hp=0).go();cam=camera(30)
    def f(t,u):
        c(t);v(t);v2(t);s=abs(math.sin((t*.95+.2)*pi*2));k=max(0,1-s*4)*.035;aim(cam,add((-.2,-4.6-t*.15,.55),shake(t,k)),add((0,3,3.35),shake(t+3,k)),roll=.03)
    return f
@shot(2)
def s2():
    night(fill=0,rim=0);town(far=0);lamp(-1.5,.9);lamp(2.2,2.6);trio((0,0,1),60,120);m=Act(folk(3),x=.05,y=0).K(-1,'rest','smile').K(.05,Rx=.6,Ry=.3,Rz=.75,Rh='open',Rr=1.4).K(w('takes')-.05,'shock',hp=-.4,gy=.8).K(w('takes')+.12,'scream','both_up').go();h=BigHand(9.5);g=w('takes')+.02;hat=empty(None,(0,0,0));hm=mat('#7a4a2a',.7,bump=.3);cyl(.17,.17,.014,(0,0,0),hm,hat);cyl(.11,.095,.11,(0,0,.006),hm,hat);cam=camera(36)
    def f(t,u):
        d=t-g;up=max(0,d-.10);z=up*up*26;q=m(t);m.p.root.location.z=z
        zz=3.1 if d<0 else 3.1;zz=6.5-3.55*ss((t-(g-.40))/.38)+z;h((.05,.50,zz),(0,-.10,-1),(0,-1,-.1),'open' if d<-.02 else 'relax',back=(.6,3.5,zz+7))
        hv=m.p.hd.g.matrix_world.translation;hat.location=(.05,-.0,1.42) if d<.10 else (.05+.25*up,-.25,max(.02,1.42+1.2*up-7*up*up));hat.rotation_euler=(0,0,0) if d<.1 else (min(3.14,up*7),up*2,0)
        aim(cam,add((-.25,-4.0,.75),shake(t,.02 if 0<d<.25 else 0)),(0,0,1.25+min(1.0,z*.25)),roll=-.03+.05*u)
    return f
@shot(3)
def s3():
    indoor(210);room('#b8a0b0',win=1.35);m=Act(MUM(),x=.18,y=.15,yaw=-.12,**{k:POSE['cradle'][k] for k in POSE['cradle']}).K(-1,'tender','cradle',hp=.32,gy=-.6,hr=.10).K(w('mum'),'smile',hp=.2,hr=-.05).K(w('baby')+.2,'grin','cradle',hp=.05,gy=0).go(lambda t,q:dict(hx=.02*math.sin(t*3)))
    b=BABY(.62);arms_baby(m.p,b,0,-1);wrapbaby(b);B=Act(b).K(-1,'calm',up=.0,lo=.3).K(w('baby')-.12,'laugh',up=.95,lo=.2,hz=.05,**{k:v for k,v in POSE['both_up'].items() if k!='lean'}).K(w('baby')+.35,'smile').go()
    k=Act(KID(),x=-.50,y=-.10,yaw=.55).K(-1,'rest','grin',hy=.35,gx=.5).K(w('bad'),'smile',hy=.2).K(w('baby')+.12,'shock','cheeks',hy=-.45,gx=-.2,yaw=.15).go();cam=camera(50)
    box((.7,.45,.5),(-1.55,1.9,.25),plank('#8a5a3a'),bev=.03);cyl(.05,.05,.3,(-1.55,1.9,.5),mat('#ffd890'));cyl(.20,.12,.22,(-1.55,1.9,.80),mat('#ffd8a0',.6,em=5))
    def f(t,u):k(t);m(t);B(t);e=ss((t-w('baby')+.15)/.35);aim(cam,mixv((-.25,-3.9,1.05),(.12,-3.0,1.10),e*.85+u*.15),mixv((.02,0,.98),(.10,0,.98),e))
    return f
@shot(4)
def s4():
    night(fill=0,rim=0,warm=300);town(far=0);trio((0,0,2.2),110,220);box((1.5,.9,.95),(0,.15,.475),plank('#8a4a3a',(1,1,8)),bev=.05);box((1.7,1.1,.10),(0,.15,1.0),plank('#6a3a2a'),bev=.03);m=Act(speak(MAYOR(),'may'),z=1.05).K(-1,'rest','angry').K(.0,'scream','shield',talk=1,Lz=.45,Rz=.45,lean=.12,mo=.5).go();cam=camera(38);lamp(-1.7,1.3)
    def f(t,u):m(t);aim(cam,add((-.45+.2*u,-2.6,1.15),shake(t,.012)),(0,0,2.0),roll=.07-.04*u)
    return f
@shot(5)
def s5():
    night(fill=0,rim=0);town(far=0);lamp(-2.3,1.6);lamp(2.3,2.2);trio((0,0,1),130,200,60,1.6);R_=[(-2.6,.2,1.57,2.9,0),(2.6,-.7,-1.57,3.1,1),(-.6,2.6,0,2.6,2),(1.9,1.4,-1.2,2.8,4),(-2.2,-1.1,1.4,3.2,5)];A=[]
    for i,(x,y,yaw,v,j) in enumerate(R_):
        a=Act(folk(j),yaw=yaw,run=1,armrun=0).K(-1,'both_up','scream').go(lambda t,q,x=x,y=y,yaw=yaw,v=v,i=i:dict(ph=t*3.4+i*.37,x=x+math.sin(yaw)*v*t,y=y-math.cos(yaw)*v*t,Lz=.8+.25*math.sin(t*19+i),Rz=.8+.25*math.sin(t*19+i+2),hy=.3*math.sin(t*9+i)));A.append(a)
    b=Act(BAKER(),x=.15,y=-.55).K(-1,'both_up','scream').go(lambda t,q:dict(yaw=t*9,run=1,ph=t*3.6,armrun=0));m=Act(MAYOR(),x=-.9,y=1.4,run=1,armrun=0,yaw=.3).K(-1,'cheeks','scream').go(lambda t,q:dict(ph=t*3.3,x=-.9+t*.9,y=1.4-t*1.9));cam=camera(30)
    def f(t,u):
        for a in A:a(t)
        b(t);m(t);aim(cam,add((.3-.5*u,-4.3,1.0),shake(t,.03)),add((0,0,1.05),shake(t+2,.02)),roll=.06*math.sin(t*6))
    return f
@shot(6)
def s6():
    night(fill=0,rim=0);town(far=0);lamp(1.9,1.4);trio((0,0,1),80,160,30);s=w('his',c=1)-.06;P=Act(BAKER(),x=.42,y=.55).K(-1,'grin','rest',Rx=.1,Lx=.1,Ly=.8,Ry=.8,Lz=-.1,Rz=-.1,Lh='flat',Rh='flat',lean=.25).K(.42,'smug',lean=.10,y=.50).K(s,'shock','both_up',x=.05,y=-.35,lean=-.12).K(s+.35,'scream').go()
    Q=Act(BAKER(1),x=.10,y=-.05).K(-1,'shock','both_up',lean=-.15).K(.40,'fear',y=-.35,lean=.05).K(s,'grin',x=-.42,y=.35,Rx=.2,Lx=.1,Ly=.9,Ry=.9,Lz=-.1,Rz=-.1,Lh='flat',Rh='flat',lean=.25).K(s+.4,'smug',lean=.1).go(lambda t,q:dict(yaw=ss((t-s)/.3)*6.283));cam=camera(44)
    def f(t,u):P(t);Q(t);e=ss((t-s)/.3);aim(cam,add(mixv((-.5,-3.6,1.15),(.45,-3.6,1.15),e),shake(t,.015*max(0,1-abs(t-s)*5))),(0.05,0,1.0),roll=.05*(1-2*e))
    return f
@shot(7)
def s7():
    indoor(210);room('#88b8a0',win=-1.35);g,D=fridge((.25,.55,0),-.12);p=speak(GRAN(leg=.32),'gran');a=Act(p,x=.25,y=.55,z=.10,yaw=-.12);e=w("i'm");a.K(-1,'rest','fear',gx=-.4).K(e-.10,'grin','cheese',talk=1,up=.98,ps=.7,gx=0).go();light('POINT',(.25,.25,1.55),14,'#d8f4ff',.1)
    k=Act(KID(),x=-.66,y=.05,yaw=.7).K(-1,'rest','calm',hy=.4,gx=.6).K(.6,'flat',hy=.3).K(e+.55,'flat','shrug',hy=-.55,yaw=.2,gx=-.3).go();cb=box((.16,.13,.07),(-.22,.78,1.52),mat('#ffd040',.5));cam=camera(46)
    def f(t,u):
        o=ss((t-.25)/.28)-ss((t-(dur()-.14))/.14);D.rotation_euler=(0,0,-2.0*o);k(t);a(t);z=ss((t-e+.1)/.25);aim(cam,mixv((-.25,-4.3,1.05),(.12,-3.0,1.05),z),mixv((-.17,.3,.88),(.10,.4,.92),z))
    return f
@shot(8)
def s8():
    night(fill=0,rim=0,warm=300);town(far=0);lamp(-1.9,1.6);trio((0,0,1.9),110,230);wd=plank('#8a4a3a',(1,1,8));box((1.5,.9,.95),(0,.35,.475),wd,bev=.05);box((1.7,1.1,.10),(0,.35,1.0),plank('#6a3a2a'),bev=.03);bx=box((.42,.32,.34),(.55,-.02,1.22),mat('#f4ecd8',.7),bev=.02);box((.2,.05,.02),(.55,-.02,1.395),mat('#1a1420'),bev=.005);text('VOTE',.13,(.55,-.19,1.22),mat('#d8303a',.6))
    m=Act(MAYOR(),x=-.12,y=.35,z=1.05).K(-1,'hips','smug',hr=.08).K(w('let'),Rx=.5,Ry=.55,Rz=.55,Rh='point',Rr=.5).K(w("we'll",),'smug','rest',Rx=.75,Ry=.85,Rz=-.42,Rh='flat',Rr=1.4,lean=.18,hy=.30,gx=.2).K(w('vote')+.15,'grin',hy=-.1,gx=0).go()
    B=[Act(folk(j),x=x,y=-1.35+.12*(i%2),yaw=pi).K(-1,'rest',hp=-.2,hy=.2*(i-1)).go() for i,(x,j) in enumerate([(-1.10,0),(-.55,4),(1.15,2)])];cam=camera(40)
    def f(t,u):
        m(t)
        for b in B:b(t)
        aim(cam,mixv((.55,-3.9,1.35),(.25,-3.3,1.55),u),(0,0,1.98),roll=-.03)
    return f
@shot(9)
def s9():
    night(fill=0,rim=0);town(far=0);lamp(-2.6,2.2);lamp(2.7,2.4);trio((0,1.0,1),130,240,40,1.5);p=w('pointed');XS=[(-1.55,1.0,0),(-.78,.7,1),(.0,.95,2),(.78,.7,3),(1.55,1.0,4),(-1.2,2.0,5),(-.4,1.9,4),(.42,2.0,0),(1.2,1.95,1)];A=[]
    for i,(x,y,j) in enumerate(XS):A.append(Act(folk(j),x=x,y=y,yaw=x*-.18).K(-1,'rest',['calm','flat'][i%2],hy=.25*(-1)**i).K(p-.05+.025*(i%4),['pointR','pointL'][i%2],['flat','angry','smug'][i%3],hy=0,gy=-.25,hp=.06,lean=.10).go())
    M=Act(MAYOR(),x=0,y=2.9,z=.5).K(-1,'hips','smug').K(p+.05,'pointR','smug').go()
    # second set-up: who they point at
    ox=30;light('AREA',(ox-1.4,-2.0,2.2),70,'#ffe0c0',1.1,look=(ox,0,1));light('AREA',(ox+1.6,1.6,2.4),150,'#8fb4ff',1,look=(ox,0,1));ground(cobble('#59546e','#8a8296'),6).location=(ox,0,.001);dup(hs(1),(ox-1.6,4.5,0),.15);dup(hs(3),(ox+1.5,4.6,0),-.15)
    m=Act(MUM(),x=ox+.12,y=.1).K(-1,'cradle','shock',lean=-.08).go();b=BABY(.62);arms_baby(m.p,b);wrapbaby(b);B=Act(b).K(-1,'smile',up=1,gx=.0).K(w('my')+.25,'laugh','both_up',up=.8,lo=.3).go();k=Act(KID(),x=ox-.52,y=-.12,yaw=.25).K(-1,'rest','shock',hy=.4,gx=.4).K(w('my')+.15,'angry','shield',hy=-.2,gx=0).go();cam=camera(34);c=w('my')-.05
    def f(t,u):
        for a in A:a(t)
        M(t);m(t);B(t);k(t)
        if t<c:e=max(0,t-p);aim(cam,add((0,-3.3+.5*min(1,e*4),1.25),shake(t,.02*max(0,1-abs(e-.06)*9))),(0,.9,1.18))
        else:cam.data.lens=46;v=(t-c);aim(cam,(ox-.12,-3.0+v*.35,1.10),(ox-.10,0,.98))
        if t<c:cam.data.lens=32
    return f
@shot(10)
def s10():
    indoor(120,'#ffcf9a');room('#7a6ab0',win=1.1);trio((0,0,.95),16,34,6,.6);m=Act(MUM(),x=.10,y=.15).K(-1,'cradle','tender',hp=.05,lean=-.30,hy=-.35).go(lambda t,q:dict(hx=.015*math.sin(t*2.6)));b=BABY(.62);g=arms_baby(m.p,b);wrapbaby(b);g.rotation_euler=(-.30,-.55,.05)
    B=Act(b).K(-1,'awe',gx=.0,up=1).K(w('hours'),'smile',hr=.12,gx=-.3).K(w("didn't"),'awe',hr=-.10,gx=.0,mo=.25).K(w('name')-.05,'laugh','both_up',up=.75,lo=.35,Lz=.35,Rz=.55).go();cam=camera(80,1.6)
    H0=[]
    def f(t,u):
        m(t);B(t);bpy.context.view_layer.update();h=b.hg.matrix_world.translation.copy()
        if not H0 or t==0:H0[:]=[h]
        h=H0[0];p=mixv((h.x-.15,h.y-2.0,h.z+.16),(h.x-.05,h.y-1.62,h.z+.12),ss(u));aim(cam,p,(h.x+.03,h.y,h.z-.02),focus=(V(p)-h).length-.10)
    return f
@shot(11)
def s11():
    indoor(140,'#ffcf9a');room('#5a8ab0',win=1.4);trio((0,0,.9),36,80,14);k=KID();b=BABY(.56);g=pack(k,b);s=w('put');a=Act(k,yaw=2.55).K(-1,'rest','fear',hy=-.9,gx=-.6).K(.45,hy=.9,gx=.6).K(s,'straps','brave',hy=.75,gx=.7,lean=.05).K(w('backpack'),'smug',hy=1.05,gx=.7,hr=.05,Lx=.36,Ly=.42,Lz=.40,Lh='point',Lr=.0).go()
    B=Act(b).K(-1,'awe').K(s+.10,'awe',up=1).K(s+.55,'laugh','both_up',Lz=.35,Rz=.35,up=.7).go();cam=camera(50)
    def f(t,u):a(t);B(t);e=t-s-.05;b.hide(True) if e<0 else unhide(b);b.root.location=(0,.06,-.09+(.9 if e<0 else max(0,.9-7*e*e) if e<.36 else .05*abs(math.sin((e-.36)*11))*math.exp(-(e-.36)*7)));b.root.rotation_euler=(0,0,pi);b.root.scale=(.56,)*3;aim(cam,mixv((.75,-3.0,1.35),(.55,-2.45,1.25),ss(u)),(0,0,.92))
    return f
@shot(12)
def s12():
    night(fill=0,rim=0);town(far=0);v=4.3;k=KID(stride=.30,runlean=2.1);b=BABY(.56);pack(k,b);trio((0,0,1),0,0,0);L1=light('AREA',(0,0,0),75,'#ffe0c0',1.2);L2=light('AREA',(0,0,0),190,'#8fb4ff',1.2);lamp(-1.5,1.2);lamp(1.5,3.0);a=Act(k,run=1.25).K(-1,'brave',hp=-.12).K(.55,'fear',hy=.35,gx=.6).K(.95,'brave',hy=0,gx=0,mo=.35).go(lambda t,q:dict(ph=t*3.3,y=5.0-t*v,z=.05*abs(math.sin(t*3.3*2*pi))));B=Act(b).K(-1,'laugh','both_up').go(lambda t,q:dict(Lz=.7+.2*math.sin(t*20),Rz=.7+.2*math.sin(t*20+1)));cam=camera(38)
    def f(t,u):
        a(t);B(t);y=5.0-t*v;b.root.location=(.11,.05,.0+.035*abs(math.sin(t*2.9*2*pi)));b.root.rotation_euler=(0,.42+.10*math.sin(t*18),0);b.root.scale=(.56,)*3
        L1.location=(-1.6,y-2,2.2);L1.rotation_euler=(V((0,y,1))-V(L1.location)).to_track_quat('-Z','Y').to_euler();L2.location=(1.6,y+1.8,2.3);L2.rotation_euler=(V((0,y,1))-V(L2.location)).to_track_quat('-Z','Y').to_euler();aim(cam,add((.75-1.3*u,y-2.9+.5*u,.45),shake(t,.022)),(0,y,.90),roll=.13-.20*u)
    return f
@shot(13)
def s13():
    night(warm=300,fill=3800,rim=12000,moony=(6,34,24));town(far=0);L=[lamp(-1.15,.6),lamp(2.5,1.9)];s=w('ground')+.10;c=Act(COUNTER(9),x=1.6,y=9.0,z=0,hz=-.02).K(-1,'flat',gy=-.9,hp=.35,ps=.7,ms=-.4).go(lambda t,q:dict(frz=.24*(1-ss((t-s+.22)/.22)),fry=.10,fp=0));v=Act(folk(5),x=-.55,y=-.7,yaw=.3).K(-1,'rest','calm',hy=.2).K(s,'scream','cheeks',hp=-.35,hy=.3,yaw=.8).go(lambda t,q:dict(z=.32*max(0,math.sin((t-s)*9))*math.exp(-(t-s)*2.5) if t>s else 0));D=dust(18,s=1.6);cam=camera(25);bn=light('AREA',(-4,-4,6),900,'#ffdcb8',3,look=(1,3,5))
    def f(t,u):
        c(t);v(t);k=math.exp(-(t-s)*3.2) if t>s else 0;D(t,s,(2.4,6.6,.1),2.6)
        for i,l in enumerate(L):l.rotation_euler=(0,.10*k*math.sin(t*30+i),0)
        aim(cam,add((-.7,-3.6,.42),shake(t,.05*k)),add((.45,2.5,3.1),shake(t+2,.09*k)),roll=-.05)
    return f
def tapped(a,t0,x):
    return lambda t,q:dict(sq=1-.38*max(0,math.sin(min(pi,(t-t0+.03)*11)))*(t>t0-.03)+.10*math.sin((t-t0)*24)*math.exp(-(t-t0)*7)*(t>t0+.25))
@shot(14)
def s14():
    night(fill=0,rim=0);town(far=0);lamp(-2.1,1.7);trio((0,0,1),85,170,30);ts=[w('one'),w('two'),w('three')];X=[-.50,0,.50];A=[Act(folk(j),x=x,y=0).K(-1,'rest','fear',hp=-.12,gy=.7).K(t0,'shock',hp=.1).K(t0+.22,'flat').go(tapped(None,t0,x)) for x,j,t0 in zip(X,(2,1,3),ts)];h=BigHand(7);cam=camera(42);hgt=[1.36,1.33,1.36]
    def f(t,u):
        for a in A:a(t)
        i=0 if t<ts[0]+.12 else 1 if t<ts[1]+.12 else 2;x0=X[max(0,i-1)];p0=ts[i-1]+.12 if i else -9;e=ss((t-p0)/max(.08,(ts[i]-p0)*.8)) if i else 1;x=x0+(X[i]-x0)*e;dn=math.exp(-((t-ts[i])/.055)**2);z=hgt[i]+.03+.42*(1-dn);d=(0,-.12,-1);h(h.tip((x,.02,z),d,(0,1,0)),d,(0,1,0),'point',back=(x+1.5,5,8));aim(cam,(-.2+.4*u,-3.9,1.0),(0,0,1.12),roll=.03)
    return f
@shot(15)
def s15():
    night(fill=0,rim=0);town(far=0);trio((0,0,1),130,240,45,1.5);lamp(-1.35,-.30,30);b1=Act(BAKER(),x=-1.35,y=.12).K(-1,'fear','rest',Lx=.2,Rx=.2,gy=.6).go();t1,t2,t3=w('baker')+.05,w('brother')+.05,w('fridge')+.08
    b1.f=tapped(0,t1,0);wd=plank('#8a5a34',(6,6,1));O=[];n=14;z=np.linspace(0,1,n);C=np.stack([0*z,0*z,z*.78],1);A_=np.tile([1.,0,0],(n,1));B_=np.tile([0,1.,0],(n,1));r=.27+.07*np.sin(z*pi);brl=meshobj(loft_v(C,A_,B_,r,r,36),gridfaces(n,36),wd);brl.location=(0,-.05,0)
    for q in(.14,.64):torus(.27+.07*math.sin(q/.78*pi)+.004,.018,(0,-.05,q),mat('#4a4a58',.4,metal=1))
    b2=Act(BAKER(1),x=0,y=-.05,z=.10).K(-1,'fear','cheeks',gy=.6).go(tapped(0,t2,0));g,D=fridge((1.35,.1,0),-.1);gr=speak(GRAN(leg=.32),'gran');a=Act(gr,x=1.35,y=.1,z=.10,yaw=-.1);e=w('cheese');a.K(-1,'fear','rest').K(e-.08,'grin','cheese',talk=1,up=1,ps=.7).go();light('POINT',(1.35,-.2,1.5),12,'#d8f4ff',.1);h=BigHand(7);cam=camera(40);P=[(-1.35,.12,1.50),(0,-.05,1.52),(1.35,-.12,1.80)]
    def f(t,u):
        b1(t);b2(t);a(t);TS=[t1,t2,t3];i=0 if t<t1+.14 else 1 if t<t2+.14 else 2;p0=TS[i-1]+.14 if i else -9;x0=P[i-1] if i else P[0];s=ss((t-p0)/max(.1,(TS[i]-p0)*.85)) if i else 1;x=mixv(x0,P[i],s);dn=math.exp(-((t-TS[i])/.06)**2);z=.02+.45*(1-dn)+(1.3*ss((t-t3-.1)/.3));d=(0,-.12,-1);h(h.tip((x[0],x[1],x[2]+z),d,(0,1,0)),d,(0,1,0),'point',back=(x[0]+1.5,5,8));o=ss((t-(e-.22))/.20);D.rotation_euler=(0,0,-1.95*o)
        cx=mixv((-1.2,),(0,),ss((t-t1-.1)/.4))[0] if t<t2+.1 else mixv((0,),(1.30,),ss((t-t2-.1)/.4))[0];z2=ss((t-e+.2)/.3);aim(cam,add((cx+.15,-3.5+.7*z2,1.15),shake(t,.012*dn)),(cx,0,1.14))
    return f
def tower(eye=False):
    """the little room under the bell: stone walls and one big arch"""
    st=mat('#8a8098',.9,bump=.6,bs=5,var=.18);w0=1.05;arch=[(-w0,0)]+[(-w0*math.cos(a),1.35+w0*.95*math.sin(a)) for a in np.linspace(0,pi,24)]+[(w0,0)]
    n=len(arch);out=[(-4,-.6)]+[(-4+8*i/(n-3),4.6) for i in range(n-2)]+[(4,-.6)];y=1.35
    v=[(x,y,z+.55) for x,z in arch]+[(x,y,z) for x,z in out]+[(x*1.0,y+.45,z+.55) for x,z in arch];f=[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[(i,2*n+i,2*n+i+1,i+1) for i in range(n-1)]+[(0,n-1,2*n-1,n)];meshobj(v,f,st,smooth=False)
    ex=[(x*1.09,z*1.0+.55) for x,z in arch]
    for i in range(1,n-2):
        a=(i-1)/(n-3)*pi;
        if i%2:box((.30,.16,.26),(-math.cos(a)*1.20,y-.05,1.90+math.sin(a)*1.14),mat('#a89cb0',.85,bump=.4,bs=6),bev=.035,rot=(0,a-pi/2,0))
    for q in(-1,1):
        for i in range(5):box((.30+.05*(i%2),.16,.25),(q*1.20,y-.05,.68+i*.262),mat('#a89cb0',.85,bump=.4,bs=6),bev=.035)
    box((2.5,.62,.14),(0,y+.10,.50),mat('#a89cb0',.85,bump=.4,bs=6),bev=.04);meshobj([(-4,-6,0),(4,-6,0),(4,2,0),(-4,2,0)],[(0,1,2,3)],plank('#7a5238',(7,.8,1)))
    for q in(-1,1):meshobj([(q*2.3,-6,0),(q*2.3,2,0),(q*2.3,2,5),(q*2.3,-6,5)],[(0,1,2,3)],st)
    z=np.array([0,.05,.16,.34,.50,.58,.62]);r=np.array([.44,.43,.33,.27,.24,.16,.02]);m=len(z);b=meshobj(loft_v(np.stack([0*z,0*z,z],1),np.tile([1.,0,0],(m,1)),np.tile([0,1.,0],(m,1)),r,r,40),gridfaces(m,40,cap=False),mat('#d89a30',.28,metal=1,bump=.1,bs=8));b.location=(0,.15,2.55);tube([(0,.15,3.1),(0,.15,5)],.03,8,mat('#8a6a4a',.9));ball(.09,(0,.15,2.56),mat('#5a4a3a',.4,metal=1));return b
def towerlight(face=(0,0,.9),k=26,r=130):
    world('#14265c','#5a7ac0',.75,stars=3);trio(face,k*2.1,r,34);light('AREA',(-.8,3.6,3.6),420,'#9ab8ff',1.6,look=(0,0,.6));light('POINT',(-1.7,.6,1.5),16,'#ffb060',.12);cyl(.07,.05,.16,(-1.7,.75,1.38),mat('#ffd890',.4,em=9))
@shot(16)
def s16():
    towerlight();tower();moon((4.5,30,14),2.2,5);k=KID();b=BABY(.56);pack(k,b);a=Act(k,hz=-.09,yaw=.25).K(-1,'fear','rest',gx=.8,mo=.5,lean=.15).K(w('held')-.05,'cheeks','shock',Lz=.27,Rz=.27,Lx=.22,Rx=.22,Ly=.42,Ry=.42,mo=0,mr=0,ms=-.2,gx=-.5,hy=-.1,hz=-.11).go();B=Act(b).K(-1,'awe',gx=.4).K(.8,'smile',gx=-.4,hr=.2).go();cam=camera(48)
    def f(t,u):a(t);B(t);b.root.location=(.10,.05,-.02);b.root.rotation_euler=(0,.38,0);b.root.scale=(.56,)*3;aim(cam,mixv((-.35,-4.1,1.15),(-.15,-2.9,1.0),ss(u)),(.05,0,1.0),roll=.02)
    return f
def book(s=1,parent=None,lines=None,cover='#8a3a3a'):
    g=empty(parent);g.scale=(s,s,s);c=mat(cover,.7,bump=.2,bs=30);p=mat('#fff4dc',.85,bump=.05,bs=9);box((1.30,.05,.92),(0,.035,0),c,g,bev=.02)
    for q in(-1,1):
        v=[];n=14
        for i in range(n):
            u=i/(n-1);x=q*u*.62;y=-.018-.020*math.sin(min(1,u*1.25)*pi);v+=[(x,y,-.43),(x,y,.43)]
        meshobj(v,[(2*i,2*i+2,2*i+3,2*i+1) if q>0 else (2*i+1,2*i+3,2*i+2,2*i) for i in range(n-1)],p,g)
    return g
def pencil(s=1,parent=None):
    g=empty(parent);g.scale=(s,s,s);cyl(.045,.045,.80,(0,0,.14),mat('#ffc52e',.45,coat=.3),g,seg=6,bev=.004);cyl(.004,.044,.14,(0,0,0),mat('#f0cfa0',.7),g,seg=20,bev=0);cyl(.001,.014,.045,(0,0,-.002),mat('#2a2430',.5),g,seg=14,bev=0);cyl(.047,.047,.07,(0,0,.94),mat('#d8dce8',.3,metal=1),g);cyl(.045,.045,.09,(0,0,1.01),mat('#f07a8a',.7),g);return g
@shot(17)
def s17():
    night(warm=0,fill=0,rim=0,moony=(-3.2,34,24));town();c=COUNTER(9);specs(c);speak(c,'cnt');a=Act(c,y=11.5).K(-1,'flat',talk=1,hp=.18,gy=-.4,gx=-.2,Lx=.18,Ly=.62,Lz=-.30,Lh='relax',Lr=-1.5,Rx=.30,Ry=.72,Rz=-.16,Rh='grip',Rr=.6).K(w('one'),hp=.0,gy=0,gx=0,bl=.5,br=.5).K(w('hundred'),'smile',talk=1,hp=-.02,hr=.06).go(lambda t,q:dict(Rx=.30+.035*math.sin(t*17),Rz=-.16+.02*math.sin(t*23)));light('AREA',(-9,-3,17),9000,'#ffe0c0',6,look=(0,11,11));light('AREA',(10,19,16),16000,'#8fb4ff',5,look=(0,11,11));light('AREA',(9,-3,7),2200,'#b8b0ff',8,look=(0,11,11));bk=book(3.4);pc=pencil(3.0);cam=camera(42)
    def f(t,u):
        a(t);bpy.context.view_layer.update();h=c.root.matrix_world@c.wr['L'];bk.location=h.translation+V((.9,-.6,1.3));bk.rotation_euler=(-.75,0,.1);H=c.root.matrix_world@c.wr['R'];pc.location=H.translation+V((-.45,-1.5,.35));pc.rotation_euler=(.55,-.45+.1*math.sin(t*17),0);aim(cam,mixv((-1.6,-9.5,9.4),(-.9,-7.6,10.0),ss(u)),(.2,11,11.0),roll=.02)
    return f
@shot(18)
def s18():
    towerlight((0,0,1.2),14,160);tower();for_=light('AREA',(-9,4,20),16000,'#8fb4ff',6,look=(0,15,2));light('AREA',(9,2,8),6000,'#ffe0c0',6,look=(0,15,2));k=KID();b=BABY(.56);pack(k,b);a=Act(k,x=-.30,y=.45,yaw=pi-.25).K(-1,'fear','rest',hz=-.12,lean=.2,Lx=.4,Ly=.8,Lz=-.3,Rx=.4,Ry=.8,Rz=-.3,Lh='grip',Rh='grip').K(w('we')-.05,'tender',hz=0,lean=-.02,sq=1.03,Lz=-.75,Rz=-.75,Ly=.1,Ry=.1).K(w('safe')+.1,'tender',sq=.95,hz=-.03,hr=.1).go();B=Act(b).K(-1,'smile').go();c=Act(COUNTER(9),x=.4,y=15,z=-9.6,yaw=.3).K(-1,'flat',hy=.0).K(.05,yaw=2.6).go(lambda t,q:dict(run=.7,ph=t*.9,armrun=1,y=15+3.5*max(0,t-.35)));cam=camera(36)
    for i in range(9):dup(hs(i%5),(-9+i*2.6,9+3*(i%3),-11.5),.2*(i%3-1),1.2)
    def f(t,u):a(t);B(t);c(t);b.root.location=(0,.06,-.07);b.root.rotation_euler=(-.15,0,pi);b.root.scale=(.56,)*3;aim(cam,mixv((.55,-2.7,1.25),(.35,-2.3,1.25),ss(u)),(0,1.2,1.45))
    return f
@shot(19)
def s19():
    towerlight((0,0,1.0),32,140);tower();k=KID();b=BABY(.62);pack(k,b);s=w('sneezed')+.05;a=Act(k,x=-.10).K(-1,'tender','rest',up=.1,hp=-.1).K(w('backpack'),'calm',hp=0).K(s+.04,'shock',ps=.45,lean=.10,hp=.12).K(s+.45,'shock',hy=.0,gx=.9,ps=.4).go();B=Act(b).K(-1,'smile',up=.9).K(s-.50,'fear',up=.25,mo=.5,hp=-.35,bl=.9,br=.9).K(s,'scream',up=.0,lo=.6,hp=.45,mo=1.2,lean=.2).K(s+.28,'awe',hp=0).K(s+.6,'grin').go();dr=[ball(.007+.004*(i%3),(0,0,-5),mat('#d8f4ff',.1,em=.5),seg=10) for i in range(16)];cam=camera(62,2.8)
    def f(t,u):
        a(t);B(t);b.root.location=(.10,.05,-.02);b.root.rotation_euler=(0,.40,0);b.root.scale=(.62,)*3;v=t-s
        for i,o in enumerate(dr):
            o.hide_render=not 0<v<.6;q=i*2.4;o.location=(.18+math.cos(q)*v*(.5+.3*(i%3)),-.30-v*(1.0+.4*(i%4)),1.22+math.sin(q)*v*.6-v*v*1.8)
        e=ss((t-s-.35)/.6);aim(cam,add(mixv((.10,-2.5,1.12),(-.02,-1.75,1.12),e),shake(t,.012*math.exp(-abs(v)*8))),mixv((.05,0,1.06),(-.05,0,1.05),e),focus=2.3-.7*e)
    return f
@shot(20)
def s20():
    towerlight((0,-.4,1.0),20,30);b0=tower();c=COUNTER(9);speak(c,'cnt');light('AREA',(-2.5,1.9,3.4),130,'#ffe0c0',1.2,look=(.3,5,1.8));light('AREA',(2.5,2.6,.2),80,'#8fb4ff',1.5,look=(.3,5,1.8));k=KID();b=BABY(.62);pack(k,b);a=Act(k,x=-.35,y=-.45).K(-1,'shock',ps=.4,gx=.3).K(w('one'),'fear',ps=.4,gx=.9,hy=.25).go();B=Act(b).K(-1,'awe',hy=-.8).go();C=Act(c,x=1.45,y=5.4,z=-9.65,yaw=0).K(-1,'flat',talk=0,up=1.02,gx=-.25,gy=-.25,ps=.55).K(w('one'),up=.55,ps=.45,ba=.3).go();cam=camera(46)
    def f(t,u):a(t);B(t);C(t);b.root.location=(.10,.05,-.02);b.root.rotation_euler=(0,.38,0);b.root.scale=(.62,)*3;aim(cam,mixv((.15,-3.0,1.2),(.12,-2.75,1.22),u),(-.02,0,1.36),roll=-.02)
    return f
@shot(21)
def s21():
    towerlight((-.3,0,1.0),34,70);tower();c=COUNTER(9);light('AREA',(-2.5,1.9,3.4),150,'#ffe0c0',1.2,look=(.3,5,1.8));light('AREA',(2.5,2.6,.2),80,'#8fb4ff',1.5,look=(.3,5,1.8));C=Act(c,x=.9,y=5.6,z=-10.1).K(-1,'flat',up=.8,gx=-.3,gy=-.2,ps=.55,blink=0).K(w('she'),'calm',up=.95,ps=.8,hr=.08).go();k=speak(KID(),'kid');b=BABY(.62);pack(k,b);a=Act(k,x=-.42,y=-.35,yaw=.45).K(-1,'fear','shield',talk=1).K(.0,'fear','shield',talk=1,lean=-.12,Lx=.95,Rx=.95,Ly=.25,Ry=.25,Lz=.15,Rz=.15).K(w('please'),'sad',talk=1,lean=.05,hr=.08,Ly=.6,Ry=.6,Lz=-.25,Rz=-.25,Lr=-1.2,Rr=-1.2).K(w('she'),'sad',talk=1,hy=-.35,gx=-.4,lean=0,Rx=.2,Rz=-.35,Ry=.5,Rh='flat',Rr=.2).go();B=Act(b).K(-1,'awe',hy=-.4).K(w('she'),'smile',hy=.2).go();cam=camera(46)
    def f(t,u):a(t);B(t);C(t);b.root.location=(-.10,.05,-.02);b.root.rotation_euler=(0,-.38,0);b.root.scale=(.62,)*3;aim(cam,add(mixv((.25,-3.1,1.05),(-.05,-2.35,1.02),ss(u)),shake(t,.004)),mixv((-.10,0,1.22),(-.28,0,1.06),ss(u)))
    return f
@shot(22)
def s22():
    towerlight((-.2,-.6,1.0),26,90);tower();h=BigHand(9.5);k=KID();b=BABY(.62);pack(k,b);a=Act(k,x=-.30,y=-1.15,yaw=pi-.5).K(-1,'fear','rest',lean=-.15,hz=-.05).K(.45,'shield','scream',lean=-.28,hz=-.10,y=-1.35).go();B=Act(b).K(-1,'awe',hy=.3).go();light('AREA',(1.5,-1.0,3.2),60,'#ffe0c0',1.2,look=(.2,.8,1.2));cam=camera(32)
    def f(t,u):a(t);B(t);b.root.location=(.0,.06,-.09);b.root.rotation_euler=(-.15,0,pi);b.root.scale=(.62,)*3;e=ss(t/1.6);h((.35,3.4-1.75*e,1.62+.04*math.sin(t*3)),(-.10,-1,-.05),(0,-.1,-1),'open',back=(1.2,9,-2));aim(cam,add(mixv((-.95,-3.5,1.35),(-.85,-3.2,1.30),u),shake(t,.005)),(.05,.3,1.28),roll=.05)
    return f
@shot(23)
def s23():
    towerlight((0,0,1.0),24,110);tower();h=BigHand(7,-1);k=KID();b=BABY(.78);pack(k,b);g=w('grabbed');a=Act(k,x=-.33,y=.34,yaw=.35).K(-1,'fear','cheeks',up=0,lo=.6,hy=-.2).K(g+.55,'fear',up=.55,lo=.1,hy=.35,gx=.7).K(g+.95,'awe','rest',hy=.45,gx=.8).go();b.root.parent=None;wrapbaby(b);B=Act(b).K(-1,'awe',hy=.10,gx=.45,gy=-.2,Rx=.5,Ry=.8,Rz=.0,Lx=.4,Ly=.9,Lz=-.1,Lh='open',Rh='open').K(g,'laugh',up=.82,lo=.35,hy=.02,gx=.25,gy=-.35,Rx=.42,Ry=.95,Rz=-.16,Lx=.10,Ly=1.0,Lz=-.16,Lh='grip',Rh='grip',lean=.12).go();cam=camera(66,2.4);light('AREA',(.8,-1.6,1.6),14,'#ffe0b8',.6,look=(.1,0,.95));bpk=mat('#3a7ab8',.8,bump=.3,bs=120,sheen=.3);box((.34,.26,.30),(.16,.10,.66),bpk,bev=.07,seg=4);torus(.145,.024,(.16,.09,.80),mat('#2a5a90',.8),scale=(1.05,.85,1))
    def f(t,u):
        a(t);B(t);b.root.location=(.16,.08,.62);b.root.rotation_euler=(0,0,.10);b.root.scale=(.78,)*3;e=ss(t/(g+.05));j=.012*math.sin((t-g)*16)*math.exp(-(t-g)*2.5) if t>g else 0;tip=mixv((.95,-.35,.98),(.115,-.155,.855+j),e);d=(-1,.10,-.05);h(h.tip(tip,d,(.0,0,-1)),d,(.0,0,-1),'point',back=(6,-1.5,-1.5));aim(cam,mixv((-.12,-3.3,1.22),(.02,-2.75,1.14),ss(u)),(.09,0,1.00),focus=2.85)
    return f
@shot(24)
def s24():
    night(warm=0,fill=0,rim=0,moony=(4.5,34,24));c=COUNTER(9);specs(c);s=w('started')-.1;a=Act(c,y=11.5).K(-1,'awe',ps=1.0,ms=-.1,mo=.15,gy=-.3,hp=.1).K(s,'sad',ps=1.35,up=.75,mk=.0,hr=.05,gy=-.3,Lx=.5,Lz=-.5).K(w('cry'),'sad',ps=1.4,up=.6,mo=.3,ms=-1.0,hr=-.05).go(lambda t,q:dict(hz=.006*math.sin(t*20)*(t>s)));light('AREA',(-9,-3,15),9000,'#ffe0c0',6,look=(0,11,11));light('AREA',(10,19,16),16000,'#8fb4ff',5,look=(0,11,11));light('AREA',(9,-3,7),2600,'#b8b0ff',8,look=(0,11,11));tm=mat('#bfe8ff',.05,em=.35,coat=1);TR=[(q,k_,ball(.020,(0,0,0),tm,c.hd.g,scale=(.8,.6,1.25),seg=16)) for q in(-1,1) for k_ in range(4)];cam=camera(50)
    def f(t,u):
        a(t);H=c.hd
        for q,k_,o in TR:
            v=(t-s-.15-k_*.28)/.75;o.hide_render=v<0;v=max(0,min(1.6,v));z=-.075-.135*min(v,1)-(max(0,v-1)**2)*.9;x=q*(.115+.012*v);y=float(H.surf(np.array([x]),np.array([max(z,-.19)]))[0])-.010;o.location=(x,y,z)
        aim(cam,mixv((-1.2,-10.5,9.8),(-.7,-7.8,10.4),ss(u)),(0,11,11.0),roll=.015)
    return f
@shot(25)
def s25():
    indoor(0);world('#20264a','#5a6a9a',.5);bk=book(1.0);bk.rotation_euler=(0,0,0);ik=mat('#3a3050',.9);rd=mat('#b0303a',.9);rows=6
    for i in range(rows):
        z=.33-i*.125;text('Night %s'%['4,811','4,812','4,813','4,814','4,815','4,816'][i],.040,(.145,-.050,z),ik,bk,ext=.0006);text('100',.072,(.325,-.050,z),ik,bk,ext=.0006);box((.50,.002,.004),(.32,-.046,z-.055),mat('#a8b8d8',.9),bk,bev=.0005)
        if i<5:text('+ me?',.034,(.475,-.050,z-.004),mat('#8a84a8',.9),bk,ext=.0005);box((.125,.002,.006),(.475,-.053,z-.004),mat('#8a84a8',.9),bk,bev=.0005,rot=(0,.12,0))
    me=text('+ me?',.044,(.485,-.050,.33-5*.125-.002),rd,bk,ext=.0008);light('AREA',(-.6,-2.4,1.6),62,'#ffe4c4',1.2,look=(.2,0,0));light('AREA',(1.9,-1.4,.6),20,'#a8c0ff',1,look=(.2,0,0));dk=box((6,.05,6),(0,.10,0),plank('#5a3a2c',(1,1,7)),bev=.01)
    ox=30;light('AREA',(ox-1.4,-1.8,2.0),80,'#ffe0c0',1,look=(ox,0,1));light('AREA',(ox+1.4,1.6,2.0),110,'#8fb4ff',1,look=(ox,0,1));bw=box((8,.1,6),(ox,2.6,2),mat('#4a4668',.9,bump=.5,bs=4,var=.2));c=w('me')-1.62 if False else w('small')+.12;k=KID();a=Act(k,x=ox).K(-1,'calm','rest',hp=.30,gy=-.6).K(c+.05,'sad',hp=.22,gy=-.5).K(w('me')+.15,'tender',hp=-.02,gy=.25,hr=.10,ps=1.3,ms=-.1).go();b2=book(.42,cover='#8a3a3a');b2.location=(ox,-.42,.72);b2.rotation_euler=(-1.0,0,pi);cam=camera(50)
    def f(t,u):
        a(t);n=w('and')if True else 0;m0=dur()-1.55
        if t<w('small')-.35:e=ss(t/(w('small')-.35));aim(cam,mixv((.26,-1.60,.12),(.33,-1.45,-.08),e),mixv((.31,0,.08),(.33,0,-.11),e),roll=.05)
        else:e=ss((t-w('small')+.35)/.5);aim(cam,mixv((.33,-1.45,-.08),(.44,-.66,-.30),e),mixv((.33,0,-.11),(.445,0,-.325),e),roll=.05-.03*e)
        if t>w('me')+.42:aim(cam,(ox+.1,-2.1+.12*(t-w('me')),1.12),(ox,0,1.04))
    return f
@shot(26)
def s26():
    night(fill=3000,rim=9000,warm=700);town();lamp(-2.4,1.3);c=COUNTER(5.2);specs(c);light('AREA',(-2.6,-1.2,5.2),950,'#ffe4c8',3,look=(.5,5,3.2));a=Act(c,x=.55,y=5.6,z=-3.3).K(-1,'sad',ps=1.2,gy=-.4,gx=-.2,hp=.2,Lx=.75,Ly=.70,Lz=.34,Rx=.8,Ry=.5,Rz=.25,Lh='relax',Rh='relax',Lr=1.4,Rr=1.4).K(w('just'),'tender',ps=1.3,gy=-.5,gx=-.45,hr=.08).go();m=Act(folk(3),x=1.15,y=.2,yaw=-.25).K(-1,'grin',Rx=.6,Ry=.3,Rz=.8,Rh='open',Rr=1.4,hz=-.0).go(lambda t,q:dict(Rx=.6+.2*math.sin(t*15)));k=Act(KID(),x=-.62,y=.25,yaw=2.3).K(-1,'calm','rest',hp=-.25).K(.5,'smile',hy=.9,gx=.7,yaw=1.9).K(w('just')-.1,'tender','rest',Rx=.5,Ry=.9,Rz=.35,Rh='flat',Rr=1.4,yaw=2.35,hy=.0).go();cam=camera(34)
    def f(t,u):a(t);k(t);m(t);aim(cam,mixv((-.2,-5.6,1.2),(.0,-4.7,1.3),ss(u)),(.25,1,2.05))
    return f
@shot(27)
def s27():
    night(fill=0,rim=0,warm=420);town();lamp(1.9,2.0);trio((0,0,1.2),50,130);g,t0=sign('100',(-.1,.25,0));t0.location=(-.0,-.05,1.08);s=w('fixed')+.12;t1=text('102',.60,(0,-.055,1.08),mat('#ff5a3a',.6,em=.5),g);x_=box((1.15,.03,.055),(0,-.075,1.07),mat('#d8303a',.6),g,bev=.01,rot=(0,-.2,0));k=KID();pc=pencil(1.25);a=Act(k,x=.72,y=-.35,yaw=-2.3).K(-1,'smug','rest',Rx=.35,Ry=.85,Rz=.45,Rh='grip',Lx=.35,Ly=.75,Lz=.15,Lh='grip',hp=-.15).K(s+.25,'grin',yaw=-.4,hp=0,hy=.0,Rx=.65,Ry=.4,Rz=-.1,Lx=.7,Lz=-.3).go(lambda t,q:dict(Rz=q['Rz']+(.10*math.sin(t*26) if .2<t<s else 0)));B=BABY(.56);pack(k,B);b=Act(B).K(-1,'awe').K(s+.2,'laugh','both_up').go();cam=camera(42)
    def f(t,u):
        a(t);b(t);B.root.location=(0,.06,-.07);B.root.rotation_euler=(-.15,0,pi);B.root.scale=(.56,)*3;bpy.context.view_layer.update();H=k.root.matrix_world@k.wr['R'];pc.location=H@V((0,-.06,-.30));pc.rotation_euler=(H.to_euler().x*.0+.55*(1 if t<s+.2 else -.2),.25,-.6);x_.hide_render=t<.45 or t>s;t0.hide_render=t>s;t1.hide_render=t<=s;z=1+.5*math.exp(-(t-s)*9)*math.cos((t-s)*22) if t>s else 1;t1.scale=(z,z,z);x_.scale=(min(1,max(.01,(t-.45)/.2)),1,1);aim(cam,mixv((.75,-3.3,1.2),(.25,-3.6,1.2),ss((t-s)/.5)),(.18,0,1.08),roll=.03)
    return f
@shot(28)
def s28():
    night(fill=3000,rim=9000,warm=760);town();lamp(-2.4,1.3);g,t0=sign('102',(-.95,-.05,0));t0.data.materials[0]=mat('#ff5a3a',.6,em=.4);c=COUNTER(5.2);specs(c);light('AREA',(-2.6,-1.2,5.2),950,'#ffe4c8',3,look=(.5,5,3.2));s=w('two')-.05;a=Act(c,x=.75,y=5.4,z=-3.3).K(-1,'awe',ps=1.2,gy=-.4,gx=-.3,hp=.15,Lx=.75,Ly=.7,Lz=.34,Rx=.8,Ry=.5,Rz=.25,Lr=1.4,Rr=1.4).K(s,'awe',ps=1.5,mo=.6,hp=.0).K(s+.40,'grin',z=-2.6,Lx=.8,Rx=.8,Lz=.95,Rz=.95,Lh='open',Rh='open',up=.72,lo=.4,sq=1.06).go();k=speak(KID(),'kid');B=BABY(.56);pack(k,B);b=Act(B).K(-1,'smile').K(s,'laugh','both_up').go();q=Act(k,x=.30,y=-.55,yaw=.35).K(-1,'smile','rest',talk=1,Lx=.8,Ly=.4,Lz=.1,Lh='open',Lr=-1).K(s,'grin','both_up',talk=1,hy=-.1).go(lambda t,p:dict(z=.18*abs(math.sin((t-s)*9)) if t>s else 0))
    CF=[(box((.05,.008,.08),(0,0,-9),mat(['#ff5a6a','#ffd24a','#4ad8c0','#6a9aff','#ff9ad8'][i%5],.5,em=.3),bev=.002),rnd.uniform(-2.2,2.2),rnd.uniform(-1.2,2),rnd.uniform(3,5.5),rnd.uniform(0,6)) for i in range(70)];cam=camera(34)
    def f(t,u):
        a(t);b(t);q(t);B.root.location=(.10,.05,-.02);B.root.rotation_euler=(0,.38,0);B.root.scale=(.56,)*3
        for o,x,y,z,r in CF:o.hide_render=t<s+.15;v=t-s;o.location=(x+.15*math.sin(v*4+r),y,z-v*1.5);o.rotation_euler=(v*7+r,v*5,r)
        aim(cam,mixv((-.1,-5.0,1.2),(.0,-5.7,1.25),ss(u)),mixv((-.12,0,1.45),(.02,0,1.95),ss((t-s)/.6)))
    return f
def cradle(loc=(0,0,0)):
    g=empty(None,loc);wd=plank('#b8794a',(1,1,6));m=20;a=np.linspace(-1.15,1.15,m);P=np.array([(math.sin(x)*.34,0,-math.cos(x)*.34+.62) for x in a]);v=[(x*(1+0*0),y,z) for y in(-.42,.42) for x,_,z in P]+[(x*.90,y*.97,z+.02) for y in(-.42,.42) for x,_,z in P];f=[(i,i+1,m+i+1,m+i) for i in range(m-1)]+[(2*m+i,3*m+i,3*m+i+1,2*m+i+1) for i in range(m-1)]+[(0,m,3*m,2*m),(m-1,3*m-1,4*m-1,2*m-1)];
    meshobj(v,f,wd,g)
    for y in(-.42,.42):
        O=box((.70,.05,.50),(0,y,.52),wd,g,bev=.10,seg=4);torus(.36,.03,(0,y,.40),wd,g,rot=(pi/2,0,0));
    ball(.26,(0,0,.60),mat('#fff4e0',.9,bump=.3,bs=30,sheen=.3),g,scale=(1.15,1.45,.55));return g
@shot(29)
def s29():
    world('#4aa8ff','#ffe0b0',1.35);light('SUN',(0,0,0),5.0,'#ffe2b0',.08,look=(4,5,-6));town(night=0,we=0);tree(-3.4,2.2,1.1,seed=1);tree(3.6,1.6,.9,seed=2);c=COUNTER(5.2);specs(c);a=Act(c,x=.35,y=4.9,z=-3.5).K(-1,'tender',ps=1.2,gy=-.7,gx=-.1,hp=.3,Lx=.8,Ly=.5,Lz=.2,Rx=.8,Ry=.3,Rz=.2,Lr=1.4,Rr=1.4).K(.9,'grin',gy=-.6,ps=1.2,hr=.08).go();hm=mat('#ff7ab0',.6);ht=cyl(.075,.004,.19,(0,-.02,.205),hm,c.hd.g,bev=0);ball(.022,(0,-.02,.40),mat('#ffe05a',.8),c.hd.g);g=cradle((-.35,-.2,0));b=BABY(.80);b.root.parent=g;B=Act(b).K(-1,'laugh','both_up',hp=.1).K(.8,'grin').K(1.2,'laugh').go(lambda t,q:dict(Lz=.6+.3*math.sin(t*15),Rz=.6+.3*math.sin(t*15+2)));h=BigHand(4.6,-1);k=Act(KID(),x=-1.35,y=.15,yaw=.5).K(-1,'smile','hips').K(.9,'grin',hy=-.3).go();light('AREA',(-2.5,-4.5,3),240,'#fff0d8',3,look=(0,0,1));cam=camera(36)
    for i,n in enumerate('123'):text(n,.42,(.75+i*.42,1.0,.32+.05*(i%2)),mat(['#ff5a6a','#ffd24a','#4ab8ff'][i],.5,coat=.4),rot=(pi/2,0,.1*(i-1)),ext=.08)
    def f(t,u):r=.16*math.sin(t*5.2);g.rotation_euler=(0,r,0);a(t);B(t);b.root.location=(0,.05,.50);b.root.rotation_euler=(-.15,0,0);b.root.scale=(.80,)*3;k(t);d=(-1,.05,-.12);h(h.tip((-.02+r*.5,-.40,.70),d,(0,0,-1)),d,(0,0,-1),'point',back=(2.7,1.2,1.0));aim(cam,mixv((-.35,-5.6,1.45),(-.15,-4.9,1.5),ss(u)),(-.02,.5,1.55))
    return f
@shot(30)
def s30():
    world('#5a6a9a','#a8a0b8',.40);light('AREA',(-1.6,-2.6,3.0),110,'#ffd8a8',1.4,look=(.2,.4,1));light('AREA',(2.6,-.4,2.4),50,'#a8b8ff',1,look=(.2,.5,1));room('#88b8a0',win=-1.35,night=0);g,D=fridge((.15,.55,0),-.10);p=speak(GRAN(leg=.32,skin='#c8c4dc',hair='#f8fcff'),'gran');e=w('is');a=Act(p,x=.15,y=.55,z=.10,yaw=-.10).K(-1,'fear','rest',up=.9,Lx=.15,Rx=.15,Ly=.4,Ry=.4,Lz=-.35,Rz=-.35).K(e-.05,'fear',talk=1,hy=-.3,gx=-.7).K(w('gone')+.25,'flat',talk=0,hy=.0,gx=0,up=.8).go(lambda t,q:dict(hx=.006*math.sin(t*70),hy=q['hy']+.02*math.sin(t*63)));light('POINT',(.15,.2,1.5),16,'#c8f0ff',.1);ic=mat('#e8f8ff',.15,em=.25,coat=1)
    for i,(x,z,l) in enumerate([(-.11,.13,.06),(.10,.135,.05),(.0,.125,.045)]):cyl(.002,.011,l,(x,-.205 if z<0 else -.175,z-l),ic,p.hd.g,seg=10,bev=0)
    fg=[ball(1,(0,0,-9),mat('#e8f8ff',1,alpha=.09),seg=14) for _ in range(12)];cam=camera(50)
    for o in fg:o.visible_shadow=False
    def f(t,u):
        o=.0+.42*ss((t-(e-.45))/.35)+.9*ss((t-e-.05)/.3);cl=ss((t-(dur()-.42))/.14);D.rotation_euler=(0,0,-1.30*o*(1-cl));a(t);p.hide(cl>.97) if cl>.97 else None
        for i,q in enumerate(fg):v=(t*.8+i/12)%1;q.hide_render=o<.1 or cl>.5;q.location=(.15+math.sin(i*2.4)*.35-.1*v,-.05-v*.5,.35+.9*((i*5)%12)/12-.25*v);z=.06+.14*v;q.scale=(z,z*.6,z*.7)
        aim(cam,mixv((-.35,-3.6,1.1),(-.02,-2.6,1.12),ss(t/(e+.5))),mixv((.05,.3,.90),(.12,.4,1.0),ss(t/(e+.5))))
    return f
