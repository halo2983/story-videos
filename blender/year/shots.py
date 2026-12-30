from kit11 import *
SHOTS.clear()
def area(p,e,c,s,look):return light('AREA',p,e,c,s,look=look)
def voice(who):
    sp=speak(type('q',(),{})(),who).vis;return lambda t:sum(sp(t+k)[0]*w_ for k,w_ in((-.06,.2),(-.03,.25),(0,.3),(.03,.25)))*1.15
def lids(t,L):return max([pulse(t,a,a+.18) for a in L]+[0])
def shk3(t,a=.03):return V((a*math.sin(t*47),0,a*math.sin(t*53)))
def onhand(p,i=1,o=(0,-.03,-.10)):return p.hands[i].g.matrix_world@V(o)
def facelight(e=1.0,x=-9,y=-3,z=4,ty=-13,tz=8):area((x,y,z),1700*e,'#ff9a50',4,(0,ty,tz));area((9,-1,15),900*e,'#8ab0ff',4,(0,ty,tz))
GRIPR=lambda Y,w,b,f=(0,1,-.2),flat=None:dict(w=w,b=b,f=f,s=Y.mn,**({'flat':flat} if flat else {}))
GRIPL=lambda Y,w,b,f=(0,1,-.2),flat=None:dict(w=w,b=b,f=f,s=Y.hr,**({'flat':flat} if flat else {}))
# ------------------------------------------------------------------ the rule
@shot(0)
def _():
    S=top('storm',hut=0,nolan=(6,));c=camera(20.5,0);Y=Year(hands=2);facelight();p=milo8();H=Horn(p);LO=Loose(150,((-9,9),(-16,1),(-1,15)),3,.50);A=Act(p,x=-.35,y=-1.2,yaw=.0).K(-1,'rest','dead4',**HB).go();area((-3,2,3),70,'#ffd0a0',1.5,(0,-1,1))
    def ex(t,u):
        q=ss(t/2.4);Y((0,-19.5+1.2*q,-6),pi,t+1,lean=.12+.14*q,hr=.05*math.sin(t*1.3),look=(-.05,-1),jaw=.18+.05*math.sin(t*3),ba=.85,wind=.18,tm=11.7+t*.12,R_=GRIPR(Y,(6.6,-13.6,5.2),(-.10,.22,1)),L=GRIPL(Y,(-6.7,-13.2,3.6),(-.25,.25,1)));LO(t,vel=(2.6,.8,-.5));H(0,t=t);p.blow(t,(.06,.05,.02),2)
        FX['pts']={'k':(0,-12,9)}
    return show(c,[A],lambda t,u:(L3((.85,4.7,.80),(.55,3.6,.95),ss(u))+hh(t),L3((-.1,-12,7.2),(-.1,-12,6.9),ss(u)),-.02),ex)
@shot(1)
def _():
    S=top('storm',hut=0,rail=0);c=camera(24,0);Y=Year(hands=0);p=milo8();H=Horn(p);LO=Loose(110,((-6,9),(-14,4),(-2,9)),4,.42);A=Act(p,x=0,y=-1.15,yaw=0).K(-1,'rest','dead4',**HB,hp=-.10).go();area((9,-8,6),900,'#ffb070',3,(0,-7,2.5));area((6,4,5),260,'#a0b8ff',2,(0,-1,1.2));l=light('POINT',(1.2,-4.0,2.8),70,'#ff7a30',.4)
    def ex(t,u):q=ss(t/1.4);Y((0,-13.6+.9*q,-10.7),pi,t,lean=.34,hx=.04,look=(0,-.35),jaw=.12,ba=.8,wind=.12,tm=11.8+t*.2,L=((-6.4,-7.4,.2),(0,.9,-.1),(0,0,-1),.35),R_=((6.4,-7.4,.2),(0,.9,-.1),(0,0,-1),.35));LO(t,vel=(-1.0,2.4,-.4));H(0,t=t);p.blow(t,(.0,.07,.02),2.5)
    return show(c,[A],lambda t,u:(V((8.2-.6*u,2.3,1.0))+hh(t),(0,-3.55,3.35),.02),ex)
@shot(2)
def _():
    S=top('storm',hut=0,nolan=(4,3));c=camera(23,0);Y=Year(hands=0);facelight(.8);p=rex8();tf=.42;sw=ClockHand(1.2,.06) if 0 else sword2(1.0,.13);holds(p,sw);A=Act(p,x=.35,y=-1.9,yaw=-.35).K(-1,'fists','brag' if 'brag' in FACE else 'yell',Rp=1.7,Re=.5,Rf=1).K(tf,'up','shock',Rf=1).go(lambda t,q:(lambda e:dict(x=.35+19*e,y=-1.9-34*e,z=17*e-5*e*e,roll=9*e,pitch=-6*e))(max(0,t-tf)*1.25));LO=Loose(80,((-6,6),(-12,3),(-1,9)),5,.42);area((-4,3,4),130,'#ffd8b0',1.5,(0,-2,1))
    def ex(t,u):
        k=ss(seg(t,tf-.05,tf+.03));q=ss(t/.34);Y((0,-19,-6),pi,t,lean=.20,hr=.10,look=(.2+.6*k,-.7),lid=.30,jaw=.05,ba=.2,bh=.3*k,L=(L3((-9.5,-3.8,3.2),(-4.75,-2.6,1.75),q),(1,.12,-.04),(0,0,-1),(.92,1.25-1.25*k)),R_=((6.8,-13,1.5),(0,.6,-.6),(0,0,-1),.4));LO(t,vel=(1.5,.6,-.5));FX['pts']={'hit':(.2,-1.9,1.3),'star':tuple(p.root.location+V((0,0,.8)))};FX['th']=tf
    return show(c,[A],lambda t,u:(V((-2.6,4.9,1.45))+hh(t)+shake(t,tf,.07,6),L3((-.2,-4,2.7),(3.0,-7,5.0),ss((t-tf)/.4)),0),ex)
def cal(par=None):
    g=empty(par);box((.52,.030,.66),(0,0,0),pbr('calw','#f7eeda',.7),g,bev=.008);box((.52,.036,.19),(0,-.004,.235),pbr('calr','#c0222c',.5),g,bev=.008);text('SAME YEAR',.075,(0,-.025,.235),pbr('calt','#fff4e0',.5),g,ext=.001,font=CZ);text('31',.34,(0,-.018,-.06),pbr('cali','#2a2022',.6),g,ext=.001,font=CZ);[torus(.022,.005,(q*.13,-.012,.33),CH(),g,rot=(0,pi/2,0),n=16,k=6) for q in(-1,1)];return g
@shot(3)
def _():
    wall9('#4f7f8c');c=camera(36,2.4);p=milo8();CL=[];X=[(x,z+.28) for x,z in((-.70,2.62),(0,2.62),(.70,2.62),(-.70,1.89),(0,1.89),(.70,1.89),(-.70,1.16),(0,1.16))]
    for i,(x,z) in enumerate(X):g=cal();g.location=(x,1.33,z);g.rotation_euler=(0,[.04,-.03,.02,-.05,.03,-.02,.05,-.04][i],0);CL.append(g)
    n9=cal();milk_=keyl(-2.4,-1.8,3.0,190,'#ffd8a8',1.2,(0,1,1.6));light('POINT',(1.9,-.3,2.4),26,'#ffb060',.2);th=.95
    A=Act(p,x=.72,y=.70,yaw=pi-.05).K(-1,'rest','flat',Rp=1.9,Lp=1.9,Re=.5,Le=.5,Ro=-.05,Lo=-.05,Lf=.6,Rf=.6).K(th,'rest','flat',Rp=1.75,Lp=1.75,Re=.15,Le=.15,Ro=-.05,Lo=-.05).K(th+.45,'rest','dead4',hy=0).K(th+.8,'rest','dead4',hy=.1).go(lambda t,q:dict(yaw=pi-.05-(pi-.35)*ss((t-th-.30)/.45),x=.72+.16*ss((t-th-.3)/.4),y=.70-.25*ss((t-th-.3)/.4)))
    def ex(t,u):
        k=ss(t/th);n9.location=L3((.66,.42,1.12),(.70,1.31,1.44),k);n9.rotation_euler=(-.25*(1-k),.06+.10*spr(t-th,3,4),0);p.blow(t,(0,0,0),1)
    return show(c,[A],lambda t,u:(V((-.05+.10*u,-4.0+.35*u,1.70))+hh(t,.6),(.12,1.2,1.66),0,4.8),ex)
def party(y=1.7,banner='HAPPY 10',c='#8a5a96'):
    wall9(c,y=y);flags((-2.6,y-.10,3.05),(2.6,y-.10,3.05),11,.28,s=.24);text(banner,.42,(0,y-.09,2.50),pbr('bnr','#ffd86a',.35,Metallic=.6,Emission_Color='#ffc040',Emission_Strength=.25),None,ext=.02);r=random.Random(3)
    for i,(x,z) in enumerate(((-1.55,2.2),(-1.25,2.75),(1.5,2.3),(1.25,2.85),(1.85,2.75))):ball(.24,(x,y-.45,z),pbr('bln%d'%i,['#e8303a','#ffc83a','#3a8ae8','#4ac08a','#e86ab0'][i],.12,Coat_Weight=1),None,seg=26,scale=(1,1,1.18));tube(crom([(x,y-.45,z-.28),(x+.04,y-.45,z-.7),(x-.02,y-.45,z-1.2)],10),.004,5,pbr('wire2','#e8e0d8',.6),None)
    keyl(-2.2,-2.6,2.6,165,'#ffd0a0',1.2,(0,.3,1.2));light('POINT',(1.8,.6,2.4),30,'#ffb060',.3)
