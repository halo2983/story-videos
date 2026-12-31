from kit13 import *
SHOTS.clear()
def area(p,e,c,s,look):return light('AREA',p,e,c,s,look=look)
def onhand(p,i=1,o=(0,-.03,-.10)):return p.hands[i].g.matrix_world@V(o)
def shk3(t,a=.03):return V((a*math.sin(t*47),0,a*math.sin(t*53)))
def arena(mood='eve',lm=1,**k):
    S=plaza9(mood,ty=44,h=30,n=10,y0=-34,bnt=k.pop('bnt',0),lamps=((-1,-3),(1,5),(-1,14)) if lm else(),**k);return S
def daysun():light('SUN',(0,0,0),3.4,'#ffe2b8',.06,look=(.42,.72,-.62))
def nkey(e=1.0,y=0,z=2,x=-5,c='#ffb878'):area((x,y-5,z+4),420*e,c,2.2,(0,y,z));area((-x,y+1,z+5),300*e,'#8ab0ff',2.2,(0,y,z))
def mkey(e=1.0,p=(0,30,18)):area((-22,p[1]-24,p[2]+16),30000*e,'#ffd0a0',9,p);area((24,p[1]-20,p[2]+8),20000*e,'#90a8ff',9,p)
def scatter(n,x0,x1,y0,y1,seed=1,keep=lambda x,y:True,face=None,s=1.0):
    r=random.Random(seed);O=[]
    for i in range(n*3):
        if len(O)>=n:break
        x,y=r.uniform(x0,x1),r.uniform(y0,y1)
        if keep(x,y):O.append(chair(r.randrange(8),(x,y,0),(r.uniform(-pi,pi) if face is None else face+r.uniform(-.35,.35)),s))
    return O
def stack(x,y,n,seed=1,s=1.0,z0=0):
    """a wobbly tower of chairs"""
    r=random.Random(seed);O=[]
    for i in range(n):O.append(chair(r.randrange(8),(x+r.uniform(-.07,.07),y+r.uniform(-.07,.07),z0+.485*i*s),r.uniform(-pi,pi),s,(r.uniform(-.06,.06),r.uniform(-.06,.06))))
    return O
def flapw(a=.55,b=0,f=1.1,ph=0):return lambda t:b+a*math.sin(2*pi*f*t+ph)
# ------------------------------------------------------------------ the town with too many chairs
def seats(near=0):
    r=random.Random(5);O=[]
    for j in range(30):
        for i in range(-7,8):
            x=i*.86+(.43 if j%2 else 0);y=j*1.02
            if abs(x)<.01 and j==0:continue
            if near and (abs(x)>4.2 or j>13):continue
            O.append(chair(r.randrange(8),(x+r.uniform(-.06,.06),y+r.uniform(-.07,.07),0),r.uniform(-.22,.22),1.0))
    return O
@shot(0)
def _():
    S=arena('dawn',bnt=1);daysun();seats();c=camera(34,2.4);p=milo8();chair(3,(0,0,0),0);A=Act(p,x=0,y=-.02,z=sitz(p)).K(-1,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,hp=.0).K(1.5,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,hy=.30,gx=.6).K(2.2,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,hy=.0).go();keyl(-2.0,-3.6,2.6,150,'#ffe4c0',1.4,(0,0,1.0))
    return show(c,[A],lambda t,u:(L3((.28,-2.55,1.15),(.0,-4.9,1.35),ss(u)**1.2)+hh(t,.7),L3((0,0,1.02),(0,.4,1.18),ss(u)),0),lambda t,u:p.blow(t,(.02,.03,0),1.4))
@shot(1)
def _():
    S=arena('dawn',bnt=1);daysun();seats();c=camera(22,0);p=milo8();chair(3,(0,0,0),0);A=Act(p,x=0,y=-.02,z=sitz(p)).K(-1,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35).go();r=random.Random(4)
    for q in(-1,1):
        for y in np.arange(-6,30,1.0):
            for k in range(3):chair(r.randrange(8),(q*(7.0+.8*k+r.uniform(-.2,.2)),y+r.uniform(-.4,.4),.40*r.random()*k),r.uniform(-pi,pi),1.1,(r.uniform(-.7,.7)*k*.5,r.uniform(-.7,.7)*k*.5))
        for k in range(5):stack(q*(5.6+.7*(k%2)),2+5.2*k,6+k%4,seed=k+(q>0)*9)
        for k in range(26):chair(r.randrange(8),(q*(9.0+3.0*r.random()),-4+34*r.random(),11.2+r.random()*1.6),r.uniform(-pi,pi),1.5,(r.uniform(-.3,.3),r.uniform(-.3,.3)))
    return show(c,[A],lambda t,u:(L3((0,-6.0,1.5),(0,-10.5,8.4),ss(u))+hh(t),L3((0,3,1.8),(0,9,3.0),ss(u)),0),lambda t,u:None)
@shot(2)
def _():
    S=classroom();c=camera(23,0);L_=[]
    for i,(mk,k,f,po) in enumerate(((milo8,(0,2),'dead4','rest'),(rex8,(1,3),'smug','rest'),(lambda:folk8(2),(2,0),'smile','rest'),(lambda:folk8(4),(4,2),'flat','rest'),(lambda:folk8(0),(5,4),'calm','rest'),(lambda:folk8(3),(3,1),'smile','rest'))):
        p=mk();x,y=S.seat[k];L_.append(Act(p,x=x,y=y-.02,z=sitz(p)).K(-1,po,f,**SIT,Lp=.75,Rp=.75,Le=.75,Re=.75,Lo=-.1,Ro=-.1).go(lambda t,q,i=i:dict(hy=.10*math.sin(t*1.7+i*2))))
    return show(c,L_,lambda t,u:(L3((2.7,-5.6,3.5),(1.2,-5.9,3.3),ss(u))+hh(t),L3((-.3,1.8,.35),(-.1,2.2,.5),ss(u)),.02))
@shot(3)
def _():
    S=classroom();c=camera(40,2.0);p=milo8();x,y=S.seat[(0,2)];A=Act(p,x=x,y=y-.02,z=sitz(p)).K(-1,'rest','dead4',**SIT,Lp=.9,Rp=.9,Le=.8,Re=.8,Lo=-.1,Ro=-.1,hy=.0).K(.40,'rest','dead4',**SIT,Lp=.9,Rp=.9,Le=.8,Re=.8,Lo=-.1,Ro=-.1,hy=-.55,gx=-1).K(1.0,'rest','dead4',**SIT,Lp=.9,Rp=.9,Le=.8,Re=.8,Lo=-.1,Ro=-.1,hy=.0).go();q=rex8();xx,yy=S.seat[(1,3)];B=Act(q,x=xx,y=yy,z=sitz(q)).K(-1,'fists','smug',**SIT).go();keyl(-1.6,-4.2,2.2,45,'#fff0d8',1.2,(0,-2.1,1))
    return show(c,[A,B],lambda t,u:(V((-.35+.25*u,-4.75+.2*u,1.25))+hh(t,.6),(.10,-2.0,1.02),0,2.7))
def bakery():
    S=type('S',(),{})();wall9('#d8a878',y=1.6,w=8,wains='#8a5a38');r=random.Random(3);w_=plankmat('#8a5a34','#4a2a14',w=.2,axis=0,gl=1)
    for k in range(7):
        z=.42+.46*k;box((5.0,.44,.05),(0,1.34,z),w_,None,bev=.01)
        for i in range(11):
            for j in range(2 if i%3 else 1):loaf(r.randrange(3),(-2.25+.45*i+r.uniform(-.04,.04),1.30+.06*j,z+.13+.17*j),r.uniform(-.35,.35),r.uniform(.92,1.08))
    keyl(-2.0,-3.0,2.6,190,'#ffd8b0',1.2,(0,0,1.3));light('POINT',(1.8,.2,2.7),40,'#ffb060',.3);return S
@shot(4)
def _():
    S=bakery();c=camera(30,2.8);p=baker8();table9(0,-.60,2.6,.8,.66,cl='#e8dcc4');r=random.Random(6);LF=[loaf(i%3,(0,0,-9),0,1.0) for i in range(34)];TG=[]
    for i in range(34):row=0 if i<18 else 1;n=(18,16)[row];j=i-(0,18)[row];TG.append((-1.15+(j+.5)*2.3/n if row==0 else (-1.0+.1*row)+(j+.5)*(2.0-.2*row)/n,-.62+.10*((j%2)*2-1)*(row<2),.80+.17*row,r.uniform(-.6,.6)))
    A=Act(p,y=.12,z=.26).K(-1,'hold','joy').go(lambda t,q:dict(Lp=1.0+.55*math.sin(t*17),Rp=1.0-.55*math.sin(t*17),Le=.9,Re=.9,hz=.02*abs(math.sin(t*17)),hr=.08*math.sin(t*8.5)))
    def ex(t,u):
        for i,(o,(x,y,z,a)) in enumerate(zip(LF,TG)):t0=.05+.055*i;q=seg(t,t0-.18,t0);e=t-t0;sd=1 if x>0 else -1;o.location=(x+(1-q)*sd*(1.9-abs(x)),y,z+1.1*(1-q)*q+(1-q)*.12);o.rotation_euler=(0,sd*(1-q)*2.4,a+(1-q)*2);o.hide_render=q<=0;s_=1+.18*spr(e,6,8);o.scale=(s_,s_,2-s_)
    return show(c,[A],lambda t,u:(L3((.35,-3.7,1.45),(-.05,-4.15,1.62),ss(u))+hh(t,.6),L3((0,0,1.30),(0,.2,1.46),ss(u)),0,4.1),ex)
@shot(5)
def _():
    S=bakery();c=camera(36,2.6);p=speak(baker8(),'B');r=random.Random(8);[loaf(r.randrange(3),((-1)**i*(.42+.75*r.random()),-.35-.55*r.random(),.10+.95*r.random()*r.random()**.5),r.uniform(-3,3),1.05) for i in range(90)];[loaf(r.randrange(3),(r.uniform(-1.4,1.4),-.55-.25*r.random(),.08+.62*r.random()),r.uniform(-3,3),1.05) for i in range(60)];fl=loaf(1,(0,0,0),0,1.0);td=1.02
    A=Act(p,y=.02).K(-1,'rest','smile').K(.35,'shrug','smile',hr=.10,bh=.6).K(.95,'shrug','calm',hr=.08).K(td+.02,'rest','calm',gy=1).go(lambda t,q:dict(hz=-.05*pulse(t,td,td+.22)))
    def ex(t,u):bpy.context.view_layer.update();top_=p.hc.matrix_world@V((0,0,p.H*.5+.47));e=t-td;z=top_.z+(6.0*(td-t) if e<0 else .10*abs(math.sin(min(e*10,2*pi)))*math.exp(-e*5));fl.location=(top_.x,top_.y,z);fl.rotation_euler=(0,.05*math.sin(e*20)*math.exp(-max(0,e)*4),.4)
    return show(c,[A],lambda t,u:(V((.1-.2*u,-4.1+.2*u,1.35))+hh(t,.6)+shake(t,td,.012,9),(0,0,1.38),0,3.9),ex)
