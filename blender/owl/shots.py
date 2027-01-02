from kit13 import *
SHOTS.clear()
BASE['blink']=0                                                    # nobody blinks in this town, unless he loses
def area(p,e,c,s,look):return light('AREA',p,e,c,s,look=look)
def voice(who):
    sp=speak(type('q',(),{})(),who).vis;return lambda t:min(1,sum(sp(t+k)[0]*w_ for k,w_ in((-.06,.2),(-.03,.25),(0,.3),(.03,.25)))*1.25)
def shk3(t,a=.03):return V((a*math.sin(t*47),0,a*math.sin(t*53)))
def owl(wings='fold',k=4.0,**q):Owl.K=k;return Owl(wings,**q)
def headat(O,P_,t,yaw=0,pitch=0,**k):
    """puts the middle of her head at P_"""
    hd_=k.get('hd',(0,0,0));o=V((hd_[0],-.12+hd_[1],O.HZ+k.get('hz',0)+hd_[2]))*O.K;R3=MX.Rotation(yaw,3,'Z')@MX.Rotation(k.get('roll',0),3,'Y')@MX.Rotation(pitch,3,'X');O(tuple(V(P_)-R3@o),yaw,t,pitch,**k)
def eyelight(e=900,c='#ffc860',n=2):return [light('POINT',(0,0,0),e,c,.8) for _ in range(n)]
def seteyes(O,L_,k=1,e=900,d=1.2):
    for i,l in enumerate(L_):l.location=O.P(((-1,1)[i]*O.EX,O.EY-d,O.EZ));l.data.energy=e*k
gold=lambda p=(0,0,1),e=220,frm=(-1.2,-3.2,4.2),s=.9:area(frm,e,'#ffc85a',s,p)
def cool(p=(0,0,1),e=90,frm=(2.6,2.2,2.6)):return area(frm,e,'#8ab4ff',1.4,p)
def put(p,x,y,yaw=0,pose='rest',face='flat',z=2.6,dy=None,**k):
    """a statue: one pose for the whole shot"""
    stonify(p);A=Act(p,x=x,y=y,yaw=yaw).K(-1,pose,face,**k).go();p.st(z);return A
# ------------------------------------------------------------------ the rule
@shot(0)
def _():
    S=roofs(moon=(-58,300,128,30));c=camera(24,0);O=owl('fold',4.7,legs=0);p=milo8();EL=eyelight(1500);LO=Loose(40,((-9,9),(2,20),(-2,14)),3,.12,.05,pbr('downf','#f4f2ff',.8));area((-9,-7,9),900,'#ffd0a0',3,(0,12,5));area((14,6,16),5000,'#9ac0ff',5,(0,22,6));keyl(-2.4,-3.4,2.2,70,'#ffd0a0',1.2,(-.3,0,1.2));area((2.2,2.6,2.6),80,'#8ab4ff',1.2,(-.3,0,1.2));A=Act(p,x=-.62,y=-.05,z=.05,yaw=.14).K(-1,'rest','dead4').K(1.7,'rest','dead4',hy=-.10).go()
    def ex(t,u):
        r=back(seg(t,.0,.42),1.1);tl=ss((t-1.12)/.34);headat(O,(1.3,21-5.5*ss((t-1.35)/1.6),-1.6+8.3*r-.5*ss((t-1.35)/1.6)),t,pitch=.22,hp=-.02,hr=.62*tl+.03*spr(t-1.46,3,5),lid=.55*(1-ss((t-.16)/.14)) ,look=(-.05,-.55),pu=.80+.45*spr(t-.34,2.5,5)+.0,ba=.9,ear=.1*spr(t-.4,3,4));seteyes(O,EL,1,1500);LO(t,vel=(1.2,-1.0,-1.1));p.blow(t,(.02,-.05*math.exp(-abs(t-.35)*4),.01),1.4);FX['pts']={'e0':tuple(O.ep(0)),'e1':tuple(O.ep(1))};FX['eye']=1
    return show(c,[A],lambda t,u:(L3((.30,-4.0,1.05),(.10,-3.35,1.12),ss(u))+hh(t)+shake(t,.36,.05,5),L3((0,8,3.6),(0,8,3.9),ss(u)),-.02),ex)
@shot(1)
def _():
    S=roofs(own=0,moon=(40,-300,110,28));c=camera(23,0);O=owl('spread',2.7);B=Beam(.55,9000);area((-20,-30,30),9000,'#ffd0a0',8,(0,0,10));area((25,-10,34),12000,'#9ac0ff',8,(0,0,10))
    def ex(t,u):
        q=u*u*(1.6-.6*u);P_=L3((5,32,15.5),(-3.0,-22,11.5),q);f=FLY(t,.95,2.2,.50);headat(O,tuple(P_+V((0,0,.5*math.sin(t*6)))),t,pitch=1.18,hp=-1.06,wp=-1.18,roll=.16-.3*u,flap=f,look=(0,-.5),pu=.6,ba=.9,feet=0)
        for i in(0,1):O.foot(i,((-1,1)[i]*.55,.55,.55),pitch=1.2,c=.55,world=0)
        g=V((P_.x+7*math.sin(t*2.6+.4),P_.y-15-4*u,-9.5));B([O.ep(0),O.ep(1)],tuple(g),3.2,1.0,.7);FX['pts']={'e0':tuple(O.ep(0)),'e1':tuple(O.ep(1))};FX['eye']=.8
    return show(c,[],lambda t,u:(V((-1.5,-37+3*u,3.6))+hh(t,2),L3((3.5,20,11.5),(-1.5,-10,13.5),ss(u)),.05-.1*u),ex)
def beamon(x,y,frm=(-7.5,-3.2,11),r=1.15,e=.42,lamp=9000):
    B=Beam(e,lamp,'#ffca86',n=1);f=V(frm);return lambda k=1.0,o=(0,0):B([f],(x+o[0],y+o[1],.0),r,k,.25)
def nightsq(**k):
    S=square13('night',**k);sc.world.node_tree.nodes['Background'].inputs[1].default_value*=.62
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.data.type=='SUN':o.data.energy*=.50
    return S
@shot(2)
def _():
    nightsq();c=camera(34,2.4);p=teacher8();b=beamon(0,0);A=Act(p,x=0,y=0,yaw=.10).K(-1,'fists','shock',mo=.25,hp=-.24,ez=1.25,gy=.6).K(.45,'fists','worry',hp=-.24,ez=1.25,gy=.6,ba=-.4,Lp=.5,Le=1.5,Rp=1.5,Re=1.6,Ro=.10,Rf=.0).K(1.15,'fists','worry',hp=-.20,ez=1.15,gy=.6,eo=.75,ba=.6,lean=.06,Rp=1.5,Re=1.6,Ro=.1,Rf=0).go(lambda t,q:dict(x=.012*math.sin(t*44)*(t>.5),hr=.02*math.sin(t*37)*(t>.5)));gold((0,0,1.2),170);cool()
    return show(c,[A],lambda t,u:(V((-.5+.25*u,-3.7+.75*ss(u),1.62))+hh(t,.6),(0,0,1.10),.02,3.6-.7*ss(u)),lambda t,u:(b(1.0),p.blow(t,(0,.03,.01)),FX.__setitem__('pts',{})))
def turn(p,th,t,h=2.0,d=.24):p.st(-.4+(h+.5)*seg(t,th,th+d) if t>=th else -9)
@shot(3)
def _():
    nightsq();c=camera(48,2.2);p=stonify(teacher8());b=beamon(0,0);tb=.22;sp=Splash(60,4,(.02,.07),'#b8b0b0');K_=dict(Lp=.5,Le=1.5,Rp=1.5,Re=1.6,Ro=.10,Rf=.0);A=Act(p,x=0,y=0,yaw=.10).K(-1,'fists','strain',**{**K_,'hp':-.16,'eyes':'dot','eo':.45,'ez':1.1}).K(tb,'fists','sleep',**K_,hp=-.14,ms=-.4).go(lambda t,q:dict(x=.014*math.sin(t*48)*(t<tb)));gold((0,0,1.2),170);cool()
    def ex(t,u):turn(p,tb+.10,t);b(1.0);sp(t-tb-.24,(0,-.05,.1),1.6,2.4,7,.35);FX['pts']={'hit':(0,-.3,.9),'gr':(0,0,0)};FX['th']=tb+.24
    return show(c,[A],lambda t,u:(V((-.22,-3.1-.25*ss((t-.35)/.3),1.55))+shake(t,tb+.26,.05,7)+hh(t,.4),(0,0,1.15),.02,3.0),ex)
@shot(4)
def _():
    nightsq();c=camera(40,2.4);p=baker8();G_=shades(p);b=beamon(0,0);A=Act(p,x=0,y=0,yaw=-.05).K(-1,'hips','smug',hp=-.10,ms=.9).K(.55,'hips','grin',hp=-.16,hr=.10,ms=1,mo=.25).go(lambda t,q:dict(hy=.12*math.sin(t*4)));gold((0,0,1.2),180);cool()
    return show(c,[A],lambda t,u:(V((.55-.35*u,-3.6+.5*ss(u),1.12))+hh(t,.6),(0,0,1.22),-.03,3.4-.5*ss(u)),lambda t,u:(b(1.0),FX.__setitem__('pts',{})))