@shot(4)
def _():
    party(banner='HAPPY 10');c=camera(33,2.0);table9(0,-.55,1.9,.85,.60,cl='#f4ece0');g=empty(None,(-.52,-.55,.66));ck=cake8(g,.27);cd=candles(g,'10',.43,.8);p=milo8();H=Horn(p);o=oldman8();HT=[];C=['#e8303a','#3a8ae8','#4ac08a','#e86ab0','#ff8a2a','#7a5af0','#e8303a','#3a8ae8','#4ac08a']
    for i in range(9):HT.append(hatcone(p.hc,0,C[i],'#ffd84a' if i%2 else '#ffffff',1.0))
    tb=w('nine')+.02;A=Act(p,y=.12).K(-1,'rest','dead4',**HB,hy=.42).K(tb+.30,'rest','dead4',**HB,hy=.42,hp=.03).go();B=Act(o,x=.98,y=.62,yaw=.25).K(-1,'hold','joy',hy=-.2,Lf=.1,Rf=.1).go(lambda t,q:dict(Lo=-.16+.16*abs(math.sin(t*13)),Ro=-.16+.16*abs(math.sin(t*13))))
    def ex(t,u):
        cd(t);z=p.H/2+.145;wb=.035*math.sin(t*3.2)+.05*spr(t-tb,3,3);x=0;r=0
        for i,h in enumerate(HT):r+=wb*.55;x+=math.sin(r)*.125;h.location=(x,.02,z+.125*i*math.cos(r));h.rotation_euler=(0,r,0)
        H(back(seg(t,tb,tb+.10),1.2)*(1-ss((t-tb-.55)/.12)),1,t);FX['tb']=tb
    return show(c,[A,B],lambda t,u:(V((-.15+.15*u,-3.75+.25*u,1.45))+hh(t,.6),(.0,0,1.50),0,3.9),ex)
def rexdesk(ans,n=9,wc='#5a7a5a'):
    wall9(wc,wains='#7a5a3a');p=rex8();table9(0,-.55,1.5,.72,.70);keyl(-2.0,-2.4,2.7,95,'#ffe0b8',1.2,(0,.3,1.4));light('POINT',(1.6,.2,2.6),24,'#ffc080',.3);r=random.Random(5);box((.5,.36,.05),(-.42,-.55,.77),pbr('bk1','#3a5a9a',.6),None,bev=.01);box((.46,.34,.05),(-.40,-.56,.82),pbr('bk2','#a83a3a',.6),None,bev=.01);return p
@shot(5)
def _():
    p=rexdesk('YES');c=camera(32,2.2);X=[(-1.0,2.72),(-.33,2.78),(.36,2.72),(1.02,2.77),(-1.05,2.02),(1.06,2.0),(-1.0,1.32),(1.02,1.28),(0,2.18)];G_=[]
    for i,(x,z) in enumerate(X):g=paper('TEST',.52,.64,None,.09,'#3a3440','#fff6e2',('F',.46,.02,-.08));[(o_.__setattr__('location',(o_.location.x,o_.location.y,.24))) for o_ in g.children if o_.type=='FONT' and o_.data.body=='TEST'];g.location=(x,1.31,z);g.rotation_euler=(0,r_:=[.06,-.05,.04,-.06,.05,-.04,-.05,.06,-.03][i],0);G_.append(g)
    A=Act(p,y=.05,z=-.10).K(-1,'fists','smug').K(.9,'hips','grin',hp=-.08).K(1.5,'hips','smile',hr=.06,hp=-.05).go()
    def ex(t,u):
        for i,g in enumerate(G_):k=ss((t-.12*i)/.10);g.scale=(max(.001,k)*(1+.25*(1-k)),)*3
    return show(c,[A],lambda t,u:(V((.12-.1*u,-4.0+.35*u,1.62))+hh(t,.6),(.0,.4,1.74),0,4.1),ex)
@shot(6)
def _():
    wall9('#5a7a5a');box((3,2.4,.08),(0,0,.7),plankmat('#9a6238','#54301a',w=.30,axis=0,gl=1),None,bev=0);c=camera(42,2.8);g=empty(None,(0,0,.75));g.rotation_euler=(-pi/2,0,.05);q=paper('MATH TEST\n(1 question)',1.10,1.45,g,.085);[o_.__setattr__('location',(o_.location.x,o_.location.y,o_.location.z+.52)) for o_ in q.children if o_.type=='FONT'];text('What year is it?',.135,(0,-.012,.22),pbr('inkp','#2a2030',.6),q,ext=.001);[box((.86,.004,.006),(0,-.009,z),pbr('ln','#8ab0d8',.6),q,bev=0) for z in(-.02,-.24,-.46)];text('yes',.34,(-.06,-.012,-.13),pbr('blu','#2a4ab8',.5),q,ext=.001).rotation_euler=(pi/2,-.08,0);f=text('F',.50,(.20,-.02,-.44),pbr('redpen','#e0141e',.4,Emission_Color='#e0141e',Emission_Strength=.2),q,ext=.003);cyl(.022,.022,.75,(.72,.1,.78),pbr('pnc','#ffc83a',.4),None,seg=6,rot=(pi/2,0,.3));keyl(-1.6,-1.2,2.8,60,'#ffe0b8',1.2,(0,0,.7));light('POINT',(1.2,.8,1.8),14,'#ffb870',.2);ts=.74
    def ex(t,u):k=seg(t,ts-.07,ts);f.scale=(2.6-1.6*k,)*3 if k>0 else(.001,)*3;f.rotation_euler=(pi/2,-.2,0);FX['ts']=ts
    return show(c,[],lambda t,u:(V((-.10+.06*u,-.85+.05*u,3.35-.22*u))+hh(t,.3)+shake(t,ts,.03,9),(.02,-.02,.75),0),ex)
# ------------------------------------------------------------------ grandpa
@shot(7)
def _():
    S=plaza9(ty=40);c=camera(25,2.6);o=oldman8();K=car9('#e8a02a');M_=Mug(1.0);keyl(-3.4,-3.6,3.6,190,'#ffd0a0',1.5,(0,0,1.6));area((3,-2,5),120,'#9ab8ff',1.5,(0,0,2));a=Act(o,yaw=.10).K(-1,'rest','calm',Lp=3.0,Lo=.10,Le=.05,Lf=.02,Rp=.75,Re=1.35,Rf=.6).K(.95,'rest','calm',Lp=3.0,Lo=.10,Le=.05,Lf=.02,Rp=1.10,Re=1.72,Ro=-.18,Rf=.6,hp=-.03).K(1.50,'rest','peace',Lp=3.0,Lo=.10,Le=.05,Lf=.02,Rp=1.34,Re=1.80,Ro=-.30,Rf=.6,hp=-.10).go();b=folk8(2);b2=baker8();B=Act(b,x=-1.75,y=2.6,yaw=.5).K(-1,'cheeks','shock').go();B2=Act(b2,x=1.9,y=3.2,yaw=-.4).K(-1,'up','joy').go(lambda t,q:dict(hz=.05*abs(math.sin(t*8))))
    def ex(t,u):h=onhand(o,0,(0,-.02,-.12));K.f((h.x,h.y+.05,h.z-.10+.02*math.sin(t*2.2)),(.03*math.sin(t*1.7),.05*math.sin(t*2.1),.55+.05*t),0,t*2);M_(tuple(onhand(o)),t)
    return show(c,[a,B,B2],lambda t,u:(V((-.75+.3*u,-5.3+.4*u,.70))+hh(t),(-.10,0,1.72),.02,5.3),ex)
@shot(8)
def _():
    S=plaza9(ty=30,h=30,tm=(-.12,-.03),lamps=((-1,-2),(1,5),(-1,13)));c=camera(19,0);o=oldman8();A=Act(o,yaw=pi).K(-1,'fists','flat').go(lambda t,q:dict(y=2.0+3.6*t,run=.72,ph=t*1.35));P_=[];L=[(0,-2.1,3.6,-1.2),(1,2.2,4.4,1.1),(2,-2.5,6.4,-1.0),(3,2.6,7.4,1.0),(4,-1.95,9.2,-.9)]
    for i,x,y,yw in L:q=folk8(i);P_.append(Act(q,x=x,y=y,yaw=yw).K(-1,'up','joy').go(lambda t,z,i=i:dict(hz=.07*abs(math.sin(t*7+i)),Lp=2.7+.25*math.sin(t*11+i),Rp=2.7+.25*math.sin(t*11+i+1.5))))
    area((-4,-5,6),500,'#ffc890',2.5,(0,5,1.5));CF=Loose(140,((-6,6),(-2,16),(0,10)),7,.12,.3,pbr('conf','#ffd23a',.5,Emission_Color='#ffd23a',Emission_Strength=.4))
    return show(c,[A]+P_,lambda t,u:(V((.35,-2.6+1.6*u,.55+.25*u))+hh(t),L3((0,16,6.5),(0,24,13.5),ss(u)),0),lambda t,u:CF(t,vel=(.4,0,-1.3)))
@shot(9)
def _():
    S=plaza9(ty=22,h=30,tower=1,lamps=((-1,-2),(1,4)),bnt=0);c=camera(24,0);o=oldman8();pillows(0,.2,34,2,1.75);tl=.58;sg=sign8('YEAR 9\nGRANDPA 0',None,1.75,.80,1,.24);sg.location=(.98,-1.55,.58);sg.rotation_euler=(-.06,.05,-.22);cyl(.04,.04,.7,(.98,-1.50,0),woodmat(),None,seg=10);F_=Loose(150,((-3,3),(-3,3),(0,5)),8,.13,.15,pbr('feath','#fff8ee',.9));sp=Splash(60,5,(.02,.07),'#fff4e4')
    A=Act(o,y=.05,yaw=.1).K(-1,'up','wail',Ll=.9,Rl=.4,Lk=.5,Rk=.3).K(tl,'up','strain',Ll=1.5,Rl=1.4,Lk=.6,Rk=.7).K(tl+.42,'rest','smile',Ll=1.5,Rl=1.35,Lk=.5,Rk=.8,Rp=1.9,Re=.75,Rf=1.0,Lp=.3,Lo=.7).go(lambda t,q:dict(z=(9.5*(1-(t/tl)**1.6)+.62) if t<tl else .62-.30*pulse(t,tl,tl+.22)+.35*pulse(t,tl+.20,tl+.55)-.12,pitch=.5*(1-seg(t,0,tl))-.32));f1=folk8(3);f2=folk8(0);B=Act(f1,x=-1.85,y=1.7,yaw=.55).K(-1,'cheeks','worry').K(tl+.3,'limp','sad',hp=.2).go();C=Act(f2,x=2.0,y=2.3,yaw=-.5).K(-1,'rest','shock').K(tl+.35,'rest','sad',hp=.25).go();keyl(-3.2,-3.6,3.6,170,'#ffd0a0',1.5,(0,0,1.0))
    def ex(t,u):F_.tt=t;F_.burst(t-tl-.01,(0,.2,1.0),6.5,5.0,4.2,(0,-1,0),.4);sp(t-tl,(0,.2,.6),3,4,8,.8);FX['pts']={'hit':(0,.1,1.0)};FX['th']=tl
    return show(c,[A,B,C],lambda t,u:(V((-.4+.2*u,-6.3+.3*u,1.05))+hh(t)+shake(t,tl,.09,5),L3((0,0,2.3),(.1,0,1.25),ss((t-tl+.15)/.35)),0),ex)