GPK=dict(x=-.05,y=1.78,yaw=0)
@shot(6)
def _():
    S=kitchen();c=camera(29,2.6);o=oldman8();M_=[Mug(1.25) for _ in range(3)];X=(-.62,-.05,.52);T0=(.55,1.25,1.95);A=Act(o,**GPK).K(-1,'rest','smile',hp=.18)
    for i,a in enumerate(T0):q=X[i];A.K(a-.26,'rest','smile',Rp=1.25,Re=.75,Ro=.0,Rf=.8,hp=.10,side=.0).K(a-.02,'rest','smile',Rp=1.02,Re=.18,Ro=(.30,-.10,-.50)[i]*-1,Rf=.8,hp=.24,hy=(-.30,0,.30)[i]*1,lean=.10,side=(-.08,0,.08)[i])
    A.K(2.35,'rest','joy',hp=.10,hy=.25).go();keyl(-1.6,-1.4,2.4,70,'#ffd8a8',1.1,(0,1.4,1.1))
    def ex(t,u):
        S.t(t)
        for i,(m,a) in enumerate(zip(M_,T0)):
            q=seg(t,a-.26,a);P_=V((X[i],1.02+.0*i,.765));h=onhand(o,1,(0,-.05,-.12));m(L3(h,P_,ss(q)) if q<1 else P_,t,(0,.05*spr(t-a,5,7),(-.6,.0,.5)[i]),jig=math.exp(-max(0,t-a)*6)*(t>a));[setattr(x,'hide_render',t<a-.26) for x in m.g.children_recursive if x not in m.st]
        FX['pts']={}
    return show(c,[A],lambda t,u:(L3((-.5,-1.55,1.62),(.30,-1.35,1.52),ss(u))+hh(t,.5),L3((-.15,1.3,1.02),(.10,1.3,1.00),ss(u)),0,2.8),ex)
def trio(S,t=0,M_=None):
    M_=[Mug(1.25) for _ in range(3)];[m(P_,0,(0,0,a)) for m,P_,a in zip(M_,((-.66,1.10,.765),(-.05,1.34,.765),(.60,1.10,.765)),(-.5,.1,2.6))];return M_
def msit(p,**k):return Act(p,x=-1.20,y=1.10,z=sitz(p),yaw=pi/2,**k)
def gsit(o,**k):return Act(o,x=-.05,y=1.96,z=sitz(o),**k)
SITA=dict(**SIT,Lp=.85,Rp=.85,Le=.7,Re=.7,Lo=-.12,Ro=-.12)
@shot(7)
def _():
    S=kitchen();M_=trio(S);c=camera(27,2.8);p=milo8();o=oldman8();A=msit(p).K(-1,'rest','dead4',**SITA).K(.45,'rest','dead4',**SITA).K(.75,'rest','dead4',**SITA,hy=-.10,gx=.4).go();B=gsit(o).K(-1,'rest','smile',**SITA).K(.5,'rest','calm',**SITA,hy=.45,gx=.8).go();area((1.6,-.6,2.3),26,'#ffe0b0',.6,(1.0,1.1,.7))
    return show(c,[A,B],lambda t,u:(L3((.10,-2.7,1.55),(.55,-2.3,1.42),ss(u))+hh(t,.5),L3((-.15,1.3,.92),(.45,1.2,.86),ss(u)),0,3.8),lambda t,u:S.t(t))
@shot(8)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(30,3.0);r=random.Random(9);scatter(70,-6.5,6.5,1.2,22,3,lambda x,y:abs(x-.3)>.8 or y>4);[chair(r.randrange(8),(q*x,y,0),r.uniform(-3,3)) for q in(-1,1) for x,y in((1.7,-.6),(2.4,.6),(1.6,1.8),(2.7,-1.4))];stack(-2.6,3.0,7,3);stack(2.9,4.2,9,5);p=teacher8();q=folk8(4);hat=chair(1,(.95,-1.0,0),-1.9)
    A=Act(p,x=-.9,y=.2).K(-1,'wave','smile').go(lambda t,z:dict(x=-1.5+1.25*t,yaw=pi/2-.55,run=.55,ph=t*1.8,Rp=2.2+.2*math.sin(t*14),Re=.5,Ro=.3,hy=-.35,eyes=None) if 0 else dict(x=-1.35+.95*t,y=.1-.25*t,yaw=pi/2-.75,run=.50,ph=t*1.7));B=Act(q,x=2.0,y=3.0).K(-1,'rest','smile').go(lambda t,z:dict(x=1.8-.9*t,y=3.0,yaw=-pi/2+.5,run=.5,ph=t*1.7+.4));keyl(-2.0,-3.6,2.6,120,'#ffe4c0',1.4,(0,0,1.0))
    return show(c,[A,B],lambda t,u:(V((.3-.3*u,-4.6,1.25))+hh(t,.7),(.0,.6,1.15),0,4.6))
@shot(9)
def _():
    S=arena('dawn',bnt=1);daysun();c=camera(33,2.4);O=stack(0,0,5,7);z0=.485*5;chair(3,(0,0,z0),0);scatter(60,-6,6,3,24,4);p=milo8();g=empty();A=Act(p,x=0,y=-.02,z=z0+sitz(p)).K(-1,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35).K(.55,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,hr=.10).K(.85,'shrug','dead4',**SIT,Lo=.35,Ro=.35).K(1.15,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35).go(lambda t,q:dict(roll=.03*math.sin(t*4),Lk=1.5+.25*math.sin(t*5),Rk=1.5-.25*math.sin(t*5)));keyl(-2.0,-3.6,z0+2.0,140,'#ffe4c0',1.4,(0,0,z0+.8))
    return show(c,[A],lambda t,u:(V((.3-.2*u,-4.3+.4*u,2.4))+hh(t,.8),(0,0,2.75),.02),lambda t,u:p.blow(t,(.03,.03,0),1.8))
# ------------------------------------------------------------------ the other bed
@shot(10)
def _():
    S=bedroom2();c=camera(27,2.4);p=milo8();cl=clothespin(None,(0,0,0),1.25);A=Act(p,x=-.62,y=-.15,yaw=.5).K(-1,'rest','dead4',hp=.35,lean=.12).K(1.0,'rest','dead4',hp=.40,hy=.5,lean=.10).K(1.9,'rest','dead4',hp=.42,hy=.75,lean=.15,gx=.8).go();keyl(-1.6,-3.0,1.2,22,'#ffd0a0',.8,(.4,-.6,.2))
    def ex(t,u):
        q=1-(1-min(1,t/2.0))**1.7;x=-.45+1.62*q;y=-1.42+.52*q*q;h=0.30*abs(math.cos(min(t*7,pi*2.5)))*math.exp(-t*3.2);cl.location=(x,y,.052+h);cl.rotation_euler=(-t*0-7.5*q*2,.0,.6+1.2*q)
    return show(c,[A],lambda t,u:(L3((-.75,-2.75,.30),(.72,-2.62,.26),ss(u))+hh(t,.4),L3((-.25,-.9,.34),(1.12,-.2,.36),ss(u)),.0,1.7),ex)
@shot(11)
def _():
    S=bedroom2();c=camera(26,0);p=speak(milo8(),'M');A=Act(p,x=-.25,y=-.95,yaw=.10).K(-1,'rest','dead4',talk=1,hy=-.1,hp=.1).K(.30,'rest','dead4',talk=1,hy=.42,yaw=.30,gx=.9).K(1.0,'rest','dead4',talk=1,hy=.42,yaw=.32,gx=.9,bh=.5,hr=.12).go();keyl(.9,-3.4,2.0,46,'#ffd8a8',.9,(-.2,-.9,1.0))
    return show(c,[A],lambda t,u:(L3((.35,-4.7,1.45),(.55,-3.9,1.35),back(u,.5))+hh(t,.6),L3((.10,0,1.0),(.42,0,.96),ss(u)),0))
@shot(12)
def _():
    S=bedroom2(lampk=1.2,dz=.26);c=camera(24,0);p=milo8();[box((.99,.16,.03),(1.18,.95-.24*k,.528),plankmat('#8a5630','#3e2210',w=.4,axis=1),None,bev=.005) for k in range(9)];cl=clothespin(None,(.86,-.42,.05),1.1);cl.rotation_euler=(.3,0,.8);l=light('POINT',(1.18,-1.0,.40),5,'#ffce90',.06);l2=light('POINT',(1.02,-.35,.06),5,'#ffd8a0',.05);light('POINT',(1.6,-.2,.2),3,'#90b0ff',.1);sp=light('AREA',(.4,-2.2,.9),30,'#ffc890',.7,(1.15,-.7,.2))
    A=Act(p,x=1.18,y=-1.02,yaw=pi+.05,z=1.56).K(-1,'rest','dead4',Lp=.3,Rp=.3).K(1.1,'rest','dead4',Lp=.3,Rp=.3,gy=0).K(1.45,'rest','flat',Lp=.3,Rp=.3,gy=-1,bh=.5,eyes='dot').go(lambda t,q:dict(roll=pi,z=2.35-.78*back(seg(t,.10,.50),1.1),hr=.10*math.sin(t*2)))
    return show(c,[A],lambda t,u:(L3((1.18,.62,.24),(1.18,.36,.22),ss(u))+hh(t,.2),L3((1.18,-1.0,.27),(1.16,-1.0,.33),ss((t-1.3)/.6)),0),lambda t,u:p.blow(t,(0,0,.13),1.0))
@shot(13)
def _():
    S=carving();c=camera(42,2.4);l=light('POINT',(-1.6,-.45,.2),16,'#ffd8a0',.05);l2=light('AREA',(-1.0,-1.6,1.2),16,'#ffb070',.6,(0,0,0));mo=light('AREA',(1.6,-1.4,.6),9,'#80a0ff',.6,(0,0,0));D_=Snow(260,((-1.2,1.2),(-1.5,-.1),(-.9,.9)),2,.16,.8);tj=w('love')
    def ex(t,u):
        x=-.75+1.3*seg(t,.0,1.25) if t<tj-.25 else -.40+.75*ss((t-tj+.25)/.9);z=.20 if t<tj-.25 else .20-.42*ss((t-tj+.25)/.35);l.location=(x,-.42,z+.02);l.data.energy=13+1.2*math.sin(t*13);S.raw.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.05+.10*ss((t-tj)/.6);D_(t,vel=(.03,.0,-.05))
    return show(c,[],lambda t,u:(L3((-.12,-2.25,.12),(.06,-1.95,.0),ss((t-.9)/1.9))+hh(t,.35),L3((0,0,.10),(.02,0,.0),ss((t-.9)/1.9)),.015),ex)