@shot(5)
def _():
    nightsq();c=camera(34,2.2);p=baker8();G_=shades(p);O=owl('fold',2.0,body=0,long=1);O.b.hide_render=True;[setattr(o,'hide_render',True) for o in O.b.children_recursive];b=beamon(0,0);tg=.50;tl=.78;A=Act(p,x=0,y=0,yaw=0).K(-1,'hips','grin',hp=-.10,ms=1,mo=.1).K(.30,'hips','flat',hp=-.16).K(tl+.05,'rest','shock',hp=-.05,mo=.4,ez=1.3).K(1.25,'rest','worry',hp=-.12,ez=1.3,gy=.6).go();gold((0,0,1.2),180);cool();S0=[o for o in O.leg]
    def ex(t,u):
        bpy.context.view_layer.update();h=p.hc.matrix_world@V((0,-p.D/2-.05,.02));q=ss(seg(t,.0,tg));up=max(0,t-tl);dz=2.6*(1-q)+.35*spr(t-tg,3,6)*.2+3.6*up*up*1.8+.12*ss(up*6);k=1.25;cl=ss(seg(t,tg-.05,tl-.04))
        O.foot(1,(0,0,-90),k=k);O.foot(0,(h.x,h.y-.30,h.z+.58*k+dz),yaw=pi/2+.06*math.sin(t*5),k=k)
        for a1,a2 in O.leg[0][2]:a1.rotation_euler=(-.10+.12*cl,0,0);a2.rotation_euler=(1.15+.62*cl,0,0)
        if t>tl:G_.matrix_world=MX.Translation((0,0,3.6*up*up*1.8+.12*ss(up*6)))@p.hc.matrix_world@MX.Rotation(.25*math.sin(up*9),4,'Y');bpy.context.view_layer.update()
        b(1.0);FX['pts']={}
    return show(c,[A],lambda t,u:(V((.35-.2*u,-3.7+.2*u,1.15))+hh(t,.6),L3((0,0,1.55),(0,0,1.45),ss(u)),-.02,3.6),ex)
REXT=dict(ez=1.55,ba=-.2,bh=1.0,mo=.0)
@shot(6)
def _():
    nightsq();c=camera(36,2.4);p=rex8();T_=tape13(p);b=beamon(0,0);A=Act(p,x=0,y=0,yaw=.10).K(-1,'up','grin',**{**REXT,'mo':.3},Le=1.9,Re=1.9,Lp=1.5,Rp=1.5,Lo=1.2,Ro=1.2,Lf=1,Rf=1,hp=-.06).K(.70,'hips','smug',**REXT,hp=-.10,hr=-.10).K(1.30,'fists','grin',**{**REXT,'mo':.2},hp=-.14,lean=-.05,Le=1.8,Re=1.8,Lp=1.4,Rp=1.4,Lo=1.1,Ro=1.1,Lf=1,Rf=1).go(lambda t,q:dict(hz=.012*math.sin(t*30)*(t>1.3)));gold((0,0,1.4),180);cool((0,0,1.3))
    return show(c,[A],lambda t,u:(V((-.45+.35*u,-4.1+.95*ss(u),1.35))+hh(t,.6),L3((0,0,1.32),(0,0,1.50),ss(u)),.03,3.9-.9*ss(u)),lambda t,u:(b(1.0),FX.__setitem__('pts',{})))
@shot(7)
def _():
    nightsq();c=camera(52,2.2);p=stonify(rex8());T_=tape13(p);b=beamon(0,0);tb=.62;sp=Splash(60,4,(.02,.07),'#b8b0b0');AR=dict(Le=1.8,Re=1.8,Lp=1.4,Rp=1.4,Lo=1.1,Ro=1.1,Lf=1,Rf=1);H0=[e.location.copy() for _,_,e in T_];R0=[e.rotation_euler.copy() for _,_,e in T_];TT=[.10,.26,.38,.50]
    A=Act(p,x=0,y=0,yaw=.10).K(-1,'fists','grin',**{**REXT,**AR,'hp':-.14,'lean':-.05}).K(.14,'fists','shock',**{**REXT,**AR,'mo':.35},gx=1,hp=-.10).K(tb-.10,'fists','strain',**{**AR,'eyes':'dot','eo':.4},hp=-.08).K(tb,'fists','sleep',**AR,ms=-.5,hp=-.06).go()
    def ex(t,u):
        for i,(q,k,e) in enumerate(T_):x=max(0,t-TT[i]);e.location=H0[i]+V((q*.16*x,-.10*min(1,x*6)-.1*x,-2.2*x*x+.10*x*(1-k)));e.rotation_euler=(R0[i].x-1.6*min(1,x*5)+x*3,R0[i].y+q*4*x,0)
        turn(p,tb+.08,t,2.3);b(1.0);sp(t-tb-.22,(0,-.05,.4),1.6,2.4,7,.4);FX['pts']={'hit':(0,-.3,1.2),'gr':(0,0,0)};FX['th']=tb+.22
    return show(c,[A],lambda t,u:(V((-.10,-3.25-.35*ss((t-tb)/.3),1.45))+shake(t,tb+.24,.05,7)+hh(t,.4),(0,0,1.50-.06*ss((t-tb)/.3)),.03,3.1),ex)
@shot(8)
def _():
    S=square13('dawn',lamps=1);c=camera(27,0);keyl(-6,-9,7,900,'#ffd8a8',3,(0,0,1));B_=[put(teacher8(),-2.0,.2,.35,'fists','sleep',Lp=.5,Le=1.5,Rp=1.5,Re=1.6,Ro=.1,Rf=0,hp=-.14),put(baker8(),2.1,.9,-.3,'rest','sleep',mo=.3,Lp=.6,Rp=.6,Le=1.2,Re=1.2,Lo=.5,Ro=.5),put(rex8(),.7,3.4,-.1,'fists','sleep',Le=1.8,Re=1.8,Lp=1.4,Rp=1.4,Lo=1.1,Ro=1.1,Lf=1,Rf=1,hp=-.06),put(folk8(0),-3.6,4.6,.5,'cheeks','sleep'),put(folk8(1),3.8,4.4,-.6,'point','sleep',hp=-.2),put(folk8(2),-1.1,6.2,.1,'up','sleep',mo=.7),put(folk8(3),2.6,7.4,-.2,'hips','sleep'),put(folk8(4),-4.9,1.4,.8,'wave','sleep')]
    p=milo8();A=Act(p,y=-1.7,yaw=pi/2).K(-1,'rest','dead4',run=.62).K(1.2,'rest','dead4',run=.62,hy=-.75).K(2.0,'rest','dead4',run=.62,hy=-.2).go(lambda t,q:dict(x=-1.55+1.12*t,ph=t*1.35));PG_=[Pigeon(1.0,seed=i) for i in range(5)];hs=[(-2.0,.2,1.63),(2.1,.9,1.95),(.7,3.4,1.93)]
    def ex(t,u):
        for i,g in enumerate(PG_):g((hs[i] if i<3 else ((-.5,1.6,0),(1.0,.2,0))[i-3]),(.6,-.8,.3,1.2,-1.9)[i],t,i*.3,peck=ss(math.sin(t*3+i*2)) if i>2 else 0)
        p.blow(t);FX['pts']={}
    return show(c,[A]+B_,lambda t,u:(L3((-.9,-7.4,1.0),(.9,-6.9,2.5),ss(u))+hh(t),L3((-.2,1,1.9),(.2,2,1.7),ss(u)),.02-.04*u),ex)
@shot(9)
def _():
    S=square13('dawn',lamps=0);c=camera(44,2.2);p=rex8();A=put(p,0,0,.12,'fists','sleep',Le=1.8,Re=1.8,Lp=1.4,Rp=1.4,Lo=1.1,Ro=1.1,Lf=1,Rf=1,hp=-.06);keyl(-2.4,-3.0,3.0,190,'#ffd8a8',1.2,(0,0,1.6));PG_=[Pigeon(.92,seed=0),Pigeon(.86,'#9a86a0',seed=1),Pigeon(.86,'#b8b0a8',seed=2)]
    def ex(t,u):
        bpy.context.view_layer.update();top=p.hc.matrix_world@V((0,-.02,p.H/2+.10));h=[p.hands[i].g.matrix_world@V((0,0,.02)) for i in(0,1)];land=1-(1-seg(t,.15,.50))**2;PG_[0](tuple(top),.5+.5*math.sin(t*2),t,0,0);PG_[1](tuple(h[0]+V((0,0,.05))),.9,t,.4,ss(math.sin(t*5)));P_=L3((1.6,-.6,3.0),tuple(h[1]+V((0,0,.05))),land);PG_[2](tuple(P_),-.9,t,.7,0);PG_[2].t.rotation_euler=(.5*(1-land),0,0);FX['pts']={}
    return show(c,[A],lambda t,u:(V((-.35+.3*u,-3.9+.35*u,1.75))+hh(t,.6),(0,0,1.78),.02,3.9),ex)
# ------------------------------------------------------------------ grandpa
SIT=dict(Ll=1.5,Rl=1.5,Lk=1.45,Rk=1.45)
def benchset():
    S=nightsq();bench(0,.10);S.lm=light('POINT',(-1.9,-.6,2.6),60,'#ffb45a',.25);dup(lamp9(0),(-2.3,.7,0),pi/2,.70);return S
MS=dict(x=0,y=.02,z=-.02)
@shot(10)
def _():
    S=benchset();c=camera(38,2.4);p=milo8();keyl(-2.2,-2.6,2.4,55,'#ffd0a0',1.1,(0,0,1.0));cool((0,0,1),60);A=Act(p,**MS).K(-1,'rest','dead4',**SIT,Lp=.45,Rp=.45,Le=.5,Re=.5).K(.45,'rest','yell',**SIT,Lp=.45,Rp=.9,Le=.5,Re=2.2,Ro=-.05,eyes='shut',mo=1.0,ba=-.4,bh=.6,hp=-.26,mw=.8).K(1.35,'rest','dead4',**SIT,Lp=.45,Rp=.45,Le=.5,Re=.5,hp=.10).K(1.75,'rest','sleep',**SIT,Lp=.45,Rp=.45,Le=.5,Re=.5,hp=.34,hr=.12).K(2.2,'rest','dead4',**SIT,Lp=.45,Rp=.45,Le=.5,Re=.5,hp=-.02).go()
    return show(c,[A],lambda t,u:(V((-.5+.4*u,-3.7+.6*ss(u),1.15))+hh(t,.6),(0,0,1.02),0,3.5-.6*ss(u)),lambda t,u:(p.blow(t),FX.__setitem__('pts',{})))
