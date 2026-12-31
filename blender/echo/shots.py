from kit12 import *
SHOTS.clear()
def area(p,e,c,s,look):return light('AREA',p,e,c,s,look=look)
def voice(who):
    sp=speak(type('q',(),{})(),who).vis;return lambda t:sum(sp(t+k)[0]*w_ for k,w_ in((-.06,.2),(-.03,.25),(0,.3),(.03,.25)))*1.15
def shk3(t,a=.03):return V((a*math.sin(t*47),0,a*math.sin(t*53)))
def onhand(p,i=1,o=(0,-.03,-.10)):return p.hands[i].g.matrix_world@V(o)
UP2=((.06,0,0),(.06,0,0));DROOP=((.55,.35,.42),(.55,.35,.42));BACK=((.25,-.55,-.10),(.25,-.55,-.10));COVER=((-.12,.95,1.05),(-.12,.95,1.05))
def ears(a,b=None,u=0):
    if b is None:return a
    return tuple(tuple(x+(y-x)*u for x,y in zip(p,q)) for p,q in zip(a,b))
def rimhands(z=1.1,y=-1.6,x=8.2):return dict(L=((-x,y,z),(.1,.85,-.5),(0,-.3,-1),.45),R_=((x,y,z),(-.1,.85,-.5),(0,-.3,-1),.45))
def nightkey(e=1.0,y=-14,z=5):area((-13,-2,12),2600*e,'#ffb070',5,(0,y,z));area((12,0,14),1700*e,'#8ab0ff',5,(0,y,z))
def daykey(e=1.0,y=-20,z=6):area((-14,-4,12),2400*e,'#ffd8a0',6,(0,y,z))
def tremble(t,i,a=.03):return a*math.sin(t*41+i*1.7)
# ------------------------------------------------------------------ the rule
@shot(0)
def _():
    S=canyon('gold');c=camera(21.5,0);E=Echo();daykey();p=milo8();W_=Word('HELLO',3.9,em=.12);A=Act(p,x=-.30,y=-1.9,yaw=.0).K(-1,'rest','dead4').go();LO=Loose(70,((-9,9),(-16,3),(0,13)),3,.16,.05,strata(2.0,0,None,'dust'));area((-3,2,4),90,'#ffe0b0',1.5,(-.3,-1.9,1))
    def ex(t,u):
        o=back(seg(t,.0,.30),1.2);j=1-.10*abs(math.sin(t*21));E((0,-25.5+1.5*u,4.7+.8*ss(u)),pi,t,hp=-.06*o,m=E.mouth('smile','big',(.35+.65*o)*j),look=(0,-.7),ba=.9,ears=ears(UP2,BACK,.55*o+.06*math.sin(t*30)),glow_=1,inem=.16,**rimhands(1.2,-7.5,9.2))
        q=ss(t/1.0);z=seg(t,2.15,2.75)**2
        W_.line((0,L3((0,-19,0),(0,-13.0,0),q).y+15*z,8.9+1.4*q+4*z),.35+.65*back(q,.8),pi,lambda i:(0,0,.22*math.sin(t*3.1+i*1.1),.10*math.sin(t*2.3+i),.09*math.sin(t*2.7+i*1.6),.08*math.sin(t*2+i),1));LO(t,vel=(1.0,7,1.0));p.blow(t,(0,.13,.02),3);FX['pts']={'m':tuple(E.mp()),'w':(0,-13,10.0)};FX['speed']=1
    return show(c,[A],lambda t,u:(L3((.95,5.0,1.25),(.70,4.2,1.35),ss(u))+hh(t)+shk3(t,.012),L3((0,-12,6.1),(0,-12,6.4),ss(u)),-.02),ex)
@shot(1)
def _():
    S=canyon('gold');c=camera(36,2.6);p=baker8();W_=Word('hello',.36,'blue');th=w('hello')-.02;H_=dict(Lp=1.95,Rp=1.95,Le=1.45,Re=1.45,Lo=.12,Ro=.12);A=Act(p,x=.58,y=-1.9,yaw=-2.15).K(-1,'cheeks','smile',**H_,lean=-.06).K(th-.12,'cheeks','joy',**H_,mo=.9,lean=.16,eyes='happy').K(th+.45,'cheeks','joy',**H_,mo=.7,lean=.18,eyes='happy').go();keyl(-2.2,1.6,2.8,150,'#ffe0b0',1.4,(.7,-1.9,1.2))
    def ex(t,u):e=max(0,t-th);W_.line((-.36-.22*e,-2.1-1.3*e,1.42+.22*e),back(seg(t-th,0,.16),1.2)*(1+.15*e),pi-.12,lambda i:(0,0,.04*math.sin(t*9+i),0,.10*math.sin(t*7+i),0,1));W_.hide(t<th);p.blow(t,(.0,.03,0),1.4);FX['pts']={}
    return show(c,[A],lambda t,u:(V((.05-.15*u,3.3-.3*u,1.15))+hh(t),(-.02,-2.2,1.30),.02,5.2),ex)
@shot(2)
def _():
    S=canyon('gold');c=camera(23,0);W_=Word('HELLO',2.15,em=.10);p=baker8();tl=.46;daykey(.8,-4,2);D_=[(-.02+.045*i) for i in(2,0,3,1,4)];A=Act(p,x=.15,y=-.6,yaw=pi+.25).K(-1,'cheeks','joy').K(.18,'rest','shock').K(tl+.05,'up','shock',Ll=1.3,Rl=.8,Lk=1.0,Rk=.6).go(lambda t,q:(lambda e:dict(x=.15+.35*e,y=-.6+5.4*e,z=3.0*e-4.6*e*e if e<.60 else .15,pitch=-2.6*e,roll=1.2*e))(min(.95,max(0,t-tl-.04))));sp=Splash(150,4,(.03,.14),'#e8c890');sp2=Splash(120,9,(.03,.12),'#d8a870');RB=Rubble(30,3,(.06,.30),strata(1.6,0,None,'rb'))
    def f(i,t):
        a=tl+D_[i];q=seg(t,a-.42,a);e=t-a;h=0 if e<0 else .34*abs(math.sin(min(e*11,2*pi)))*math.exp(-e*5);r=(1-q);return(0,-34*r**1.15,(16*r*(1-r)*1.6-9*r*r)+h,-1.5*r+.10*math.exp(-max(0,e)*5)*math.sin(e*25)*(e>0),(.7*(i%2*2-1))*r,0,1)
    def ex(t,u):
        W_.line((0,-3.2,.72),1,pi,lambda i:f(i,t));sp(t-tl,(1.2,-3.0,.1),7,4,9,2.0,(0,4,0));sp2(t-tl-.10,(-2.0,-3.0,.1),7,4,9,1.8,(0,4,0));RB(float(t-tl),(0,-2.9,.2),6,4,9,.03,(0,3,0));p.blow(t,(0,-.10,.05),3);FX['pts']={'hit':(0,-3.0,1.0),'gr':(0,-2.6,0)};FX['th']=tl
    return show(c,[A],lambda t,u:(V((.5-.3*u,6.3+.3*u,1.05))+hh(t)+shake(t,tl,.20,4),L3((0,-6,2.4),(0,-4,1.6),ss(t/.6)),.03),ex)
@shot(3)
def _():
    S=canyon('gold');c=camera(41,2.6);p=teacher8();W_=Word('goodbye',.24,'blue');th=w('goodbye')-.02;A=Act(p,x=.62,y=-1.9,yaw=-2.25).K(-1,'rest','smile',Rp=2.0,Ro=.25,Re=.3,Rf=.0,Lp=-.2,Lo=.25,hr=-.10).K(th-.10,'rest','joy',mo=.8,eyes='happy',Rp=2.0,Ro=.25,Re=.3,Rf=.0,Lp=-.4,Lo=.35,lean=.12,hr=.10).go(lambda t,q:dict(Rp=2.0+.22*math.sin(t*15),Re=.55+.45*math.sin(t*15+1),Ro=.30,hz=.05*abs(math.sin(t*7.5)),roll=.05*math.sin(t*7.5)));keyl(-2.2,1.6,2.8,150,'#ffe0b0',1.4,(.7,-1.9,1.2))
    def ex(t,u):e=max(0,t-th);W_.line((-.42-.06*e,-2.1-1.0*e,1.66+.22*e),back(seg(t-th,0,.16),1.2)*(1+.10*e),pi-.12,lambda i:(0,0,.04*math.sin(t*9+i),0,.10*math.sin(t*7+i),0,1));W_.hide(t<th);p.blow(t,(.0,.03,0),1.5);FX['pts']={}
    return show(c,[A],lambda t,u:(V((-.15+.3*u,3.2-.5*u,1.15))+hh(t),(.0,-2.2,1.30),-.02,5.0),ex)
@shot(4)
def _():
    S=canyon('gold');c=camera(23,0);W_=Word('GOODBYE',1.12,em=.10);p=teacher8();tl=.34;daykey(.7,-4,3)
    def at(t):e=t-tl;return V((1.5*e*e*2.2,-1.0+(-14*(1-seg(t,0,tl)) if e<0 else 1.0*e),(.48 if e<0 else .48)+2.0*max(0,e)+5.5*max(0,e)**2+1.5*(1-seg(t,0,tl))))
    A=Act(p).K(-1,'wave','smile').K(tl-.06,'wave','shock').K(tl+.10,'up','shock',Ll=1.55,Rl=1.45,Lk=1.4,Rk=1.5).K(tl+.70,'wave','worry',Ll=1.55,Rl=1.45,Lk=1.4,Rk=1.5,Ro=.4).go(lambda t,q:(lambda P:dict(x=(.05 if t<tl else P.x),y=(-1.0 if t<tl else P.y),z=(0 if t<tl else P.z+.18),yaw=pi+.35-.8*max(0,t-tl)))(at(t)));sp=Splash(120,4,(.03,.12),'#e8c890')
    def ex(t,u):
        P=at(t);e=max(0,t-tl);W_.line(tuple(P),1,pi,lambda i:(0,-.5*abs(i-3)*(0) ,.10*math.sin(t*6+i*.9)+.22*e*(3-i)*.6,.0,.07*math.sin(t*6+i),0,1));sp(t-tl,(0,-1.2,.05),5,4,9,1.4,(0,3,0));p.blow(t,(0,-.08,-.12),3);FX['pts']={'hit':(0,-1,.7),'gr':(0,-1,0)};FX['th']=tl;FX['speed']=int(t>tl)
    return show(c,[A],lambda t,u:(V((.4,6.6,1.0))+hh(t)+shake(t,tl,.12,5),L3((0,-4,2.0),(.9,-3,5.6),ss((t-tl)/1.0)),.0),ex)