@shot(14)
def _():
    S=kitchen();M_=trio(S);c=camera(34,2.4);p=speak(milo8(),'M');o=oldman8();A=msit(p).K(-1,'rest','dead4',**SITA,talk=1,hy=-.55).K(.95,'rest','dead4',**SITA,talk=1,hy=-.55,hr=.08).go();B=gsit(o).K(-1,'rest','calm',**{**SITA,'Rp':1.55,'Re':1.5,'Ro':-.15},hp=.12).K(1.35,'rest','calm',**{**SITA,'Rp':1.35,'Re':1.3,'Ro':-.15},hp=.02,hy=-.45).go();keyl(.8,-1.2,1.9,34,'#ffd8a8',.9,(-1.1,1.1,1.1))
    return show(c,[A,B],lambda t,u:(L3((.75,-1.75,1.42),(.50,-1.45,1.36),ss(u))+hh(t,.5),(-.72,1.25,1.06),0,2.9),lambda t,u:S.t(t))
class Tear:
    def __init__(s,p,q=1):s.p=p;s.q=q;m=pbr('tear13','#bfe6ff',.03,Coat_Weight=1,Emission_Color='#c8ecff',Emission_Strength=.8);s.o=nov(ball(.026,(0,0,0),m,p.hc,seg=18,scale=(.85,.6,1.25)));s.tr=nov(ball(1,(0,0,0),pbr('tearl','#d8f0ff',.05,Coat_Weight=1,Alpha=.45),p.hc,seg=14))
    def __call__(s,u):
        """0..1 on its way down the cheek"""
        p=s.p;x=s.q*(p.face.x+.058);z0=p.face.z*p.c.get('head',1.08)-.040;z=z0-.075*u;s.o.hide_render=u<=0;s.tr.hide_render=u<=.05;s.o.location=(x+.010*s.q*u,-p.D/2-.012,z);k=min(1,u*5+.2);s.o.scale=(k,k,k);s.tr.location=(x+.005*s.q*u,-p.D/2-.006,(z+z0)/2);s.tr.scale=(.0075,.005,max(.002,(z0-z)/2))
@shot(15)
def _():
    S=kitchen();M_=trio(S);c=camera(44,2.2);o=speak(oldman8(),'G');T_=Tear(o,1);A=gsit(o).K(-1,'rest','smile',**SITA,talk=1).K(.42,'rest','laugh',**SITA,talk=0,hp=-.10,mo=.5).K(1.05,'rest','smile',**SITA,talk=1,hp=.02).K(1.9,'rest','joy',**SITA,talk=1,hr=.10).go(lambda t,q:dict(hz=.012*abs(math.sin(t*22))*(.40<t<.98)));keyl(-1.0,-.6,2.0,34,'#ffd8a8',.8,(-.05,1.9,1.2))
    return show(c,[A],lambda t,u:(L3((-.42,-.62,1.36),(-.20,-.12,1.32),ss(u))+hh(t,.4),(-.05,1.9,1.20),0,2.1),lambda t,u:(S.t(t),T_(.75*seg(t,1.05,2.4)),o.blow(t,None,.8)))
@shot(16)
def _():
    S=kitchen();M_=trio(S);c=camera(42,2.0);p=speak(milo8(),'M');A=msit(p).K(-1,'rest','dead4',**SITA,talk=1,hy=-.42).K(.9,'rest','dead4',**SITA,talk=1,hy=-.42,hr=.10,ba=-.3).go();keyl(.7,-.8,1.8,30,'#ffd8a8',.8,(-1.1,1.1,1.1))
    return show(c,[A],lambda t,u:(L3((.10,-.75,1.22),(-.05,-.50,1.20),ss(u))+hh(t,.4),(-1.12,1.10,1.06),0,2.2-.25*ss(u)),lambda t,u:(S.t(t),p.blow(t,None,.8)))
@shot(17)
def _():
    S=kitchen();M_=trio(S);c=camera(42,2.0);o=speak(oldman8(),'G');T_=Tear(o,1);A=gsit(o).K(-1,'rest','smile',**SITA,talk=1).K(.45,'rest','calm',**SITA,talk=1,ms=.1).K(.62,'rest','worry',**{**SITA,'Lp':1.75,'Le':1.55,'Lo':-.08,'Lf':.25},talk=1,hp=.02).K(1.45,'rest','worry',**{**SITA,'Lp':1.35,'Le':1.35,'Lo':.02,'Lf':.05},talk=1,hp=.20,gy=-1,hy=.10).K(2.1,'rest','sad',**{**SITA,'Lp':1.35,'Le':1.35,'Lo':.02,'Lf':.05},hp=.22,gy=-1,hy=.55,gx=.8).go();keyl(-1.0,-.6,2.0,30,'#ffd0a0',.8,(-.05,1.9,1.2))
    return show(c,[A],lambda t,u:(L3((-.20,-.35,1.32),(.02,.10,1.28),ss(u))+hh(t,.35),(-.05,1.9,1.18),0,2.0),lambda t,u:(S.t(t),T_(.75+.25*seg(t,0,.6) if t<.75 else 0),o.blow(t,None,.8)))
@shot(18)
def _():
    S=bedroom2(lampk=.12);c=camera(33,2.4);p=speak(milo8(),'M');P_=Pillow(1.0);A=Act(p,x=-1.18,y=.92,z=.20).K(-1,'rest','dead4',talk=1,Ll=1.5,Rl=1.5,hy=0).K(1.0,'rest','dead4',talk=1,Ll=1.5,Rl=1.5,hy=.55,gx=.9).go();keyl(-.2,-2.0,2.2,60,'#a0b8ff',1.0,(-1.1,.8,1.0));light('POINT',(-1.6,-.6,1.2),7,'#ffc080',.2);qx=cloth8('#3f62b8','knit',2.2);n=40;u_=np.linspace(-1,1,n);X,Y=np.meshgrid(u_,np.linspace(0,1,n));qn=fbm(n,5,3,0,5)-.5;Z=.72+.16*np.exp(-(X/.42)**4)*(1-.3*Y)+qn*.09;Z=np.where(np.abs(X)>.80,.70-(np.abs(X)-.8)*1.6+qn*.05,Z);meshobj(np.stack([-1.18+np.sign(X)*np.minimum(np.abs(X)*.70,.57),.86-1.75*Y,Z],2).reshape(-1,3),gridfaces(n,n,closed=False,cap=False),qx,None)
    return show(c,[A],lambda t,u:(L3((-.55,-2.55,1.62),(-.62,-1.95,1.48),ss(u))+hh(t,.4),L3((-1.0,.8,1.06),(-1.05,.8,1.12),ss(u)),0,2.9),lambda t,u:(P_((-1.18,1.20,.98),(1,0,0),(0,-1,.35)),p.blow(t,None,.6)))
# ------------------------------------------------------------------ two moons
MP=(0,56,31)
@shot(19)
def _():
    S=arena('eve');c=camera(21,0);p=milo8();scatter(46,-6,6,3,26,6);MO=Moth(24);A=Act(p,x=-.35,y=-1.2,yaw=pi-.15).K(-1,'rest','dead4').K(1.5,'rest','dead4',hp=-.35).go();nkey(.55,-1.2,1);chair(0,(.55,-1.0,0),.9)
    def ex(t,u):MO(MP,t,-.05,rev=.0,lit=0,moon=3.4,open_=1.05,ripple=.15);[setattr(o,'hide_render',1) for o in MO.root.children_recursive if o.name.startswith(('mbody','fur','strands','antn','tube','ball','hair'))];p.blow(t,(.03,.02,0),1.2);FX['pts']={'a':tuple(MO.moonp(-1)),'b':tuple(MO.moonp(1))}
    return show(c,[A],lambda t,u:(L3((.45,-4.6,.62),(.30,-4.1,.72),ss(u))+hh(t,.6),L3((0,10,3.2),(0,20,12.6),ss((t-.25)/1.5)),0),ex)
@shot(20)
def _():
    S=arena('eve',lm=0);c=camera(21,0);MO=Moth(24);tb=w('blinked')-.05
    def ex(t,u):
        o=1.05
        for a,d in((tb,.26),(tb+.58,.20)):o=min(o,1.05*abs(1-2*seg(t,a,a+d)) if a<t<a+d else 1.05)
        r=.03+.10*ss((t-tb-.9)/.6);MO(MP,t,-.05,rev=r*.6,lit=r*2.0,moon=3.4,open_=o,ripple=.2);[setattr(x,'hide_render',1) for x in MO.root.children_recursive if x.name.startswith(('mbody','fur','strands','antn','tube','ball','hair'))];FX['pts']={'a':tuple(MO.moonp(-1)),'b':tuple(MO.moonp(1))}
    return show(c,[],lambda t,u:(V((0,2,8))+hh(t),L3((0,56,29),(0,56,31),ss(u)),0),ex)
@shot(21)
def _():
    S=arena('eve',lm=1);c=camera(20,0);p=milo8();scatter(40,-6,6,3,26,6);MO=Moth(24);mkey(.9,(0,50,34));A=Act(p,x=-.5,y=-1.0,yaw=pi-.1).K(-1,'rest','dead4',hp=-.35).go();nkey(.5,-1.2,1);D_=Dust(1700,((-13,13),(-2,34),(0,30)),3,3.4,5)
    def fl(t):return -.62+.72*back(seg(t,.55,1.35),1.4)+.30*math.sin(2*pi*.75*(t-1.2))*(t>1.35)*min(1,(t-1.35)*2)
    def ex(t,u):
        k=ss(seg(t,.0,1.1));MO((0,55-12*ss((t-.7)/2.2),30+15*back(seg(t,.35,1.6),.6)+.9*math.sin(t*2)),t,fl,rev=.06+.42*k,lit=.2+.8*k,moon=3.0,open_=1.05,hp=.30);D_(t,vel=(.3,-1.0,-3.4));D_.o.hide_render=t<.55;p.blow(t,(.02,-.10*(t>1.0),.02),2.2);FX['pts']={'m':tuple(MO.P((0,0,.1)))};FX['dz']=t
    return show(c,[A],lambda t,u:(L3((.5,-4.4,.62),(.2,-5.4,.80),ss(u))+hh(t)+shk3(t,.012)*(t>1.0),L3((0,20,12.0),(0,20,18.5),ss((t-.3)/1.3)),-.02),ex)
@shot(22)
def _():
    S=arena('eve');c=camera(34,2.8);p=rex8();scatter(40,-6,6,3.2,24,7);tw=w('always',1)-.05;C=[chair(i,(0,0,0),0,1.0) for i in(1,2,3)];A=Act(p,x=.05,y=0,yaw=.0).K(-1,'up','grin',Le=.1,Re=.1,Lf=1,Rf=1).go(lambda t,q:(lambda s_:dict(Lp=2.75,Rp=2.75,Lo=.30,Ro=.30,Le=1.15*(1-s_),Re=1.15*(1-s_),hz=-.05*(1-s_),hp=-.05,mo=.5*(1-s_)))(.5+.5*math.sin(t*9.5)));nkey(1.0,0,1.3,-4)
    def ex(t,u):
        a,b=onhand(p,0,(0,0,-.09)),onhand(p,1,(0,0,-.09));m=(a+b)/2
        for i,o in enumerate(C):o.location=m+V((0,.05,.02+.50*i));o.rotation_euler=(0,.04*math.sin(t*9.5+i),(.2,-.5,2.7)[i]);o.scale=(1.25,)*3
        p.blow(t,(0,.02,.02),1.4);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((-.7,-5.0,1.15),(.35,-4.6,1.0),ss(u))+hh(t),L3((0,0,1.75),(0,0,1.72),ss(u)),.02),ex)