CAR=dict(Lp=.95,Rp=.95,Le=1.05,Re=1.05,Lo=-.10,Ro=-.10,Lf=.2,Rf=.2)
def carry(o,B_):
    bpy.context.view_layer.update();a,b=[o.hands[i].g.matrix_world@V((0,-.03,-.05)) for i in(0,1)];m=(a+b)/2;B_.location=m+V((0,0,.02));B_.rotation_euler=(0,0,o.root.rotation_euler.z);B_.scale=(.95,)*3
@shot(11)
def _():
    S=benchset();c=camera(33,2.2);p=milo8();o=oldman8();B_=bundle();keyl(-2.2,-3.2,2.6,75,'#ffd0a0',1.2,(.3,0,1.1));cool((.4,0,1),70);A=Act(p,**MS).K(-1,'rest','dead4',**SIT,Lp=.45,Rp=.45,Le=.5,Re=.5).K(.55,'rest','dead4',**SIT,Lp=.45,Rp=.45,Le=.5,Re=.5,hy=.75,gx=1,hp=-.12).go();tw=1.15
    C=Act(o,yaw=-.95).K(-1,'rest','smile',**CAR,run=.7).K(tw,'rest','smile',**CAR,run=0,lean=.10,hp=.08,hy=-.2).go(lambda t,q:(lambda u:dict(x=2.7-1.62*u,y=.55-.72*u,ph=t*1.6))(ss(t/tw)*.7+min(1,t/tw)*.3))
    return show(c,[A,C],lambda t,u:(V((-.35+.35*u,-4.2+.3*u,1.22))+hh(t,.6),L3((.25,0,1.06),(.45,0,1.10),ss(u)),0,4.0),lambda t,u:(carry(o,B_),p.blow(t),o.blow(t),FX.__setitem__('pts',{})))
@shot(12)
def _():
    CAR=dict(Lp=.58,Rp=.58,Le=1.22,Re=1.22,Lo=-.10,Ro=-.10,Lf=.2,Rf=.2)
    S=benchset();c=camera(31,2.4);p=milo8();o=speak(oldman8(),'G');B_=bundle();b=beamon(.2,-.7,(7.5,-4.4,11),2.0,.42,14000);gl=gold((.2,-.6,1.2),0,(.8,-4.6,4.4),1.2);cool((.2,0,1),80);kl=keyl(-2.2,-3.2,2.6,60,'#ffd0a0',1.2,(.3,0,1.1));tb=.10;A=Act(p,**MS).K(-1,'rest','dead4',**SIT,Lp=.45,Rp=.45,Le=.5,Re=.5,hy=.6,gx=.6).K(.35,'rest','flat',**SIT,Lp=.45,Rp=.45,Le=.5,Re=.5,hy=.25,hp=.0,eyes='tired').go()
    C=Act(o).K(-1,'rest','smile',**CAR,lean=.10).K(tb+.04,'rest','shock',**CAR,hp=-.10).K(.34,'rest','angry',**CAR,talk=1,ms=-.2,hy=-.30,hp=-.05).K(1.15,'rest','angry',**CAR,talk=1,ms=.1,hp=-.24,lean=-.08,hy=0,gy=.8,ba=.9).go(lambda t,q:(lambda k:dict(x=1.08-.86*k,y=-.17-.80*k,yaw=-.95+1.0*k,run=.6*pulse(t,.30,1.0),ph=t*2.0))(ss((t-.34)/.62)))
    def ex(t,u):k=ss((t-tb)/.08);b(k);gl.data.energy=300*k;kl.data.energy=60-40*k;carry(o,B_);o.blow(t,(0,.05*k,.02));p.blow(t,(0,.04*k,.01));FX['pts']={};FX['th']=tb
    return show(c,[A,C],lambda t,u:(V((-.55+.3*u,-4.7+.65*ss(u),1.0))+hh(t,.6)+shake(t,tb,.03,6),L3((.45,-.1,1.15),(.18,-.5,1.22),ss(t/1.0)),.03,4.3-.7*ss(u)),ex)
@shot(13)
def _():
    S=nightsq(hall=0,moon=0);c=camera(27,0);O=owl('fold',3.0,legs=0);EL=eyelight(1500);o=oldman8();B_=bundle();area((-9,-6,9),750,'#ffc890',3,(0,7,5));area((10,4,12),1800,'#8ab4ff',4,(0,9,6));light('POINT',(-1.6,-1.4,2.2),25,'#ffb870',.3);C=Act(o,x=-.05,y=0,yaw=pi).K(-1,'rest','angry',**CAR,hp=-.30,lean=-.05).K(1.0,'rest','angry',**CAR,hp=-.30,lean=.03).go(lambda t,q:dict(x=-.05+.010*math.sin(t*46)*min(1,t),hr=.02*math.sin(t*39)*min(1,t)))
    def ex(t,u):headat(O,(0,8.6-1.9*ss(t/1.5),5.4-.9*ss(t/1.5)),t,pitch=.95,hp=-.42,hr=.10*math.sin(t*1.4),lid=.10+.12*ss(t/1.2),slid=.12*ss(t),look=(0,-.6),pu=.75-.35*ss(t/1.4),ba=1.0);seteyes(O,EL,1,260);carry(o,B_);o.blow(t,(0,-.04,.02));FX['pts']={'e0':tuple(O.ep(0)),'e1':tuple(O.ep(1))};FX['eye']=1
    return show(c,[C],lambda t,u:(L3((.62,-3.0,1.15),(.45,-2.5,1.05),ss(u))+hh(t)+shk3(t,.006*u),L3((0,4,3.05),(0,4,2.95),ss(u)),-.04+.05*u),ex)
@shot(14)
def _():
    S=benchset();c=camera(35,2.3);o=stonify(oldman8());B_=bundle();p=milo8();gold((.2,-.6,1.2),70,(1.2,-4.6,4.4),1.2);cool((.2,0,1),90);keyl(-2.2,-3.6,2.2,50,'#ffd0a0',1.2,(0,-.6,1.1));C=Act(o,x=.22,y=-.97,yaw=.05).K(-1,'rest','sleep',**CAR,ms=-.3,hp=-.18,lean=-.03).go();sp=Splash(50,4,(.02,.05),'#b8b0b0');A=Act(p,x=-.55,y=-.95,yaw=.55).K(-1,'rest','dead4',hy=.35,hp=-.06).K(.28,'rest','dead4',Rp=1.05,Re=.30,Ro=.15,Rf=.7,hy=.45,hp=.05).K(.95,'rest','worry',eyes='tired',Rp=1.0,Re=.35,Ro=.15,Rf=.7,hy=.35,hp=-.14).go(lambda t,q:dict(Rp=1.05+.12*math.sin(t*16)*(.35<t<.85)))
    def ex(t,u):o.st(9);carry(o,B_);sp(t+.06,(.22,-.97,.1),1.2,1.4,6,.35);p.blow(t);FX['pts']={}
    return show(c,[C,A],lambda t,u:(V((-.35+.2*u,-4.6+.35*ss(u),1.15))+hh(t,.5),(-.12,-.95,1.10),0,3.7-.35*ss(u)),ex)
@shot(15)
def _():
    S=nightsq();c=camera(46,2.0);p=milo8();tk=.62;gl=gold((0,0,1.1),0,(.3,-3.4,3.6),.8);cool((0,0,1),70);kl=keyl(-1.8,-2.4,1.8,34,'#ffd0a0',.9,(0,0,1.1));A=Act(p,yaw=0).K(-1,'rest','dead4',hp=.26,gy=-1).K(tk-.12,'rest','dead4',hp=-.04,gy=.3).K(tk+.18,'rest','dead4',hp=-.24,gy=1).go();b=beamon(0,0,(6.5,-3.0,10),1.1,.42,9000)
    def ex(t,u):k=ss((t-tk)/.30);gl.data.energy=115*k;b(k);p.blow(t,(0,.05*k,.02*k),1);FX['pts']={}
    return show(c,[A],lambda t,u:(V((.06,-2.75+.45*ss(u),1.40+.25*ss(u)))+hh(t,.5),(0,0,1.13),0,2.7-.45*ss(u)),ex)
# ------------------------------------------------------------------ the duel
OW=dict(pitch=.95,hp=-.42)
@shot(16)
def _():
    S=nightsq(hall=0,moon=0,fount=0);c=camera(25,0);O=owl('fold',3.0,legs=0);EL=eyelight(1100);v=voice('E');area((-9,-7,8),800,'#ffc890',3,(0,5,5));area((10,3,12),2200,'#8ab4ff',4,(0,7,6));p=milo8();A=Act(p,x=.42,y=-1.0,yaw=pi).K(-1,'rest','dead4',hp=-.25).go();light('POINT',(1.8,-2.2,2.0),22,'#ffb870',.3)
    def ex(t,u):
        k=ss(t/2.6);headat(O,(.25*math.sin(t*.8),7.6-1.5*k,6.2-1.35*k),t,hr=.42*ss((t-.35)/.7)-.20*ss((t-2.0)/.6),lid=.20-.10*pulse(t,1.9,3.0),slid=.10,look=(.05,-.75),pu=.95-.2*k,ba=.55,mo=v(t)*1.25,hd=(0,0,.05*v(t)),**OW);seteyes(O,EL,1,260);p.blow(t,(0,-.03-.03*v(t),.01),1.2);FX['pts']={'e0':tuple(O.ep(0)),'e1':tuple(O.ep(1))};FX['eye']=1
    return show(c,[A],lambda t,u:(L3((-.25,-3.6,1.05),(-.10,-3.0,1.25),ss(u))+hh(t),L3((0,3,3.45),(0,3,3.25),ss(u)),.03),ex)