def lounge():
    S=room10(door=1);armchair(.75,2.95,-.35);keyl(-1.6,-1.4,2.6,45,'#ffd8b0',1.0,(.2,2,1.0));return S
@shot(10)
def _():
    S=lounge();c=camera(27,2.4);o=oldman8();p=milo8();tb=.42;A=Act(o,x=.10,y=1.75,yaw=-1.05).K(-1,'rest','calm',lean=.5,Rp=.9,Lp=.9).K(tb,'rest','shock',lean=1.12,Rp=1.3,Lp=1.3,hp=-.4,Ll=.25,Rl=-.05).K(tb+.22,'rest','strain',lean=1.05,Rp=1.0,Lp=-.75,Le=.9,Lo=.1,hp=-.55,Ll=.25,Rl=-.05).go(lambda t,q:dict(x=.10+.012*math.sin(t*60)*(t>tb)));B=Act(p,x=-1.15,y=2.35,yaw=.75).K(-1,'rest','flat').K(tb+.3,'rest','dead4',hr=.10).go();sl=box((.16,.34,.09),(.62,1.42,.05),cloth8('#c8402e','cotton'),None,bev=.04)
    return show(c,[A,B],lambda t,u:(V((-.35+.2*u,-1.9+.3*u,1.25))+hh(t,.6),(-.18,1.9,.98),0,3.9),lambda t,u:(S.t(t),p.blow(t)))
@shot(11)
def _():
    S=lounge();c=camera(38,1.9);o=speak(oldman8(),'G');tp=1.36;A=Act(o,x=.72,y=2.70,yaw=-.25,hz=-.03).K(-1,'rest','cry',Ll=1.5,Rl=1.5,Lk=1.5,Rk=1.5,Lp=1.9,Le=1.75,Lo=-.25,Rp=.3,Ro=.6,hp=-.30,talk=1,eyes='squeeze',tr=0).K(.80,'rest','cry',Ll=1.5,Rl=1.5,Lk=1.5,Rk=1.5,Lp=1.9,Le=1.75,Lo=-.25,Rp=.3,Ro=.6,hp=-.36,hr=.12,talk=1,eyes='squeeze',tr=0).K(tp,'rest','peek',Ll=1.5,Rl=1.5,Lk=1.5,Rk=1.5,Lp=1.9,Le=1.75,Lo=-.25,Rp=.3,Ro=.6,hp=-.16,hr=.10,gx=-.9,bh=.6,talk=1).go();keyl(-.6,.2,2.2,22,'#ffd8b0',.8,(.7,2.7,1.2))
    return show(c,[A],lambda t,u:(V((.35,.05+.35*u,1.30))+hh(t,.5),(.66,2.7,1.16),0,2.6-.3*u),lambda t,u:S.t(t))
@shot(12)
def _():
    S=top('eve',hut=1);c=camera(23,0);p=milo8();H=Horn(p);S.dr.rotation_euler=(0,0,-1.9);th=w('horn')+.05;A=Act(p).K(-1,'rest','dead4',**HB).go(lambda t,q:(lambda k:dict(x=1.9*(1-k),y=1.3-2.2*k,yaw=-.75*(1-k),run=.62*(1-ss((t-1.05)/.25)),ph=t*1.9))(ss(t/1.35)));area((-4,-5,4),330,'#ffd0a0',2,(0,-1,1));light('POINT',(2.7,1.8,1.6),50,'#ffb050',.3);LO=Loose(30,((-6,6),(-6,6),(0,7)),5,.36)
    def ex(t,u):H(back(seg(t,th,th+.09),1.2)*(1-ss((t-th-.28)/.1)),1,t);p.blow(t,(.05,.03,.01),1.6);LO(t,vel=(1.2,.2,-.5))
    return show(c,[A],lambda t,u:(L3((-2.4,-4.6,2.5),(-1.3,-3.9,1.25),ss(u))+hh(t),L3((.9,2,1.6),(.05,0,1.42),ss(u)),0),ex)
# ------------------------------------------------------------------ the Old Year
@shot(13)
def _():
    S=plaza9('storm',ty=34,h=22,tm=(-.10,-.02),lamps=((-1,-9),(1,-2),(-1,6)),bnt=0,y0=-17,n=6);c=camera(31,0);Y=Year(hands=0);area((-16,12,20),9000,'#ff9a50',7,(0,40,36));area((16,14,44),6000,'#8ab0ff',7,(0,46,38));LO=Loose(170,((-12,12),(4,40),(0,40)),6,.75);g,d,hd_=S.tw;tc=.42
    def ex(t,u):
        k=ss(t/tc);hd_[0].rotation_euler=(0,-.10*(1-k),0);hd_[1].rotation_euler=(0,-.02*(1-k),0);q=ss((t-.35)/1.15);r=ss((t-.75)/.35);Y((0,50.5-2.0*ss((t-1.3)/.8),-9+32.5*q),0,t,lean=.05+.25*ss((t-1.2)/.8),hx=-.12*(1-q)+.05,look=(0,-1*ss((t-1.3)/.5)),lid=1-.95*ss((t-1.35)/.22),jaw=.3*ss((t-1.6)/.3),ba=.7,wind=.3,tm=0,L=(L3((-8.6,40,10),(-6.2,39.0,23.6),r),L3((0,-.3,1),(.15,-1,-.12),r).normalized(),(0,0,-1) if r>.5 else (0,-1,0),.45*r),R_=(L3((8.6,40,10),(6.2,39.0,23.6),ss((t-1.0)/.35)),L3((0,-.3,1),(-.15,-1,-.12),ss((t-1.0)/.35)).normalized(),(0,0,-1) if t>1.18 else (0,-1,0),.45*ss((t-1.0)/.35)));LO(t,vel=(1.5,-2,3.0*q-.8));FX['pts']={'k':(0,29.4,16)};FX['kn']=[tc]
    return show(c,[],lambda t,u:(V((-1.6+.7*u,-13.0,1.1))+hh(t)+shake(t,tc,.05,5)+shake(t,.95,.05,5)+shake(t,1.22,.07,5),L3((0,30,13.5),(0,34,24.5),ss((t-.35)/1.3)),.03*u),ex)
@shot(14)
def _():
    S=top('storm',hut=0,nolan=(6,));c=camera(29,0);Y=Year(hands=0);v=voice('Y');facelight(1.1);LO=Loose(120,((-8,8),(-15,-4),(0,14)),4,.42)
    def ex(t,u):j=v(t);q=ss(t/2.1);Y((0,-19.5+1.6*q,-6.4),pi,t,lean=.14+.16*q,hr=.04*math.sin(t*2),jaw=j,hx=.03-.06*j,look=(-.1,-.8),lid=.04,ba=.85,bh=.15*j,wind=.2+.2*j,tm=0,L=((-5.6,-6.4,1.7),(.1,.95,-.35),(0,-.2,-1),.45),R_=((5.6,-6.4,1.7),(-.1,.95,-.35),(0,-.2,-1),.45));LO(t,vel=(1.5,2.0+5*j,-.4))
    return show(c,[],lambda t,u:(V((1.0-.3*u,1.6-.5*u,2.0))+hh(t)+shk3(t,.02)*v(t),(0,-12,7.7),.02),ex)
def hornhand(H,p,t,u=0,f=(.10,-1,.25)):b=onhand(p,1,(0,-.035,-.075));H(u,0,t,at=(b,V(f),V((0,0,1))))
@shot(15)
def _():
    S=top('storm',hut=0);c=camera(37,1.9);p=speak(milo8(),'M');H=Horn(p);LO=Loose(60,((-3,3),(-1.5,6),(0,4)),9,.30);A=Act(p,y=-.3,yaw=-.06).K(-1,'rest','dead4',Rp=.95,Re=1.45,Ro=.05,Rf=.8,hp=-.16,talk=1).K(.75,'rest','flat',Rp=.95,Re=1.45,Ro=.05,Rf=.8,hp=-.14,hr=.08,talk=1).go();keyl(-2.8,-3.4,2.5,62,'#ffbe80',1.2,(0,0,1.2));area((3.0,1.6,3),110,'#8ab0ff',1.2,(0,-.3,1.2))
    def ex(t,u):hornhand(H,p,t);p.blow(t,(.05,.05,.02),2);LO(t,vel=(2.0,1.4,-.4))
    return show(c,[A],lambda t,u:(V((-.35+.1*u,-3.55+.25*u,1.05))+hh(t,.6),(.04,-.3,1.16),0,3.2-.25*u),ex)
@shot(16)
def _():
    S=top('storm',hut=0,nolan=(6,));c=camera(19.5,0);Y=Year(hands=2);v=voice('Y');facelight(1.2);l=light('POINT',(0,-11,2),0,'#ff7a2a',2);p=milo8();A=Act(p,x=-.55,y=-.4).K(-1,'rest','flat').go();LO=Loose(260,((-11,11),(-17,5),(-1,17)),4,.50);area((-3,3,3),60,'#ffd0a0',1.2,(0,-.4,1))
    def ex(t,u):j=v(t);q=back(seg(t,.0,.55),1.1);Y((0,-19.5,-6+1.2*q),pi,t,lean=.16-.10*q+.10*ss((t-1.6)/.5),jaw=j,hx=-.10*q-.05*j,hr=.03*math.sin(t*33)*j,look=(0,-.8),lid=0,ba=1.0,wind=.25+.75*j,tm=11+t*3,fl=4,R_=GRIPR(Y,L3((6.8,-14.0,4),(7.6,-14.0,8.0),q),L3((.3,.3,1),(-.36,.10,.9),q)),L=GRIPL(Y,L3((-6.8,-14.0,3),(-7.6,-14.0,7.6),q),L3((-.3,.3,1),(.42,.16,.9),q)));LO(t,vel=(3,3+6*j,2.5));l.data.energy=5200*j;p.blow(t,(.02,.05+.10*j,.04),3);FX['pts']={'m':tuple(Y.P((0,-.40,-.28)))};FX['v']=j
    return show(c,[A],lambda t,u:(V((.55,3.6-.2*u,.85))+hh(t)+shk3(t,.035)*v(t),L3((0,-10,6.4),(0,-10,8.6),ss(t/.6)),-.03),ex)