@shot(23)
def _():
    S=arena('eve');c=camera(40,2.2);p=speak(milo8(),'M');scatter(30,-6,6,2.4,24,8);A=Act(p,x=0,y=0,yaw=.1).K(-1,'rest','dead4',talk=1,hy=.15).K(.75,'rest','dead4',talk=1,hy=.10,hp=-.03,lean=.05).go();nkey(.75,0,1.0,-3);l=light('POINT',(1.6,-1.6,3.0),22,'#ffd070',.5);D_=Dust(240,((-2.5,2.5),(-1.8,5),(0,3)),5,.75,6)
    return show(c,[A],lambda t,u:(L3((.12,-2.9,1.05),(.05,-2.25,1.06),ss(u))+hh(t,.6),(0,0,1.06),0,2.7-.6*ss(u)),lambda t,u:(D_(t,vel=(.15,-.1,-.5)),p.blow(t,(.05,.03,.02),1.5)))
@shot(24)
def _():
    S=arena('eve');c=camera(27,0);p=speak(rex8(),'R');scatter(40,-6,6,3.2,24,7);MO=Moth(24);mkey(.8,(0,40,26));nkey(1.0,0,1.3,-4);tr=w("i'm",1)
    A=Act(p,x=.1,y=0).K(-1,'hips','smug',talk=1,hy=.2).K(.25,'point','smug',talk=1,Rp=1.75,Re=1.85,Ro=-.3,hr=.10).K(1.25,'hips','laugh',talk=0,hp=-.18,mo=.9).K(1.85,'hips','grin',talk=1,hp=.0).K(tr+.10,'up','grin',talk=1,Lp=1.9,Rp=1.9,Lo=.95,Ro=.95,Le=1.75,Re=1.75,Lf=1,Rf=1,lean=-.10).go(lambda t,q:dict(hz=.018*abs(math.sin(t*24))*(1.2<t<1.8)))
    def ex(t,u):MO((1.5,38-7*u,20+4*back(u,.4)),t,flapw(.38,-.05,.8),rev=.30+.15*u,moon=2.6,hp=.35,hy=-.05);p.blow(t,(0,.02+.05*u,.02),1.5);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((-.35,-4.4,.80),(.10,-3.9,.62),ss(u))+hh(t),L3((0,0,1.55),(0,0,1.95),ss(u)),.02),ex)
@shot(25)
def _():
    skyeve(1.0,'eve');W_=Window();c=camera(36,2.6);p=speak(baker8(),'B');A=Act(p,x=0,y=.62).K(-1,'rest','shock',talk=1).K(.12,'rest','yell',talk=1,Lp=1.35,Rp=1.35,Le=.35,Re=.35,Lo=.0,Ro=.0,lean=.35,Lf=.1,Rf=.1).K(.80,'point','yell',talk=1,Rp=1.7,Re=.1,Ro=-.1,Rf=.1,lean=.42).go(lambda t,q:dict(y=.62-.30*back(seg(t,0,.22),1),z=.55));keyl(-1.8,-3.2,2.6,120,'#ffd8a8',1.1,(0,0,1.6));area((2.4,-2.4,3.0),70,'#90a8ff',1.2,(0,0,1.6))
    return show(c,[A],lambda t,u:(V((.55-.2*u,-3.7+.2*u,1.45))+hh(t,.8)+shake(t,.10,.03,6),(0,0,1.80),.03,3.6),lambda t,u:W_(back(seg(t,-.02,.20),1.1)))
@shot(26)
def _():
    S=arena('eve');c=camera(27,0);p=speak(rex8(),'R');scatter(36,-6,6,3.2,24,7);ch=chair(1,(.95,.55,0),-.5,1.2);MO=Moth(24);mkey(.8,(0,32,24));nkey(1.0,0,1.3,-4);T0=w('forget',2)-.03;GO=Gone(p,12000);D_=Dust(1500,((-4.5,4.5),(-2.5,12),(0,9)),5,1.2,6);LL=light('POINT',(0,-1.0,1.8),0,'#ffc040',.5)
    A=Act(p,x=-.05,y=0).K(-1,'hips','grin',talk=1,hp=-.08).K(.30,'up','laugh',talk=1,eyes='happy',Lp=1.5,Rp=1.5,Lo=1.15,Ro=1.15,Le=.2,Re=.2,lean=-.14,hp=-.18).K(1.2,'up','grin',talk=1,Lp=1.5,Rp=1.5,Lo=1.2,Ro=1.2,Le=.2,Re=.2,lean=-.10,hp=-.05).K(T0-.10,'up','shock',talk=1,Lp=1.5,Rp=1.5,Lo=1.1,Ro=1.1,Le=.3,Re=.3,lean=.0,hp=.10,gy=-1).go(lambda t,q:{} if t<T0 else dict(blink=0))
    def ex(t,u):
        MO((.5,38,21+1.2*math.sin(t*2)),t,flapw(.50,.05,.9),rev=.5,moon=2.6,hp=.55);D_(t,d=(.4*t,-.8*t,-3.0*t+8.0*max(0,.9-t)),vel=(.2,-.3,-2.4));LL.data.energy=70*pulse(t,T0-.25,T0+.7);GO(t-T0);FX['pts']={'m':(0,-.1,1.2)}
        if t<T0:p.blow(t,(0,.05,-.02),1.6)
    return show(c,[A],lambda t,u:(L3((.15,-4.0,.75),(-.15,-4.7,.95),ss(u))+hh(t),L3((0,0,1.70),(0,0,1.50),ss(u)),-.02),ex)
@shot(27)
def _():
    skyeve(1.0,'eve');W_=Window();c=camera(38,2.6);p=speak(baker8(),'B');D_=Dust(300,((-2,2),(-2.6,-.2),(0,4)),5,.6,6);A=Act(p,x=0,y=.42,z=.55).K(-1,'point','yell',Rp=1.7,Re=.1,Ro=-.1,Rf=.1,lean=.30,mo=.3).K(.22,'rest','flat',talk=1,Rp=1.0,Re=.8,lean=.15,bh=.4,hr=.0).K(.60,'shrug','calm',talk=1,hr=.16,lean=.10,bh=.4).K(1.35,'rest','smile',talk=1,hr=.05).go();keyl(-1.8,-3.2,2.6,120,'#ffd8a8',1.1,(0,0,1.6));area((2.4,-2.4,3.0),70,'#90a8ff',1.2,(0,0,1.6))
    return show(c,[A],lambda t,u:(V((.25-.15*u,-3.5+.25*u,1.55))+hh(t,.5),(0,0,1.80),0,3.4),lambda t,u:(W_(1),D_(t,vel=(.1,0,-.8))))
@shot(28)
def _():
    S=arena('eve');c=camera(36,2.2);p=speak(milo8(),'M');scatter(24,-6,6,3.4,24,8);chair(1,(.78,1.9,0),-.3,1.2);D_=Dust(900,((-3,3),(-1.8,8),(0,4.5)),5,.8,6);A=Act(p,x=-.18,y=0,yaw=.0).K(-1,'rest','dead4',talk=1,hy=-.55,hp=.05).K(.30,'rest','dead4',talk=1,hy=-.55,hp=.05).K(.62,'rest','dead4',talk=1,hy=.0,ba=.4).go();nkey(.75,0,1.0,-3);light('POINT',(1.2,1.0,2.6),40,'#ffc850',.4)
    return show(c,[A],lambda t,u:(L3((.30,-2.7,1.08),(.12,-2.35,1.08),ss(u))+hh(t,.6),(.10,0,1.05),0,2.6),lambda t,u:(D_(t,vel=(.15,-.1,-.75)),p.blow(t,(.05,.03,.02),1.5)))
@shot(29)
def _():
    S=arena('eve',bnt=1);c=camera(20,0);MO=Moth(24);mkey(1.1,(0,20,34));D_=Dust(3400,((-20,20),(-26,34),(0,30)),9,4.2,6);scatter(60,-6,6,-20,24,6)
    def ex(t,u):MO((0,30-8*u,30),t,flapw(.55,.10,.95,.6),pitch=-.45,rev=.55,moon=3.0,hp=.35);D_(t,vel=(.6,-1.2,-4.6));FX['pts']={}
    return show(c,[],lambda t,u:(L3((3.6,-31,13.5),(1.6,-32,11.0),ss(u))+hh(t,2),L3((0,14,17.5),(0,14,19.5),ss(u)),.04),ex)
@shot(30)
def _():
    S=arena('eve');c=camera(50,1.8);p=milo8();scatter(16,-6,6,4,24,8);A=Act(p,x=0,y=0,yaw=.12).K(-1,'rest','dead4',Lp=.75,Le=1.25,Lo=-.05,Rp=.1).go();nkey(.9,0,1.0,-3);area((-1.6,-2.2,1.6),36,'#ffd090',.6,(0,0,.8));n=520;g=np.random.default_rng(4);G_=Glit(n,7);r1=g.random((n,3));bpy.context.view_layer.update()
    def ex(t,u):
        # flakes come down, touch the wool and slide off sideways
        ph=(t*.85*(.8+.4*r1[:,1])+r1[:,0])%1.0;x0=(r1[:,2]-.5)*1.5;z=1.75-1.45*ph;on=(np.abs(x0)<.30);hit=.56+.30*r1[:,1]**.8;q=np.clip((ph-hit)/(1-hit),0,1);x=x0+np.where(on,np.sign(x0+1e-3)*q**.8*.42,0);y=np.where(on,-.205-.10*np.sin(np.pi*q)-.02,-.55+1.3*r1[:,1]);z=np.where(on&(ph>hit),1.75-1.45*hit+.05*np.sin(q*pi)-.50*q**2,z);G_(np.stack([x,y,z],1),.0042*(.6+.9*r1[:,1])*np.clip((1-ph)*6,0,1)*np.clip(ph*8,0,1))
        p.blow(t,(.05,.03,.02),1.3)
    return show(c,[A],lambda t,u:(L3((.30,-1.62,.98),(-.12,-1.42,.86),ss(u))+hh(t,.35),L3((0,0,.86),(0,0,.80),ss(u)),0,1.35),ex)