@shot(5)
def _():
    wall9('#5a7a5a');box((3,2.4,.08),(0,0,.7),plankmat('#9a6238','#54301a',w=.30,axis=0,gl=1),None,bev=0);c=camera(40,2.8);keyl(-1.6,-1.2,2.8,60,'#ffe0b8',1.2,(0,0,.7));light('POINT',(1.2,.8,1.8),14,'#ffb870',.2);G=[]
    for i,(x,y,r) in enumerate(((-.28,.42,.35),(.30,.50,-.28),(.02,.52,.08))):g=empty(None,(x,y,.752+.004*i));g.rotation_euler=(-pi/2,0,r);q=empty(g);box((1.0,.008,.68),(0,0,0),pbr('pcb%d'%i,['#8ac0e8','#f0b070','#c890c8'][i],.6),q,bev=.004);box((.92,.009,.30),(0,-.002,-.14),pbr('pcg%d'%i,['#c8603c','#e0c060','#4a8a7a'][i],.7),q,bev=0);G.append(g)
    g=empty();q=paper('',1.14,.78,g,.1,bg='#fff4dc');text('Still flying.',.120,(-.20,-.010,.15),pbr('inkp','#2a3a8a',.6),q,ext=.001);text('Send lunch.',.105,(-.20,-.010,-.02),pbr('inkp','#2a3a8a',.6),q,ext=.001);[box((.36,.003,.004),(.36,-.008,-.02-.09*k),pbr('ln','#8a90a8',.6),q,bev=0) for k in range(3)];box((.19,.006,.22),(.43,-.008,.22),pbr('stmp','#d8483a',.6),q,bev=.003);text('AIR',.075,(.43,-.013,.22),pbr('stw','#fff4e0',.6),q,ext=.001,font=MB);tk=.26
    def ex(t,u):k=seg(t,0,tk);g.location=(L3((1.6,-1.3,1.5),(0,-.10,.775),1-(1-k)**2));g.rotation_euler=(-pi/2,0,1.6*(1-k)-.06+.05*spr(t-tk,4,5));FX['pts']={}
    return show(c,[],lambda t,u:(V((-.05+.05*u,-.86+.05*u,3.75-.20*u))+hh(t,.3)+shake(t,tk,.02,9),(.0,.02,.75),0),ex)
@shot(6)
def _():
    S=canyon('gold');c=camera(38,2.8);p=rex8();W_=Word('THE BEST',.25,'blue');th=w('best')-.02;A=Act(p,x=.62,y=-1.9,yaw=-2.25).K(-1,'hips','smug',lean=-.06,hp=-.10).K(.45,'rest','grin',lean=-.14,hp=-.18,Lp=1.1,Le=1.9,Lo=-.25,Lf=1,Rp=-.2,Re=.5).K(th-.34,'fists','flat',lean=-.30,hp=-.30,Ll=.2,Rl=.2,Lk=.5,Rk=.5).K(th-.06,'fists','yell',lean=.30,hp=.10,Ls=.1,Lp=-.9,Rp=-.9,Lo=.5,Ro=.5,Le=.3,Re=.3).go(lambda t,q:dict(hz=.025*math.sin(t*40)*(t>th)-.10*pulse(t,th-.36,th-.05)+.16*pulse(t,th-.05,th+.22),x=.62-.12*ss((t-th+.1)/.15)));keyl(-2.2,1.6,2.9,155,'#ffe0b0',1.4,(.7,-1.9,1.3))
    def ex(t,u):e=max(0,t-th);W_.line((-.44-.15*e,-2.1-1.2*e,1.62+.24*e),back(seg(t-th,0,.16),1.2)*(1+.12*e),pi-.12,lambda i:(0,0,.04*math.sin(t*9+i),0,.10*math.sin(t*7+i),0,1));W_.hide(t<th);p.blow(t,(.0,.03,.0),1.5);FX['pts']={}
    return show(c,[A],lambda t,u:(V((.2-.35*u,3.8-.5*u-.35*ss((t-th)/.2),.80))+hh(t)+shake(t,th,.03,6),(-.04,-2.2,1.48),.03,5.4),ex)
@shot(7)
def _():
    S=canyon('gold');c=camera(23,0);W1=Word('THE',2.1,em=.10);W2=Word('BEST',2.1,em=.10);p=rex8();tl=.40;daykey(.8,-4,2);A=Act(p,x=.0,y=.9,yaw=pi-.25).K(-1,'fists','yell').K(.16,'fists','shock').K(tl+.02,'cheeks','shock',lean=.25,Ll=.3,Rl=-.2).K(tl+.42,'fists','angry',lean=-.1).K(tl+.60,'fists','yell',lean=.10,hp=.05).go();sp=Splash(150,4,(.03,.13),'#e8c890')
    def f(i,t,a):q=seg(t,a-.40,a);e=t-a;h=0 if e<0 else .30*abs(math.sin(min(e*11,2*pi)))*math.exp(-e*5);r=1-q;return(0,-30*r,14*r*(1-r)*1.6-8*r*r+h,-1.2*r,.6*(i%2*2-1)*r+.05*math.sin(i*2.1),0,1)
    def ex(t,u):
        W2.line((0,-2.6,.74),1,pi,lambda i:f(i,t,tl+.03*i));W1.line((0,-2.6,2.30),1,pi,lambda i:f(i,t,tl+.22+.03*i));sp(t-tl,(0,-2.4,.1),7,4,9,2.6,(0,4,0));p.blow(t,(0,-.14*math.exp(-max(0,t-tl)*3)*(t>tl-.05),.03),3);FX['pts']={'hit':(0,-2.4,1.2),'gr':(0,-2.0,0)};FX['th']=tl
    return show(c,[A],lambda t,u:(V((1.0-.4*u,6.0,.95))+hh(t)+shake(t,tl,.18,4)+shake(t,tl+.24,.10,5),(.0,-2.4,1.75),-.03),ex)
@shot(8)
def _():
    S=canyon('gold');c=camera(25,0);p=rex8();r=random.Random(6);WS=[];X=[(q*(1.04+.05*(k%2)),-1.6-.12*(k%3),.27+.56*k) for k in range(6) for q in(-1,1)]
    for i,(x,y,z) in enumerate(X):WS.append((Word(['ME!','NO!'][i%2],.72,em=.08),x,y,z,.10+.145*i))
    L_=[o for o in bpy.data.objects if o.type=='LIGHT'];E0_=[o.data.energy for o in L_];wb=sc.world.node_tree.nodes['Background'].inputs[1];w0=wb.default_value;Kk=['yell','angry'];A=Act(p,x=0,y=-.2,yaw=.12).K(-1,'fists','yell')
    for k in range(9):A.K(.12+.21*k,('fists','up','fists','hips')[k%4],('yell','angry','yell','yell')[k%4],lean=.10*(-1)**k,hy=.35*(-1)**k)
    A.K(1.75,'limp','tired',lean=.25,hp=.25).go();kl=keyl(-3.0,-4.2,2.6,55,'#ffe0b0',1.4,(0,-.2,1.2));sun=[o for o in L_ if o.data.type=='SUN'][:3];mo=light('SUN',(0,0,0),0,'#90a8ff',.1,look=(.4,.6,-.6))
    def ex(t,u):
        k=ss(t/1.8);wb.default_value=w0*(1-.80*k)
        for o,e in zip(L_,E0_):
            if o.data.type=='SUN':o.data.energy=e*(1-.94*k);o.data.color=(1,1-.35*k,1-.55*k)
        mo.data.energy=2.2*k;L_[1 if len(L_)>1 else 0]
        for W_,x,y,z,a in WS:q=seg(t,a-.09,a);e=t-a;W_.line((x,y,z+3*(1-q)+.10*spr(e,5,6)),1,.10*math.sin(x*3),lambda i:(0,0,0,0,.06*math.sin(x*5+i),0,1 if q>0 else 0))
        FX['pts']={}
    return show(c,[A],lambda t,u:(V((-.3+.6*u,-7.0+.4*u,1.7))+hh(t),(.0,-.9,1.85),0),ex)
@shot(9)
def _():
    S=canyon('night');c=camera(33,2.4);p=rex8();g=empty(p.bod,(0,-p.td/2-.07,.30));m=pbr('silv','#c8d0e4',.42,Metallic=.55,Emission_Color='#c8d0e4',Emission_Strength=.10);cyl(.17,.17,.035,(0,0,0),m,g,seg=40,rot=(pi/2,0,0));torus(.165,.018,(0,-.018,0),m,g,rot=(pi/2,0,0),n=44,k=10);text('2',.24,(0,-.045,-.005),pbr('mdt','#3a4a7a',.4),g,ext=.012,font=MB);[tube([(q*.05,0,.15),(q*.14,.01,.30),(q*.20,.07,.40)],.022,8,pbr('rib9','#3a6ae0',.7),g,flat=.3) for q in(-1,1)];W_=Word('1ST',1.15,em=.14)
    A=Act(p,x=0,y=-.8,yaw=.12).K(-1,'limp','tired',hp=.22,lean=.16).K(.55,'limp','worry',hp=.05,lean=.10,mo=.35).K(.85,'limp','sad',hp=.24,lean=.18).go();keyl(-2.2,-3.6,2.4,75,'#ffd0a0',1.2,(0,-.8,1.2));area((3,1.5,3.5),130,'#8ab0ff',1.4,(0,-.8,1.2))
    def ex(t,u):W_.line((.0,1.6,3.02),1,.05,lambda i:(0,0,0,0,(.05,-.04,.06)[i],0,1));p.blow(t,(.02,.01,0),1);g.rotation_euler=(0,.12*math.sin(t*3),0)
    return show(c,[A],lambda t,u:(V((-.25+.15*u,-4.7+.25*u,1.15))+hh(t,.6),(.0,-.6,1.48),0,3.8),ex)
# ------------------------------------------------------------------ it comes for our words
@shot(10)
def _():
    S=canyon('night');c=camera(25,0);E=Echo(arms=0);nightkey(.85,-20,2);W_=Word('...',.9,'gold',em=.7);tp=1.10
    def ex(t,u):
        k=back(seg(t,.12,.75),.7);o=pulse(t,tp-.12,tp+.60);E((0,-21,-9+10.6*k),pi,t,hp=.04-.12*o,m=E.mouth('shut','o',ss(o*1.6)*.8),lid=1-.95*ss(seg(t,.50,.72)) if t<1.62 else .12+.25*ss((t-1.62)/.2),look=(0,-.55 if t>1.5 else 0),pu=.8,ba=-.45*ss((t-1.5)/.3),bh=.5*ss((t-1.5)/.3),ears=ears(UP2,DROOP,.55*ss((t-1.55)/.4)));e=t-tp;m=E.mp();W_.line((m.x,m.y+1.2+.9*min(1,max(0,e)*3),m.z+.4-(0 if e<.2 else 4.0*(e-.2)**2)),1.5*back(seg(e,0,.15),1),pi,lambda i:(0,0,-.35*max(0,e-.25)*i,0,0,0,1));W_.hide(e<0);FX['pts']={}
    return show(c,[],lambda t,u:(V((1.6-.6*u,2.6-.6*u,2.4))+hh(t),L3((0,-20,1.0),(0,-20,3.8),ss(t/.9)),.02),ex)