@shot(17)
def _():
    skyeve(1,'storm');lowtown9(0,60,7,0,60,30,110);mountains(y=200,w=480,h=85,seed=5,snow=.95);c=camera(21,0);Y=Year(hands=1);area((-16,10,8),7000,'#ff9a50',6,(0,34,14));area((14,-6,16),4200,'#8ab0ff',5,(0,8,6));area((-12,-4,9),2600,'#ffb070',5,(0,10,5));X=[(-9.5,9.0,8.6),(-5.4,11.5,10.4),(-2.7,9.3,9.0),(4.7,10.8,10.6),(8.3,9.2,8.8),(11.6,11.6,10.2)];TP=[spire(x,y,0,h,1.7,6.2,i) for i,(x,y,h) in enumerate(X)];[dup(cottage(1+i%5,1,0),(x,y,0),(-1)**i*.1,1.15) for i,(x,y) in enumerate(((-7.4,14.5),(-2.6,15.6),(3.0,15.2),(8.6,14.4),(-13,12),(15,12.5)))];hb=V((2.0,21.5,6.9));a_=lambda t:-1.10+2.35*seg(t,.12,.62)**1.25;dt=[]
    for x,y,h in X:
        an=math.atan2(x-hb.x,hb.y-y);dt.append(next((t for t in np.linspace(0,1.2,400) if a_(t)>=an),9))
    RB=[Rubble(16,10+i,(.10,.45),wallstone('#b8a08c')) for i in range(6)]
    def ex(t,u):
        a=a_(t);b=(math.sin(a),-math.cos(a),-.07);Y((1.0,45,-4.0),0,t,lean=.42,tw=.35*(a/1.2),look=(.3*a,-.8),ba=1.0,jaw=.7,wind=.8,tm=t*4,R_=None,L=None) if 0 else Y((0,36.5,-4.2),0,t,lean=.26,tw=.30*(a/1.2),look=(.4*a,-.8),ba=1.0,jaw=.7,wind=.8,tm=t*4,**{'L':((-8,26,3),(0,-.6,-.6),(0,0,-1),.6),'R_':GRIPR(Y,tuple(hb),b,(math.cos(a),math.sin(a),.0),(0,0,1))})
        for i,(g,t0,(x,y,h)) in enumerate(zip(TP,dt,X)):
            e=max(0,t-t0);g.location=(x+7.5*e+(.35 if e>0 else 0),y-1.2*e,6.2+3.4*e-6.5*e*e);g.rotation_euler=(-.5*e,1.6*e,.4*e);RB[i](float(t-t0),(x,y,6.2),6,4,9,-9,(9,-2,1))
        FX['pts']={'t':tuple(Y.mn.P(14)),'b':tuple(Y.mn.P(6))};FX['sw']=a
    return show(c,[],lambda t,u:(V((-.6+1.4*u,-3.2,5.2))+hh(t)+shake(t,.36,.12,5),L3((.0,14,8.2),(1.2,14,8.0),u),.06*(u-.5)),ex)
def blockset(S_=1):
    S=top('storm',hut=0,nolan=(0,1,7));Y=Year(hands=1,pages=.4);p=milo8();H=Horn(p,em=.25);return S,Y,p,H
PHI=.95;FH=V((math.sin(PHI),-math.cos(PHI),0));BD=V((math.cos(PHI),math.sin(PHI),0))   # where he blows, and how the blade lies
def bladeat(Y,off,t,jig=0):
    """off = how far the edge still is from the tip of the horn"""
    m=V((0,0,1.22))+FH*(1.40+1.40+off);Y((-9,-27,-6),pi,t,lean=.2,ba=1,wind=.5,R_=None,L=None);Y.mn(tuple(m-BD*14.4+V((0,0,.02*jig))),tuple(BD+V((.002*jig,0,.0015*jig))),(0,0,1))
@shot(18)
def _():
    S,Y,p,H=blockset();c=camera(25,0);tq=.40;A=Act(p,x=.0,y=0,yaw=.15).K(-1,'rest','dead4',**HB,hy=.10).K(tq-.12,'rest','strain',**HB,hy=PHI-.15,hp=.0,lean=.0).K(tq,'rest','dead4',**HB,hy=PHI-.15,hp=.0).go(lambda t,q:dict(hz=-.05*math.exp(-abs(t-tq-.03)*9)));LO=Loose(220,((-7,7),(-7,7),(0,8)),4,.40);RB=Rubble(34,3,(.03,.14),wallstone());sp=Splash(120,31,(.03,.12),'#e8d8c8');l=light('POINT',(1.2,-.4,1.6),0,'#ffe0a8',.4);keyl(-3.4,-3.6,2.8,110,'#ffc890',1.4,(0,0,1.2));area((3.5,4,4),240,'#8ab0ff',2,(0,0,1.2))
    def ex(t,u):
        e=t-tq;x=15*(1-seg(t,0,tq))**1.35+.10*abs(spr(e,5,6));bladeat(Y,x,t,3*spr(e,9,5));H(back(seg(t,tq-.11,tq-.01),1.0) if t<tq else 1-.10*math.exp(-e*8),.9 if e>0 else .3,t);p.blow(t,(-.16*math.exp(-abs(e)*4)*(e>-.05),.05,.02),2.5);LO(t,vel=(-2.5,1,-.3),d=(-2.5*t-9*(1-math.exp(-max(0,e)*4)),t,0));RB(float(e),(1.3,-.7,.1),6,4,9,.03,(-3,0,0));sp(e,(1.2,0,.05),7,2.4,9,1.0);l.data.energy=420*math.exp(-max(0,e)*6)*(e>0);FX['pts']={'hit':tuple(H.tip()),'gr':(1.0,0,.05)};FX['th']=tq
    return show(c,[A],lambda t,u:(L3((-.7,-4.9,3.1),(.25,-4.0,2.7),ss((t-tq-.1)/1.4))+hh(t)+shake(t,tq,.15,3.5),L3((.62,-.3,1.15),(.52,-.3,1.02),ss((t-tq)/1.0)),-.03),ex)
@shot(19)
def _():
    S,Y,p,H=blockset();c=camera(36,2.0);A=Act(p,x=0,y=0,yaw=.15).K(-1,'rest','dead4',**HB,hy=PHI-.15,gx=-.9).K(.70,'rest','dead4',**HB,hy=PHI-.15,gx=-.9,hr=.05).go();keyl(-2.8,-3.0,2.3,60,'#ffc890',1.2,(0,0,1.2));area((3.0,2.6,3),150,'#8ab0ff',1.4,(0,0,1.2));LO=Loose(50,((-4,4),(-1.5,5),(0,5)),9,.28)
    def ex(t,u):bladeat(Y,-.02,t,1.2*math.sin(t*41));H(1-.55*ss((t-.92)/.35),.35,t,droop=.25*ss((t-.85)/.4));p.blow(t,(.02,.03,.01),1.6);LO(t,vel=(-1.0,.5,-.5))
    return show(c,[A],lambda t,u:(V((.62+.1*u,-2.95+.12*u,2.15))+hh(t,.5),(.40,0,1.12),0,3.2),ex)
@shot(20)
def _():
    S=top('storm',hut=0);c=camera(25,2.2);p=milo8();H=Horn(p,em=.3);TH=w('in',2)+.12;LO=Loose(330,((-7,7),(-6,9),(0,10)),4,.42);l=light('POINT',(0,-1.0,1.5),0,'#c8ecff',.4);l2=light('POINT',(0,1.2,1.0),0,'#9ae4ff',.4);sp=Splash(170,4,(.02,.06),'#ffffff');keyl(-2.8,-3.4,2.4,60,'#ffc890',1.2,(0,0,1.2));area((3,2,3),110,'#8ab0ff',1.2,(0,0,1.2))
    A=Act(p).K(-1,'fists','dead4',Rf=.9,Lf=.9).K(.55,'fists','peace',Rf=.9,Lf=.9,hp=-.05).K(TH-.25,'fists','peace',Rf=1,Lf=1,hp=-.18,lean=-.10).K(TH-.02,'fists','angry',Rf=1,Lf=1,hp=.04,lean=.06,Ls=.10).go(lambda t,q:dict(z=.10*ss((t-TH)/.8),sq=1+.05*ss((t-.5)/(TH-.6))*(t<TH)))
    def ex(t,u):
        e=t-TH;on=e>=0;a=ss((t-TH+1.0)/.9)*.30;p.pw=1 if on else a;q=ss((t-.35)/(TH-.45));hornhand(H,p,t,0,(.25,-1,.10));p.blow(t,(.02*math.sin(t*7),(-.16*q if not on else .02),(.10+.03*math.sin(t*11)) if on else .02),3 if on else 1.5)
        if not on:LO(t,vel=(.6,.3,-.3),to=((0,-1.05,1.02),seg(t,.25,TH-.02)))
        else:LO.tt=t;LO.burst(e+.02,(0,1.2,1.6),19,4,1.0,(0,5,3),1.6,flip=1)
        l.data.energy=(40+190*math.exp(-e*7)) if on else 14*a;l2.data.energy=(110+420*math.exp(-e*4)) if on else 0;sp(e,(0,0,.1),3.0,5.0,3.0,.5);FX['aura']=[(p,1.0 if on else a*.5)];FX['pts']={'hit':(0,0,.9),'m':(0,-.45,1.15)};FX['th']=TH;FX['suck']=q if not on else 0
    def cm(t,u):
        if t<TH:q=t/TH;return(V((-.05,-3.55+.45*q,1.16))+hh(t,.5)+shk3(t,.012*q),(0,0,1.18),0,3.3-.4*q)
        e=t-TH;k=back(e/.55,.8);return(V((-.5*k,-3.1-1.15*k+.5*ss((e-.5)/1.3),1.16-.72*k))+shake(t,TH,.12,3)+hh(t),(0,0,1.18+.30*k),.04*k,2.9+1.6*k)
    return show(c,[A],cm,ex)