@shot(17)
def _():
    S=nightsq();c=camera(52,1.8);p=speak(milo8(),'M');gold((0,0,1.1),105,(.3,-3.0,3.4),.8);cool((0,0,1),70);A=Act(p,yaw=0).K(-1,'rest','dead4',hp=-.12,gy=.7,talk=1).K(1.18,'rest','dead4',hp=.02,gy=.0,hr=.05,talk=0).go()
    return show(c,[A],lambda t,u:(V((.04,-2.65+.55*ss(u),1.22))+hh(t,.4),(0,0,1.14),0,2.6-.55*ss(u)),lambda t,u:(p.blow(t,(0,.02,.01),.8),FX.__setitem__('pts',{})))
STILL=dict(hp=.02,hr=.05)
def flyer(kind,seed=0):
    g=empty();r=random.Random(seed)
    if kind=='bench':b_=bench(0,0);b_.parent=g;b_.location=(0,0,-.5)
    elif kind=='cot':o=dup(cottage(2,1,0),(0,-2.5,-2.6));o.parent=g
    elif kind=='lamp':o=dup(lamp9(0),(0,0,-2.2));o.parent=g
    elif kind=='pig':q=Pigeon(1.0);q.g.parent=g
    elif kind=='tile':box((.42,.36,.05),(0,0,0),tilemat(),g,bev=.01)
    elif kind=='goat':q=Goat(1.0);q.g.parent=g;q.g.location=(0,0,-.45)
    elif kind=='door':box((1.0,.08,2.0),(0,0,0),pbr('door13','#8a2a24',.4,Coat_Weight=.5),g,bev=.02)
    return g
@shot(18)
def _():
    S=square13('storm',moon=0,hall=0,hy=30);c=camera(30,0);p=milo8();gold((0,0,1.1),200,(.6,-4.0,4.0),1.0);cool((0,0,1),110);area((-7,6,9),2600,'#9ab8ff',5,(1,14,2));area((6,-5,5),700,'#ffc890',2,(0,3,2));LO=Loose(260,((-10,10),(-3,26),(0,9)),4,.13,.05,pbr('leafy','#c8a060',.8));F_=[(flyer('tile',i),(-3.5+.72*i,-1.6+.6*(i%4),1.2+.45*(i%5)),.10+.16*i,(9*(-1)**i,7,3)) for i in range(11)]+[(flyer('bench'),(-1.9,-1.2,1.6),.35,(6,2,3)),(flyer('goat'),(1.6,-1.5,2.2),.85,(4,1,2)),(flyer('lamp'),(-2.6,.2,2.8),1.25,(5,2,1)),(flyer('cot'),(4.2,2,3.6),1.05,(1.6,.5,.7)),(flyer('door'),(1.3,-1.6,1.5),1.55,(8,3,2)),(flyer('bench'),(1.7,-1.4,1.0),.05,(4,5,1)),(flyer('pig'),(-1.0,-1.8,1.9),.65,(9,2,3)),(flyer('pig'),(.9,-1.8,2.2),1.15,(7,4,3)),(flyer('lamp'),(2.6,.4,2.4),.6,(4,3,2))]
    A=Act(p,yaw=0).K(-1,'rest','dead4',**STILL).go()
    def ex(t,u):
        for g,a,t0,w_ in F_:e=t-t0;g.location=(a[0]*(1+.10*e),a[1]+15*e+6*e*e,a[2]+1.2*math.sin(e*3+a[0]));g.rotation_euler=tuple(x*e for x in w_)
        LO(t,vel=(0,26,1));g_=.75+.25*math.sin(t*9);p.blow(t,(.16*g_*ss(t/.25)+.05*math.sin(t*13),.34*g_*ss(t/.25),.05+.03*math.sin(t*17)),7);FX['pts']={'m':(0,-1,1.2)};FX['speed']=1
    return show(c,[A],lambda t,u:(L3((-.35,-4.1,.80),(.30,-3.2,.95),ss(u))+hh(t,2)+shk3(t,.022),(0,0,1.32),.05-.10*u),ex)
@shot(19)
def _():
    S=square13('storm',moon=0);c=camera(22,0);O=owl('spread',2.7);area((-14,-6,20),2600,'#c8d8ff',6,(0,12,20));area((16,-4,10),1700,'#ffc080',5,(0,12,16));EL=eyelight(1500);p=milo8();ti=[.12,.42,.80];X=[(-2.3,1.2),(2.5,.2),(-.9,2.6)];L_=[light('POINT',(x,y,1.5),0,'#d8e6ff',.5) for x,y in X];sp=[Splash(60,i,(.02,.08),'#e8f0ff') for i in range(3)];A=Act(p,x=.1,y=-.4,yaw=pi).K(-1,'rest','dead4',**STILL).go();light('POINT',(-1.5,-2.4,1.8),16,'#ffc890',.3)
    def ex(t,u):
        r=ss(t/.35);O((0,14.1,8.6),0,t,hp=.25,look=(0,-.6),pu=.5,ba=1,mo=.0,wp=-1.15,flap=(.12*math.sin(t*5),.10,.10,0,1.0,-.45+1.20*r));seteyes(O,EL,1,350)
        for (x,y),t0,l,s_ in zip(X,ti,L_,sp):e=t-t0;l.data.energy=5200*math.exp(-max(0,e)*10)*(e>=0);s_(e,(x,y,.05),3,6,11,.2)
        p.blow(t,(0,-.06,.03),3);FX['pts']={**{'b%d'%i:(x,y,0) for i,(x,y) in enumerate(X)},'top':(0,14,33),'e0':tuple(O.ep(0)),'e1':tuple(O.ep(1))};FX['ti']=ti;FX['eye']=.8
    return show(c,[A],lambda t,u:(L3((.9,-6.0,.65),(.5,-5.2,.70),ss(u))+hh(t)+sum((shake(t,a,.07,5) for a in ti),V((0,0,0))),L3((0,6,9.2),(0,6,9.8),ss(u)),.03),ex)
@shot(20)
def _():
    S=square13('storm',hall=0,moon=0);c=camera(24,0);O=owl('fold',3.0);N_=Onion(2.5);EL=eyelight(900);p=milo8();area((-8,-5,8),900,'#ffd0a0',3,(0,5,3));area((9,2,11),1200,'#9ac0ff',4,(0,8,5));A=Act(p,x=-.05,y=-1.5,yaw=pi).K(-1,'rest','dead4',**STILL).go();tl=.40;tc=1.05;sp=Splash(170,6,(.03,.10),'#f4ffd8');sd=light('POINT',(0,3,4),0,'#fffbe0',.6);light('POINT',(-1.6,-3.4,2.0),18,'#ffc890',.3)
    def ex(t,u):
        d=1-seg(t,0,tl);op=1-(1-seg(t,tc,tc+.55))**3;q=ss((t-tc-.15)/.4);N_((0,3.4,2.72+13*d*d+.22*abs(spr(t-tl,3,6))),op,0,1);wt=ss((t-1.45)/.4);headat(O,(0,10.2-.7*q,5.9),t,lid=.18+.20*wt+.07*math.sin(t*31)*wt,slid=.18*wt,look=(0,-.55),pu=.7+.25*wt,ba=.9-1.5*wt,tear=min(.52,.9*wt),hr=.05*math.sin(t*9)*wt,hp=-.42,pitch=.95,feet=0);seteyes(O,EL,1,220)
        k=2.6;z=13*(1-seg(t,tc-.20,tc+.04)**2)+10*ss((t-tc-.12)/.4);O.foot(1,(-.42*k+.1,3.4,2.0+z+1.0),pitch=pi/2-.25,yaw=0,c=-.1,k=k);O.foot(0,(0,40,-60))
        e=t-tc;sp(e,(0,2.6,2.6),7,5,11,1.2,(0,-2,0));sd.data.energy=260*math.exp(-max(0,e)*8)*(e>0);p.blow(t,(0,-.10*math.exp(-max(0,e)*2)*(e>0),.02),2);FX['pts']={'hit':(0,1.6,3.2),'gr':(0,3.4,0),'e0':tuple(O.ep(0)),'e1':tuple(O.ep(1))};FX['th']=tc;FX['th2']=[tl];FX['eye']=.5*q
    return show(c,[A],lambda t,u:(L3((.55,-5.6,1.05),(.35,-4.8,1.25),ss(u))+hh(t)+shake(t,tl,.10,5)+shake(t,tc,.12,4.5),L3((0,3,3.15),(0,3,3.6),ss((t-tc)/.6)),-.03),ex)