def townnight(E_=1,n=30):
    S=canyon('night',town=0,ledge=0,mesas=1);r=random.Random(8);S.H=[]
    for i,(x,y,ry) in enumerate(((-6.6,9.5,-.35),(6.8,8.6,.32),(-6.3,16.8,-.60),(6.5,16,.55),(-14,10,-.2),(14.5,9,.2),(-15.5,18,-.4),(15.5,17,.4))):
        dup(cottage(1+i%5,1,0),(x,y,-.05),pi+ry,1.0)
        if i<4:light('POINT',(x-(1.6 if x>0 else -1.6),y+1.4,2.0),130,'#ffb45a',.3);lantern(x-(2.9 if x>0 else -2.9),y+1.0,0,40,1.3)
        S.H.append((x,y+.6))
    return S
@shot(11)
def _():
    S=townnight();CR=crowd(S);c=camera(23,0);E=Echo();nightkey(1.0,-8,9);tg=.52;sp=Splash(140,4,(.04,.16),'#c0a890')
    def ex(t,u):
        g=ss(seg(t,.10,tg));g2=ss(seg(t,.28,tg+.20));k=back(seg(t,.45,1.35),.6);E((0,-15.5+3*k,-7+17.0*k),pi,t,hp=.10+.10*k,lean=0,m=E.mouth('shut','smile',.0),lid=.10,look=(0,-1),pu=.55,ba=.55,ears=ears(BACK,UP2,k),L=(L3((-7.2,-6,-6),(-7.6,3.4,1.6),g),(.12,.9,-.45),(0,-.3,-1),.4),R_=(L3((7.2,-6,-6),(7.8,3.0,1.6),g2),(-.12,.9,-.45),(0,-.3,-1),.4));sp(t-tg,(-7,4.6,.2),6,4,9,1.4);FX['pts']={'gr':(-7,4.6,0)};FX['th']=tg
    return show(c,[a for _,a in CR],lambda t,u:(V((.6-.4*u,19.6-.6*u,1.5+.2*u))+hh(t)+shake(t,tg,.10,5)+shake(t,tg+.20,.10,5),L3((0,0,3.4),(0,-4,7.4),ss((t-.35)/1.1)),-.02),ex)
def crowd(S,face='shock',pose='rest'):
    P_=[];r=random.Random(2)
    for i,(k,x,y) in enumerate(((2,1.55,13.6),(4,-1.45,13.0),(1,.35,11.6))):q=folk8(k);P_.append((q,Act(q,x=x,y=y,yaw=.15*(-1)**i).K(-1,pose,face,hp=-.45).go(lambda t,z,i=i:dict(hz=.02*abs(math.sin(t*9+i))))))
    area((-3,17,4),260,'#ffc890',2,(0,13,1));return P_