RUNP=dict(Rp=-.7,Re=.5,Ro=.4,Rf=1,Lp=-.9,Le=.3,Lo=.35,Lf=.9)
RUNH=dict(**HB,Lp=-.9,Le=.3,Lo=.35,Lf=.9)
def trailpts(at,t,p,n=22,dt=.035,off=(0,.10,1.0)):
    P_=[]
    for i in range(n):q=at(max(-.6,t-i*dt));P_.append(tuple(V(q)+V(off)+V((.10*math.sin(i*.9-t*30),0,.10*math.cos(i*.8-t*26)))*min(1,i/5)))
    return P_
@shot(21)
def _():
    S=top('storm',hut=0,nolan=(5,6,7));c=camera(24,0);Y=Year(hands=1);p=milo8();H=Horn(p,em=.3);LO=Loose(200,((-10,10),(-18,4),(-3,14)),4,.45);area((13,-2,12),3400,'#ffc890',5,(0,-9,6));l=light('POINT',(0,0,0),130,'#c8ecff',.4);area((-6,4,6),600,'#8ab0ff',3,(0,-6,3));W0=V((1.8,-14.6,7.4));B0=(V((-.4,-1.4,.35))-(W0+V((0,2.0,0)))).normalized()
    def pose(t):Y((0,-21,-6),pi,t,lean=.16,look=(-.2,-.9),ba=.2+.5*math.sin(t*3),bh=.5,lid=0,jaw=.5,wind=.4,tm=t*3,R_=dict(w=tuple(W0+V((0,0,.12*math.sin(t*9)))),b=tuple(B0),f=(-1,0,0),s=Y.mn,flat=(0,.35,1)),L=((-7.4,-13,4.5),(-.2,.6,.6),(.5,.6,0),.15))
    def at(t):z=16.2-12.4*seg(t,.10,1.45)**1.05;return Y.mn.P(z)+V((0,0,.20))
    A=Act(p,yaw=0).K(-1,'rest','angry',**RUNH,lean=.45).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,yaw=.12,run=1.2,ph=t*4.3,pitch=0))((pose(t),at(t))[1]))
    def ex(t,u):pose(t);p.pw=1;P=at(t);l.location=P+V((1.6,.8,1.8));p.blow(t,(0,.18,-.03),3);H(0,0,t);LO(t,vel=(0,6,-.6));FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(P+V((0,0,.7)))};FX['speed']=1
    def cm(t,u):pose(t);P=at(t);k=ss(t/1.2);return(P+L3((4.6,2.3,.6),(3.9,4.2,1.6),k)+hh(t,2),P+L3((-.1,-.4,1.0),(-.2,-1.9,1.75),k),-.07)
    return show(c,[A],cm,ex)
@shot(22)
def _():
    S=top('storm',hut=0,shaft=0,nolan=(6,));c=camera(22,0);Y=Year(hands=2);p=milo8();H=Horn(p,em=.3);LO=Loose(220,((-10,10),(-16,2),(-1,16)),4,.45);facelight(1.2,ty=-13,tz=9);l=light('POINT',(0,0,0),160,'#c8ecff',.4);tc=.74;sk=light('POINT',(0,-8.4,10),0,'#ffe0a0',.5)
    def at(t):return V((.2+.5*t,-.2-2.6*ss(t/1.0),2.2+8.6*t-3.6*t*t))
    A=Act(p).K(-1,'rest','angry',**RUNH,lean=.35,Ll=1.3,Rl=1.0,Lk=1.9,Rk=1.7).K(tc+.1,'rest','angry',**HB,Lp=2.0,Lo=.7,Le=.2,Lf=.9,Ll=1.2,Rl=.5,Lk=1.6,Rk=1.2).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,yaw=0,pitch=.25-.35*t,roll=.12*math.sin(t*4)))(at(t)))
    def ex(t,u):
        k=ss(seg(t,tc-.42,tc))**1.4;f=-.75+1.72*k+.05*spr(t-tc,8,6);hz=8.0;pr={}
        for n,q,g in(('R_',1,GRIPR),('L',-1,GRIPL)):b=(-q*math.sin(f),.52,math.cos(f));pr[n]=g(Y,(q*(8.4-2.2*k),-13.2,6.2-.4*k),b,(-q*math.cos(f),.1,-math.sin(f)))
        Y((0,-20.5,-6),pi,t,lean=.20,look=(0,-.2+1.0*ss((t-tc)/.3)),ba=.9-1.2*ss((t-tc)/.25),bh=.8*ss((t-tc)/.25),lid=0,jaw=.4+.4*ss((t-tc)/.2),wind=.6,tm=t*5,**pr);p.pw=1;l.location=at(t)+V((1.4,1.2,1));p.blow(t,(0,.10,-.12),3);H(0,0,t);LO(t,vel=(0,3,4));e=t-tc;sk.data.energy=1800*math.exp(-max(0,e)*8)*(e>0);FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(at(t)+V((0,0,.7))),'hit':(0,-9.4,9.8)};FX['th']=tc
    return show(c,[A],lambda t,u:(V((2.6-.8*u,4.6,3.8+1.6*u))+hh(t,2)+shake(t,tc,.10,5),L3((-.2,-8,6.6),(-.1,-9,10.2),ss(t/1.1)),.05-.05*u),ex)
@shot(23)
def _():
    S=top('storm',hut=0,shaft=1,nolan=(2,3,4,6));c=camera(20,0);Y=Year(hands=0);p=milo8();H=Horn(p,em=.3,L0=.4);LO=Loose(200,((-12,12),(-24,2),(-3,16)),4,.5);facelight(1.3,ty=-15,tz=6);l=light('POINT',(0,0,0),120,'#c8ecff',.4);n=460;SC=Scarf(n,1.35,.16,72,fr=0);SC.o.data.materials[0]=foil(.22,2.6,'big');cn=(0,-18.6)
    a=np.linspace(0,2*pi*2.65,330)+pi*.55;r=np.interp(a,[a[0],a[0]+1.2,a[-1]],[8.6,8.0,7.0]);C=np.stack([cn[0]+np.cos(a)*r*1.02,cn[1]+np.sin(a)*r*.86,-1.4+9.6*(a-a[0])/(a[-1]-a[0])],1)
    A=Act(p,x=-1.0,y=-1.6,yaw=0).K(-1,'rest','angry',**HB,Lp=-.6,Lo=.6,Lf=.9,lean=-.10,Ll=.5,Rl=-.3,Lk=.5).go(lambda t,q:dict(hz=-.06,x=-1.0))
    def ex(t,u):
        g=.10+.90*ss(seg(t,.0,1.15))**.9;sq=ss((t-1.0)/.25);o,f,up=H.mouth();a0=V(o)+V(f)*.13;ST=crom([tuple(a0),tuple(a0+V(f)*.9),tuple(a0+V((-1.6,-3.2,.6))),tuple(C[0]+np.array((0,1.6,.2))),tuple(C[0])],60)[:-1];CC=C.copy();CC[:,0]=cn[0]+(CC[:,0]-cn[0])*(1-.10*sq);CC[:,1]=cn[1]+(CC[:,1]-cn[1])*(1-.10*sq);P_=sampled(np.concatenate([ST,CC]),900);d_=P_[:max(12,int(900*g))];P_=sampled(d_,n);u_=np.linspace(0,1,n);P_[:,2]+=.25*np.sin(u_*38-t*26)*np.clip((u_-.80)/.2,0,1)*(1-sq);m=np.clip(u_*72*g/7,0,1);SC(P_,np.stack([(1-m)*1.0,0*m,m+.05],1),w=np.interp(u_*72*g,[0,1.2,6,60],[.09,.16,1.35,1.35]));H(1,0,t);H.S.o.hide_render=True
        for o_ in H.fe:o_.hide_render=True
        w_=.10*math.sin(t*19)*(1-.6*sq);Y((0,-20.6,-6),pi,t,lean=.10-.10*sq,hy=w_,hr=.10*math.sin(t*9),look=(.7*math.sin(t*9),-.6),lid=0,ba=-.6,bh=.9,jaw=.6,wind=.5,tm=t*6,L=((-6.9,-15.2,2.0+1.8*sq),(-.35,.25,.9),(.6,.7,0),.1),R_=((6.9,-15.2,2.0+1.8*sq),(.35,.25,.9),(-.6,.7,0),.1));Y.mood(0,.6);p.pw=1;l.location=p.root.location+V((1.4,1.2,1.6));p.blow(t,(0,.10,.02),3);LO(t,vel=(-3,-3,1.5));FX['aura']=[(p,1.0)];FX['speed']=1;FX['pts']={'m':tuple(p.root.location+V((0,0,.8)))};FX['sq']=1.02
    return show(c,[A],lambda t,u:(L3((-3.3,3.7,1.7),(-4.9,5.4,4.6),ss(u))+hh(t,2)+shake(t,1.02,.05,6),L3((-.4,-13,3.6),(0,-14,4.4),ss(u)),-.05+.04*u),ex)