@shot(21)
def _():
    S=square13('storm',moon=0);c=camera(22,0);O=owl('spread',2.5,long=1);C_=chunk13(1.42);p=milo8();area((-6,-7,5),480,'#ffd0a0',2.5,(0,0,3));area((7,-3,9),1300,'#9ac0ff',3,(0,0,5));EL=eyelight(900);tg=.36;tu=.62;sp=Splash(170,8,(.03,.14),'#a89a98');RB=Rubble(50,5,(.06,.26),pbr('earth13','#5a4034',.95),None);A=Act(p,yaw=0).K(-1,'rest','dead4',**STILL)
    lift=lambda t:9.5*max(0,t-tu)**2+.10*pulse(t,tg,tu)
    A.go(lambda t,q:dict(z=lift(t),x=.03*math.sin(t*50)*(tg<t<tu+.1)))
    def ex(t,u):
        z=lift(t);C_.location=(0,0,z+.012);C_.rotation_euler=(.03*math.sin(t*20)*(t>tg),.03*math.sin(t*17)*(t>tg),0);d=1-seg(t,0,tg);k=1.25;c_=ss((t-tg+.05)/.12)
        O.cage(0,(0,0,z+13*d*d),1-c_);O.foot(1,(2.6,2.4,z+4.4+13*d*d),pitch=.9,c=.7)
        f=(.75-.95*ss((t-tu+.12)/.24)+.8*ss((t-tu-.18)/.3),.3,-.2,0,.9);bz=z+13*d*d;headat(O,(-.6,-4.6,bz+10.4),t,pitch=1.0,hp=-.50,wp=-1.0,flap=f,look=(0,-.9),pu=.6,ba=.9,feet=0);seteyes(O,EL,1,300);sp(t-tu,(0,0,.05),7,5,10,1.4);RB(float(t-tu),(0,0,.1),5,4,9,.03,(0,0,0));p.blow(t,(0,.04,-.10*ss((t-tu)/.2)),4);FX['pts']={'hit':(0,0,.4),'gr':(0,0,0)};FX['th']=tu;FX['th2']=[tg]
    return show(c,[A],lambda t,u:(L3((-1.9,-7.4,.45),(-1.7,-9.6,.6),ss((t-tu+.1)/.5))+hh(t)+shake(t,tg,.12,5)+shake(t,tu,.14,4),L3((0,0,3.9),(0,0,7.4),ss((t-tu+.15)/.6)),.04),ex)
def carried(O,C_,p,P_,t,k=1.25,c_=.47):
    """she flies with the piece of the square in her feet. P_ = top of the piece"""
    P_=V(P_);C_.location=P_;O.cage(0,P_,0);O.foot(1,tuple(P_+V((2.6,2.4,4.2))),pitch=.9,c=.7)
@shot(22)
def _():
    sky13('high',moon=(46,-260,70,26));c=camera(22,0);O=owl('spread',2.5,long=1);C_=chunk13(1.42);p=milo8();cs=cloudsea(-46,3);PU=Puffs(34,((-15,15),(-13,16),(-34,34)),2,(2.2,5.0));area((-9,-9,2),1500,'#ffd0a0',3,(0,0,3));area((10,-4,12),3000,'#9ac0ff',4,(0,0,5));EL=eyelight(700);A=Act(p,yaw=0,z=0).K(-1,'rest','dead4',**STILL).go(lambda t,q:dict(z=.35*math.sin(t*5.6)));tb=1.05
    def ex(t,u):
        z=.35*math.sin(t*5.6);carried(O,C_,p,(0,0,z),t);headat(O,(0,-4.4,z*.8+8.0),t,pitch=1.02,hp=-.72,wp=-1.0,flap=FLY(t,.95,1.2,.62),look=(0,-.6),pu=.6,ba=.9,feet=0,roll=.08*math.sin(t*3));seteyes(O,EL,1,250);q=ss((t-tb)/.35);PU(t,(0,8,-62),(0,0,-34*q-26*max(0,t-tb)),((0,-8,3),4.5));cs.location.z=-14-34*max(0,t-tb) if t>tb else -400;p.blow(t,(.02*math.sin(t*9),.06,-.10+.03*math.sin(t*14)),5);FX['pts']={'m':(0,0,1)};FX['speed']=1-q
    return show(c,[A],lambda t,u:(L3((-4.0,-15.0,-2.2),(3.0,-14.0,1.6),ss(u))+hh(t,3)+shk3(t,.03*(1-u)),(0,0,4.9),.10-.18*u),ex)
@shot(23)
def _():
    sky13('high',moon=(-52,300,60,30));c=camera(30,0);O=owl('spread',2.5,body=0,long=1);[setattr(o,'hide_render',True) for o in O.b.children_recursive];C_=chunk13(1.42);p=milo8();cloudsea(-26,5);keyl(-2.4,-3.6,2.6,110,'#ffd0a0',1.2,(0,0,1.1));area((3,2,3),140,'#9ac0ff',1.4,(0,0,1.1));A=Act(p,yaw=0).K(-1,'rest','dead4',**STILL).go();PU=Puffs(14,((-20,20),(6,40),(-16,2)),4,(2,4.5),a=.4);DN=Loose(26,((-4,4),(-3,8),(-1,4)),5,.10,.05,pbr('downf','#f4f2ff',.8))
    def ex(t,u):carried(O,C_,p,(0,0,0),t);PU(t,(-7,3,0));DN(t,vel=(-1.5,4,.5));p.blow(t,(.04*math.sin(t*8),.12,.02),5);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((.6,-4.5,.62),(-.1,-3.7,.80),ss(u))+hh(t,1.5),(0,0,1.02),.05-.08*u),ex)
def twoshot(O,p,t,hy_,mz,**k):pass
@shot(24)
def _():
    sky13('high',moon=(-250,60,60,30));c=camera(27,0);O=owl('spread',2.5,long=1);C_=chunk13(1.5);p=milo8();cloudsea(-24,7);v=voice('E');area((9,-6,8),1500,'#ffd0a0',3,(0,-1,2));area((4,9,12),2400,'#9ac0ff',4,(0,2,3));EL=eyelight(500);A=Act(p,x=0,y=-4.1,yaw=pi-.32).K(-1,'rest','dead4',**STILL).go();LO=Loose(70,((-3,3),(-16,4),(-1,6)),6,.10,.05,pbr('downf','#f4f2ff',.8))
    def ex(t,u):
        o=v(t);k=ss(t/.2);C_.location=(0,-4.1,0);O.foot(0,(-1.0,-1.2,-1.2),pitch=-.9,c=.45);O.foot(1,(1.0,-1.2,-1.2),pitch=-.9,c=.45);headat(O,(0,1.05-.55*o+.08*math.sin(t*30)*o,2.35+.25*o),t,pitch=.50,hp=-.22-.10*o,wp=-.8,flap=FLY(t,.7,0,.5),lid=0,look=(0,-.35),pu=.42,ba=1.0,mo=o*1.25,ear=.35*o,feet=0);seteyes(O,EL,1,450);LO(t,vel=(0,-9-20*o,0));p.blow(t,(.0,.10+.30*o,.02+.02*math.sin(t*25)),6);FX['pts']={'m':tuple(O.P((0,-1.2,-.3)))};FX['v']=o
    return show(c,[A],lambda t,u:(L3((10.4,-4.6,1.6),(8.2,-4.2,1.5),ss(u))+hh(t,1.5)+shk3(t,.05)*v(t),L3((0,-1.55,1.95),(0,-1.75,1.9),ss(u)),-.03),ex)
@shot(25)
def _():
    sky13('high',moon=0);c=camera(24,0);O=owl('spread',2.5,body=0,long=0);[setattr(o,'hide_render',True) for o in O.b.children_recursive];C_=chunk13(1.5);p=milo8();cloudsea(-60,9,hole=(0,0,20));lowtown9(z=-120,n=110,seed=5,x0=0,y0=0,R0=4,R1=60);area((-6,-6,9),900,'#ffd0a0',3,(0,0,-3));area((7,4,8),900,'#9ac0ff',3,(0,0,-3));to=.26;PU=Puffs(16,((-14,14),(-14,14),(-60,-6)),6,(2,4),a=.4)
    fall=lambda t:-15.0*max(0,t-to)**2-1.5*max(0,t-to)
    A=Act(p,yaw=0).K(-1,'rest','dead4',hp=-.75,hr=.05).go(lambda t,q:dict(z=fall(t),yaw=.5*max(0,t-to)))
    def ex(t,u):
        z=fall(t);C_.location=(0,0,z);C_.rotation_euler=(.10*math.sin(t*4),.08*math.sin(t*5),.5*max(0,t-to));op=back(seg(t,to-.06,to+.12),1.5)
        for i,q in((0,-1),(1,1)):O.foot(i,(q*(1.75+1.0*op),.1,.75+.6*op),yaw=q*pi/2+pi,pitch=.35-.5*op,c=.47-.75*op,k=1.7)
        PU(t,(0,0,30*u));p.blow(t,(0,.0,.05+.30*ss((t-to)/.4)),5);FX['pts']={'m':(0,0,z)};FX['speed']=ss((t-to)/.3)
    return show(c,[A],lambda t,u:(V((.6,-3.8,5.2))+hh(t)+shake(t,to,.06,5),V((0,-.2,fall(t)*.55+.6)),.05+.25*u),ex)
@shot(26)
def _():
    sky13('high',moon=(30,260,190,30));c=camera(23,0);O=owl('fold',3.0);C_=chunk13(1.5);p=milo8();area((-6,-7,-3),1300,'#ffd0a0',3,(0,0,1));area((8,-2,8),1800,'#9ac0ff',4,(0,1,6));EL=eyelight(900);PU=Puffs(34,((-24,24),(24,54),(-50,50)),8,(2.6,6.5),a=.6);A=Act(p,yaw=0).K(-1,'rest','dead4',**STILL).go()
    def ex(t,u):
        q=u**1.8;C_.location=(0,0,0);C_.rotation_euler=(.08*math.sin(t*7),.10*math.sin(t*6),.0);A.p.root.rotation_euler=(.08*math.sin(t*7),.10*math.sin(t*6),0);headat(O,tuple(L3((5,19,40),(.3,2.6,7.4),q)),t,pitch=2.35,hp=-1.15,roll=.5*(1-q),lid=.04,look=(0,-.2),pu=.42,ba=1.0,feet=0)
        for i in(0,1):O.foot(i,((-1,1)[i]*.5,.65,.6),pitch=1.7,c=.6,world=0)
        seteyes(O,EL,1,300);PU(t,(0,0,95),(0,0,0),((0,-4,2),2.5));p.blow(t,(.02*math.sin(t*20),.02,.26+.03*math.sin(t*23)),6);FX['pts']={'m':(0,0,1),'e0':tuple(O.ep(0)),'e1':tuple(O.ep(1))};FX['speed']=1;FX['eye']=1
    return show(c,[A],lambda t,u:(L3((-2.2,-5.6,-1.6),(-1.4,-5.0,-1.1),ss(u))+hh(t,3)+shk3(t,.03+.03*u),L3((.4,0,3.2),(0,0,2.9),ss(u)),-.10+.14*u),ex)