SW=['good morning','please','thank you','oops','bless you','soup','hello?','more cake','mine too','yes','why','la la la','ouch','see you']
@shot(12)
def _():
    S=townnight();CR=crowd(S);[a.K(.12,'cheeks','shock',mo=1,hp=-.45) for _,a in CR];[a.go(a.f) for _,a in CR];c=camera(22,0);E=Echo();nightkey(1.0,-8,10);r=random.Random(5);WS=[]
    for i,x in enumerate(SW):h=S.H[i%8];WS.append((Word(x,.62 if not i%2 else 1.0,'gold',em=2.0),(V((h[0]*.62,h[1]-.5,1.8)) if i%2 else V(((1.55,-1.45,.35)[(i//2)%3],(13.1,12.5,11.1)[(i//2)%3],1.35))),.12+.11*i,r.uniform(-1,1)))
    l=light('POINT',(0,-6,8),0,'#ffb040',1.5)
    def ex(t,u):
        o=ss(seg(t,.0,.35));E((0,-12.5,9.5-.4*o),pi,t,hp=.22,m=E.mouth('shut','o',o*(1+.08*math.sin(t*18))),lid=.0,look=(0,-1),pu=.6,ba=.7,ears=ears(UP2,((.35,.15,.1),(.35,.15,.1)),o),inem=.30,**rimhands(1.6,3.2,7.7));m=E.mp();m=V((m.x,m.y+.1,m.z-.3));l.location=m+V((0,2.0,0));l.data.energy=1500*o
        for W_,a,t0,q in WS:
            k=seg(t,t0,t0+1.05);k=k**1.5;P_=lambda k:curve3(tuple(a),tuple(a+V((q*2,0,5))),(q*4,-3,m.z+1.5*q),tuple(m),k);s_=back(seg(t,t0,t0+.18),1)*(1-.80*k)
            for i in range(len(W_.L)):kk=max(0,min(1,k-.020*(i-len(W_.L)/2)*(k>0)));b=P_(kk);b2=P_(min(1,kk+.02));W_.set(i,tuple(b+V((-W_.x[i]*s_,0,.10*math.sin(t*9+i)))),(0,.2*math.sin(t*8+i),pi),s_*(0 if k>=1 else 1))
        FX['pts']={'m':tuple(m)};FX['suckm']=o
    return show(c,[a for _,a in CR],lambda t,u:(L3((.5,19.0,1.5),(.2,17.6,1.7),ss(u))+hh(t),L3((0,-6,7.6),(0,-7,7.8),ss(u)),.0),ex)
def stolen(W_,p,t,t0,to=(-1.8,-.9,3.3),k=1.0,dt=.05,cr=.25,yaw=0,life=.9):
    """letters come out of a mouth one after another and are pulled away"""
    bpy.context.view_layer.update();o=p.hc.matrix_world@V((0,-p.D/2-.05,-.10))
    n=len(W_.L)
    for i in range(n):
        e=t-t0-dt*i;q=max(0,min(1,e/life));a=V((W_.x[i]*k,-.50,-.16+.08*math.sin(t*8+i)));u=ss(min(1,e/.30));z=(q**2.2);P_=o+a*u;P_=P_+(V(to)-P_)*z;W_.set(i,tuple(P_),(0,.25*math.sin(t*7+i)*(.3+z),yaw),k*back(seg(e,0,.16),1)*(1-.5*z) if 0<e else 0)
@shot(13)
def _():
    wall9('#6a9a8c');c=camera(35,2.4);p=baker8();table9(0,-.62,2.0,.7,.66,cl='#e8dcc4');r=random.Random(2);[ball(.13,(x,-.60+.08*(i%2),.78),pbr('bread','#c8823a',.6),None,seg=20,scale=(1.5,.9,.75)) for i,x in enumerate((-.72,-.40,.42,.75))];keyl(-2.0,-3.0,2.6,190,'#ffd8b0',1.2,(0,0,1.3));light('POINT',(1.7,.4,2.6),30,'#ffb060',.3);W_=Word('good morning',.30,'gold',em=2.0);t0=.30
    A=Act(p,y=.05).K(-1,'up','joy',mo=.4).K(t0-.05,'up','shock',mo=1.0,hp=-.10).K(.95,'cheeks','shock',lean=-.05).K(1.35,'cheeks','worry').go()
    return show(c,[A],lambda t,u:(V((.15-.2*u,-4.3+.3*u,1.35))+hh(t,.6),(-.05,0,1.42),0,3.9),lambda t,u:(stolen(W_,p,t,t0,(-2.4,-1.4,3.6),1.0,.045,life=1.0),FX.__setitem__('pts',{})))
@shot(14)
def _():
    wall9('#8a5a96',wains='#6a4a3a');c=camera(37,2.4);p=rex8();text('REX',.42,(0,1.31,2.75),pbr('bnr','#ffd86a',.35,Metallic=.6,Emission_Color='#ffc040',Emission_Strength=.25),None,ext=.02,font=MB);[text('*',.30,(x,1.31,z),pbr('bnr','#ffd86a',.35),None,ext=.02) for x,z in((-.95,2.6),(.95,2.6))];keyl(-2.0,-3.0,2.6,180,'#ffe0c0',1.2,(0,0,1.4));light('POINT',(1.7,.4,2.6),30,'#ffb060',.3);W_=Word('me',.34,'gold',em=2.0);t0=.62
    A=Act(p).K(-1,'hips','smug').K(t0-.10,'hips','shock',mo=.9).K(t0+.10,'rest','shock',hy=-.15).K(1.15,'rest','worry',gx=-1,gy=1).K(1.5,'shrug','worry',mo=.5).go()
    def ex(t,u):
        o=p.hc.matrix_world@V((0,-p.D/2-.12,-.10));e=t-t0;q=max(0,min(1,(e-.55)/.55))**2;P_=o+V((-.42*ss(e/.35),-.45*ss(e/.2),.05*math.sin(t*6)-.06));P_=P_+(V((-2.2,-1.2,3.6))-P_)*q;W_.line(tuple(P_),back(seg(e,0,.14),1.5) if e>0 else 0,0,lambda i:(0,0,0,0,.12*math.sin(t*9+i),0,1))
    return show(c,[A],lambda t,u:(V((-.1+.2*u,-4.3+.3*u,1.40))+hh(t,.6),(0,0,1.52),0,3.9),ex)
def abed(S,p,face='dead4',**k):return Act(p,x=.12,y=1.0,z=-.05).K(-1,'rest',face,**k)
def bedpillow():P_=Pillow(1.25);P_((.12,1.33,1.02),(1,0,0),(0,-1,.35));return P_
GP=dict(x=-.76,y=.20,yaw=1.0)
@shot(15)
def _():
    S=bedroom();c=camera(25,0);p=milo8();o=speak(oldman8(),'G');bedpillow();W_=Word('good night',.26,'gold',em=2.2);t0=.12;A=abed(S,p,'dead4',hy=-.45,gx=-.8).K(1.0,'rest','flat',hy=-.35,gx=-.5,gy=1.0,hp=-.18).K(1.7,'rest','dead4',hy=.0,gy=1,hp=-.30).go();B=Act(o,**GP).K(-1,'rest','smile',talk=1,lean=.10,Rp=.9,Re=.5).K(.62,'rest','shock',mo=.8,lean=.05,hp=-.1).K(1.15,'rest','worry',Rp=1.9,Re=1.9,Ro=-.25,hp=-.15,hy=.35).go()
    def ex(t,u):
        S.quilt(t);bpy.context.view_layer.update();o_=o.hc.matrix_world@V((0,-o.D/2-.10,-.12));to=V((0,1.7,2.72))
        for i in range(len(W_.L)):
            e=t-t0-.055*i;q=max(0,min(1,(e-.55)/1.25))**1.8;a=V((-.50+(.5+W_.x[i])+.10,-.55,.42+.05*math.sin(t*7+i)));P_=o_+a*ss(min(1,e/.35));P_=curve3(tuple(P_),tuple(P_+V((.2,-.3,.9))),(.1,.6,3.0),tuple(to+V((0,1.6*q,.5*q))),q) if q>0 else P_;W_.set(i,tuple(P_),(0,.2*math.sin(t*6+i),0),back(seg(e,0,.16),1)*(1-.45*q) if 0<e and q<1 else 0)
        FX['pts']={}
    return show(c,[A,B],lambda t,u:(L3((.0,-3.55,1.55),(.0,-3.25,1.75),ss(u))+hh(t,.6),L3((-.22,.6,1.48),(-.12,.8,1.85),ss((t-.9)/1.3)),0),ex)
@shot(16)
def _():
    S=bedroom();S.mn.data.energy=50;c=camera(38,1.9);o=oldman8();A=Act(o,**{**GP,'yaw':.55}).K(-1,'rest','worry',Rp=1.75,Re=1.95,Ro=-.30,hp=.05,mo=.0).K(.35,'rest','worry',Rp=1.75,Re=1.95,Ro=-.30,hp=-.03,mo=.45).K(.60,'rest','worry',Rp=1.75,Re=1.95,Ro=-.30,mo=.05).K(.80,'rest','worry',Rp=1.75,Re=1.95,Ro=-.30,mo=.5,hp=-.03).K(1.10,'rest','sad',Rp=1.6,Re=1.95,Ro=-.30,hp=.16).go();keyl(-1.9,-2.2,2.0,30,'#ffd0a0',1.0,(-.86,.2,1.2))
    return show(c,[A],lambda t,u:(V((-.45,-2.75+.25*u,1.30))+hh(t,.5),(-.80,.2,1.26),0,2.9),lambda t,u:(S.quilt(t),o.blow(t)))
@shot(17)
def _():
    S=bedroom(lampon=.25);c=camera(40,1.9);p=milo8();bedpillow();A=abed(S,p,'sleep',hp=.10,hr=.16).K(.78,'rest','peek',hp=.08,hr=.14).K(1.35,'rest','sleep',hp=.10,hr=.16).go();keyl(-1.4,-1.8,2.3,18,'#a8c0ff',1.0,(.1,1,1.2))
    return show(c,[A],lambda t,u:(V((.0,-2.1+.2*u,1.50))+hh(t,.4),(.12,1.0,1.20),0,3.0),lambda t,u:(S.quilt(t),p.blow(t,(0,0,0),.6)))
@shot(18)
def _():
    S=bedroom(lampon=.35);c=camera(40,1.8);p=speak(milo8(),'M');P_=Pillow(1.15);A=abed(S,p,'dead4',talk=1,hp=-.04).K(1.12,'rest','dead4',talk=1,hp=.02,Rp=1.2,Re=1.2,Ro=-.1,Rf=1).go();keyl(-1.2,-1.8,1.9,26,'#ffd0a0',.9,(.1,1,1.2))
    def ex(t,u):k=back(seg(t,1.10,1.32),1);S.quilt(t);P_(L3((.12,1.33,1.02),(.62,.60,1.02),k),L3((1,0,0),(.35,0,1),k),(0,-1,.3));p.blow(t,(0,0,0),.8)
    return show(c,[A],lambda t,u:(V((.02,-1.95+.55*ss(u),1.42))+hh(t,.4),(.12,1.0,1.25),0,2.9-.5*ss(u)),ex)
# ------------------------------------------------------------------ face to face
def held(P_,p,d=(.2,-.2,1),flat=(0,-1,.2),i=1,k=None,off=.30):
    h=onhand(p,i,(0,-.02,-.07));u=V(d).normalized();P_(h+u*off,tuple(u),flat,k)
@shot(19)
def _():
    S=canyon('night');c=camera(21.5,0);E=Echo();nightkey(1.05,-15,6);v=voice('E');p=milo8();P_=Pillow(1.15);tv=w('mine')-.05;A=Act(p,x=-.35,y=-1.9,yaw=0).K(-1,'rest','dead4',Rp=.15,Ro=.28,Rf=1).go();LO=Loose(80,((-8,8),(-16,3),(0,12)),3,.13,.05,strata(2.0,0,None,'dust'));area((-3,3,3),80,'#ffd0a0',1.5,(-.3,-1.9,1));l=light('POINT',(0,-11,5),0,'#ffb040',2)
    def ex(t,u):
        o=back(seg(t,tv-.04,tv+.14),1.3)*(1-.25*ss((t-tv-.7)/.3));an=pulse(t,tv-.40,tv);E((0,-19.5+2.6*ss(t/1.6)-1.2*an,5.0+.5*an),pi,t,hp=.10-.18*an+.10*o,m=E.mouth('shut','big',o*(1-.08*math.sin(t*37))),lid=.05,look=(-.05,-.95),rage=0,pu=.42,ba=1.0,ears=ears(UP2,BACK,o),inem=.10+.12*o,**rimhands(1.2,-5.5,9.0));held(P_,p,(-.25,.05,-1),(1,0,0));LO(t,d=(0,2*t+16*max(0,t-tv),t),vel=(0,6,0));p.blow(t,(0,.04+.20*(o>.2),.02),2.5);l.data.energy=1300*o;FX['pts']={'m':tuple(E.mp())};FX['th']=tv;FX['v']=o
    return show(c,[A],lambda t,u:(L3((.95,4.4,1.05),(.55,3.4,1.10),ss(u))+hh(t)+shk3(t,.05)*(t>tv),L3((0,-12,4.6),(0,-12,4.9),ss(u)),-.03),ex)
@shot(20)
def _():
    S=canyon('night',town=16);c=camera(22,0);W_=Word('MINE',4.2,em=.16);p=milo8();P_=Pillow(1.15);A=Act(p,x=-.0,y=-2.0,yaw=0).K(-1,'rest','dead4',Rp=.15,Ro=.28,Rf=1).go();area((-9,-10,8),1500,'#ffb070',4,(0,-12,3));area((9,-14,9),900,'#8ab0ff',4,(0,-10,3));LO=Loose(90,((-8,8),(-34,2),(-1,12)),3,.16,.05,strata(2.0,0,None,'dust'))
    def ex(t,u):
        y=lambda i:-36+27.5*seg(t,-.1,1.12)-2.2*i;[W_.set(i,((-3.4,-.9,1.0,3.5)[i]*-1*.9,y(abs(1.5-i)*.6),2.6+.4*math.sin(t*7+i*2)),(.15*math.sin(t*9+i),.35*math.sin(t*5+i*1.7),pi+.25*math.sin(t*6+i)),1) for i in range(4)];held(P_,p,(-.25,.05,-1),(1,0,0));LO(t,vel=(0,30,1));p.blow(t,(0,.20,.03),3);FX['speed']=1;FX['pts']={'m':(0,-2,1)}
    return show(c,[A],lambda t,u:(L3((5.4,-40+0,6.2),(3.4,-19,3.4),seg(t,-.05,1.1))+hh(t)+shk3(t,.03),L3((0,-14,2.4),(0,-2,1.2),ss(t/1.0)),.10-.10*u),ex)
@shot(21)
def _():
    S=canyon('night',town=0);[setattr(o,'location',(o.location.x,o.location.y-10,o.location.z)) for o in list(bpy.data.objects) if o.type in('MESH','CURVES')];c=camera(25,0);tq=.42;W_=Word('MINE',4.3,em=.12);p=milo8();P_=Pillow(1.5);keyl(-3.6,-3.4,2.8,120,'#ffc890',1.4,(0,0,1.2));area((4,4,4),260,'#8ab0ff',2,(0,0,1.2));area((5,-4,6),500,'#ffb070',2.5,(3,0,1.6));l=light('POINT',(1.3,-.6,1.5),0,'#ffe0b0',.4);sp=Splash(130,31,(.03,.12),'#d8b890');RB=Rubble(34,3,(.03,.16),strata(1.6,0,None,'rb'))
    A=Act(p,x=-.75,y=-.6,yaw=pi/2-.35).K(-1,'rest','dead4',Rp=.2,Rf=1).K(tq-.14,'rest','dead4',Rp=1.50,Re=.05,Ro=.0,Rf=.9,hy=-.30,lean=.14,Ll=.45,Rl=-.45).K(tq+.5,'rest','dead4',Rp=1.50,Re=.12,Ro=.0,Rf=.9,hy=-.75,gx=-.6,lean=.10,Ll=.40,Rl=-.40).go(lambda t,q:dict(x=-.75-.16*ss((t-tq)/.12)*(t>tq)));T0=[tq,tq+.30,tq+.52,tq+.74];X0=[1.16,3.03,5.1,7.7]
    def ex(t,u):
        kick=sum(.10*pulse(t,a,a+.12) for a in T0[1:])
        for i in range(4):r=1-seg(t,T0[i]-.40,T0[i]);e=t-T0[i];W_.set(i,(X0[i]+17*r**1.2+.12*spr(e,5,6)-(kick*.4 if i<2 else 0),-.35,1.12+.5*r+.08*math.sin(t*20)*r),(0,.03*math.sin(i*3)+.5*r*(-1)**i+(.05*spr(e,6,5)),-.42),1)
        h=onhand(p,1,(0,-.02,-.07));sq=math.exp(-abs(t-tq-.05)*8)*(t>tq-.02);P_(h+V((.13,0,.05)),(0,.35,1),(1,-.1,0),1.45);P_.g.scale=(1.45*(1+.12*sq),1.45*(1-.45*sq),1.45*(1+.12*sq));e=t-tq;l.data.energy=420*math.exp(-max(0,e)*6)*(e>0);sp(e,(.6,-.5,.05),6,2.6,9,1.0,(-2,0,0));RB(float(e),(1.4,-.5,.4),5,3.5,9,.03,(-1.5,0,0));p.blow(t,(-.16*math.exp(-abs(e)*4)*(e>-.05),.02,.02),2.5);FX["pts"]={"hit":(.12,-.7,1.15),"gr":(.1,-.6,.05)};FX['th']=tq;FX['th2']=T0[1:]
    return show(c,[A],lambda t,u:(L3((-1.5,-5.6,.70),(-1.3,-6.7,.80),ss((t-tq)/1.2))+hh(t)+shake(t,tq,.16,3.5)+sum((shake(t,a,.06,6) for a in T0[1:]),V((0,0,0))),L3((.25,-.4,1.55),(.62,-.4,1.72),ss((t-tq)/1.2)),-.04),ex)
@shot(22)
def _():
    S=canyon('night');c=camera(25,2.2);p=milo8();P_=Pillow(1.15);TH=w('silence')+.95-.65;TH=w('silence')+.12;LO=Loose(260,((-6,6),(-6,7),(0,8)),4,.12,.06,strata(2.2,0,None,'dust'));l=light('POINT',(0,-1.0,1.5),0,'#c8ecff',.4);l2=light('POINT',(0,1.2,1.0),0,'#9ae4ff',.4);sp=Splash(170,4,(.02,.06),'#ffffff');keyl(-2.8,-3.9,2.4,60,'#ffc890',1.2,(0,-.4,1.2));area((3,2,3),110,'#8ab0ff',1.2,(0,-.4,1.2))
    A=Act(p,y=-.4).K(-1,'fists','dead4',Rf=1,Lf=.9).K(.55,'fists','peace',Rf=1,Lf=.9,hp=-.03).K(TH-.25,'fists','peace',Rf=1,Lf=1,hp=.12,lean=.04).K(TH-.02,'fists','angry',Rf=1,Lf=1,hp=.03,lean=.06,Ls=.10).go(lambda t,q:dict(z=.10*ss((t-TH)/.8)))
    def ex(t,u):
        e=t-TH;on=e>=0;a=ss((t-TH+1.0)/.9)*.30;p.pw=1 if on else a;held(P_,p,(.30,-.1,-1),(.5,-1,0));p.blow(t,(.02*math.sin(t*7),.02,(.10+.03*math.sin(t*11)) if on else .01),3 if on else 1.0*(1-.8*ss(t/TH)))
        if not on:LO(0,d=(.9*t*(1-t/(2*TH)),.4*t,-.9*t*(1-t/(2*TH))))
        else:LO.tt=t;LO.burst(e+.02,(0,1.2,1.6),19,4,1.0,(0,5,3),1.6,flip=1)
        l.data.energy=(20+170*math.exp(-e*7)) if on else 14*a;l2.data.energy=(110+420*math.exp(-e*4)) if on else 0;sp(e,(0,-.4,.1),3.0,5.0,3.0,.5);FX['aura']=[(p,1.0 if on else a*.5)];FX['pts']={'hit':(0,-.4,.9),'m':(0,-.85,1.15)};FX['th']=TH
    def cm(t,u):
        if t<TH:q=t/TH;return(V((-.05,-3.95+.45*q,1.16))+hh(t,.5),(0,-.4,1.18),0,3.3-.4*q)
        e=t-TH;k=back(e/.55,.8);return(V((-.5*k,-3.5-1.15*k+.5*ss((e-.5)/1.3),1.16-.72*k))+shake(t,TH,.12,3)+hh(t),(0,-.4,1.18+.30*k),.04*k,2.9+1.6*k)
    return show(c,[A],cm,ex)
RUNP=dict(Rp=-.6,Re=.4,Ro=.5,Rf=1,Lp=-.9,Le=.3,Lo=.35,Lf=.9)
@shot(23)
def _():
    S=canyon('night');c=camera(23,0);E=Echo();nightkey(1.0,-22,7);p=milo8();P_=Pillow(1.15);W1=Word('GOODBYE',2.6,em=.14);W2=Word('HELLO',2.6,em=.14);LT=[(W1,i) for i in range(7)]+[(W2,i) for i in range(5)];l=light('POINT',(0,0,0),140,'#c8ecff',.4);LO=Loose(90,((-9,9),(-24,4),(-3,16)),4,.14,.05,strata(2.0,0,None,'dust'));ST=[0,.27,.54,.81,1.08,1.35,1.70];SP=[V((-.4,-3.0,.0)),V((1.0,-5.2,2.0)),V((-.9,-7.4,3.6)),V((1.1,-9.5,5.2)),V((-.6,-11.4,6.9)),V((.8,-13.0,8.7)),V((.2,-14.6,10.8))]
    def at(t):
        t=max(0,min(1.699,t));i=next(k for k in range(6) if t<ST[k+1]);u=(t-ST[i])/(ST[i+1]-ST[i]);return SP[i].lerp(SP[i+1],u)+V((0,0,1.15*4*u*(1-u)*.8))
    A=Act(p,yaw=0).K(-1,'rest','angry',**RUNP,lean=.35,Ll=1.2,Rl=-.5,Lk=1.4,Rk=.6)
    for i,a in enumerate(ST[1:-1]):A.K(a-.02,'rest','angry',**RUNP,lean=.40,Ll=.4,Rl=.5,Lk=1.3,Rk=1.3).K(a+.12,'rest','angry',**RUNP,lean=.30,**(dict(Ll=1.3,Rl=-.6,Lk=1.4,Rk=.5) if i%2 else dict(Rl=1.3,Ll=-.6,Rk=1.4,Lk=.5)))
    A.go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,yaw=.12*math.sin(t*9)))(at(t)))
    def ex(t,u):
        E((0,-27,7.5),pi,t,hp=-.05,m=E.mouth('shout','big',.5+.5*math.sin(t*16)),look=(-.05*math.sin(t*3),-.2+.5*u),pu=.45,ba=1.0,ears=ears(BACK),inem=.3,**rimhands(1.2,-9,9.5));m=E.mp();P0=at(t)
        for j,(W_,i) in enumerate(LT):
            if 1<=j<=5:h=SP[j];a=ST[j];e=t-a;pos=h+V((0,0,-1.02-.55*pulse(t,a,a+.22)))+V((0,7.0*max(0,e)*max(0,e)*2.2,-3*max(0,e)**2))+V((0,-9*max(0,a-t),1.0*max(0,a-t)));rot=(.10*math.sin(t*5+j)+.8*max(0,e),.14*math.sin(j*2.1)+.5*max(0,e)*(-1)**j,pi)
            else:x=(-5.2,0,0,0,0,0,5.0,-4.0,4.4,-6.2,6.4,-3.4)[j];k=(t*.85+j*.17)%1.0;pos=V((x*(.35+.9*k),m.y+(26*k),m.z-1+(j%3-1)*2.2*k));rot=(t*2+j,t*1.4*(-1)**j,pi+j)
            W_.set(i,tuple(pos),rot,1 if 1<=j<=5 else min(1,.25+1.2*((t*.85+j*.17)%1.0)))
        p.pw=1;l.location=P0+V((1.6,.8,1.8));held(P_,p,(.3,.5,-.9),(1,0,0));p.blow(t,(0,.16,-.03),3);LO(t,vel=(0,14,-.6));FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(P0+V((0,0,.7)))};FX['speed']=1
    def cm(t,u):P=at(t);Q_=SP[0].lerp(SP[6],min(1,t/1.7));P=Q_.lerp(P,.45);return(P+L3((2.9,5.2,.9),(2.0,5.8,1.2),u)+hh(t,2),P+L3((-.2,-3,1.2),(-.1,-4,1.2),u),-.07+.1*u)
    return show(c,[A],cm,ex)
@shot(24)
def _():
    S=canyon('night',town=0);c=camera(23,0);E=Echo();nightkey(.9,-26,10);p=milo8();P_=Pillow(1.6);tc=.62;W_=Word('O',4.6,em=.14);W2=Word('BEST',2.6,em=.14);area((-7,-16,16),2600,'#ffc890',4,(0,-13,10));area((8,-8,12),1500,'#8ab0ff',4,(0,-13,10));l=light('POINT',(0,0,0),150,'#c8ecff',.4);RB=[Rubble(46,40+i,(.12,.62),strata(1.0,0,None,'rb')) for i in range(2)];sk=light('POINT',(0,-13,11),0,'#ffe8c0',.6);C0=V((0,-15,11.4))
    def at(t):e=t-tc;return V((-.1+.3*t,-10.3-2.7*ss(t/tc)-3.5*max(0,e),10.3+1.8*math.sin(min(1,t/tc)*pi/2)+.8*max(0,e)))
    A=Act(p).K(-1,'rest','angry',Rp=2.6,Re=.5,Ro=.3,Rf=1,Lp=-.4,Lo=.6,lean=-.25,Ll=1.1,Rl=-.3,Lk=1.6,Rk=1.0).K(tc-.16,'rest','angry',Rp=3.2,Re=.6,Ro=.2,Rf=1,Lp=.8,Lo=.6,lean=-.35,Ll=.9,Rl=-.2,Lk=1.7,Rk=1.4).K(tc,'rest','yell',Rp=1.0,Re=.05,Ro=-.2,Rf=1,Lp=-.8,Lo=.6,lean=.45,Ll=.3,Rl=-.5,Lk=1.0,Rk=.6).K(tc+.35,'rest','angry',Rp=.4,Re=.05,Ro=-.4,Rf=1,Lp=-.9,Lo=.6,lean=.45,Ll=.6,Rl=-.4,Lk=1.0,Rk=.6).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,yaw=-.25+.5*ss((t-tc+.1)/.2),roll=.10*math.sin(t*5)))(at(t)))
    def ex(t,u):
        e=t-tc;kk=ss(seg(t,tc,tc+.25));E((0,-29,8.8),pi,t,m=E.mouth('big','o',kk),look=(0,-.1+.3*kk),pu=.45+.3*kk,ba=1.0-1.5*kk,bh=.7*kk,ears=ears(BACK,UP2,kk),inem=.12,L=((-9.5,-17,3),(.1,.8,.3),(0,-.3,-1),.4),R_=((9.5,-17,3),(-.1,.8,.3),(0,-.3,-1),.4));p.pw=1;P0=at(t);l.location=P0+V((1.4,1.4,1.2));y=C0.y-15*(1-seg(t,-.2,tc));W_.set(0,(C0.x,y,C0.z),(.3*math.sin(t*4),.5*t,pi),1 if e<0 else 0);[rb(float(e),(C0.x,C0.y+.6,C0.z-.2),13+3*i,7,6,-40,(0,-7,1)) for i,rb in enumerate(RB)];[W2.set(i,((-6,-3.4,3.9,6.2)[i],-26+16*t+i,(7.5,14.6,8.2,13.6)[i]),(t+i,t*1.3,pi+i),1) for i in range(4)];an=math.radians(1);d=L3((-.2,.9,.8),(.1,-1,-.25),ss(seg(t,tc-.13,tc+.03)));h=onhand(p,1,(0,-.02,-.07));P_(h+V(d).normalized()*.42,tuple(d),(0,-1,.6) if t<tc else (0,-.4,-1),1.6);sk.data.energy=800*math.exp(-max(0,e)*8)*(e>0);p.blow(t,(0,.14,.02),3);FX['aura']=[(p,1.0)];FX['pts']={'hit':tuple(C0+V((0,1.6,0))),'m':tuple(P0+V((0,0,.7)))};FX['th']=tc
    return show(c,[A],lambda t,u:(L3((3.2,-6.0,10.2),(3.6,-5.2,11.2),u)+hh(t,2)+shake(t,tc,.20,3.5),(-.1,-13.0,11.5),.05-.10*u),ex)