@shot(31)
def _():
    S=arena('eve');c=camera(39,2.2);p=speak(milo8(),'M');scatter(20,-6,6,3.4,24,8);D_=Dust(700,((-3,3),(-1.6,8),(0,4.5)),6,.8,6);A=Act(p,x=0,y=0,yaw=-.05).K(-1,'rest','dead4',talk=1,Lp=1.05,Le=1.15,Lo=-.10,Lf=.2,hp=.28,hy=-.25,gy=-.6).K(.85,'rest','flat',talk=1,Lp=1.05,Le=1.15,Lo=-.10,Lf=.2,Rp=1.0,Re=1.35,Ro=-.35,Rf=.8,hp=.24,hy=-.22,gy=-.6,bh=.4).K(1.72,'rest','flat',talk=1,Lp=.95,Le=1.1,Lo=-.10,Lf=.2,Rp=.9,Re=1.25,Ro=-.30,Rf=.8,hp=-.20,hy=.0,gy=1).go();nkey(.75,0,1.0,-3);area((-1.2,-1.9,1.9),24,'#ffd090',.6,(0,0,1.0))
    return show(c,[A],lambda t,u:(L3((.10,-2.6,1.02),(.0,-2.2,1.04),ss(u))+hh(t,.5),(0,0,1.00),0,2.4),lambda t,u:(D_(t,vel=(.15,-.1,-.75)),p.blow(t,(.05,.03,.02),1.5)))
# ------------------------------------------------------------------ the fight
@shot(32)
def _():
    S=arena('eve');c=camera(21,0);p=milo8();scatter(44,-6,6,2.6,26,6);MO=Moth(22);mkey(1.0,(0,28,20));nkey(.6,-1.2,1);A=Act(p,x=-.45,y=-1.2,yaw=pi-.12).K(-1,'rest','dead4',hp=-.25).K(.45,'point','dead4',Rp=1.75,Re=.05,Ro=-.05,hp=-.28).go();D_=Dust(1200,((-9,9),(-3,24),(0,18)),4,2.0,5)
    def ex(t,u):MO((0,34-3*ss(u),18.5+.7*math.sin(t*2.2)),t,flapw(.30,.10,.7),rev=.45,moon=2.8,hp=.62,hy=.06*math.sin(t*2));D_(t,vel=(.2,-1.2,-2.0));p.blow(t,(.02,-.06,.02),1.8);FX['pts']={'m':tuple(MO.P((0,-.1,.2)))}
    return show(c,[A],lambda t,u:(L3((.55,-4.7,.55),(.40,-4.0,.60),ss(u))+hh(t),L3((0,14,8.4),(0,14,8.9),ss(u)),-.02),ex)
class Storm:
    """chairs that the wind picks up"""
    def __init__(s,n=46,seed=2,R0=(2.2,11),y0=10,z=(1,20),sc_=1.25):
        r=random.Random(seed);s.O=[(chair(r.randrange(8),(0,0,0),0,sc_),r.uniform(0,6.28),r.uniform(*R0),r.uniform(*z),r.uniform(.7,1.3),V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1))),r.uniform(0,.55)) for _ in range(n)];s.y0=y0
    def __call__(s,t,lift=1.0,om=1.5,skip=0):
        for i,(o,a,R_,z,v,ax,dl) in enumerate(s.O):
            q=lift(t-dl) if callable(lift) else lift;q=max(0,q);b=a+om*v*t*(q>0);x=math.cos(b)*R_;y=s.y0+math.sin(b)*R_*.8;zz=z*min(1.4,q)+.4*math.sin(t*3+a)*min(1,q);o.location=(x,y,max(0,zz));o.rotation_euler=(ax.x*2.6*v*q*(1+t),ax.y*2.6*v*q*(1+t),a+ax.z*2*t*min(1,q))
@shot(33)
def _():
    S=arena('storm');c=camera(20,0);p=milo8();MO=Moth(22);mkey(1.0,(0,28,20));nkey(.6,-1.2,1);ST=Storm(70,2,(1.8,8.0),5,(1.2,15),1.45);D_=Dust(1300,((-9,9),(-6,24),(0,18)),4,1.7,5);A=Act(p,x=-.35,y=-1.0,yaw=pi-.12).K(-1,'rest','dead4',hp=-.2).K(.55,'fists','dead4',lean=.30,hp=-.35,Lf=1,Rf=1,Ll=.35,Rl=-.30).go(lambda t,q:dict(x=-.35+.02*math.sin(t*40)*(t>.5)));tf=.42
    def fl(t):return (-.75*ss(t/tf) if t<tf else -.75+1.75*back(seg(t,tf,tf+.26),1.0)) if t<tf+.40 else (.45+.55*math.cos(2*pi*1.5*(t-tf-.40))*math.exp(-(t-tf-.4)*.35) if t<9 else 0)
    def ex(t,u):MO((0,31,18.0-1.6*pulse(t,tf-.1,tf+.6)),t,fl,rev=.55,moon=3.0,hp=.55);ST(t,lambda x:.95*ss((x-tf-.05)/.8)+.25*max(0,x-1.0),1.9);D_(t,d=(0,-1.0*t-13*max(0,t-tf),-.5*t+1.5*max(0,t-tf)),vel=(0,-13 if t>tf else -1,.5));p.blow(t,(.0,-.22*(t>tf+.05),.03),3.5);FX['pts']={'m':tuple(MO.P((0,-.1,.0))),'gr':(0,6,0)};FX['th']=tf+.12;FX['speed']=int(t>tf)
    return show(c,[A],lambda t,u:(L3((.75,-4.9,.55),(.2,-5.6,1.0),ss(u))+hh(t)+shake(t,tf+.14,.20,2.2),L3((0,14,8.2),(0,12,8.8),ss(u)),-.03+.05*u),ex)
@shot(34)
def _():
    S=arena('storm');c=camera(37,2.4);p=speak(milo8(),'M');ST=Storm(46,5,(2.6,8.5),7,(.6,8.5));tc=w('chairs',1)-.02;A=Act(p,x=0,y=0,yaw=.05).K(-1,'rest','dead4',talk=1,gy=1,hp=-.14).K(.62,'rest','dead4',talk=1,gx=1,hy=.18,hp=-.12).K(tc-.10,'rest','cool',talk=1,hp=.02).K(tc+.45,'rest','cool',hp=.02).go();nkey(.85,0,1.0,-3);D_=Dust(500,((-3,3),(-1.8,8),(0,4.5)),6,.75,6)
    def ex(t,u):ST(t+1.2,1.0,1.6);D_(t,vel=(4.2,-.6,.4));p.blow(t,(.17+.04*math.sin(t*13),.03,.03),3.2);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((.10,-2.75,1.02),(.0,-2.30,1.03),ss(u))+hh(t,1.0)+shk3(t,.006),(0,0,1.12),.02,2.5),ex)
@shot(35)
def _():
    S=arena('storm',lm=1);c=camera(25,2.2);p=milo8();TH=1.02;ST=Storm(40,6,(3.0,9),6,(1.0,11));l=light('POINT',(0,-1.0,1.5),0,'#c8ecff',.4);l2=light('POINT',(0,1.2,1.0),0,'#9ae4ff',.4);sp=Splash(170,4,(.02,.06),'#ffffff');keyl(-2.8,-3.9,2.4,60,'#ffc890',1.2,(0,-.4,1.2));area((3,2,3),110,'#8ab0ff',1.2,(0,-.4,1.2));D_=Dust(900,((-5,5),(-4,8),(0,7)),6,1.0,6)
    A=Act(p,y=-.4).K(-1,'rest','cool',Lf=.4,Rf=.4).K(.45,'rest','peace',hp=.04,Lf=.6,Rf=.6).K(TH-.25,'fists','peace',Rf=1,Lf=1,hp=.12,lean=.04).K(TH-.02,'fists','angry',Rf=1,Lf=1,hp=.03,lean=.06,Ls=.10).go(lambda t,q:dict(z=.12*ss((t-TH)/.8)))
    def ex(t,u):
        e=t-TH;on=e>=0;a=ss((t-TH+.9)/.85)*.30;p.pw=1 if on else a;p.blow(t,(.02*math.sin(t*7),.02,(.10+.03*math.sin(t*11)) if on else .01),3 if on else 1.0*(1-.8*ss(t/TH)));k=1.2+min(t,TH)*.9*(1-.55*min(1,t/TH))+max(0,e)*2.2;ST(k,1.0+.5*back(seg(e,0,.5),1)*(e>0),1.4)
        if e<0:D_(0,d=(1.0*t*(1-t/(2*TH)),.2*t,-.4*t*(1-t/(2*TH))))
        else:D_(0,d=(.5,.2+9*(1-math.exp(-2.0*e)),-.2+6*(1-math.exp(-2.0*e))),vel=(0,9*math.exp(-2*e)*2,6*math.exp(-2*e)*2+.5))
        l.data.energy=(20+170*math.exp(-e*7)) if on else 14*a;l2.data.energy=(110+420*math.exp(-e*4)) if on else 0;sp(e,(0,-.4,.1),3.0,5.0,3.0,.5);FX['aura']=[(p,1.0 if on else a*.5)];FX['pts']={'hit':(0,-.4,.9),'m':(0,-.85,1.15)};FX['th']=TH
    def cm(t,u):
        if t<TH:q=t/TH;return(V((-.05,-3.85+.5*q,1.12))+hh(t,.5),(0,-.4,1.12),0,3.3-.4*q)
        e=t-TH;k=back(e/.55,.8);return(V((-.5*k,-3.4-1.25*k+.5*ss((e-.5)/1.3),1.12-.70*k))+shake(t,TH,.12,3)+hh(t),(0,-.4,1.12+.36*k),.04*k,2.9+1.6*k)
    return show(c,[A],cm,ex)