@shot(27)
def _():
    S=square13('storm',moon=0);c=camera(27,0);O=owl('spread',3.0);C_=chunk13(1.5);p=milo8();area((8,-7,6),1500,'#ffd0a0',3,(0,0,2));area((3,9,10),2200,'#9ac0ff',4,(0,2,3));EL=eyelight(600);tl=.26;ts=.70;sp=Splash(190,8,(.03,.15),'#a89a98');RB=Rubble(46,5,(.05,.24),pbr('earth13','#5a4034',.95),None);g2=Splash(120,9,(.02,.08),'#d8d0d0')
    z=lambda t:(16*(1-seg(t,0,tl)) if t<tl else .16*spr(t-tl,3.2,6))
    A=Act(p,x=0,y=-1.55,yaw=pi-.30).K(-1,'rest','dead4',**STILL).go(lambda t,q:dict(z=z(t)+.30))
    def ex(t,u):
        C_.location=(0,-1.55,z(t)+.30);q=1-(1-seg(t,tl+.02,ts))**2.2;e=t-ts;y=L3((0,26,30),(0,2.62,2.15),q);y=y+V((0,-.22*spr(e,2.4,5)*(e>0),0));headat(O,tuple(y),t,pitch=1.15,hp=-1.02+.0*q,wp=-1.0,flap=(.95-.55*ss(e/.6),.5,.5,0,1.0) if e>-.2 else (.2,.1,.1,.5,.4),lid=.0,look=(0,-.25),pu=.40,ba=1.0,feet=0);O.foot(0,(-3.2,6.4,1.1),k=3.0);O.foot(1,(3.2,6.4,1.1),k=3.0);seteyes(O,EL,1,600)
        sp(t-tl,(0,-1.55,.05),7,5,10,1.5);RB(float(t-tl),(0,-1.55,.1),6,4,9,.03,(0,0,0));g2(e,(0,-2.2,.1),7,1.4,5,1.0,(0,-9,0));p.blow(t,(0,(.46*math.exp(-max(0,e)*2.2) if e>-.05 else .02),.02+(.2 if t<tl else 0)),5);FX['pts']={'hit':(0,-1.1,1.4),'gr':(0,-1.55,0)};FX['th']=ts;FX['th2']=[tl]
    return show(c,[A],lambda t,u:(L3((8.4,-3.4,1.1),(5.5,-2.7,1.45),ss((t-ts+.1)/1.2))+hh(t,.8)+shake(t,tl,.18,4.5)+shake(t,ts,.12,5),L3((0,-.6,2.2),(0,-.70,1.75),ss((t-ts)/1.1)),.03),ex)
@shot(28)
def _():
    S=nightsq();c=camera(26,2.2);p=milo8();TH=w('dreams')+.10;l=light('POINT',(0,-1.0,1.5),0,'#c8ecff',.4);l2=light('POINT',(0,1.2,1.0),0,'#9ae4ff',.4);sp=Splash(170,4,(.02,.06),'#ffffff');gl=keyl(-2.8,-3.9,2.4,70,'#ffc870',1.2,(0,-.4,1.2));area((3,2,3),110,'#8ab0ff',1.2,(0,-.4,1.2));DN=Loose(120,((-6,6),(-6,7),(0,8)),4,.12,.06,pbr('downf','#f4f2ff',.8));ST_=[put(baker8(),-2.3,3.4,.3,'cheeks','sleep'),put(teacher8(),2.4,3.0,-.3,'fists','sleep')]
    A=Act(p,y=-.4).K(-1,'rest','dead4',**STILL).K(TH-.25,'rest','dead4',hp=.10,hr=.03).K(TH-.02,'rest','dead4',hp=.0,hr=.0,Lo=.22,Ro=.22,Lf=.6,Rf=.6).go(lambda t,q:dict(z=.10*ss((t-TH)/.8)))
    def ex(t,u):
        e=t-TH;on=e>=0;a=ss((t-TH+1.0)/.9)*.30;p.pw=1 if on else a;p.blow(t,(.02*math.sin(t*7),.02,(.10+.03*math.sin(t*11)) if on else .01),3 if on else .8)
        if not on:DN(0,d=(.5*t,.3*t,-.6*t))
        else:DN.tt=t;DN.burst(e+.02,(0,1.2,1.6),19,4,1.0,(0,5,3),1.6,flip=1)
        l.data.energy=(20+170*math.exp(-e*7)) if on else 14*a;l2.data.energy=(110+420*math.exp(-e*4)) if on else 0;sp(e,(0,-.4,.1),3.0,5.0,3.0,.5);FX['aura']=[(p,1.0 if on else a*.5)];FX['pts']={'hit':(0,-.4,.9),'m':(0,-.85,1.15)};FX['th']=TH
    def cm(t,u):
        if t<TH:q=t/TH;return(V((-.05,-3.75+.55*q,1.16))+hh(t,.5),(0,-.4,1.18),0,3.2-.5*q)
        e=t-TH;k=back(e/.55,.8);return(V((-.5*k,-3.2-1.35*k+.5*ss((e-.5)/1.3),1.16-.72*k))+shake(t,TH,.12,3)+hh(t),(0,-.4,1.18+.30*k),.04*k,2.7+1.8*k)
    return show(c,[A]+ST_,cm,ex)
@shot(29)
def _():
    S=nightsq();c=camera(26,1.8);p=milo8();ts=1.18;l=light('POINT',(0,0,0),60,'#c8ecff',.4);lg=light('POINT',(0,-1.0,.15),0,'#9ae4ff',.3);keyl(-2.6,-3.9,1.6,50,'#ffc870',1.2,(0,-.4,.7));area((3,2,3),130,'#8ab0ff',1.2,(0,-.4,1));sp=Splash(120,4,(.02,.06),'#d8f0ff');ST_=[put(folk8(0),-2.2,2.6,.3,'cheeks','sleep'),put(folk8(2),2.0,3.2,-.3,'up','sleep')]
    A=Act(p,yaw=0).K(-1,'rest','dead4',hp=.0,Lf=.6,Rf=.6).K(.45,'rest','dead4',Rl=.95,Rk=1.25,hp=.04,Lf=.6,Rf=.6,lean=.02,side=-.04).K(ts-.16,'rest','dead4',Rl=.62,Rk=.12,Ll=-.25,hp=.06,Lf=.6,Rf=.6,lean=.12).K(ts+.05,'rest','dead4',Rl=.42,Rk=.10,Ll=-.32,Lk=.1,hp=.08,Lf=.6,Rf=.6,lean=.14).go(lambda t,q:dict(y=-.10-.55*ss((t-.45)/(ts-.45))))
    def ex(t,u):e=t-ts;p.pw=1;l.location=(1.3,.9,1.6);lg.location=(.12,-1.0,.2);lg.data.energy=240*math.exp(-max(0,e)*3)*(e>0);sp(e,(.1,-.95,.03),3.4,2.2,6,.25);p.blow(t,(.02*math.sin(t*7),.02,.10+.03*math.sin(t*11)),3);FX['aura']=[(p,1.0)];FX['pts']={'hit':(.12,-1.0,.05),'gr':(.12,-1.0,.02),'m':(0,-.5,1)};FX['th']=ts
    return show(c,[A]+ST_,lambda t,u:(L3((-.85,-3.2,.34),(-.65,-3.7,.26),ss(u))+hh(t,.6)+shake(t,ts,.09,5),L3((0,-.5,.62),(0,-.6,.70),ss(u)),.05,2.9),ex)
BK=(0,2.50,2.12)
@shot(30)
def _():
    S=nightsq(moon=0);c=camera(33,0);O=owl('fold',3.0);p=milo8();area((8,-7,6),1100,'#ffd0a0',3,(0,0,2));area((3,9,10),2000,'#9ac0ff',4,(0,2,3));EL=eyelight(450);l=light('POINT',(1.2,-1.8,1.6),60,'#c8ecff',.4);sk=light('POINT',(.5,-.95,1.25),0,'#fff0d0',.4);tb=.55;sp=Splash(120,4,(.02,.05),'#fff4d8')
    A=Act(p,x=0,y=-1.42,yaw=pi-.12).K(-1,'rest','dead4',hp=.05,lean=.05,Lf=.6,Rf=.6).K(.16,'rest','dead4',hp=-.10,lean=-.06,Lf=.6,Rf=.6).K(tb-.13,'rest','dead4',hp=.30,lean=.34,Lf=.6,Rf=.6).K(tb+.06,'rest','dead4',hp=.22,lean=.27,Lf=.6,Rf=.6).go()
    def ex(t,u):
        e=t-tb;r=1.1*(1-math.exp(-max(0,e)*4)) if e>0 else 0;s_=spr(e,3.2,3.2) if e>0 else 0;headat(O,(0,BK[1]+r+.16*s_,BK[2]+.20*r+.06*s_),t,pitch=1.15,hp=-1.02-.16*r,hr=.06*s_,lid=0,look=(0,-.25),pu=.42+.9*ss(e/.5),ba=1.0-2.0*ss(e/.35),bh=1.0*ss(e/.3),ear=.4*ss(e/.2),mo=.35*ss(e/.2)*(1-.5*ss((e-.6)/.4)),feet=0);O.foot(0,(-3.2,6.4,1.1),k=3.0);O.foot(1,(3.2,6.4,1.1),k=3.0);seteyes(O,EL,1,450);p.pw=1;sk.data.energy=700*math.exp(-max(0,e)*7)*(e>0);sp(e,(0,-1.1,1.2),5,2.5,6,.1);p.blow(t,(0,.02+.10*math.exp(-abs(e)*4),.08),3);FX['aura']=[(p,1.0)];FX['pts']={'hit':(.1,-1.0,1.25),'gr':(0,-1.1,0)};FX['th']=tb
    return show(c,[A],lambda t,u:(L3((6.4,-2.6,1.25),(7.4,-2.6,1.45),ss((t-tb)/.7))+hh(t,.6)+shake(t,tb,.12,4),L3((0,-.95,1.45),(0,-.25,1.95),ss((t-tb)/.7)),.03),ex)