def beforeface(E,t,**k):E((0,-22,8.5),pi,t,**k)
@shot(25)
def _():
    S=canyon('night');c=camera(24,0);E=Echo();nightkey(1.15,-17,9);p=milo8();P_=Pillow(1.6);l=light('POINT',(0,0,0),80,'#c8ecff',.4);tf=.78
    def at(t):return V((.0,-9.4-2.6*ss(t/.9),7.6+3.0*math.sin(min(1,t/.9)*pi/2)+.08*math.sin(t*2)))
    A=Act(p).K(-1,'rest','angry',Rp=2.7,Re=.3,Ro=.2,Rf=1,Lp=2.2,Lo=.5,Le=.4,lean=-.15,Ll=1.0,Rl=-.2,Lk=1.6,Rk=1.2).K(.8,'rest','angry',Rp=3.0,Re=.25,Ro=.12,Rf=1,Lp=2.8,Lo=.2,Le=.4,lean=-.28,Ll=.8,Rl=.0,Lk=1.6,Rk=1.4).go(lambda t,q:(lambda P:dict(x=P.x,y=P.y,z=P.z,yaw=0))(at(t)))
    def ex(t,u):
        k=ss(seg(t,tf,tf+.40));pk=ss(seg(t,1.75,2.05));E((0,-22-.9*k,8.0-.9*k),pi,t,hp=.0+.16*k-.05*pk,hr=.05*k,m=E.mouth('shout','wob',ss(seg(t,.55,.85))),lid=.75*k-.45*pk,slid=.35*k,look=(0,.35),pu=.5+.35*k,ba=1.0-2.0*k,bh=.6*k,ears=ears(BACK,((-.16,.62-.10*pk,1.02-.22*pk),(-.16,.62,1.02)),k),L=(L3((-9.0,-9,1.2),(-4.2,-14.4,6.0),k),L3((.1,.85,-.5),(.45,.15,.9),k),L3((0,-.3,-1),(.2,1,-.1),k),.45),R_=(L3((9.0,-9,1.2),(4.2,-14.4,5.8),k),L3((-.1,.85,-.5),(-.45,.15,.9),k),L3((0,-.3,-1),(-.2,1,-.1),k),.45),tear=0);p.pw=1;P0=at(t);l.location=P0+V((1.2,1.6,1.4));h=onhand(p,1,(0,-.02,-.07));P_(h+V((-.10,.10,.42)),(-.25,.1,1),(0,-1,.3),1.6);p.blow(t,(0,.03,.08),2);FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(P0+V((0,0,.7)))}
    return show(c,[A],lambda t,u:(L3((1.5,-4.6,8.4),(.7,-5.6,10.4),ss(u))+hh(t),L3((0,-16,9.4),(0,-18,9.6),ss(u)),-.05+.05*u),ex)