@shot(24)
def _():
    skyeve(1,'storm');lowtown9(n=120);mountains(y=-330,w=560,h=88,seed=3,snow=.95,dip=.2);mountains(y=215,w=480,h=80,seed=5,snow=.95);c=camera(25,0);Y=Year(hands=0);p=milo8();H=Horn(p,em=.35);th=.86;LO=Loose(420,((-12,12),(-22,4),(-2,18)),4,.55);area((14,-2,14),4200,'#ffc890',5,(0,-13,9));area((8,-16,3),900,'#8ab0ff',4,(0,-13,9));l=light('POINT',(0,0,0),160,'#c8ecff',.4);fl=light('POINT',(1.5,-9.5,10),0,'#fff0d0',1);K=2.4
    def pose(t):
        e=t-th;k=ss(e/.10);b=1-math.exp(-max(0,e)*2.2);Y((0,-20.0-9.5*b,-6-1.2*b),pi,t,lean=.20-.50*b,hx=-.12*k-.14*b,hr=.05*spr(e,5,3),look=(-.05,(-.15 if e<0 else .2)),lid=0,ba=-.7,bh=.9,jaw=.25+.75*k,wind=.25+.75*k*math.exp(-max(0,e)*.8),tm=t*9,fl=8,L=((-7.4,-13-9*b,3.5+6*b),(-.4,.4,.8),(.6,.7,0),.05),R_=((7.4,-13-9*b,3.5+6*b),(.4,.4,.8),(-.6,.7,0),.05));Y.mood(0,.55 if e<0 else .35)
    pose(0);bpy.context.view_layer.update();NS=None
    def nose():return Y.P((0,-.515,0))
    A=Act(p).K(-1,'rest','angry',**HB,Lp=2.2,Lo=.7,Le=.2,Lf=.9,lean=-.10,Ll=.9,Rl=.4,Lk=1.3,Rk=.9).K(th-.10,'rest','strain',**HB,Lp=2.2,Lo=.7,Le=.2,Lf=.9,lean=.16,Ll=.5,Rl=.2,Lk=.9,Rk=.7).K(th+.5,'rest','dead4',**HB,Lp=.6,Lo=.5,Ll=.5,Rl=.2,Lk=.7,Rk=.5).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,yaw=0,pitch=-.12*seg(t,0,th)))(at(t)))
    def n0():pose(min(1e9,th-.001));return nose()
    N0=n0()
    def at(t):e=t-th;return V((N0.x,N0.y+(.13+.95)*K*.80+.62+.8*(1-ss(t/th))+2.2*(1-math.exp(-max(0,e)*2.5)),N0.z-1.16-1.7*(1-math.sin(min(1,t/th)*pi/2))-1.6*max(0,e)**1.6))
    def ex(t,u):
        pose(t);e=t-th;p.pw=1;l.location=p.root.location+V((1.4,.9,1.6));p.blow(t,(0,.10+.12*(e>0)*math.exp(-max(0,e)*3),.05),3);H((back(seg(t,th-.17,th-.01),.7) if e<0 else max(.0,1-ss((e-.35)/.3))),.8,t,k=K*.80)
        if e<=0:LO(t,vel=(0,-1.5,.3))
        else:LO.tt=t;LO.burst(e+.03,tuple(N0+V((0,-1.5,0))),30,3,1.4,(0,-14,2),1.6)
        fl.data.energy=9000*math.exp(-max(0,e)*6)*(e>0);FX['aura']=[(p,1.0)];FX['pts']={'hit':tuple(N0),'m':tuple(p.root.location+V((0,0,.7)))};FX['th']=th
    def cm(t,u):e=t-th;k=back(seg(t,th,th+.75),.3);return(L3((7.0,N0.y+3.4,N0.z-.6),(31,N0.y+5.5,N0.z+2.5),k)+hh(t,2)+shake(t,th,.24,3),L3((0,N0.y+1.3,N0.z-.3),(0,N0.y-6.6,N0.z-.8),k),-.05+.06*k)
    return show(c,[A],cm,ex)
# ------------------------------------------------------------------ the little doors
def tiphold(Y,tip,pos,call):
    """the giant holds the long hand so that its point is at tip and its grip near pos"""
    b=(V(tip)-V(pos)).normalized();g=V(tip)-b*17.0;w=V(pos)+V((1.5,-1.5,0))
    for _ in range(3):call(dict(w=tuple(w),b=tuple(b),f=(-.6,.8,-.1),s=Y.mn,flat=(.2,.5,1)));w+=(g-Y.mn.M.translation)*.9
    Y.mn(tuple(g),tuple(b),(.2,.5,1))
def calm(Y,t,**k):
    q=dict(lean=.22,look=(-.1,-.9),ba=-.65,bh=.35,lid=.12,wind=.05,tm=0,L=((-5.8,-6.6,1.25),(.1,.95,-.30),(0,-.2,-1),.30),R_=((5.8,-6.6,1.25),(-.1,.95,-.30),(0,-.2,-1),.30));q.update(k);Y((0,-18.4,-8.6),pi,t,**q);Y.mood(0,k.pop('pu',1.05) if 0 else 1.05)
@shot(25)
def _():
    S=top('eve',hut=0);c=camera(27,0);Y=Year(hands=0);v=voice('Y');facelight(.9,ty=-13,tz=6);p=milo8();A=Act(p,x=.02,y=-1.0,yaw=.0).K(-1,'rest','dead4').go();area((-4,2,3),110,'#ffd0a0',1.4,(-.9,-1.2,1));LO=Loose(110,((-8,8),(-13,-4),(0,13)),4,.40);tl=w('he')-.15
    def ex(t,u):j=v(t);k=ss((t-tl)/.35);calm(Y,t,jaw=j*.8,lid=max(.10+.10*(1-k),lids(t,[.05,1.9])),hr=.16*k,hx=.02,bh=.2+.6*k,look=(-.25,-.95),ba=-.55-.3*k);p.blow(t,(.02,.02,.01),1.3);LO(t,vel=(.5,.3,-1.1))
    return show(c,[A],lambda t,u:(L3((1.35,4.2,1.75),(1.0,3.4,1.75),ss(u))+hh(t),(-.05,-12,5.0),0),ex)
@shot(26)
def _():
    skyeve(1,'eve');lowtown9(n=110);mountains(y=-330,w=560,h=88,seed=3,snow=.95,dip=.2);c=camera(25,0);Y=Year(hands=0);p=milo8();to=.42;l=light('POINT',(0,-12.6,1.7),0,'#ffc870',.5);area((7,-5,7),700,'#ffc890',3,(0,-13,1.5));area((-7,-6,5),420,'#8ab0ff',3,(0,-12,1));LO=Loose(50,((-6,6),(-13,-6),(-3,8)),4,.34);Y.inn.data.materials[0]=glow('#ff9a3a',.50,'inn2');NM_={x.name for x in Y.b.children_recursive};g=empty(Y.b,(0,-4.62,5.70));cake8(g,.62);cd=candles(g,'10',1.0,1.9);[ball(.24,(x,-4.45,z),pbr('bln%d'%i,['#e8303a','#ffc83a','#3a8ae8','#4ac08a'][i],.12,Coat_Weight=1),Y.b,seg=22,scale=(1,1,1.18)) for i,(x,z) in enumerate(((-.95,8.35),(.95,8.25),(-.80,7.75),(.85,7.65)))];text('HAPPY 10',.42,(0,-4.50,8.62),pbr('bnr2','#ffe08a',.35,Emission_Color='#ffd060',Emission_Strength=.8),Y.b,ext=.03);KD_=[x for x in Y.b.children_recursive if x.name not in NM_];PM=(-4.4,-10.6,-.95)
    A=Act(p,x=-.55,y=-10.6,z=-.36,yaw=.12).K(-1,'rest','flat').K(to+.6,'rest','flat',hp=-.05,Lp=.1).go()
    def ex(t,u):o=back(seg(t,to,to+.55),.9);Y((0,-18.4,-6.2),pi,t,lean=.03,look=(0,-1),ba=-.6,lid=.3,doors=o,wind=.05,L=(PM,(.96,-.05,.0),(0,0,1),.10),R_=((6.8,-13.5,-1.5),(0,.5,-.8),(-.9,.2,0),.3));cd(t,int(o>.25));[setattr(x,'hide_render',not o>.25) for x in KD_];l.data.energy=150*o;p.blow(t,(.0,.05*o,.02),1.5);LO(t,vel=(.4,1.0,-.7));FX['pts']={'k':(0,-13.4,1.3)};FX['op']=to
    return show(c,[A],lambda t,u:(L3((2.4,-5.0,1.4),(1.4,-6.2,1.15),ss(u))+hh(t),L3((-.20,-13,1.15),(-.28,-13.4,1.10),ss(u)),0),ex)
@shot(27)
def _():
    party(banner='HAPPY 10');grade(hd=0,bloom=.20,ev=1.12,sat=1.02,warm=1.5);c=camera(34,1.8);table9(0,-.62,1.9,.80,.60,cl='#f4ece0');g=empty(None,(-.56,-.62,.66));cake8(g,.25);cd=candles(g,'10',.40,.75);p=speak(milo8(),'M');o=oldman8();h=hatcone(p.hc,p.H/2+.145,'#e8303a','#ffffff',1.0,0,.12);h2=hatcone(o.hc,o.H/2+.222,'#3a8ae8','#ffd84a',.9,0,-.15);tq=1.35
    A=Act(p,y=.05).K(-1,'up','grin',talk=1,hp=-.10).K(.9,'up','grin',talk=1,hp=-.14,hr=.06).K(1.55,'cheeks','joy',hp=-.03).go(lambda t,q:dict(hz=.05*abs(math.sin(t*7))*(t<1.4)));B=Act(o,x=.52,y=.70,z=.06,yaw=.14).K(-1,'hold','joy').K(tq-.1,'hold','smile',hy=.0).K(tq+.25,'rest','tiredsmile',hp=.14,hy=-.30,gx=-.7).go();keyl(1.9,-2.4,2.3,60,'#ffe0b8',1.0,(.5,.7,1.5));CF=Loose(40,((-2,2),(.2,1.4),(0,3.4)),7,.07,.3,pbr('conf','#ffd23a',.5,Emission_Color='#ffd23a',Emission_Strength=.4))
    return show(c,[A,B],lambda t,u:(L3((-.10,-3.5,1.35),(.18,-3.1,1.50),ss((t-1.2)/.9))+hh(t,.6),L3((.10,0,1.28),(.34,.3,1.45),ss((t-1.2)/.9)),0,L3((3.5,0,0),(3.75,0,0),ss((t-1.25)/.5)).x),lambda t,u:(cd(t),CF(t,vel=(.1,0,-.8)),p.blow(t)))