@shot(31)
def _():
    S=nightsq(hall=0,moon=0);c=camera(40,0);O=owl('fold',3.0,legs=0);area((-7,-9,8),1300,'#ffd0a0',3,(0,0,5));area((9,-3,9),1300,'#9ac0ff',3,(0,0,5));l=light('POINT',(-2,-6,3),200,'#a8e4ff',.6);TL=(.55,.80,1.05,1.28,1.50)
    def ex(t,u):
        f=sum(pulse(t,a,a+.17)*(.30+.09*i) for i,a in enumerate(TL));headat(O,(0,0,5),t,pitch=.4,hp=-.22,lid=min(.86,.05+.22*ss(t/1.2)+f),slid=.10+.18*ss(t/1.4)+f*.4,look=(-.0,-.45),pu=1.15-.25*ss(t/1.6)+.04*math.sin(t*22),ba=-.95,bh=.8,tear=.02+min(1.0,.50*ss(t/1.0)+.5*seg(t,1.35,2.15)),hr=.012*math.sin(t*34),feet=0);FX['pts']={}
    return show(c,[],lambda t,u:(L3((-1.7,-6.9,4.85),(-1.45,-6.0,4.92),ss(u))+hh(t,.5),(-1.12,-2,5.02),.03),ex)
@shot(32)
def _():
    S=nightsq(hall=0,moon=0);c=camera(30,0);O=owl('fold',3.0,legs=0);tb=.20;LG=[area((-7,-9,8),1300,'#ffd0a0',3,(0,0,5)),area((9,-3,9),1300,'#9ac0ff',3,(0,0,5))];wb=sc.world.node_tree.nodes['Background'].inputs[1];w0=wb.default_value;LL=[(o,o.data.energy) for o in bpy.data.objects if o.type=='LIGHT']
    def ex(t,u):
        k=ss((t-tb)/.09);d=1-ss((t-tb-.05)/.10);headat(O,(0,0,5.2-.15*k),t,pitch=.4,hp=-.22+.06*k,lid=.35+.65*k,slid=.3+.35*k,look=(0,-.4),pu=.9,ba=-.6,bh=.5-.6*k,feet=0,tear=0);wb.default_value=w0*d
        for o,e in LL:o.data.energy=e*d
        FX['dark']=1-d;FX['pts']={}
    return show(c,[],lambda t,u:(V((0,-9.2,4.9))+hh(t,.4),(0,-1,5.1),0),ex)
# ------------------------------------------------------------------ morning
@shot(33)
def _():
    S=square13('dawn',lamps=0);c=camera(30,2.4);o=stonify(oldman8());B_=bundle();P2=[stonify(baker8()),stonify(teacher8()),stonify(rex8())];XY=[(-1.75,2.0,.25),(1.75,2.5,-.3),(-.2,4.6,0)];keyl(-2.6,-3.4,3.0,190,'#ffd8a8',1.3,(0,0,1.2));TT=[.42,.75,.95,1.12];CB=[Crumbs(120,i,1.45+.2*(i>0)) for i in range(4)];DU_=[Splash(80,i,(.02,.07),'#d8ccc4') for i in range(4)]
    A=[Act(o,x=.12,y=0,yaw=.0).K(-1,'rest','sleep',**CAR,ms=-.3,hp=-.18).K(TT[0]+.04,'rest','shock',**CAR,mo=.4,hp=-.10).K(TT[0]+.55,'rest','flat',**CAR,hp=.25,hy=.2).K(TT[0]+1.0,'rest','joy',**CAR,hp=-.05,hy=-.35).go(lambda t,q:dict(hz=.05*spr(t-TT[0],4,6),hr=.10*math.sin(t*38)*math.exp(-max(0,t-TT[0])*6)*(t>TT[0])))]
    for i,(q,(x,y,r)) in enumerate(zip(P2,XY)):A.append(Act(q,x=x,y=y,yaw=r).K(-1,('cheeks','fists','fists')[i],'sleep').K(TT[i+1]+.03,'up','shock').K(TT[i+1]+.45,('hug','cheeks','up')[i],'joy').go(lambda t,z,i=i:dict(hz=.10*abs(math.sin((t-TT[i+1])*8))*(t>TT[i+1]+.4))))
    def ex(t,u):
        for q,t0,(x,y),cb,d_ in zip([o]+P2,TT,[(.12,0)]+[a[:2] for a in XY],CB,DU_):e=t-t0;q.st(9 if e<0 else -9);cb(e,(x,y,0),1.0);d_(e,(x,y,.4),2.2,2.6,7,.4)
        carry(o,B_);FX['pts']={'hit':(.12,-.2,1.1)};FX['th']=TT[0]
    return show(c,A,lambda t,u:(L3((-.35,-3.3,1.10),(.2,-4.3,1.35),ss(u))+hh(t,.6)+shake(t,TT[0],.05,6),L3((.1,0,1.18),(0,.6,1.25),ss(u)),-.02,3.3+1.0*ss(u)),ex)
def crowd13(near=1):
    L_=[(baker8(),-1.35,.10,1.0,'cheeks'),(teacher8(),1.35,.15,-1.0,'hug'),(rex8(),-.95,1.35,.45,'up'),(folk8(2),1.05,1.45,-.4,'up'),(folk8(0),-2.2,1.6,.8,'wave')];return [Act(q,x=x,y=y,yaw=r).K(-1,ps,'joy',mo=.5).go(lambda t,z,i=i:dict(hz=.11*abs(math.sin(t*7.2+i*1.1)))) for i,(q,x,y,r,ps) in enumerate(L_)]
@shot(34)
def _():
    S=square13('dawn',lamps=0);c=camera(23,0);O=owl('fold',2.0);keyl(-3.4,-5,4.2,330,'#ffd8a8',1.8,(0,0,1.1));p=milo8();A=Act(p,y=-.35,yaw=0).K(-1,'rest','dead4',**STILL).go();C=crowd13();CF=Loose(90,((-5,5),(-3,8),(0,6)),7,.07,.05,pbr('confe','#ffd86a',.6))
    def ex(t,u):O((0,8.6,0),0,t,hp=.35,lid=.30,slid=.15,look=(0,-.8),pu=.9,ba=-1.5,bh=.4);CF(t,vel=(.4,0,-1.2));p.blow(t);FX['pts']={}
    return show(c,[A]+C,lambda t,u:(L3((-.7,-6.6,1.35),(.3,-5.8,1.4),ss(u))+hh(t),L3((0,1,3.1),(0,1,2.75),ss(u)),.02),ex)
@shot(35)
def _():
    S=square13('dawn',lamps=0);c=camera(42,2.0);p=milo8();b_=baker8();keyl(2.3,-3.4,2.5,130,'#ffd8a8',1.1,(0,0,1.1));A=Act(p,yaw=0).K(-1,'rest','dead4',**STILL).go();B=Act(b_,x=-.60,y=-.52,yaw=1.38).K(-1,'rest','smile',hp=.10,Lp=1.95,Le=.25,Lo=-.10,Lf=.0,lean=.10).K(.85,'rest','worry',hp=.14,Lp=1.92,Le=.25,Lo=-.10,Lf=0,lean=.22,hr=.12).go(lambda t,q:dict(Lo=-.10+.34*math.sin(t*15),Lp=1.93+.05*math.sin(t*7)))
    return show(c,[A,B],lambda t,u:(V((.10-.1*u,-3.75+.35*ss(u),1.18))+hh(t,.5),(-.26+.06*u,0,1.14),0,3.6-.35*ss(u)),lambda t,u:(p.blow(t,(0,0,0),.5),b_.blow(t),FX.__setitem__('pts',{})))
@shot(36)
def _():
    S=square13('dawn',lamps=0);c=camera(50,1.8);p=milo8();BB=Bubble(p);b_=baker8();keyl(-2.2,-3.0,2.4,105,'#ffd8a8',1.0,(0,0,1.1));tp=1.72;A=Act(p,yaw=0).K(-1,'rest','dead4',**STILL).go(lambda t,q:dict(hp=.02+.05*math.sin(t*3.9+1.2),hr=.06));B=Act(b_,x=-1.02,y=.35,yaw=.75).K(-1,'rest','worry',hr=.10,lean=.1).K(1.35,'cheeks','shock',mo=.7).go()
    def ex(t,u):BB(snore(t-.05,.62,.105,.02) if .05<t<tp else 0);p.blow(t,(0,0,0),.5);b_.blow(t);FX['pts']={'hit':tuple(p.hc.matrix_world@V((.05,-p.D/2-.10,-.08)))};FX['th']=tp
    return show(c,[A,B],lambda t,u:(V((.10,-2.75+.55*ss(u),1.16))+hh(t,.4),(-.06,0,1.13),0,2.7-.55*ss(u)),ex)