PALM=V((0,-11.0,6.55))                                         # where Milo stands in its hand
def palmhand(z=0):return ((PALM.x-.25,PALM.y-2.1,PALM.z-1.02+z),(.05,1,.06),(0,0,1),.16)
@shot(26)
def _():
    S=canyon('night',town=24);c=camera(31,2.2);E=Echo();p=speak(milo8(),'M');P_=Pillow(1.25);l=light('POINT',(0,0,0),60,'#c8ecff',.4);tl=.42;keyl(-2.4,-14.4,8.4,70,'#ffd0a0',1.2,(0,-11,7.6));area((3.5,-8.6,9.4),120,'#8ab0ff',1.4,(0,-11,7.6))
    A=Act(p,x=0,y=PALM.y,yaw=.0).K(-1,'rest','angry',Rp=2.9,Re=.25,Ro=.12,Rf=1,Lp=.6,Lo=.4,Ll=.4,Rl=.1,Lk=.6,Rk=.5).K(tl,'rest','flat',Rp=1.2,Re=.6,Rf=1,Ll=.3,Rl=.3,Lk=.7,Rk=.7).K(tl+.28,'rest','flat',Rp=.12,Ro=.30,Rf=1,talk=1,hp=-.16,hr=.06).K(1.6,'rest','flat',Rp=.12,Ro=.30,Rf=1,talk=1,hp=-.18,hr=.12,gy=.6).go(lambda t,q:dict(z=PALM.z+1.5*(1-ss(t/tl))-.05*pulse(t,tl,tl+.25)))
    def ex(t,u):
        E((0,-22.9,7.2),pi,t,m=E.MO['wob'],L=((-6,-14,2),(.4,.2,.9),(.2,1,0),.45),R_=palmhand(-.10*pulse(t,tl,tl+.3)))
        for o in E.h.children_recursive:o.hide_render=True
        a=1-ss((t-.30)/.45);p.pw=a;l.data.energy=90*a;l.location=PALM+V((1.0,.9,1.6));held(P_,p,L3((-.1,.1,1),(.30,-.1,-1),ss((t-tl+.12)/.3)),(.3,-1,0));p.blow(t,(.02,.03,.03*a),1.6);FX['aura']=[(p,a)] if a>.02 else None;FX['pts']={}
        if not FX['aura']:FX.pop('aura')
    return show(c,[A],lambda t,u:(V((.35-.2*u,-14.9+.45*u,7.75))+hh(t,.6),(0,-11,7.62),0,3.7-.4*u),ex)
@shot(27)
def _():
    S=canyon('night');c=camera(21,0);E=Echo();nightkey(1.1,-18,8);v=voice('E');p=milo8();P_=Pillow(1.25);A=Act(p,x=0,y=PALM.y,z=PALM.z,yaw=0).K(-1,'rest','flat',Rp=.12,Ro=.30,Rf=1).K(.10,'rest','peace',Rp=.12,Ro=.30,Rf=1,lean=-.05).go();W1=Word('HOW',1.25,em=.14);W2=Word('ARE',1.25,em=.14);W3=Word('YOU',1.25,em=.14);LO=Loose(80,((-8,8),(-18,-3),(1,15)),4,.13,.05,strata(2.0,0,None,'dust'));l=light('POINT',(0,-15,7),0,'#ffb040',2);TT=[w('how'),w('are'),w('you')]
    def ex(t,u):
        j=min(1.1,v(t)*1.1);j=max(j,.35*(t<1.5));E((0,-21.5+1.0*ss(t/.4),8.3),pi,t,hp=.10*j,m=E.mouth('shut','big',j),lid=.45,look=(0,-.6),pu=.6,ba=.5,ears=ears(UP2,BACK,.4+.6*j),inem=.1+.25*j,L=((-7.0,-13.5,3.0),(.3,.5,.8),(.3,1,0),.4),R_=palmhand());m=E.mp();l.data.energy=3000*j;l.location=m+V((0,3,0))
        for W_,a,(x_,y_,z_,k_) in((W1,TT[0],(1.30,-12.6,11.3,.86)),(W2,TT[1],(-1.42,-12.6,11.15,.86)),(W3,TT[2],(0,-12.0,12.45,1.15))):e=t-a;q=back(seg(e,0,.20),1.1);W_.line(tuple(L3(m,(x_,y_+1.2*max(0,e),z_),q)),max(.02,q)*k_,pi,lambda i:(0,0,.05*math.sin(t*20+i),.12*math.sin(t*9+i),.10*math.sin(t*11+i),0,1 if e>0 else 0))
        held(P_,p,(.1,.9,-.5),(1,0,0));p.blow(t,(0,.05+.26*j,.03),4);LO(t,vel=(0,16,1));FX['pts']={'m':tuple(m)};FX['v']=j
    return show(c,[A],lambda t,u:(V((1.0-.3*u,-5.6,7.7))+hh(t)+shk3(t,.06)*min(1,v(t)),(0,-15,8.9),-.03),ex)
@shot(28)
def _():
    S=canyon('night',town=24);c=camera(40,1.9);E=Echo();p=speak(milo8(),'M');P_=Pillow(1.25);keyl(-2.0,-14.0,8.3,52,'#ffd0a0',1.1,(0,-11,7.6));area((3.0,-8.8,9.2),100,'#8ab0ff',1.3,(0,-11,7.6));A=Act(p,x=0,y=PALM.y,z=PALM.z,yaw=.0).K(-1,'rest','dead4',talk=1,hp=-.10).K(.62,'rest','flat',talk=1,hp=-.12,hr=.05).K(1.0,'rest','smile',talk=1,hp=-.14,hr=.14,gy=.5).go()
    def ex(t,u):
        E((0,-22.0,7.2),pi,t,m=E.MO['wob'],R_=palmhand())
        for o in E.h.children_recursive:o.hide_render=True
        held(P_,p,(.30,-.1,-1),(.3,-1,0));q=math.exp(-t*3);p.blow(t,(.02,.22*q,.03+.06*q),1.6)
    return show(c,[A],lambda t,u:(V((.15,-14.3+.45*ss(u),7.72))+hh(t,.5),(0,-11,7.68),0,3.1-.4*ss(u)),ex)
@shot(29)
def _():
    S=canyon('night');c=camera(27,0);E=Echo();nightkey(.95,-18,8);area((0,-6,8),420,'#ffd8b0',4,(0,-17,8));v=voice('E');tm=w('me');p=milo8();A=Act(p,x=PALM.x+1.4,y=PALM.y-.6,z=PALM.z-2.0,yaw=0).K(-1,'rest','flat').go();W_=Word('me?',.95,'gold',em=1.2)
    def ex(t,u):
        k=ss(seg(t,.45,.95));b=max(pulse(t,.25,.42),pulse(t,1.02,1.18));fi=ss(seg(t,tm-.35,tm-.02));j=v(t)
        E((0,-22,8.0),pi,t,hp=.06*k,hr=.14*k,m=E.mouth(E.mouth('wob','shut',k),'o',j*.55),lid=max(.04,b),look=(0,-.5),pu=.6+.62*k,ba=-.75*k,bh=.8*k,ears=ears(BACK,((.10,.05,.05),(.50,.30,.35)),k),inem=.12+.10*k,L=(L3((-5.4,-14,1.6),(-2.4,-15.6,4.0),fi),L3((.1,.6,.6),(.85,-.55,.25),fi),L3((0,1,-.2),(.2,-.6,-1),fi),(.85,.05)),R_=((PALM.x+1.15,PALM.y-2.7,PALM.z-3.0),(.05,1,.06),(0,0,1),.16));e=t-tm;m=E.mp();W_.line((m.x+1.9*min(1,.4+max(0,e)*2),m.y+3.4,m.z-.1+.5*max(0,e)),back(seg(e,0,.2),1.3),pi,lambda i:(0,0,.05*math.sin(t*5+i),0,.08*math.sin(t*4+i),0,1));W_.hide(e<0);p.blow(t);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((.7,-2.0,8.8),(.45,-3.6,8.8),ss(u))+hh(t),(0,-18,8.9),0),ex)