RUNP=dict(Rp=-.7,Re=.4,Ro=.5,Rf=1,Lp=-.9,Le=.3,Lo=.35,Lf=1)
@shot(36)
def _():
    S=arena('storm',lm=1);c=camera(22,0);p=milo8();ST=[0,.32,.62,.90,1.18,1.46,1.76,2.20];SP=[V((-.4,-14,.9)),V((1.3,-11.4,2.9)),V((-1.2,-9.0,4.9)),V((1.4,-6.6,6.9)),V((-1.3,-4.3,9.0)),V((1.1,-2.0,11.2)),V((-.6,.4,13.6)),V((.2,3.0,16.6))];CH=[chair(i%8,(0,0,0),0,1.35) for i in range(7)];SM=Storm(40,9,(4.2,12),-6,(1,20));l=light('POINT',(0,0,0),160,'#c8ecff',.4);D_=Dust(900,((-9,9),(-20,10),(0,20)),4,1.5,6);nkey(.6,-12,3);area((-9,6,18),5200,'#ffd0a0',5,(0,-5,8));area((9,4,14),3600,'#90a8ff',5,(0,-5,8))
    def at(t):
        t=max(0,min(2.199,t));i=next(k for k in range(7) if t<ST[k+1]);u=(t-ST[i])/(ST[i+1]-ST[i]);return SP[i].lerp(SP[i+1],u)+V((0,0,1.05*4*u*(1-u)*.9))
    A=Act(p,yaw=pi).K(-1,'rest','angry',**RUNP,lean=.35,Ll=1.2,Rl=-.5,Lk=1.4,Rk=.6)
    for i,a in enumerate(ST[1:-1]):A.K(a-.02,'rest','angry',**RUNP,lean=.40,Ll=.4,Rl=.5,Lk=1.3,Rk=1.3).K(a+.13,'rest','angry',**RUNP,lean=.30,**(dict(Ll=1.3,Rl=-.6,Lk=1.4,Rk=.5) if i%2 else dict(Rl=1.3,Ll=-.6,Rk=1.4,Lk=.5)))
    A.go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,yaw=pi+.14*math.sin(t*9)))(at(t)))
    def ex(t,u):
        P0=at(t);SM(t+1.0,1.0,1.2)
        for j,o in enumerate(CH):
            h=SP[j];a=ST[j];e=t-a;o.location=h+V((.10*math.sin(t*3+j),.10*math.sin(t*2+j*2),-.66-.35*pulse(t,a,a+.2)))+V(((-1)**j*1.5,-3.0,-9))*(max(0,e-.05)**2)+V(((-1)**j*-6*max(0,a-t)**2,0,1.6*max(0,a-t)));o.rotation_euler=(.10*math.sin(t*4+j)+3.0*max(0,e-.05),.12*math.sin(t*5+j*2)+2.2*max(0,e-.05)*(-1)**j,j*1.3+t*.8);o.hide_render=(o.location-sc.camera.location).length<2.9
        p.pw=1;l.location=P0+V((1.4,1.4,1.6));p.blow(t,(0,.14,-.04),3);D_(t,vel=(0,-9,1));FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(P0+V((0,0,.7)))};FX['speed']=1
    def cm(t,u):P=at(t);Q_=SP[0].lerp(SP[7],min(1,t/2.2));P=Q_.lerp(P,.45);return(P+L3((-2.5,4.1,1.3),(2.3,4.4,1.9),ss(u))+hh(t,2),P+L3((.0,-1.5,.9),(0,-1.0,.7),u),.08-.14*u)
    return show(c,[A],cm,ex)
@shot(37)
def _():
    S=arena('storm',lm=0);c=camera(20,0);p=milo8();MO=Moth(22);mkey(1.0,(0,22,20));tw=.72;SM=Storm(46,11,(3.4,12),8,(4,24));C=chair(4,(0,0,0),0,1.35);RB=Rubble(46,3,(.05,.42),plankmat('#a8683a','#5e3418',key='rb',w=.2,axis=0));l=light('POINT',(0,0,0),150,'#c8ecff',.4);D_=Dust(900,((-11,11),(-6,20),(4,28)),4,2.0,6)
    def at(t):e=t-tw;return V((1.2-1.6*ss(t/.6) if t<tw else -.4-2.4*ss(e/.5)-.6*e,6.0+1.5*t,16.0+1.2*math.sin(min(1,t/tw)*pi) if t<tw else 16.0+4.2*math.sin(min(1,e/1.1)*pi*.55)+.3*e))
    A=Act(p,yaw=pi).K(-1,'rest','angry',**RUNP,lean=.3,Ll=1.2,Rl=-.5,Lk=1.4,Rk=.6).K(tw-.12,'fists','angry',lean=.55,Ll=1.3,Rl=1.3,Lk=1.9,Rk=1.9,Lf=1,Rf=1).K(tw+.10,'fists','angry',lean=.9,Ll=1.9,Rl=1.9,Lk=2.1,Rk=2.1,Lf=1,Rf=1).K(tw+.75,'rest','angry',lean=.1,Lp=1.2,Rp=1.2,Lo=.8,Ro=.8,Ll=.6,Rl=-.3,Lk=1.0,Rk=.6,Lf=.3,Rf=.3).go(lambda t,q:(lambda P,e:dict(x=P.x,y=P.y,z=P.z,yaw=pi-.4,pitch=6.283*ss(e/.70)))(at(t),t-tw))
    def fl(t):e=t-tw;return -.75*ss(t/(tw-.18)) if t<tw-.18 else -.75+2.35*back(seg(t,tw-.18,tw+.12),.6)-.35*ss((t-tw-.35)/.7)
    def ex(t,u):
        e=t-tw;P0=at(t);MO((4.2,27,17.0-4.5*ss((t-tw)/.7)),t,fl,yaw=.10,rev=.6,moon=2.3,hp=.40,roll=-.10+.24*ss((t-.45)/.3));C.location=(-.4,7.1,14.6) if e<0 else(0,0,-99);C.rotation_euler=(.3*t,.2,t);RB(float(e),(-.4,7.1,15),7,3.5,9,.03,(-3,-4,0));SM(t+2,1.0,1.5);p.pw=1;l.location=P0+V((1.4,-1.6,1.6));p.blow(t,(0,-.12,-.05),3);D_(t,vel=(-7 if e>0 else -1,-4,1));FX['aura']=[(p,1.0)];FX['pts']={'hit':(-.4,7.1,15.4),'m':tuple(P0)};FX['th']=tw;FX['speed']=1
    def cm(t,u):P=at(t);G_=V((-.3-1.2*u,7,16.3+2.2*u));P=P*.88+G_*.12;return(P+V((-1.5+1.0*u,-4.6,-.6))+hh(t,1.5)+shake(t,tw,.30,3),P+L3((.75,2,1.0),(.45,2,.75),ss(u)),.05-.09*u)
    return show(c,[A],cm,ex)
@shot(38)
def _():
    S=arena('storm',lm=0);c=camera(33,0);p=milo8();MO=Moth(22);C=chair(1,(0,0,0),0,1.35);SM=Storm(26,12,(4.0,11),16,(16,34));l=light('POINT',(0,0,0),150,'#c8ecff',.4);area((-8,2,22),4200,'#ffd0a0',4,(0,16,25));D_=Dust(700,((-9,9),(6,24),(15,36)),4,1.8,6)
    at=lambda t:V((.5-.5*u_(t),15.0,21.6+4.4*(1-(1-u_(t))**2)));u_=lambda t:min(1,t/1.6)
    A=Act(p,yaw=.0).K(-1,'up','angry',Lp=2.2,Rp=2.2,Le=.3,Re=.3,Lo=.15,Ro=.15,Lf=1,Rf=1,lean=-.05,Ll=.6,Rl=-.3,Lk=1.2,Rk=.6).K(.75,'up','angry',Lp=2.95,Rp=2.95,Le=.55,Re=.55,Lo=.20,Ro=.20,Lf=1,Rf=1,lean=-.32,hp=.15,Ll=.9,Rl=-.1,Lk=1.7,Rk=1.2).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,yaw=pi-.55))(at(t)))
    def ex(t,u):
        a,b=onhand(p,0,(0,0,-.09)),onhand(p,1,(0,0,-.09));m=(a+b)/2;C.location=m+V((0,-.02,.10));C.rotation_euler=(-.55,.05*math.sin(t*6),pi-.55);P0=at(t);MO((-13.0,28,28.2+3.2*ss(u)),t,flapw(.16,-.12,.6),rev=.42,moon=3.6,hp=.2);SM(t*.7,1.0,.8);p.pw=1;l.location=P0+V((-1.6,-1.8,1.0));p.blow(t,(0,.02,-.12+.10*u),3);D_(t*.6,vel=(-.4,-.8,-1.2));FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(P0+V((0,0,.8))),'mo':tuple(MO.moonp(1))}
    return show(c,[A],lambda t,u:(L3((1.0,8.6,20.9),(.5,9.4,23.3),ss(u))+hh(t,1.0),L3((.30,16,23.2),(.1,16,26.9),ss(u)),-.03),ex)
@shot(39)
def _():
    S=arena('storm',lm=0);c=camera(22,0);p=milo8();MO=Moth(22);tc=.34;C=chair(1,(0,0,0),0,1.6);RB=[Rubble(44,40+i,(.03,.24),plankmat('#c8503c','#7a2418',key='rbr',w=.2,axis=0)) for i in range(2)];l=light('POINT',(0,0,0),170,'#c8ecff',.4);sk=light('POINT',(0,21,24),0,'#ffe8c0',.6);area((-14,6,34),12000,'#ffd0a0',6,(0,24,24));area((12,8,28),8000,'#90a8ff',6,(0,24,24));SP_=Dust(900,((-9,9),(12,28),(15,34)),4,1.8,6);G_=Glit(2000,6);g=np.random.default_rng(2);dv=g.normal(size=(2000,3));dv/=np.linalg.norm(dv,axis=1)[:,None];sv=g.uniform(.2,1,2000)
    H0=V((0,22.2,26.0))
    def at(t):e=t-tc;return L3((1.7,18.2,29.0),(.45,20.8,26.3),ss(t/tc)**.8) if e<0 else V((.45+.5*e,20.8-1.6*e,26.3+1.5*e-2.0*e*e))
    A=Act(p).K(-1,'up','yell',Lp=3.0,Rp=3.0,Le=.55,Re=.55,Lo=.2,Ro=.2,Lf=1,Rf=1,lean=-.35,Ll=.9,Rl=-.1,Lk=1.7,Rk=1.2).K(tc-.10,'up','yell',Lp=2.7,Rp=2.7,Le=.2,Re=.2,Lf=1,Rf=1,lean=-.10,Ll=.6,Rl=.1,Lk=1.5,Rk=1.2).K(tc,'rest','yell',Lp=1.05,Rp=1.05,Le=.05,Re=.05,Lo=-.1,Ro=-.1,Lf=1,Rf=1,lean=.55,Ll=.5,Rl=.2,Lk=1.2,Rk=.9).K(tc+.35,'rest','angry',Lp=.7,Rp=.7,Le=.1,Re=.1,Lf=1,Rf=1,lean=.5,Ll=.7,Rl=.0,Lk=1.2,Rk=.7).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,yaw=pi+.35))(at(t)))
    def ex(t,u):
        e=t-tc;k=ss(seg(e,.10,.75)) if e>0 else 0;MO((0,24.5+4.5*k,20.6-2.6*k-.5*pulse(e,0,.16)),t,lambda x:-.30-.05*math.sin(x*5)+(.55*back(seg(x-tc,0,.3),.8) if x>tc else 0),pitch=-.50*k,rev=.6,moon=3.0,hp=.35-.8*k);a,b=onhand(p,0,(0,0,-.09)),onhand(p,1,(0,0,-.09));m=(a+b)/2;P0=at(t)
        if e<0:q=ss(t/tc);C.location=m+V((0,.1,.15));C.rotation_euler=(-.4-1.4*q,0,.35)
        else:C.location=(0,0,-99)
        [r_(float(e),tuple(H0+V((0,-.4,.2))),8,6,9,.05,(1,-2,0)) for r_ in RB];x=max(0,e);G_(np.array(H0)+dv*(15*sv*(1-math.exp(-3.2*x))/3.2*3.2)[:,None]*1.0+np.array((0,-2.0*x,-2.0*x*x)),.040*sv*(e>0)*np.clip(1.3-x*.6,0,1));sk.data.energy=9000*math.exp(-x*7)*(e>0);p.pw=1;l.location=P0+V((1.4,-1.8,1.0));p.blow(t,(0,.02,.10),3);SP_(t,vel=(0,-6*(e>0)-1,1));FX['aura']=[(p,1.0)];FX['pts']={'hit':tuple(H0)};FX['th']=tc
    return show(c,[A],lambda t,u:(L3((-4.0,14.6,27.2),(-4.6,13.4,27.0),ss(u))+hh(t,1.0)+shake(t,tc,.4,3.2),L3((.35,21.6,26.9),(.2,22.4,25.6),ss((t-tc)/.6)),-.06),ex)