@shot(28)
def _():
    S=top('eve',hut=0,nolan=(1,));c=camera(21,0);Y=Year(hands=1);facelight(.9,ty=-13,tz=6);o=oldman8();area((-5,4,4),260,'#ffd0a0',1.6,(0,-.6,1.2));LO=Loose(60,((-8,8),(-13,4),(0,12)),4,.40);tj=1.72;UP=dict(Rp=2.75,Ro=.05,Re=.15,Rf=.05)
    def at(t):e=max(0,t-tj)/1.0;return V((0+3.1*e*1.15,-.6+6.4*e*1.15,4.6*e-9.0*e*e*(1.0)))
    A=Act(o,yaw=0).K(-1,'rest','flat',**UP,Lp=-.1,Lo=.25).K(.95,'rest','flat',**UP,Lp=-.1,Lo=.25,hy=.75).K(1.45,'wave','smile',hp=-.1).K(tj-.12,'rest','peace',Ll=.5,Rl=.5,Lk=.9,Rk=.9,Rp=2.2,Re=1.2).K(tj+.1,'up','peace',Ll=.7,Rl=.5,Lk=.4,Rk=.5).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,hz=q['hz']-.10*pulse(t,tj-.3,tj),pitch=-.55*ss((t-tj)/.7)))(at(t)))
    def ex(t,u):
        k=ss((t-1.30)/.45);h=onhand(o,1,(0,-.02,-.17)) if t<1.3 else V((.17,-.62,1.78));tp=h+V((0,0,.05+.012*math.sin(t*23)))+V((.8,-.6,4.2))*k
        tiphold(Y,tp,V((4.2,-15.2,8.2))+V((.6,0,2.5))*k,lambda R:calm(Y,t,jaw=.05+.25*ss((t-1.9)/.3),hr=.22*ss((t-1.95)/.35),look=(-.1+.9*ss((t-1.9)/.3),-.95),ba=.25-1.0*k,bh=.5*k,R_=R,lid=max(.1,lids(t,[1.5]))));LO(t,vel=(.6,.3,-1.0));FX['pts']={'k':tuple(tp)}
    return show(c,[A],lambda t,u:(L3((-2.3,3.4,1.0),(-2.9,4.3,1.5),ss(u))+hh(t),L3((.35,-5,3.0),(1.1,-5,3.0),ss((t-1.4)/.9)),0),ex)
@shot(29)
def _():
    skyeve(1.1,'eve');lowtown9(-62,190,9,0,0,1,75);c=camera(26,2.6);o=oldman8();LO=Loose(70,((-4,4),(-4,4),(-9,3)),4,.34);area((-3,-2,5),330,'#ffd0a0',1.6,(0,0,0));area((3,3,2),90,'#9ab4ff',1.5,(0,0,0));bpy.data.worlds
    A=Act(o,x=0,y=-.25,z=-.1).K(-1,'rest','peace',Lp=2.6,Le=2.1,Lo=.55,Rp=2.6,Re=2.1,Ro=.55,Ll=.35,Rl=.10,Lk=.55,Rk=.25).go(lambda t,q:dict(pitch=-1.45+.06*math.sin(t*2),roll=.08*math.sin(t*1.6),yaw=.35-.25*t,z=.05*math.sin(t*3)))
    return show(c,[A],lambda t,u:(V((.35-.2*u,.2,3.9-.35*u))+hh(t,2),(0,.62,0),.25-.35*u,3.6),lambda t,u:(LO(t,vel=(.6,.3,9)),o.blow(t,(0,-.05,.10),4),FX.__setitem__('fall',1)))
# ------------------------------------------------------------------ letting go
@shot(30)
def _():
    S=top('eve',hut=1);c=camera(25,0);o=speak(oldman8(),'G');to=.12;l=light('POINT',(2.75,2.3,1.6),0,'#ffb050',.3);area((-4,-3,4),240,'#ffd0a0',1.8,(1.5,1,1.2))
    A=Act(o).K(-1,'fists','yell',talk=1).K(.72,'rest','worry',Rp=1.5,Re=.2,Ro=.2,Rf=.05,talk=1,lean=.10).go(lambda t,q:(lambda k:dict(x=2.75-1.75*k,y=2.55-2.1*k,yaw=-.72*(1-.5*k),run=1.0*(1-ss((t-.62)/.2)),ph=t*2.9))(ss(seg(t,.10,.78))))
    def ex(t,u):q=back(seg(t,to-.10,to+.10),1.5);S.dr.rotation_euler=(0,0,-2.1*q);l.data.energy=120*q;[setattr(x,'hide_render',t<.10) for x in o.root.children_recursive];o.blow(t,(0,.06,0),2);FX['pts']={'k':(2.8,2.6,1.0)}
    return show(c,[A],lambda t,u:(V((-.3+.2*u,-3.7+.2*u,1.30))+hh(t)+shake(t,to,.05,6),L3((1.9,1.5,1.35),(1.0,.5,1.35),ss(t/.8)),-.02),ex)
@shot(31)
def _():
    S=top('eve',hut=0);c=camera(39,1.9);o=speak(oldman8(),'G');keyl(-2.4,-2.8,2.4,52,'#ffd0a0',1.2,(0,0,1.3));area((2.6,1.8,3),90,'#8ab0ff',1.2,(0,0,1.3));LO=Loose(26,((-3,3),(.6,6),(0,4)),9,.30);t1=w("wasn't")
    A=Act(o,yaw=.12).K(-1,'rest','sad',hp=.16,gy=-.8,talk=1,Lp=.7,Rp=.7,Le=1.3,Re=1.3,Lo=-.28,Ro=-.28).K(t1-.15,'rest','sad',hp=.10,gy=-.5,talk=1,Lp=.7,Rp=.7,Le=1.3,Re=1.3,Lo=-.28,Ro=-.28).K(t1+.35,'rest','tearsmile',hp=.02,hy=-.10,gx=-.6,gy=-.5,talk=1,tr=0,Lp=.7,Rp=.7,Le=1.3,Re=1.3,Lo=-.28,Ro=-.28).go()
    return show(c,[A],lambda t,u:(V((-.30+.1*u,-3.25+.45*u,1.32))+hh(t,.6),(.02,0,1.34),0,3.0-.4*u),lambda t,u:(LO(t,vel=(.4,.2,-.7)),o.blow(t,(.02,0,0),1.3)))
@shot(32)
def _():
    S=top('eve',hut=0);c=camera(42,1.9);p=speak(milo8(),'M');H=Horn(p,em=.12);H2=Horn(p,em=.12);keyl(2.2,-2.8,2.2,46,'#ffd0a0',1.2,(0,0,1.2));area((-2.6,1.8,3),90,'#8ab0ff',1.2,(0,0,1.2));A=Act(p,yaw=.10).K(-1,'rest','flat',hp=-.18,hy=.10,talk=1,gy=.4).K(.55,'rest','smile',hp=-.20,hy=.10,talk=1,gy=.4,Rp=1.35,Re=.55,Ro=.0,Rf=.8).go()
    def ex(t,u):hornhand(H,p,t,0,(-.55,-1,.45));b=onhand(p,1,(0,-.035,-.085));H2(0,0,t,at=(b,V((.65,-1,.45)),V((0,0,1))));p.blow(t,(.02,0,.01),1.3)
    return show(c,[A],lambda t,u:(V((.25-.1*u,-3.1+.25*u,1.30))+hh(t,.5),(-.02,0,1.16),0,2.9-.25*u),ex)
@shot(33)
def _():
    S=top('eve',hut=0);c=camera(31,2.2);p=milo8();o=oldman8();H=Horn(p,em=.25);G2=Horn(o,em=.25);tb=1.18;keyl(-2.8,-3.4,2.6,85,'#ffd0a0',1.3,(0,0,1.2));area((3,2,3),130,'#8ab0ff',1.4,(0,0,1.2));l=light('POINT',(0,-1.6,1.4),0,'#ffd070',.5);CF=[Loose(90,((-3,3),(-3,3),(0,4)),20+i,.10,.35,pbr('cf%d'%i,c_,.5,Emission_Color=c_,Emission_Strength=.45)) for i,c_ in enumerate(('#ffd23a','#ff5a8a','#4ad8ff'))]
    IN=dict(**HB);A=Act(p,x=-.42,y=0,yaw=.10).K(-1,'rest','dead4',**IN,hy=-.35,gx=.8).K(.55,'rest','peace',**IN,hp=-.10).K(tb-.10,'rest','peace',**IN,hp=-.18,lean=-.08).K(tb+.02,'rest','strain',**IN,hp=.02,lean=.10).go();B=Act(o,x=.44,y=.10,z=-.22,yaw=-.10,Ll=1.2,Lk=1.9,Rl=.0,Rk=1.4).K(-1,'rest','tiredsmile',**IN,hy=.35,gx=-.8).K(.55,'rest','peace',**IN,hp=-.10).K(tb-.10,'rest','peace',**IN,hp=-.18,lean=-.08).K(tb+.02,'rest','strain',**IN,hp=.02,lean=.10).go()
    def ex(t,u):
        k=back(seg(t,tb,tb+.12),1.1);H(k,.9*(k>.5),t);G2(k,.9*(k>.5),t+.3);l.data.energy=150*math.exp(-max(0,t-tb)*2)*(t>tb);[q.__setattr__('tt',t) or q.burst(t-tb,((-.42,.44,0)[i],-1.6,1.15),5.5,3.0,2.5,(0,-3,1),.1) for i,q in enumerate(CF)];p.blow(t,(0,.04*k,0),1.5);o.blow(t,(0,.04*k,0),1.5);FX['pts']={'hit':(0,-1.7,1.2)};FX['th']=tb
    return show(c,[A,B],lambda t,u:(V((-.15+.1*u,-4.1-.25*back(seg(t,tb,tb+.4),1),1.28))+hh(t,.6)+shake(t,tb,.03,6),(.02,0,1.18),0,4.0),ex)
@shot(34)
def _():
    S=top('eve',hut=0);c=camera(28,0);Y=Year(hands=0);v=voice('Y');facelight(1.0,ty=-13,tz=6);LO=Loose(420,((-7,7),(-20,-9),(-6,12)),4,.62,.25);l=light('POINT',(0,-11,5),0,'#ffd070',2);tv=2.25
    def ex(t,u):
        j=v(t);k=ss((t-.2)/.5);g=seg(t,1.15,2.5);calm(Y,t,jaw=j*.8+.06*k,lid=.22+.70*ss((t-1.75)/.5),slid=.35*ss((t-1.75)/.5),hr=.06*math.sin(t*1.3),hx=.05,ba=-.75,bh=.5,look=(-.1,-.9),wind=.1+.7*g,gone=g,doors=0);LO.b=np.array(((-7,7),(-20,-9),(-6,12)),float);LO(t,vel=(.5,1.5,1.0),d=(0,2*t,14*g*g*1.6),k=ss(g*3));l.data.energy=2600*ss((t-1.6)/.9);FX['out']=ss((t-tv)/.4);FX['pts']={'k':(0,-12.5,5.4)}
    return show(c,[],lambda t,u:(L3((-3.4,2.6,1.7),(-2.2,1.6,2.6),ss(u))+hh(t),(.1,-12,5.4),0),ex)