@shot(30)
def _():
    S=canyon('gold',town=14,mesas=1,ledge=1);c=camera(33,0);E=Echo(arms=0);area((8,-34,20),3800,'#ffd8a0',7,(0,-8,0));FK_=[folk8(0),folk8(2),folk8(4)];X=[(-1.5,-1.2),(0.1,-1.7),(1.6,-1.0)];AA=[];tt=.95
    for i,(q,(x,y)) in enumerate(zip(FK_,X)):AA.append(Act(q,x=x,y=y).K(-1,'cheeks','yell').K(tt+.10*i,'rest','flat').go(lambda t,z,i=i,x=x,y=y:(lambda k:dict(yaw=pi*ss((t-tt-.1*i)/.25),y=y+4.2*max(0,t-tt-.12-.1*i),run=.55*(t>tt+.12+.1*i),ph=t*1.9+i*.3,hz=.05*abs(math.sin(t*17+i))*(t<tt)))(0)))
    WS=[(Word(x,.80,'blue'),V(a),sd) for x,a,sd in(('hey',(-1.5,-2,1.6),-.75),('hello',(.1,-2.4,1.9),.25),('yoo hoo',(1.6,-2,1.6),.75))]
    def ex(t,u):
        k=ss(seg(t,1.15,1.75));E((0,-11,-6.9-.6*k),pi,t,hp=-.18+.30*k,hr=.0,m=E.MO['smile'],look=(0,0),ears=ears(((.02,-.12,-.05),(.02,-.12,-.05)),DROOP,k))
        for W_,a,sd in WS:q=seg(t,.05,.95);P0=a.lerp(V((sd*2.4,-8,3.3 if abs(sd)<.3 else 2.45)),q);W_.line(tuple(P0),(.7+.9*q)*(1-ss(seg(t,.85,1.05))),pi*0,lambda i:(0,0,.08*math.sin(t*9+i),0,.1*math.sin(t*7+i),0,1))
        FX['pts']={}
    return show(c,AA,lambda t,u:(V((.9-.5*u,-25.0,2.2+.6*u))+hh(t),(0,-2,1.1),.0),ex)
@shot(31)
def _():
    S=canyon('night');c=camera(29,0);E=Echo();nightkey(.95,-18,8);area((3,-6,7),380,'#ffd8b0',4,(0,-17,8));v=voice('E');p=milo8();P_=Pillow(1.25);Q0=V((-2.1,-15.2,4.9));area((-6,-10,8),260,'#ffd0a0',2,tuple(Q0+V((0,0,1))));A=Act(p,x=Q0.x,y=Q0.y,z=Q0.z,yaw=.30).K(-1,'rest','flat',hp=-.15,gx=-.4).K(1.15,'rest','peace',Lp=1.55,Le=.15,Lo=.25,hp=-.05).go(lambda t,q:dict(Lp=q['Lp']+.16*math.sin(t*9)*(t>1.3)))
    def ex(t,u):
        j=v(t);k=ss(t/1.4);E((.9,-22,7.4),pi,t,hp=.14+.05*k,hr=-.10*k,m=E.mouth(E.mouth('sad','wob',.4),'talk',j*.7),lid=.18+.20*k+pulse(t,1.15,1.35)*.6,slid=.22*k,look=(.55,-.65),pu=1.25,ba=-1.0,bh=.7,ears=ears(DROOP,((.62,.42,.50),(.62,.42,.50)),k),inem=.10,R_=((8,-13,1.4),(-.2,.7,-.4),(0,0,-1),.4),L=((Q0.x-.35,Q0.y-2.0,Q0.z-1.02),(.12,1,.06),(0,0,1),.16),tear=seg(t,.7,2.3));held(P_,p,(.30,.2,-1),(.3,-1,0));p.blow(t);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((-.4,-3.4,7.4),(-.6,-4.4,7.2),ss(u))+hh(t),L3((-.2,-18,7.3),(-.4,-18,7.0),ss(u)),.0),ex)
# ------------------------------------------------------------------ everything comes back
@shot(32)
def _():
    S=townnight();CR=crowd(S,'joy','up');c=camera(21,0);E=Echo();nightkey(1.0,-8,9);r=random.Random(5);WS=[];l=light('POINT',(0,-6,9),0,'#ffb040',2)
    for i,x in enumerate(SW+['hello','goodbye','good night']):h=S.H[i%8];WS.append((Word(x,.72,'gold',em=2.6),V((h[0]*.62+r.uniform(-1.5,1.5),h[1]+r.uniform(-2,5),2.4)),.20+.075*i,r.uniform(-1,1)))
    pr=glow('#ffc850',9,'spk2');b=nov(ball(.075,(0,0,-999),pr,None,seg=6));SPK=[(nov(dup(b,(0,0,-999),0,r.uniform(.5,1.4))),r.uniform(-1,1),r.uniform(0,1),r.uniform(0,2.2),r.uniform(-1,1)) for _ in range(150)]
    def ex(t,u):
        o=back(seg(t,.05,.40),.9);E((0,-12.5,9.0),pi,t,hp=-.42*o,m=E.mouth('smile','big',o*(1-.06*math.sin(t*20))),lid=.55*o,look=(0,.6),ba=-.3,ears=ears(UP2,((.30,-.2,0),(.30,-.2,0)),o),inem=.35,**rimhands(1.6,3.2,7.7));m=E.mp();l.location=m+V((0,2,2));l.data.energy=2600*o
        P_=lambda a,q,k:curve3(tuple(m+V((0,.3,.5))),(q*4,-5,m.z+13),(a.x*1.5+q*3,a.y-3,18),tuple(a),k)
        for W_,a,t0,q in WS:
            k=seg(t,t0,t0+2.3);k=1-(1-k)**1.5;s_=(.25+1.0*min(1,k*2.2))*(1 if k>0 else 0)
            for i in range(len(W_.L)):b_=P_(a,q,max(0,min(1,k-.012*(i-len(W_.L)/2))));W_.set(i,tuple(b_+V((-W_.x[i]*s_,0,.10*math.sin(t*6+i)))),(0,.2*math.sin(t*5+i),pi),s_)
        for ob,q,s0,t0,q2 in SPK:k=seg(t,t0,t0+1.9);ob.location=P_(V((q*13,4+q2*14,1)),q*1.3,1-(1-k)**1.4) if 0<k<1 else (0,0,-999)
        FX['pts']={'m':tuple(m)}
    return show(c,[a for _,a in CR],lambda t,u:(L3((.6,18.2,1.4),(.2,19.8,1.8),ss(u))+hh(t),L3((0,-6,9.0),(0,-6,11.0),ss(u)),.0),ex)
@shot(33)
def _():
    S=townnight();c=camera(27,2.6);p=speak(baker8(),'B');f=folk8(1);f2=folk8(3);W_=Word('GOOD MORNING',.135,'gold',em=1.9);A=Act(p,x=0,y=11.5,yaw=pi).K(-1,'up','joy',mo=.8,hp=-.1).K(.55,'up','laugh',talk=1,hp=-.14).go(lambda t,q:dict(hz=.09*abs(math.sin(t*9))));B=Act(f,x=-1.25,y=10.2,yaw=pi-.5).K(-1,'rest','shock').K(.7,'cheeks','tired').go();C=Act(f2,x=1.3,y=10.0,yaw=pi+.5).K(-1,'rest','tired').K(.6,'up','joy').go();keyl(2.4,15.0,2.8,240,'#ffd8b0',1.5,(0,11.0,1.2));cf=nov(ball(.05,(0,0,-999),glow('#ffc850',8,'spk2'),None,seg=6));r=random.Random(4);SP_=[(nov(dup(cf,(0,0,0),0,r.uniform(.4,1.1))),r.uniform(-3,3),r.uniform(7,14),r.uniform(0,6),r.uniform(.6,1.2)) for _ in range(60)]
    def ex(t,u):
        bpy.context.view_layer.update();o=p.hc.matrix_world@V((0,-p.D/2-.05,-.10));e=t-.10;W_.line((o.x,o.y+.55+.5*max(0,e),o.z+.62+.28*max(0,e)),back(seg(e,0,.2),1.2)*(1+.25*max(0,e)),pi,lambda i:(0,0,.05*math.sin(t*9+i*.7),0,.10*math.sin(t*7+i),0,1));W_.hide(e<0)
        for ob,x,y,z,v_ in SP_:ob.location=(x+.2*math.sin(t*2+z),y,(z-t*v_)%6)
    return show(c,[A,B,C],lambda t,u:(V((-.3+.3*u,15.5-.2*u,1.15))+hh(t),(0,11.4,1.50),0,4.0),ex)
@shot(34)
def _():
    S=canyon('gold');c=camera(25,0);E=Echo();daykey(.9);v=voice('E');p=speak(rex8(),'R');ts=w('second')-.05;A=Act(p,x=.55,y=-2.0,yaw=pi-.12).K(-1,'fists','grin',lean=-.08).K(.30,'up','yell',talk=1,hp=-.1).K(ts-.05,'hips','smug').K(ts+.38,'rest','shock',hy=.5).K(ts+.85,'limp','flat',hp=.12,hy=.0).go();keyl(3.0,2.6,2.6,110,'#ffe0b0',1.4,(.5,-2,1.3))
    def ex(t,u):
        k=ss(seg(t,ts-.35,ts));j=v(t);E((-1.6,-14.5+.6*k,3.5+.5*k),pi-.10,t,hp=.10*k,hr=.12*k,m=E.mouth(E.mouth('smile','grin',k*.6),'talk',j),lid=.10+.30*k,slid=.18*k,look=(-.75,-.75),pu=1.0,ba=.0,bh=.45*k,ears=ears(((.12,0,0),(.12,0,0)),((.05,0,0),(.55,.2,.35)),k),L=((-10,-6,1.0),(.2,.8,-.4),(0,0,-1),.4),R_=((6.5,-6.4,.9),(-.2,.8,-.4),(0,0,-1),.4));p.blow(t,(.02,.03+.05*j,0),1.5);FX['pts']={}
    return show(c,[A],lambda t,u:(V((.9-.2*u,2.7-.2*u,1.25))+hh(t),L3((-.2,-6,2.5),(-.3,-6,2.8),ss(u)),.0),ex)