@shot(40)
def _():
    S=arena('storm',lm=1);c=camera(21,0);p=barearm(milo8(),1);MO=Moth(22);mkey(1.0,(0,36,28));area((-5,-1,13),900,'#ffd0a0',2.5,(-1.2,5,11));l=light('POINT',(0,0,0),60,'#c8ecff',.4);p.thr.hide_render=True;n=2600;G_=Glit(n,6);g=np.random.default_rng(5);r1=g.random((n,3));dv=g.normal(size=(n,3));dv/=np.linalg.norm(dv,axis=1)[:,None];Y=tube(np.zeros((60,3))+np.linspace(0,1,60)[:,None],.030,7,pbr('yarn14','#ffb81c',.8,Emission_Color='#ffb020',Emission_Strength=.8),None,name='yarn');Y.data.materials[0].cycles.emission_sampling='NONE'
    at=lambda t:V((-1.35+.15*t,5.0+.2*t,13.4+.9*t-2.1*t*t));MA=lambda t:V((1.0+6.5*(t/2.6)**1.2,32+34*(t/2.6)**1.1,27+9.5*t+1.2*t*t))
    A=Act(p).K(-1,'rest','angry',Rp=2.3,Re=.1,Ro=.25,Rf=.2,Lp=.8,Lo=.9,Le=.4,lean=-.15,Ll=.7,Rl=-.1,Lk=1.2,Rk=.6).K(1.0,'rest','dead4',Rp=2.3,Re=.1,Ro=.25,Rf=.2,Lp=1.2,Lo=1.0,Le=.4,lean=-.2,hp=-.1,Ll=.9,Rl=.2,Lk=1.2,Rk=.8).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,yaw=pi-.65+.10*t,roll=.12*math.sin(t*2)))(at(t)))
    def ex(t,u):
        M_=MA(t);MO(tuple(M_),t,lambda x:.55+.45*math.sin(x*6.2),yaw=.5*math.sin(t*2.4),roll=1.6*ss(t/2.4)*1.2+.25*math.sin(t*5),pitch=-.55,rev=.55,moon=3.0,open_=1.05-.75*ss(t/.6),hp=-.3);x=t+.15;s0=np.array(MA(0));P_=s0+dv*(17*r1[:,:1]**.5*(1-math.exp(-1.5*x)))+np.array((0,-4.0*x,-1.0*x*x-.4*x))+.5*np.sin(t*2+r1*6.28);G_(P_,.058*(.4+r1[:,1])*np.clip(1.5-.20*x,0,1));a=onhand(p,1,(0,0,-.10));b=MO.P((.115,-.13,-.14));q=np.linspace(0,1,60);A0=np.array(a);B0=np.array(b);L_=A0+(B0-A0)*q[:,None];L_[:,2]-=(3.2*np.exp(-t*1.2)+.6)*4*q*(1-q);L_[:,0]+=.5*np.sin(q*14+t*8)*q*(1-q)*2;setv(Y,tube_v(L_,.022+.05*q,7));p.pw=max(0,1-t/.9);l.location=at(t)+V((-1,-1.6,1.4));p.blow(t,(0,0,.14),3);FX['aura']=[(p,max(0,1-t/.8))];FX['pts']={'m':tuple(M_)}
    return show(c,[A],lambda t,u:(at(t)*.6+V((-1.35,5.0,13.4))*.4+L3((1.0,-4.8,-.2),(1.3,-5.4,-.4),ss(u))+hh(t,1.5)+shake(t,0,.10,3),L3((1.0,20,18.4),(3.0,30,24.0),ss(u)) if 0 else L3((.3,16,15.6),(1.2,22,21.0),ss(u)),-.05),ex)
# ------------------------------------------------------------------ gold snow
def goldnight(e=1.0):
    S=arena('eve',bnt=1);area((-7,-4,12),900*e,'#ffcf80',5,(0,3,1));return S
@shot(41)
def _():
    S=goldnight();c=camera(29,2.6);p=speak(barearm(milo8(),1),'M');C=chair(3,(0,0,0),0,1.0);tl=.16;tm=.50;D_=Dust(1500,((-4,4),(-2.5,12),(0,7)),6,1.0,6);sp=Splash(60,3,(.02,.05),'#e8d8b8');r=random.Random(2);scatter(26,-6,6,2.6,22,11);[chair(r.randrange(8),(x,y,.25),r.uniform(-3,3),1.0,(1.6,r.uniform(-1,1))) for x,y in((-1.9,.6),(1.8,1.2),(-1.4,2.4),(2.4,-.4))];nkey(.8,0,1.1,-3.5)
    A=Act(p,z=sitz(p),y=-.02).K(-1,'up','dead4',**SIT,Lp=2.4,Rp=2.4,Lo=.4,Ro=.4).K(tm+.02,'up','dead4',**SIT,Lp=1.6,Rp=1.6,Lo=.5,Ro=.5).K(tm+.22,'rest','dead4',**SIT,Lp=.55,Rp=.55,Le=.35,Re=.35,talk=1).go(lambda t,q:dict(z=sitz(p)+(9.0*(tm-t)+6*(tm-t)**2 if t<tm else 0),hz=-.06*pulse(t,tm,tm+.25)))
    def ex(t,u):e=t-tl;C.location=(0,0,(9*(tl-t)*3 if e<0 else .10*abs(math.sin(min(e*13,2*pi)))*math.exp(-e*6)));C.rotation_euler=(0,(.5*(tl-t)*6 if e<0 else .10*spr(e,5,6)),0);sp(t-tm,(0,0,.05),2.0,1.2,6,.3);D_(t,vel=(.15,-.1,-.8));p.blow(t,(0,0,.10*max(0,1-t/tm)+.0),2.0 if t<tm else 1.2);FX['pts']={}
    return show(c,[A],lambda t,u:(V((.35-.25*u,-4.3+.4*u,1.0))+hh(t,.7)+shake(t,tl,.03,8)+shake(t,tm,.05,7),(0,0,1.08),0,4.2),ex)
@shot(42)
def _():
    S=goldnight();c=camera(39,2.2);p=speak(barearm(milo8(),1),'M');chair(3,(0,0,0),0);scatter(20,-6,6,3.0,22,11);nkey(.8,0,1.1,-3);D_=Dust(800,((-3,3),(-1.7,8),(0,4.5)),6,.8,6);p.thr.hide_render=True;Y=tube(np.zeros((50,3))+np.linspace(0,1,50)[:,None],.010,7,pbr('yarn14','#ffb81c',.8,Emission_Color='#ffb020',Emission_Strength=.8),None,name='yarn')
    A=Act(p,z=sitz(p),y=-.02).K(-1,'rest','dead4',**SIT,Lp=.55,Le=.35,Rp=.55,Re=.35,talk=1).K(.40,'rest','dead4',**SIT,Lp=.55,Le=.35,Rp=1.6,Re=1.05,Ro=.42,Rf=.15,hy=.40,gx=.9,talk=1).K(1.15,'rest','flat',**SIT,Lp=.55,Le=.35,Rp=1.6,Re=1.0,Ro=.42,Rf=.05,hy=.42,gx=.9,bh=.3,talk=1).go(lambda t,q:dict(Rt=.5*math.sin(max(0,t-.5)*5)*(t>.5)))
    def ex(t,u):bpy.context.view_layer.update();a=np.array(p.arms[1][2].matrix_world@V((.07,0,.0)));q=np.linspace(0,1,50);b=np.array((7.5,16,15.0));L_=a+(b-a)*(q**1.3)[:,None];L_[:,2]-=2.0*4*q*(1-q)*(.35+.05*math.sin(t*3));L_[:,0]+=.12*np.sin(q*22+t*5)*q;setv(Y,tube_v(L_,.0075+.02*q,7));D_(t,vel=(.15,-.1,-.8));p.blow(t,(.03,.02,0),1.2)
    return show(c,[A],lambda t,u:(L3((.15,-2.75,1.12),(.30,-2.45,1.14),ss(u))+hh(t,.5),(.16,0,1.10),0,2.55),ex)
@shot(43)
def _():
    S=goldnight(1.4);c=camera(26,0);L_=[];r=random.Random(3);X=((oldman8,(-.62,.2),'joy'),(baker8,(1.02,.7),'joy'),(teacher8,(-1.62,1.3),'laugh'),(lambda:folk8(2),(.18,1.8),'joy'),(lambda:folk8(4),(1.85,2.4),'laugh'),(lambda:folk8(1),(-1.0,3.0),'joy'))
    for i,(mk,(x,y),f) in enumerate(X):
        p=mk();A=Act(p,x=x,y=y,yaw=.25*(-1)**i).K(-1,'rest',f,hp=-.30)
        if i in(0,3):A.K(.5,'up',f,hp=-.38,Lp=1.9,Rp=1.9,Lo=.55,Ro=.55,Le=.5,Re=.5,Lf=.05,Rf=.05)
        if i==1:A.K(.9,'cheeks',f,hp=-.30)
        if i==4:A.K(.3,'up',f,hp=-.35)
        A.go(lambda t,q,i=i:dict(hz=.05*abs(math.sin(t*5+i))*(i==4),hy=.12*math.sin(t*1.3+i)));L_.append(A)
    scatter(30,-6.5,6.5,4.5,24,12);nkey(1.1,.8,1.4,-4.5);D_=Dust(2600,((-6,6),(-3,16),(0,10)),6,1.25,6)
    return show(c,L_,lambda t,u:(L3((-1.0,-4.9,1.1),(.5,-5.2,1.35),ss(u))+hh(t,.8),L3((0,1.2,1.75),(.05,1.2,2.15),ss(u)),0),lambda t,u:(D_(t,vel=(.2,-.1,-.95)),FX.__setitem__('pts',{})))