FWC=['#ffcf5a','#ff5a8a','#5ad8ff','#b88aff','#7affa0','#ff8a3a']
def works(L,R0=17):return [(Firework((x,y,z),R0*k,FWC[i%6],120,i+3,8,i%2),Rocket((x*.8,y,-32),(x,y,z)),t0) for i,(x,y,z,k,t0) in enumerate(L)]
def runworks(FW,t):
    for f,r,t0 in FW:f(t-t0);r((t-t0+.7)/.7)
@shot(35)
def _():
    S=top('eve',hut=0);c=camera(22,0);p=milo8();o=oldman8();FW=works([(-14,-52,26,1.0,-.10),(15,-60,34,1.15,.22),(0,-56,44,1.3,.55),(-22,-66,42,1.0,.95),(20,-58,18,.9,1.25),(-4,-50,20,.8,1.5)]);A=Act(p,x=-.55,y=-1.6,yaw=.10).K(-1,'rest','smile',hp=-.35,Rp=.25,Ro=.35).go();B=Act(o,x=.42,y=-1.6,yaw=-.10).K(-1,'rest','smile',hp=-.35,Lp=.25,Lo=.35).go();area((-3,3,3),60,'#ffd0a0',1.5,(0,-1.6,1));CF=Loose(120,((-6,6),(-9,4),(0,9)),7,.13,.3,pbr('conf','#ffd23a',.5,Emission_Color='#ffd23a',Emission_Strength=.4))
    return show(c,[A,B],lambda t,u:(L3((.3,4.6,1.15),(.1,3.6,1.35),ss(u))+hh(t),L3((0,-12,5.0),(0,-12,5.4),ss(u)),0),lambda t,u:(runworks(FW,t),CF(t,vel=(.5,0,-1.2)),p.blow(t,(.02,0,.01),1.4),o.blow(t)))
@shot(36)
def _():
    p=rexdesk('SAME');c=camera(35,2.0);g=paper('',.80,1.0,None,.1);g.scale=(.72,)*3;text('What year is it?',.092,(0,-.012,.34),pbr('inkp','#2a2030',.6),g,ext=.001);text('same',.26,(-.02,-.012,.06),pbr('blu','#2a4ab8',.5),g,ext=.001).rotation_euler=(pi/2,-.08,0);f=text('F',.50,(.17,-.02,-.26),pbr('redpen','#e0141e',.4,Emission_Color='#e0141e',Emission_Strength=.2),g,ext=.003);ts=w('failed')+.05
    A=Act(p,y=.05,z=-.10).K(-1,'rest','grin',Lp=.55,Rp=.55,Le=1.15,Re=1.15,Lo=.02,Ro=.02,Lf=.7,Rf=.7,hp=.0).K(ts+.25,'rest','smug',Lp=.55,Rp=.55,Le=1.15,Re=1.15,Lo=.02,Ro=.02,Lf=.7,Rf=.7,hr=.08).go()
    def ex(t,u):a=onhand(p,0);b=onhand(p,1);m=(a+b)/2;g.location=(m.x,m.y-.06,m.z+.03);g.rotation_euler=(-.12,.03*math.sin(t*2),0);k=seg(t,ts-.07,ts);f.scale=(2.4-1.4*k,)*3 if k>0 else(.001,)*3;f.rotation_euler=(pi/2,-.2,0);FX['ts']=ts
    return show(c,[A],lambda t,u:(V((-.1+.1*u,-3.0+.25*u,1.45))+hh(t,.5)+shake(t,ts,.02,9),(0,0,1.28),0,2.6),ex)
@shot(37)
def _():
    S=top('eve',hut=0);c=camera(38,1.9);B=Baby(1.75);p=milo8();o=oldman8();FW=works([(-20,60,34,1.1,-.3),(16,66,40,1.2,.5),(2,70,30,1.0,1.2)]);pg=[];keyl(-1.8,-3.2,1.8,34,'#ffd8a8',.9,(0,-1.0,.5));area((2.4,1.0,2.6),70,'#9ab4ff',1.2,(0,0,.8));SQ=dict(Ll=1.75,Rl=1.75,Lk=2.35,Rk=2.35)
    A=Act(p,x=-.50,y=.10,yaw=.30,hz=-.34).K(-1,'cheeks','flat',**SQ,lean=.42,hp=.02,gx=.3,gy=-.6).K(1.2,'cheeks','smile',**SQ,lean=.45,hp=.04,gx=.3,gy=-.6).go();C=Act(o,x=.52,y=.18,yaw=-.30,hz=-.34).K(-1,'hold','smile',**SQ,lean=.42,hp=.05,gx=-.3,gy=-.6).K(1.2,'hold','joy',**SQ,lean=.45,hp=.07).go();tw_=1.05
    def ex(t,u):op=1-max(pulse(t,.18,.36),pulse(t,1.5,1.66));k=ss((t-.62)/.2);B((0,-1.15,.0),0,t,op=op,wave=k,ring=pulse(t,tw_,tw_+.35),mo=.3+.7*pulse(t,tw_,tw_+.5),roll=.10*math.sin(t*3));[q(0,vel=(0,0,0)) for q in pg];p.blow(t,(0,0,0),1);o.blow(t,(0,0,0),1);runworks(FW,t);FX['ring']=tw_
    return show(c,[A,C],lambda t,u:(V((-.10+.1*u,-3.25+.35*u,.62))+hh(t,.5),(0,-.9,.52),0,2.15-.3*u),ex)
@shot(38)
def _():
    S=plaza9(ty=32,h=30,tm=(0,0),lamps=((-1,-2),(1,5)),bnt=1);c=camera(20,0);FW=[(Firework((x,y,z),13*k,FWC[i%6],110,i+3,8,i%2),t0) for i,(x,y,z,k,t0) in enumerate(((-15,52,46,1.0,-.2),(16,56,52,1.2,.25),(-4,60,62,1.3,.75),(20,50,36,.9,1.2),(-19,54,34,1.0,1.6)))];MK=[baker8,teacher8,rex8,lambda:folk8(0),lambda:folk8(1),lambda:folk8(3),lambda:folk8(4)];XY=[(-1.15,2.3),(1.10,2.5),(0,3.7),(-2.35,3.9),(2.3,4.1),(-1.25,5.4),(1.35,5.6)];AA=[]
    for i,(m,(x,y)) in enumerate(zip(MK,XY)):q=m();AA.append(Act(q,x=x,y=y,yaw=pi+.25*(-1)**i).K(-1,'point','joy',hp=-.45,Rp=2.55,Ro=.25,Re=.1,Rf=(.0),Lp=.4 if i%2 else 2.5,Lo=.3).go(lambda t,z,i=i:dict(hz=.05*abs(math.sin(t*6.5+i)))))
    keyl(-3.5,-3.0,4.2,240,'#ffd0a0',2,(0,3.5,1.2));CF=[Loose(130,((-7,7),(-1,16),(0,12)),7+i,.13,.3,pbr('conf%d'%i,c_,.5,Emission_Color=c_,Emission_Strength=.4)) for i,c_ in enumerate(('#ffd23a','#ff5a8a'))]
    return show(c,AA,lambda t,u:(L3((.2,-3.0,1.35),(.0,-1.6,2.3),ss(u))+hh(t),L3((0,16,8.0),(0,24,15.5),ss(u)),0),lambda t,u:([f(t-t0) for f,t0 in FW],[q(t,vel=(.4,0,-1.4)) for q in CF]))
@shot(39)
def _():
    S=top('dawn',hut=0);c=camera(26,0);p=milo8();o=oldman8();B=Baby(1.25);tr=2.42;A=Act(p,x=-.46,y=-2.0,yaw=.04).K(-1,'rest','smile',Rp=.18,Ro=.34,Re=.05,Rf=.6,hp=-.05).K(1.0,'rest','smile',Rp=.18,Ro=.34,Re=.05,Rf=.6,hy=.45,hp=-.15).K(tr+.03,'rest','shock',Rp=.18,Ro=.34,Re=.05,Rf=.6,hy=.6,hp=-.25).go(lambda t,q:dict(hz=.10*pulse(t,tr,tr+.25)));C=Act(o,x=.36,y=-2.0,yaw=-.04).K(-1,'rest','smile',Lp=.12,Lo=.30,Le=.05,Lf=.6).K(.8,'rest','smile',Lp=.12,Lo=.30,Le=.05,Lf=.6,hy=-.40,hp=.06).K(tr+.03,'rest','shock',Lp=.12,Lo=.30,Le=.05,Lf=.6,hy=0,hp=-.10).go(lambda t,q:dict(hz=.12*pulse(t,tr,tr+.25)));area((-3,3.5,3),70,'#ffd8b0',2,(0,-2,1.2));LO=Loose(36,((-7,7),(-14,2),(-2,10)),4,.34)
    def ex(t,u):
        bpy.context.view_layer.update();h=o.hc.matrix_world@V((0,.02,o.H*.40+.235));k=pulse(t,tr,tr+.5);B(tuple(h+V((0,0,-.01+.07*abs(math.sin(t*30))*k))),pi+.1,t,op=1 if t>tr or t<1.6 else 1-.9*ss((t-1.6)/.3),ring=1 if t>tr else 0,mo=k,wave=k);p.blow(t,(.05,-.02,.01),1.6);o.blow(t,(.04,-.02,0),1.5);LO(t,vel=(.8,-.6,.7));FX['ring']=tr
    return show(c,[A,C],lambda t,u:(L3((.25,1.9,1.55),(.10,3.2,1.75),ss(t/2.3))+hh(t),L3((-.02,-6,1.75),(0,-6,1.9),ss(t/2.3)),0),ex)