def chat(mood):
    S=canyon(mood);E=Echo();p=milo8();return S,E,p
SITP=dict(Ll=1.55,Rl=1.55,Lk=1.45,Rk=1.45)
@shot(35)
def _():
    S,E,p=chat('gold');c=camera(23,0);daykey(1.0,-13,5);P_=Pillow(1.3);A=Act(p,x=-.9,y=-2.55,z=-.42,yaw=0).K(-1,'rest','flat',**SITP,Lp=.5,Rp=.5,lean=.05).go();P_((-.9,-2.5,.10),(1,0,0),(0,0,1));area((-3,2,3),70,'#ffe0b0',1.5,(-.9,-2.5,1))
    def ex(t,u):
        j=abs(math.sin(t*9.5))*(.55+.45*math.sin(t*3.1)**2);E((1.4,-15.5,4.2+.2*math.sin(t*3)),pi+.08,t,hp=.05*math.sin(t*5),hr=.10*math.sin(t*3.3),m=E.mouth('smile','talk',j),lid=.06,look=(-.5,-.75),pu=1.1,ba=-.2,bh=.4+.3*math.sin(t*4),ears=ears(((.12+.06*math.sin(t*6),0,0),(.12-.06*math.sin(t*6),0,0))),L=((-5.4,-9.5+.6*math.sin(t*5),4.4+1.0*math.sin(t*6)),(.2,.3,.9),(.3,.9,0),.25+.1*math.sin(t*7)),R_=((7.2,-9.8,4.2+1.1*math.sin(t*6+1.5)),(-.2,.3,.9),(-.3,.9,0),.25));p.blow(t,(.0,.04+.05*j,.0),1.6);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((-.1,2.7,1.35),(-.3,2.2,1.5),ss(u))+hh(t),L3((.2,-9,3.6),(.2,-9,3.9),ss(u)),0),ex)
@shot(36)
def _():
    S,E,p=chat('gold');c=camera(26,0);daykey(1.05,-13,6);v=voice('E');G_=Goat(4.6);tg=w('goat');P_=Pillow(1.3);A=Act(p,x=-1.55,y=-2.55,z=-.42,yaw=0).K(-1,'rest','flat',**SITP,Lp=.5,Rp=.5,lean=.05).K(tg+.1,'rest','flat',**SITP,Lp=.5,Rp=.5,hp=-.3,hy=-.35).go();P_((-1.55,-2.5,.10),(1,0,0),(0,0,1))
    def ex(t,u):
        j=v(t);g=ss(seg(t,tg-.25,tg+.15));E((.5,-16.0,3.6+.15*math.sin(t*4)),pi+.03,t,hp=.02+.10*j-.08*g,hr=.08*math.sin(t*4.1)*(1-.7*g),m=E.mouth('smile','talk',j*1.15),lid=.04+pulse(t,1.0,1.15),look=(-.35*(1-g),-.7+1.65*g),pu=1.15,ba=-.35,bh=.55+.4*g,ears=ears(((.14+.08*math.sin(t*7),0,0),(.14-.08*math.sin(t*7),0,0))),L=(L3((-5.4,-9.6,4.0+.9*math.sin(t*6)),(-4.3,-14.5,9.0),g),L3((.2,.3,.9),(.8,-.2,.35),g),L3((.3,.9,0),(.3,1,-.2),g),(L3((.3,0,0),(.85,0,0),g).x,.05+.25*(1-g))),R_=((6.6,-9.8,3.9+1.0*math.sin(t*6+1.5)),(-.2,.3,.9),(-.3,.9,0),.25));T_=E.P((0,.0,E.RH+.0));G_(tuple(T_),pi+.55,t,1,-.25,.10*abs(math.sin(t*8))*(j>.5));p.blow(t,(0,.04+.05*j,0),1.5);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((.4,3.6,3.0),(.35,2.8,4.0),ss(u))+hh(t),L3((.1,-12,5.3),(.3,-12,6.9),ss(u)),0),ex)
@shot(37)
def _():
    S,E,p=chat('night');c=camera(31,2.4);area((-9,-2,9),1500,'#ffb070',4,(0,-13,5));q_=meshobj(np.zeros((30*24,3)),gridfaces(24,30,closed=False,cap=False),quiltmat(),None);A=Act(p,x=0,y=-1.6,z=-.42,yaw=pi).K(-1,'rest','tired',**SITP,Lp=.6,Rp=.6,hp=.05).K(.55,'rest','dead4',**SITP,Lp=.6,Rp=.6,hp=.0).go();keyl(2.0,2.2,2.2,46,'#ffd0a0',1.0,(0,-1.6,.8));u_=np.linspace(-1,1,30);v_=np.linspace(0,1,24);X,Y=np.meshgrid(u_,v_);ang=X*2.05;R1=.30+.12*Y**1.2;setv(q_,np.stack([np.sin(ang)*R1*1.18,-1.60-np.cos(ang)*R1*.95,.74-.80*Y**.9+.015*np.sin(X*11+Y*7)],2).reshape(-1,3));P_=Pillow(1.3);P_((0,-1.65,.08),(1,0,0),(0,0,1))
    def ex(t,u):j=abs(math.sin(t*13));E((-2.0,-17,5.6),pi-.12,t,hr=.10*math.sin(t*5),m=E.mouth('smile','talk',j),lid=.08,look=(-.3,-.8),pu=1.1,bh=.5,ears=((.14,0,0),(.14,0,0)),L=((-8.6,-9.5,4.6+1.0*math.sin(t*8)),(.2,.3,.9),(.3,.9,0),.25),R_=((4.8,-10.5,5.0+1.0*math.sin(t*8+1.5)),(-.2,.3,.9),(-.3,.9,0),.25));p.blow(t,(0,-.03,0),1.2);FX['pts']={}
    return show(c,[A],lambda t,u:(V((.15,2.2-.15*u,1.30))+hh(t,.5),(-.05,-2.4,1.16),0,3.6),ex)
@shot(38)
def _():
    S=bedroom(lampon=.9);c=camera(30,2.4);p=speak(milo8(),'M');o=speak(oldman8(),'G');bedpillow();A=abed(S,p,'flat',hy=-.45,gx=-.7,talk=1).K(.9,'rest','smile',hy=-.45,gx=-.7,talk=1).K(1.5,'rest','smile',hy=-.35,gx=-.6,talk=1,hp=-.06).go();B=Act(o,**{**GP,'yaw':1.0}).K(-1,'rest','smile',talk=1,lean=.14,Rp=1.0,Re=.4,hp=.05).K(1.3,'rest','joy',lean=.18,Rp=1.35,Re=.25,Ro=-.05,hp=.08).go()
    return show(c,[A,B],lambda t,u:(L3((-.05,-3.35,1.45),(-.05,-2.95,1.42),ss(u))+hh(t,.5),(-.22,.7,1.30),0,4.0),lambda t,u:(S.quilt(t),p.blow(t),o.blow(t)))
def windoweye(E,t,**k):
    """one great eye fills the round window"""
    s=E.K;E((2.32+k.pop('dx',0),1.95+4.25+k.pop('dy',0),2.62-1.25+k.pop('dz',0)),0,t,**k)
@shot(39)
def _():
    S=bedroom();c=camera(29,0);p=milo8();E=Echo(arms=0,body=0);bedpillow();tl=.42;ey=light('POINT',(0,2.05,2.6),0,'#ffc060',.3);A=abed(S,p,'smile').K(tl+.25,'rest','sleep',hp=.10,hr=.15).go();area((-3,3.2,6),260,'#8ab0ff',2,(0,4,2.6))
    def ex(t,u):
        S.lamp(1 if t<tl else .06);S.quilt(t);k=ss(seg(t,.95,1.75));windoweye(E,t,dx=.6*(1-k),dz=-13*(1-k),lid=.12+pulse(t,1.98,2.16)*.9,look=(-.10,-.75),pu=1.15,ears=((0,0,0),(0,0,0)));ey.data.energy=26*k;p.blow(t,(0,0,0),.6);FX['pts']={}
    return show(c,[A],lambda t,u:(L3((.05,-3.5,1.60),(.05,-3.0,1.95),ss(u))+hh(t,.5),L3((.05,1.0,1.60),(.03,1.0,2.12),ss((t-.6)/1.3)),0),ex)
@shot(40)
def _():
    S=bedroom(lampon=.06);c=camera(30,0);p=milo8();E=Echo(arms=0,body=0);bedpillow();ey=light('POINT',(0,2.05,2.6),26,'#ffc060',.3);tw=w('good');W_=Word('good night, Milo',.17,'gold',em=1.7);gl=light('POINT',(0,0,1.6),0,'#ffc060',.2);A=abed(S,p,'sleep',hp=.10,hr=.15).K(1.7,'rest','peace',hp=.08,hr=.13).go();area((-3,3.2,6),260,'#8ab0ff',2,(0,4,2.6))
    def ex(t,u):
        S.quilt(t);windoweye(E,t,lid=.12+.80*ss(seg(t,2.05,2.60)),slid=.30*ss(seg(t,1.4,2.3)),look=(-.05,-.85),pu=1.2,ears=((0,0,0),(0,0,0)));ey.data.energy=26*(1-.7*ss(seg(t,2.05,2.6)));p.blow(t,(0,0,0),.5);n=len(W_.L)
        for i in range(n):
            e=t-tw+.12-.055*i;q=ss(seg(e,0,1.45));P0=V((W_.x[i]*.25,1.45,2.35));P1=V((W_.x[i]+.08,.05-.10*math.cos(W_.x[i]*2),1.02+.10*math.sin(i*.9)*.3));P_=curve3(tuple(P0),(W_.x[i]*.6-.75,.5,2.2),(W_.x[i]*1.1-.45,-.2,1.5),tuple(P1),q)+V((0,0,.025*math.sin(t*3+i)));W_.set(i,tuple(P_),(0,.10*math.sin(t*2.5+i),0),back(seg(e,0,.2),1) if e>0 else 0)
        gl.data.energy=7*ss(seg(t,tw,tw+1.0));gl.location=(.05,-.1,1.35);FX['pts']={};FX['out']=ss((t-2.72)/.28)
    return show(c,[A],lambda t,u:(L3((.04,-3.05,1.90),(.05,-3.25,1.78),ss(u))+hh(t,.5),L3((.03,1.0,2.05),(.05,1.0,1.90),ss(u)),0),ex)