@shot(44)
def _():
    S=goldnight();c=camera(56,1.6);p=barearm(milo8(),1);scatter(14,-6,6,4,22,11);nkey(.8,0,1.1,-3);area((.9,-1.6,1.8),16,'#ffd890',.5,(.3,-.5,1.0));A=Act(p,x=0,y=0).K(-1,'rest','dead4',Rp=1.10,Re=.75,Ro=.10,Rf=.02,hp=.2,Rt=-1.3).go();n=70;G_=Glit(n,9);g=np.random.default_rng(7);r1=g.random((n,3));D_=Dust(420,((-2,2),(-1.3,5),(0,3)),6,.6,6);lg=light('POINT',(0,0,0),0,'#ffc040',.05)
    def ex(t,u):
        bpy.context.view_layer.update();H=p.hands[1].g.matrix_world;hc=np.array(H@V((-.02,0,-.075)));t0=.1+1.3*r1[:,0];e=np.clip((t-t0)/.55,0,1);off=np.stack([(r1[:,1]-.5)*.17,(r1[:,2]-.5)*.12,.045+0*e],1);P_=hc+off+np.stack([.05*np.sin(t*3+r1[:,1]*6)*(1-e),0*e,.75*(1-e)],1);s_=np.where(t<t0+.55,1,np.clip(1-(t-t0-.55)/.5,0,1));G_(P_,.0042*(.7+.6*r1[:,2])*s_*(e>0));lg.location=hc+np.array((0,-.02,.10));lg.data.energy=.9*ss(t/1.4);D_(t,vel=(.1,-.05,-.55))
        ex.h=V(hc)
    ex.h=V((.2,-.6,1.0))
    def f_(t,u):return (ex.h+L3((-.18,-1.05,.40),(-.05,-.86,.34),ss(u))+hh(t,.25),ex.h+V((0,.02,.03)),0,.98-.12*ss(u))
    def g_(t,u):A(t);bpy.context.view_layer.update();ex(t,u);aim(c,*f_(t,u));bpy.context.view_layer.update()
    return g_
@shot(45)
def _():
    S=goldnight();c=camera(41,2.0);p=speak(barearm(milo8(),1),'M');o=oldman8();scatter(16,-6,6,4.5,22,11);nkey(.8,0,1.1,-3);D_=Dust(900,((-3,3),(-1.6,8),(0,4.5)),6,.8,6);A=Act(p,x=-.12,y=0).K(-1,'rest','dead4',hp=-.12,gy=1,talk=1).K(.30,'rest','dead4',hp=.02,talk=1).K(1.35,'rest','flat',hp=.0,hy=.0,talk=1,ba=-.4).go();B=Act(o,x=.80,y=2.9).K(-1,'rest','joy',hp=-.2,yaw=-.3).K(.75,'rest','flat',hp=.0,yaw=-.2).K(1.25,'rest','worry',Rp=2.4,Re=1.7,Ro=.15,hy=-.4,yaw=.6).go()
    n=60;G_=Glit(n,7);g=np.random.default_rng(3);r1=g.random((n,3))
    def ex(t,u):bpy.context.view_layer.update();M=np.array(p.hc.matrix_world);a=r1[:,0]*6.283;v=np.stack([np.cos(a)*p.W*.46*r1[:,1]**.5,np.sin(a)*p.D*.46*r1[:,1]**.5,p.H*.5+.085-.03*r1[:,1]],1);G_(v@M[:3,:3].T+M[:3,3],.0035*(.6+.8*r1[:,2])*(r1[:,2]<.3+.5*u));D_(t,vel=(.15,-.1,-.7));p.blow(t,(.02,.02,0),.9)
    return show(c,[A,B],lambda t,u:(L3((.18,-2.5,1.08),(.10,-1.95,1.08),ss(u))+hh(t,.4),(.06,0,1.06),0,2.35-.4*ss(u)),ex)
# ------------------------------------------------------------------ the third cup
@shot(46)
def _():
    S=kitchen(1);M_=[Mug(1.25) for _ in range(3)];X=((-.66,1.10,.765),(-.05,1.30,.765),(.60,1.10,.765));c=camera(27,2.6);o=oldman8();A=Act(o,**GPK).K(-1,'rest','smile',Rp=1.15,Re=.55,Ro=-.40,Rf=.8,hp=.22,hy=.25,lean=.10).K(.75,'rest','smile',Rp=1.02,Re=.18,Ro=-.50,Rf=.7,hp=.24,hy=.30,lean=.12).K(1.35,'rest','smile',hp=.10,hy=.15).K(2.0,'rest','joy',hp=.06,yaw=.0).go()
    def ex(t,u):
        [m(P_,t,(0,0,a)) for m,P_,a in zip(M_,X,(-.5,.1,2.6))];q=ss(seg(t,.45,.75));h=onhand(o,1,(0,-.05,-.12));M_[2](L3(h,X[2],q),t,(0,.05*spr(t-.75,5,7),2.6));FX['pts']={}
    return show(c,[A],lambda t,u:(L3((-.60,-1.35,1.55),(.35,-1.55,1.50),ss(u))+hh(t,.4),L3((-.12,1.2,.92),(.02,1.3,1.00),ss(u)),0,2.75),ex)
@shot(47)
def _():
    S=kitchen(1);M_=trio(S);c=camera(33,2.4);p=speak(barearm(milo8(),1),'M');A=Act(p,x=-1.75,y=.35,yaw=.75).K(-1,'rest','tired',Lp=2.0,Le=1.7,Lo=-.1,Lf=.8,talk=1,hp=.08).K(.8,'rest','dead4',talk=1,hp=.0).go(lambda t,q:dict(x=-2.05+.65*ss(t/1.0),run=.40*(t<.95),ph=t*1.5));keyl(-.4,-1.6,2.0,30,'#fff0d8',.9,(-1.5,.4,1.1))
    return show(c,[A],lambda t,u:(V((-.75+.1*u,-2.25+.15*u,1.22))+hh(t,.5),(-1.35,.6,1.02),0,2.85))
@shot(48)
def _():
    S=kitchen(1);M_=trio(S);c=camera(39,2.2);o=speak(oldman8(),'G');A=Act(o,**{**GPK,'yaw':1.9}).K(-1,'rest','smile',talk=1,yaw=1.9).K(.22,'rest','joy',talk=1,yaw=-.25).K(.85,'rest','joy',talk=1,yaw=-.30,Rp=2.2,Re=.6,Ro=.3,Rf=.05).go();keyl(-1.3,-1.0,2.2,40,'#fff0d8',.9,(0,1.7,1.3))
    return show(c,[A],lambda t,u:(V((-.45,-1.15+.1*u,1.38))+hh(t,.5),(-.05,1.7,1.24),0,2.75))
@shot(49)
def _():
    S=kitchen(1);M_=trio(S);c=camera(45,2.0);o=speak(oldman8(),'G');A=Act(o,**{**GPK,'yaw':-.30}).K(-1,'rest','joy',talk=1).K(.30,'rest','smile',talk=1,hr=.0,mo=0).K(.75,'rest','smile',talk=1,hr=.16,bh=.5,lean=.08).K(1.7,'rest','calm',talk=1,hr=.16,bh=.6,lean=.12,ms=.7).go();keyl(-1.3,-1.0,2.2,38,'#fff0d8',.9,(0,1.7,1.3))
    return show(c,[A],lambda t,u:(L3((-.50,-1.05,1.36),(-.38,-.35,1.32),ss(u))+hh(t,.35),L3((-.05,1.7,1.24),(-.05,1.7,1.24),u),0,2.75-.65*ss(u)),lambda t,u:o.blow(t,None,.7))
@shot(50)
def _():
    S=kitchen(1);M_=trio(S);c=camera(45,1.9);p=barearm(milo8(),1);A=Act(p,x=-1.40,y=.35,yaw=.75).K(-1,'rest','dead4').K(.65,'rest','flat',bh=.5,ba=-.5).K(1.2,'rest','worry',ms=-.25,hp=.05,bh=.4).go();keyl(-.4,-1.6,2.0,26,'#fff0d8',.9,(-1.4,.4,1.1))
    return show(c,[A],lambda t,u:(L3((-.75,-1.55,1.12),(-.95,-1.00,1.10),ss(u))+hh(t,.3),(-1.38,.35,1.06),0,2.0-.55*ss(u)),lambda t,u:p.blow(t,None,.5))
def jsit(j):return Act(j,x=1.10,y=1.10,z=sitz(j),yaw=-pi/2+.45)
@shot(51)
def _():
    S=kitchen(1);M_=trio(S);c=camera(38,1.6);p=barearm(milo8(),1);j=speak(june8(),'J');[setattr(x,'hide_render',True) for x in M_[2].g.children_recursive];M3=Mug(1.25);A=Act(p,x=-1.15,y=.10,yaw=.75).K(-1,'rest','worry',ms=-.25).K(1.05,'rest','shock',mo=.0,yaw=1.25,hy=.35).go();B=jsit(j).K(-1,'rest','smile',**SIT,Lp=1.15,Rp=1.15,Le=1.25,Re=1.25,Lo=-.32,Ro=-.32,Lf=.6,Rf=.6,talk=1,hy=.45).go();keyl(.4,-1.4,2.1,34,'#fff0d8',.9,(.9,1.0,1.1))
    def ex(t,u):a,b=onhand(j,0,(0,-.03,-.06)),onhand(j,1,(0,-.03,-.06));M3((a+b)/2+V((0,0,-.09)),t,(0,0,2.6));p.blow(t,None,.6);j.blow(t,None,.7)
    return show(c,[A,B],lambda t,u:(L3((-.65,-1.75,1.18),(-.15,-1.55,1.16),ss((t-.35)/1.2))+hh(t,.4),L3((-.95,.4,1.04),(.78,1.0,1.02),ss((t-.35)/.95)),0,1.95+1.0*ss((t-.55)/.75)),ex)
@shot(52)
def _():
    S=kitchen(1);M_=trio(S);c=camera(44,1.8);j=speak(june8(),'J');[setattr(x,'hide_render',True) for x in M_[2].g.children_recursive];M3=Mug(1.25);m=pbr('cocom','#5a2c16',.35,Coat_Weight=.5);[ball(.021,(q*.024,-j.D/2-.004,-.082),m,j.hc,seg=16,scale=(1.35,.35,.62)) for q in(-1,1)];B=jsit(j);H_=dict(**SIT,Lp=1.15,Rp=1.15,Le=1.25,Re=1.25,Lo=-.32,Ro=-.32,Lf=.6,Rf=.6);B.K(-1,'rest','smile',**H_,talk=1,hy=.45).K(.35,'rest','smile',**H_,talk=1,hy=.45,hr=.12).K(1.9,'rest','grin',**H_,talk=0,hy=.45,hr=.14,mo=.0,eyes='happy').K(2.6,'rest','smile',**H_,hy=.45,hr=.05).go();keyl(.2,-1.2,2.1,32,'#fff0d8',.9,(1.0,1.0,1.1))
    def ex(t,u):a,b=onhand(j,0,(0,-.03,-.06)),onhand(j,1,(0,-.03,-.06));M3((a+b)/2+V((0,0,-.09)),t,(0,0,2.6));j.blow(t,None,.7);FX['pts']={}
    return show(c,[B],lambda t,u:(L3((.30,-1.05,1.20),(.45,-.62,1.18),ss(u*1.3))+hh(t,.35),L3((1.05,1.08,1.08),(1.05,1.08,1.18),ss(u*1.6)),0,2.3-.42*ss(u*1.3)),ex)