@shot(37)
def _():
    S=nightsq(moon=0);c=camera(33,0);O=owl('fold',3.0);p=milo8();BB=Bubble(p);area((8,-7,6),1100,'#ffd0a0',3,(0,0,2));area((3,9,10),2000,'#9ac0ff',4,(0,2,3));EL=eyelight(500);keyl(3.2,-3.4,1.8,50,'#ffc870',1.0,(0,-1.6,1.1));A=Act(p,x=0,y=-1.75,yaw=pi-.85).K(-1,'rest','dead4',**STILL).go(lambda t,q:dict(hp=.03+.05*math.sin(t*3.9)))
    def ex(t,u):headat(O,(0,2.55,2.45),t,pitch=1.15,hp=-1.02,hr=.10*math.sin(t*1.2),lid=.12,look=(0,-.3),pu=.6,ba=1.0,feet=0);O.foot(0,(-3.2,6.4,1.1),k=3.0);O.foot(1,(3.2,6.4,1.1),k=3.0);seteyes(O,EL,1,500);BB(snore(t+.25,.70,.17,.04));p.blow(t,(0,0,0),.6);FX['pts']={'e0':tuple(O.ep(1))};FX['eye']=0
    return show(c,[A],lambda t,u:(L3((7.0,-3.4,1.35),(4.2,-4.0,1.22),ss(u))+hh(t,.6),L3((0,-.75,1.85),(0,-1.52,1.34),ss(u)),.02),ex)
@shot(38)
def _():
    S=square13('dawn',lamps=0);c=camera(27,0);O=owl('fold',2.9);area((-9,-9,12),3200,'#ffd8a8',4,(0,3,11));p=milo8();o=oldman8();A=Act(p,x=.75,y=-4.2,yaw=pi+.1).K(-1,'rest','dead4',hp=-.3).go();C=Act(o,x=-.65,y=-4.0,yaw=pi-.1).K(-1,'hips','worry',hp=-.35).go();TJ=1.55
    def ex(t,u):
        d=ss(t/1.4) if t<TJ else 1-back(seg(t,TJ,TJ+.22),1.6);d=max(0,d) if t<TJ+.5 else .55*ss((t-TJ-.5)/.9);O((0,3.5,0),0,t,hp=.22+.55*d,hr=.10*math.sin(t*1.1)+.12*d,lid=.28+.52*d,slid=.12+.25*d,look=(0,-.6),pu=.9,ba=-1.5,bh=.3-.3*d,roll=.035*math.sin(t*1.6));p.blow(t);o.blow(t);FX['pts']={}
    return show(c,[A,C],lambda t,u:(L3((-1.0,-15.2,1.9),(.6,-14.2,2.5),ss(u))+hh(t),L3((0,0,6.7),(0,0,6.6),ss(u)),.02),ex)
@shot(39)
def _():
    S=square13('dawn',lamps=0,hall=0);c=camera(29,0);O=owl('fold',2.9,legs=0);area((-7,-8,8),1500,'#ffd8a8',3,(0,0,3));o=oldman8();C=Act(o,x=.42,y=-3.95,yaw=pi+1.15).K(-1,'rest','smile',Lp=1.25,Le=.35,Lf=.1,Lo=-.1,hp=-.22).go(lambda t,q:dict(Lp=1.22+.16*math.sin(t*8.5)));keyl(-1.0,-6.2,2.4,70,'#ffe0b8',1.0,(1.1,-3.4,1.2))
    def ex(t,u):headat(O,(-.55,0,3.0+.05*math.sin(t*8.5)),t,pitch=1.05,hp=-.62,hr=-.10,lid=.42+.18*ss(t/1.2),slid=.24,look=(.5,-.7),pu=1.15,ba=-1.6,bh=.5,feet=0,tear=0);o.blow(t);FX['pts']={}
    return show(c,[C],lambda t,u:(L3((1.3,-10.6,1.55),(.9,-9.8,1.7),ss(u))+hh(t,.7),L3((-.1,-1,2.75),(-.1,-1,2.8),ss(u)),-.02),ex)
def tucked(k=2.6,**q):O=owl('fold',k,legs=0,**q);Q_=bigquilt(O);return O,Q_
@shot(40)
def _():
    S=square13('dawn',lamps=0);c=camera(24,0);O,Q_=tucked(2.6);area((-10,-10,14),4200,'#ffd8a8',4,(0,2,8));tq=.62;PL=[(baker8(),-4.3,-7.9),(teacher8(),4.2,-8.0),(rex8(),-1.9,-8.9),(folk8(0),2.0,-9.0),(oldman8(),.1,-9.5)];A=[Act(q,x=x,y=y,yaw=math.atan2(x,-(y-2))+pi).K(-1,'fists','joy',lean=-.1).K(.12,'hold','strain',lean=.25,Lf=1,Rf=1).K(tq-.15,'up','joy',lean=-.18,mo=.5).K(tq+.7,'hips','joy').go(lambda t,z,i=i:dict(hz=.05*abs(math.sin(t*8+i))*(t>tq+.4))) for i,(q,x,y) in enumerate(PL)]
    def ex(t,u):
        k=back(seg(t,.12,tq),.9);Q_.scale=(1.06-.06*k,1.06-.06*k,max(.05,.06+.94*k));O((0,2.5,0),0,t,hp=.30+.25*ss(t),lid=.60+.25*ss(t/1.4),slid=.25,look=(0,-.7),pu=1,ba=-1.4,bh=.3,hr=.08);FX['pts']={}
    return show(c,A,lambda t,u:(L3((-1.8,-17.6,2.6),(1.2,-17.3,3.2),ss(u))+hh(t),L3((0,0,5.4),(0,0,6.1),ss(u)),.0),ex)
@shot(41)
def _():
    S=square13('dawn',lamps=0,hall=0);c=camera(30,0);O,Q_=tucked(2.6);v=voice('E');area((-8,-9,14),2200,'#ffd8a8',3,(0,0,13));G_=Pigeon(1.5,seed=0)
    def ex(t,u):k=ss((t-.2)/1.7);O((0,0,0),0,t,hp=.12+.26*k+.02*math.sin(t*2),hr=.10*k,lid=.55+.45*k,slid=.25+.36*k,look=(0,-.5),pu=1.1,ba=-1.4,mo=v(t)*.6+.25*pulse(t,-.2,.9)*(t<.9)*0,hd=(0,0,-.22*k));G_(tuple(O.P((.16,-.18,.98))),.5,t,.2,0);FX['pts']={}
    return show(c,[],lambda t,u:(L3((-1.6,-13.5,12.0),(.3,-12.0,12.5),ss(u))+hh(t),(0,0,13.1),.02-.03*u),ex)
@shot(42)
def _():
    S=square13('night',moon=(-46,190,96,22));c=camera(21,0);O,Q_=tucked(2.7);area((-14,-10,18),4200,'#ffc890',5,(0,3,9));area((15,-6,20),5000,'#9ac0ff',6,(0,3,10));p=milo8();cp=cape(p);A=Act(p,x=1.7,y=-6.4,yaw=.35).K(-1,'rest','dead4',**STILL).go();SM=[nov(ball(1,(0,0,0),puffmat('#cfe0ff',.5),None,seg=20)) for _ in range(4)];light('POINT',(.6,-8.6,2.0),40,'#ffc890',.4)
    def ex(t,u):
        b=math.sin(t*2.0);O((0,3.5,0),0,t,hp=.30+.04*b,hr=.12,lid=1,slid=.62,ba=-1.5,bh=.5,hd=(0,0,-.22+.03*b));Q_.scale=(1+.012*b,1+.012*b,1+.012*b);m=O.P((-.55,-1.25,-.30))
        for i,o_ in enumerate(SM):q=((t*.36+i*.25)%1);o_.location=m+V((-3.0*q-1.6*q*q,-1.5*q,3.0*q));r=.22+.9*q;o_.scale=(r,r,r*.8);o_.hide_render=q>.93
        p.blow(t,(0,0,0),.6);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((.9,-10.2,12.6),(-.5,-17.2,3.4),ss((t-.75)/1.7))+hh(t),L3((0,0,13.2),(0,0,7.7),ss((t-.65)/1.7)),.0),ex)
@shot(43)
def _():
    S=square13('night',hall=0,moon=(-60,200,90,22),lamps=1);c=camera(38,2.2);O,Q_=tucked(2.7);p=milo8();cp=cape(p);BB=Bubble(p);area((-5,-9,6),500,'#ffd0a0',2,(0,-2,3));keyl(-2.0,-10.2,2.3,75,'#ffd0a0',1.0,(.1,-7.1,1.1));area((2.6,-6.0,2.8),90,'#8ab4ff',1.2,(.1,-7.1,1.1));A=Act(p,x=.10,y=-7.15,yaw=.10).K(-1,'rest','dead4',hp=.02,hr=.05).go(lambda t,q:dict(hp=.03+.05*math.sin(t*3.2),lean=.02*math.sin(t*1.6)))
    def ex(t,u):b=math.sin(t*2.0);O((0,3.5,0),0,t,hp=.42+.03*b,hr=.10,lid=1,slid=.36,ba=-.3,hd=(0,0,-.22+.03*b));Q_.scale=(1+.012*b,)*3;BB(snore(t-.2,.52,.115,.02) if t>.2 else 0);p.blow(t,(0,0,0),.6);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((.05,-10.6,1.16),(.02,-10.1,1.18),ss(u))+hh(t,.4),(.05,-7.1,1.20),0,3.3-.4*ss(u)),ex)
