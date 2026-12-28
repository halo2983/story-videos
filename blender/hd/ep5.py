from kit7 import *
SHOTS.clear()
def au(p,u,**pts):FX['aura']=[(p,u)];FX['pts']={k:tuple(v) for k,v in pts.items()}
def walk(t,q,y0,v=-1.2,k=0):return dict(y=y0+v*t,ph=t*1.45+k)
# =============================================================== 0..10 evening: everybody gets a sword
@shot(0)
def _():
    C=evetown(1);asleep(C,y=60,z=-20,x=-5);C.lid(1);c=camera(27);A=Act(hero(),x=.30,yaw=0).K(-1,'rest','dead4',run=.5,swing=.6).go(lambda t,q:walk(t,q,.55));L=[A]
    for i,(p,x,y,s) in enumerate(((ppl(0),-1.25,1.3,1.25),(ppl(3),1.25,1.2,1.7),(ppl(9),-1.75,3.6,2.4),(ppl(4),.62,3.3,1.3),(ppl(5),-.55,3.9,1.6),(ppl(2),1.85,4.4,1.5))):
        onback(p,fs(i+1,s,.10+.05*s),.45+.1*(i%3)) if i%2 else holds(p,fs(i+1,s,.10+.05*s),1)
        L.append(Act(p,x=x).K(-1,'rest','smile' if i%2 else 'grin',run=.55,swing=.5,**({} if i%2 else dict(Rp=1.15,Ro=.25,Re=.75))).go(lambda t,q,y=y,i=i,h=i%2:{**walk(t,q,y,k=i*.37),**({} if h else dict(Rp=1.15+.05*math.sin(t*9)))}))
    keyl(1.6,-3.4,2.4,120)
    return show(c,L,lambda t,u:((.25,-3.9-.75*t,.42),(-.25,6-.75*t,3.6-.2*u)))
@shot(1)
def _():
    eve();L=slope();C=Crag(6);C.lid=Lids(C);asleep(C,y=46,z=-26);C.lid(1);c=camera(30);p=ppl(0);s=fs(5,1.5,.20);s.parent=None;A=Act(p,x=.1,y=.2,yaw=pi-.5).K(-1,'point','strain',Rp=.95,Ro=-.15,Re=.35,Lp=.95,Lo=-.15,Le=.35,lean=.35).K(.42,'up','yell' if 0 else 'joy',Rp=2.7,Ro=.05,Re=.1,Lp=1.2,Lo=.4,lean=-.12,hz=.02).go();keyl(-2.2,-3,2.6,130);rb=Rubble(24,3,(.04,.14));rock((1.8,1.4,1.5),(.45,1.15,.2),STN['slope'][0],None,470,taper=.3)
    def ex(t,u):
        k=ss((t-.40)/.22);h=V(hand(p));b=V((.42,.85,1.0));s.location=lerp(b,h+V((0,0,.05)),k);s.rotation_euler=(0,pi*(1-k)+.25*k,.0);rb(t-.42,(.42,.8,1.0),3,4)
    return show(c,[A],((-1.5,-3.7,.75),(.35,2.0,2.0),(-1.2,-3.3,.6),(.35,2.0,2.55)),ex)
@shot(2)
def _():
    evetown(3,sleeper=0);c=camera(31);L=[];X=((ppl(2),-3.0,.9,.12),(ppl(4),-1.45,1.6,.20),(ppl(3),.25,2.7,.34),(ppl(9),2.35,4.3,.60))
    for i,(p,x,s,w_) in enumerate(X):holds(p,fs([0,1,2,4][i],s,w_),1);L.append(Act(p,x=x,y=0,yaw=.05).K(-1,'hips','smile',Rp=1.45,Ro=.16,Re=.35).K(.15+.36*i,'hips',['smile','grin','grin','laugh'][i],Rp=1.95,Ro=.16,Re=.12,hz=.05).go())
    keyl(-1,-3.6,3,150);keyl(3,-3.6,3.6,150)
    return show(c,L,lambda t,u:((lerp((-2.6,),(2.3,),ss(u*1.05))[0],-4.3-1.7*ss(u),.55),(lerp((-2.6,),(2.05,),ss(u*1.05))[0],0,1.15+2.0*ss(u)),.0))
@shot(3)
def _():
    evetown(5,sleeper=0);c=camera(36);p=ep1.baker();s=holds(p,sword2(1.05,.15,'#ffb25a','#ff7a2a',e=.8),1);F_=Fire(s,1.0,.12);A=Act(p,x=-.15,y=0,yaw=.10).K(-1,'point','joy',Rp=1.55,Ro=.05,Re=.35,Lp=1.35,Lo=-.05,Le=.5).K(.6,'point','laugh',Rp=1.75,Ro=.05,Re=.25,Lp=1.6,Lo=-.05,Le=.45).go();ft=light('POINT',(.3,-.8,1.8),60,'#ff9a3a',.3);keyl(-1.8,-2.8,2.2,60)
    br=[];bm=mat('#e0a050',.8,bump=.4,bs=16)
    for i in range(4):br.append(box((.26,.10,.24),(0,0,0),bm,bev=.05,seg=4))
    g=empty();box((1.7,.7,.9),(.55,-.75,.42),D('#a8683a'),g,bev=.04);box((1.85,.85,.09),(.55,-.75,.91),D('#ffffff',.6),g,bev=.03)
    def ex(t,u):
        F_(t);ft.data.energy=70+18*math.sin(t*17)
        for i,b in enumerate(br):e=(t*1.05+i*.25)%1;b.location=(.80+.25*i,-.75+.1*i,.98+1.15*4*e*(1-e)*(.6+.1*i));b.rotation_euler=(e*6+i,e*4,0);
    return show(c,[A],((.5,-4.2,1.35),(.12,0,1.35),(.38,-3.8,1.35),(.12,0,1.42)),ex)
@shot(4)
def _():
    evetown(2,sleeper=0);c=camera(24);b=bus();b.location=(2.35,3.4,0);b.rotation_euler=(0,0,.0);p=rex();s=holds(p,busw(6.0,1.05),1);s.rotation_euler=(pi/2,.0,0);A=Act(p,x=-.75,y=.3,yaw=-.05).K(-1,'up','strain',Rp=1.2,Ro=.45,Re=.4,Lp=1.2,Lo=.0,Le=.5,lean=.12).K(.38,'hips','brag' if 'brag' in FACE else 'grin',Rp=1.66,Ro=.62,Re=.02,hp=-.12).go();L=[A]+[Act(ppl(i),x=x,y=y,yaw=yw).K(-1,'up','shock',hp=-.35).go(lambda t,q,k=k:dict(hz=.04*abs(math.sin(t*10+k)))) for k,(i,x,y,yw) in enumerate(((2,-2.0,1.6,1.0),(4,1.15,1.2,-.7),(6,-1.75,3.0,.7)))];keyl(-2,-4,2.4,170)
    return show(c,L,((-.55,-4.9,.35),(.1,0,1.8),(-.75,-6.0,.35),(.25,0,3.25)))
@shot(5)
def _():
    eve();slope(n=40,seed=2);C=Crag(6);C.lid=Lids(C);asleep(C,y=46,z=-26);C.lid(1);c=camera(34);p=hero();rock((1.5,1.2,1.25),(0,1.15,.1),STN['slope'][0],None,471,taper=.3);sw=Little(None,1.0,(0,.78,.98));sw.g.rotation_euler=(pi+.25,0,0);A=Act(p,x=.0,y=0,yaw=pi).K(-1,'rest','dead4',run=.4).K(.45,'point','flat',Rp=1.35,Ro=-.18,Re=.18,run=0,lean=.10).go(lambda t,q:dict(y=-.55+.55*ss(t/.45),ph=t*1.5));keyl(-2.0,-2.6,2.6,110)
    L=[A]+[Act(ppl(i),x=x,y=y,yaw=yw).K(-1,'rest','smile').go() for i,x,y,yw in((3,1.45,1.0,-1.6),(4,1.75,.2,-1.5),(0,2.3,1.6,-1.3),(9,2.6,-.4,-1.6))];[holds(a.p,fs(i,1.5,.2),1) for i,a in enumerate(L[1:])]
    return show(c,L,((-2.9,-1.5,1.35),(0,.50,1.12),(-2.2,-.95,1.30),(0,.60,1.10)))
@shot(6)
def _():
    evetown(1,sleeper=0);c=camera(46,1.2);p=hero();sw=Little(p.arms[1][3],1.05);A=Act(p,yaw=.10).K(-1,'point','dead4',Rp=.6,Ro=-.2,Re=1.0).K(.18,'point','dead4',Rp=1.42,Ro=-.12,Re=.55,gx=.6,hy=.1).go();keyl(-1.2,-2.2,1.9,60);keyl(1.4,-2.0,1.2,22,'#a8c0ff')
    return show(c,[A],lambda t,u:((.22,-2.95+.35*u,1.40),(.12,0,1.34),0,2.45-.35*u))
@shot(7)
def _():
    evetown(4,sleeper=0);c=camera(30);L=[];r=random.Random(3)
    for k,(i,x,y,ps) in enumerate(((0,-1.0,.2,'point'),(3,.85,.4,'cheeks'),(4,-.05,1.0,'point'),(9,-1.85,1.4,'up'),(6,1.75,1.6,'point'),(2,.75,2.1,'up'),(7,-.9,2.3,'cheeks'))):L.append(Act(ppl(i),x=x,y=y,yaw=-x*.12).K(-1,ps,'laugh',hp=-.25,**(dict(Rp=1.45) if ps=='point' else {})).go(lambda t,q,k=k:dict(lean=-.16+.20*math.sin(t*11+k*1.7),hz=.05*abs(math.sin(t*11+k)))))
    f=Act(finch(),x=-.75,y=-.75,z=.25).K(-1,'cheeks','laugh').go(lambda t,q:dict(roll=pi/2*.92,Ll=.7*math.sin(t*16),Rl=-.7*math.sin(t*16)));f.k;L.append(f);keyl(0,-3.8,2.6,150)
    return show(c,L,((.1,-4.3,1.25),(0,.6,1.10),(.0,-3.7,1.2),(0,.6,1.12)))
@shot(8)
def _():
    evetown(2,sleeper=0);c=camera(33);p=speak(rex(),'rex');s=busw(6.0,1.05);s.location=(1.10,1.0,4.6);s.rotation_euler=(pi,.10,0);A=Act(p,x=.42,y=.35,yaw=-.35).K(-1,'point','grin',talk=1,lean=.38,Rp=1.15,Ro=-.25,Re=.55,Lp=-.2,Lo=.7,Le=1.2,hp=.10).K(w('toothpick')-.05,'cheeks','laugh',talk=1,lean=.12,hp=-.18).go();h=hero();sw=Little(h.arms[1][3],1.05);B=Act(h,x=-.50,y=-.05,yaw=.75).K(-1,'point','dead4',Rp=1.30,Ro=-.0,Re=.7).K(.7,gx=.8,hy=-.1).go();keyl(-1.6,-2.8,2.4,95)
    return show(c,[A,B],((-.15,-3.9,1.45),(.05,.2,1.42),(-.05,-3.5,1.45),(.05,.2,1.48)))
@shot(9)
def _():
    evetown(1,sleeper=0);c=camera(50,1.4);p=speak(hero(),'kid');sw=Little(p.arms[1][3],1.05);A=Act(p,yaw=.12).K(-1,'point','dead4',Rp=1.35,Ro=-.1,Re=.85,talk=1).K(w('i')-.05 if 0 else .75,'point','cool',Rp=1.35,Ro=-.1,Re=.85,talk=1,hy=.12).go();keyl(-1.2,-2.2,1.9,60);keyl(1.4,-2.0,1.2,22,'#a8c0ff')
    return show(c,[A],lambda t,u:((.10,-2.55+.25*u,1.32),(.04,0,1.36),0,2.2-.25*u))
@shot(10)
def _():
    C=evetown(1);c=camera(30);L=[]
    for k,(i,x,y) in enumerate(((0,-1.2,.2),(3,1.15,.3),(4,-.35,.8),(9,-2.0,1.3),(6,1.95,1.4))):p=ppl(i);L.append(Act(p,x=x,y=y,yaw=-x*.1).K(-1,'cheeks' if k%2 else 'point','laugh',hp=-.2).go(lambda t,q,k=k:dict(lean=-.12+.15*math.sin(t*10+k*1.7))))
    te=w('mountain');g=light('POINT',(0,56,17),1,'#ff7a30',4);keyl(0,-3.8,2.4,120)
    def ex(t,u):
        e=ss((t-te)/.35);asleep(C,eye=e,heat=1.6*e,brow=-.12+.75*e,z=-27.5+1.5*e);C.lid(1-e);C.lid.o[0][1].hide_render=e>.95;C.lid.o[1][1].hide_render=e>.95;g.data.energy=26000*e;FX['pts']={'eyes':tuple(C.P('head',(0,-1,.8)))}
    return show(c,L,lambda t,u:((0,-4.4+.5*ss((t-.3)/1.4),1.35),(0,12,1.6+3.2*ss((t-.35)/1.0))),ex)
# =============================================================== 11..18 he stands up
@shot(11)
def _():
    city(1,far=1,hor='#ff7a4a');c=camera(24);C=Crag(5);R_=Rubble(46,5,(.5,2.6));d1=dust(30,'#7a6aa8',2);g=warmgiant((0,50,40),30000,8);A=Act(hero(),x=.0,y=2.2,yaw=pi).K(-1,'rest','flat',hp=-.3).go();sw=Little(A.p.arms[1][3],1.05)
    def ex(t,u):
        k=ss(t/1.35);C(y=66,z=-26+26*k,lean=.55-.50*k,heat=1.7,jaw=.55*ss((t-.7)/.5),brow=.85,Lp=.9-.8*k,Rp=.9-.8*k,Le=1.0-.6*k,Re=1.0-.6*k,Lo=.45,Ro=.45,hp=-.1);R_(t+.05,(0,56,2),24,15,z0=0);d1(t+.25,(0,56,-2),32,4,5.5,1.9,.35)
    return show(c,[A],lambda t,u:(V((0,-4.6,.75))+shake(t,.05,.10,1.2),(0,20,6.5+5.5*ss(t/1.4))),ex)
@shot(12)
def _():
    city(2,far=0,pk=1);c=camera(27);L=[];X=((9,-1.55,.7,1.9),(0,-.55,-.05,1.4),(3,.60,.10,1.7),(4,1.55,.8,1.3),(2,-2.35,1.8,1.4),(6,2.3,1.9,1.6),(5,.05,1.6,1.6))
    for k,(i,x,y,s) in enumerate(X):p=ppl(i);holds(p,fs(k,s,.10+.06*s,e=.35),1);t0=.10+.07*k;L.append(Act(p,x=x,y=y,yaw=-x*.10).K(-1,'fists','angry',Rp=.2,Re=.4).K(t0,'fists','yell' if k%2 else 'angry',Rp=2.05,Ro=.10+.12*(k%3),Re=.15,lean=.10,Ll=.25,Rl=-.2).go(lambda t,q,k=k:dict(hz=.02*math.sin(t*20+k))))
    warmgiant((0,-9,8),900,2);light('SUN',(0,0,0),1.6,'#ff9a5a',.2,look=(.1,.9,-.35))
    return show(c,L,((.0,-4.1,.45),(0,.6,1.75),(.0,-3.5,.45),(0,.6,1.80)))
@shot(13)
def _():
    city(2,far=1,towers=1,pk=0);c=camera(25);C=Crag(3.2);mt=steel('#e8eefc',.5);R1=Rubble(70,7,(.10,.40),mt,shard=1);d1=dust(16,'#8a80b8',3);g=warmgiant((0,1.5,7),1700,2);p=rex();s=holds(p,busw(5.0,.95),1);th=w('broke',1)-.02
    A=Act(p,x=-.10,y=-2.4,yaw=pi-.12).K(-1,'up','yell',Rp=1.9,Ro=.0,Re=.05,Lp=1.7,Lo=-.1,Le=.2,lean=-.10).K(th-.16,'point','yell',Rp=1.02,Ro=.0,Re=.0,Lp=1.0,Lo=-.1,Le=.1,lean=.25).K(th+.16,'up','shock',Rp=1.6,Ro=.5,Re=.3,lean=-.25).go();L=[A]
    for k,(i,x,y,yw) in enumerate(((0,-1.55,-1.5,pi-.4),(3,1.45,-1.5,pi+.35),(4,2.3,-.7,pi+.8))):q_=ppl(i);sw=holds(q_,fs(k+1,1.2,.18,e=.35),1);a=Act(q_,x=x,y=y,yaw=yw).K(-1,'up','yell',Rp=2.5,Re=.2,Ro=.1).K(th-.14,'point','yell',Rp=1.3,Re=0,Ro=0,lean=.3).K(th+.18,'up','shock',lean=-.3).go(lambda t,q:dict());a.sw=sw;L.append(a)
    stub=[]
    def ex(t,u):
        C(y=3.6,z=0,x=0,heat=1.7,Ll=0,lean=.25,hp=.4,brow=.4,Lp=.3,Rp=.3);b=t>=th
        for o in s.children:
            if o.name.startswith('o') and len(o.data.vertices)==9 or o.name.startswith('box') and o.location.z>1 or o.location.z>.6:o.hide_render=b
        for a in L[1:]:
            for o in a.sw.children:
                if o.type=='MESH' and len(o.data.vertices)==9:o.hide_render=b
        R1(t-th,(0,.6,2.0),6,6,z0=0,dir_=(0,-3.2,0));d1(t-th,(0,1.2,.2),4.5,.4,.45,.9);FX['pts']={'hit':(0,.6,2.2)};FX['th']=th
    return show(c,L,lambda t,u:(V((1.5,-7.6,1.0))+shake(t,th,.16,4),(-.1,0,2.7)),ex)
@shot(14)
def _():
    city(3,far=1,pk=1);c=camera(27);C=Crag(5);warmgiant((-10,22,34),26000,5);light('POINT',(16,16,40),26000,'#5a8cff',4);sp=speak(type('q',(),{})(),'crag').vis
    def ex(t,u):C(y=40,z=-9,lean=.62,hp=-.18,heat=1.9,brow=.9,jaw=.10+.55*sp(t)[0],Lp=1.0,Lo=.6,Le=.9,Rp=.9,Ro=.7,Re=1.0,Lf=.5,Rf=.5,hy=.10*math.sin(t*1.5));FX['pts']={'mouth':tuple(C.P('head',(0,-1,.2)))}
    return show(c,[],((-.9,-3.5,1.0),(0,24,20.5),(-.5,-2.0,1.0),(0,24,21.5)),ex)
@shot(15)
def _():
    city(2,far=0);c=camera(27);L=[];h=hero();sw=Little(h.arms[1][3],1.05);L.append(Act(h,x=0,y=1.35,yaw=.0).K(-1,'point','dead4',Rp=.55,Ro=.1,Re=.4).go())
    for k,(i,x,y,yw) in enumerate(((0,-1.22,.55,1.35),(3,1.28,.5,-1.35),(4,-1.55,1.65,1.6),(9,1.95,1.7,-1.6),(6,-1.05,2.8,2.4),(2,1.0,2.8,-2.4))):L.append(Act(ppl(i),x=x,y=y,yaw=yw*.86).K(-1,'rest','worry').K(.10+.09*k,'point','shock' if k%2 else 'worry',Rp=1.5,Ro=-.05 if x<0 else .25,Re=0,lean=-.10,hy=-.35 if x<0 else .35).go())
    light('SUN',(0,0,0),1.5,'#ff9a5a',.2,look=(.1,.9,-.35));keyl(0,-3.4,2.4,70)
    return show(c,L,((0,-4.0,1.55),(0,1.3,1.02),(0,-3.0,1.45),(0,1.3,1.10)))
@shot(16)
def _():
    city(1,far=0);c=camera(48,1.4);p=speak(hero(),'kid');A=Act(p,yaw=-.06).K(-1,'rest','dead4',hp=-.16,gy=.6,talk=1).K(w('great')-.08,'rest','flat',eyes='tired',hp=-.04,talk=1,ba=.1).go();light('SUN',(0,0,0),1.3,'#ff9a5a',.2,look=(.2,.9,-.45));keyl(-1.3,-2.3,1.9,42)
    return show(c,[A],lambda t,u:((.02,-2.35+.22*u,1.30),(0,0,1.36),0,2.0-.22*u))
@shot(17)
def _():
    city(1,far=1,pk=1);c=camera(26);C=Crag(5);g=warmgiant((-8,26,34),26000,5);light('POINT',(16,16,40),24000,'#5a8cff',4);sp=speak(type('q',(),{})(),'crag').vis;h=hero();sw=Little(h.arms[1][3],1.05);A=Act(h,y=.6,x=.35,yaw=pi-.15).K(-1,'point','flat',Rp=.7,Ro=.15,Re=.5,hp=-.35).K(1.0,'point','flat',Rp=1.5,Ro=.12,Re=.35,hp=-.3).go();tc=dur()*.50
    def ex(t,u):
        k=ss(t/.8);C(y=42,z=-10,lean=.60,hp=-.12,heat=1.9,brow=.7,jaw=.08+.55*sp(t)[0],Rp=.8+.55*k,Ro=-.15,Re=.35-.1*k,Rf=1.0-.0*k,Lp=1.0,Lo=.6,Le=.9,hy=-.05+.06*math.sin(t*1.7))
        f,g_=C.arm[1][4][0];f.rotation_euler=(-.15,0,0);g_.rotation_euler=(-.1,0,0)
    def cm(t,u):
        if t<tc:e=t/tc;return((-1.0+.2*e,-3.6+.3*e,.85),(.4,16,9.6))
        e=(t-tc)/(dur()-tc);return((-5+1.5*e,3,24),(0.2,36,25.5+.3*e))
    return show(c,[A],cm,ex)

@shot(18)
def _():
    city(4,far=0);c=camera(31);L=[]
    for k,(i,x,y) in enumerate(((0,-.95,.1),(3,.95,.2),(4,.02,.75),(9,-1.8,1.2),(2,1.85,1.3))):L.append(Act(ppl(i),x=x,y=y,yaw=-x*.08).K(-1,'cheeks' if k%2 else 'rest','laugh').K(.12+.05*k,'cheeks' if k in(1,2) else 'rest',['worry','shock','shock','worry','sad'][k],hp=.05,lean=-.06).go(lambda t,q,k=k:dict(hx=.012*math.sin(t*50+k))))
    light('SUN',(0,0,0),1.7,'#ff9a5a',.2,look=(.1,.9,-.35));keyl(0,-3.4,2.2,60)
    return show(c,L,((0,-3.9,1.35),(0,.4,1.18),(0,-3.2,1.35),(0,.4,1.25)))
# =============================================================== 19..28 the fight
def cyl_(p,e):return light('POINT',p,e,'#86c2ff',.5)
@shot(19)
def _():
    city(1,far=1);c=camera(25);C=Crag(5,trees=0);h=hero();sw=Little(h.arms[1][3],1.5);warmgiant((7,8,13),4200,2);light('POINT',(-6,-5,6),700,'#6a94ff',1.5);keyl(-1.5,-3.4,1.2,90,look=(0,1,1.8));light('POINT',(1.6,-2.2,.4),160,'#ff9a5a',.4);th=.72;S_=Slabs();R1=Rubble(50,3,(.04,.17));d1=dust(20,'#8078b0',4);A=Act(h,yaw=.06).K(-1,'point','flat',Rp=.8,Ro=.1,Re=.3,hp=-.3).K(.36,'rest','dead4',Rp=2.05,Ro=-.02,Re=-.42,Lp=.05,hp=-.16,hy=.10,gx=.4).go(lambda t,q:dict(z=-.10*ss((t-th)/.05)))
    def ex(t,u):
        sw(0,1,crack=1.6*(t>th)*(.4+.6*math.exp(-(t-th)*2)));k=min(1,max(0,(t-.10)/(th-.10)));k=k**2.6;j=.10*math.sin(t*48)*math.exp(-max(0,t-th)*3)*(t>th);C(lean=.55,Rp=1.32+.35*(1-k),Re=.02+.9*(1-k),Rf=1,Lp=.3,Lo=.5,Lf=.8,hp=-.10,heat=1.9,brow=.95,jaw=.35,Rl=0)
        C.put('R',V((0.55,1.30,3.88+j))+V((1.5,13,13))*(1-k));S_(ss((t-th)/.10),(0,.1,0));R1(t-th,(0,.5,.1),8.5,4.2,z0=0);d1(t-th,(0,.6,-.1),8.5,.5,.42,1.0);FX['pts']={'hit':tuple(sw.tipw()),'m':(0,0,.8)};FX['th']=th
    return show(c,[A],lambda t,u:(V(lerp((-1.9,-5.2,.75),(-1.05,-3.0,1.0),ss((t-.2)/.5)))+shake(t,th,.30,3.4),(.12,.6,lerp((2.4,),(1.62,),ss((t-.2)/.5))[0])),ex)
@shot(20)
def _():
    storm();ground();c=camera(62,2.2);h=hero();sw=Little(h.arms[1][3],1.05);A=Act(h,yaw=.10).K(-1,'point','dead4',Rp=1.42,Ro=-.12,Re=.55,gx=.5,gy=.2,hy=.12).go();keyl(-1.2,-2.2,1.9,34);l=cyl_((.3,-.7,1.45),0);r=random.Random(5);m=rustmat()[0];fl=[(box((.030,.012,.036),(0,0,-9),m,bev=0),r.uniform(.08,.95),r.uniform(-.9,.9),r.uniform(.3,1.2)) for _ in range(26)];tf=w('off',1)-.06
    def ex(t,u):
        k=ss(t/tf);on=t>=tf;sw(.50 if on else 0,rust=not on,crack=.2+4.5*k*k,w=.9);l.data.energy=4*k*k+(34 if on else 0);b,tp=sw.g.matrix_world@V((0,0,.02)),sw.g.matrix_world@V((0,0,.48))
        for i,(o,f,vx,vy) in enumerate(fl):
            t0=tf*.45*(i/26)+(tf*.35 if i%2 else 0) if i<12 else tf;e=t-t0;o.hide_render=e<0
            if e>=0:p=b+(tp-b)*f;o.location=p+V((vx*.45*e,-.35*vy*e,.35*vy*e-3.2*e*e));o.rotation_euler=(e*9*vx,e*11,i)
        FX['pts']={'hit':tuple((b+tp)/2)};FX['th']=tf
    return show(c,[A],lambda t,u:((.34,-1.95+.2*u,1.44),(.27,0,1.30),0,1.42),ex)
@shot(21)
def _():
    city(1,far=1,pk=1);c=camera(30);C=Crag(5);warmgiant((-8,22,34),16000,5);h=hero();sw=Little(h.arms[1][3],1.05);TH=w('blade',1)+.10;A=Act(h,yaw=.0).K(-1,'point','dead4',Rp=1.15,Ro=-.15,Re=.65,hp=.14,eyes='shut').K(TH-1.0,'point','dead4',Rp=1.15,Ro=-.15,Re=.65,hp=.06,eyes='tired').K(TH-.02,'point','cool',Rp=2.05,Ro=.12,Re=.02,Lp=-.2,Lo=.45,Le=.35,hp=-.06).go(lambda t,q:dict(z=.22*ss((t-TH-.1)/.9)));keyl(-1.3,-2.3,1.9,36);l=cyl_((0,-1.0,1.6),0);l2=cyl_((0,1.1,.6),0);R1=Rubble(40,9,(.04,.20));S_=Slabs(1.0,3.6,3,4)
    def ex(t,u):
        on=t>=TH;e=t-TH;a=ss((t-TH+1.0)/.9)*.30;h.pw=1 if on else a;f=1 if on else 0
        sw(.50+(7.5*snap(min(1,e/.45)) if on else 0),rust=0,w=1.0+(1.3*math.exp(-e*4)+.6 if on else 0));l.data.energy=(46+150*math.exp(-e*9)) if on else 14+20*a;l2.data.energy=(220+300*math.exp(-e*5)) if on else 0
        C(y=46+9*snap(min(1,max(0,e)/.7)),z=-8,lean=.45-.75*snap(min(1,max(0,e)/.6)),hp=-.05,heat=1.7,brow=.9-1.6*f*ss(e/.3),jaw=.1+.35*f,Lp=.6+1.2*f*ss(e/.4),Rp=.6+1.2*f*ss(e/.4),Lo=.7,Ro=.7,Le=.9,Re=.9);S_(ss(e/.12) if on else 0,(0,0,0))
        for i,(o,k,an,q,uu,ra,rb_) in enumerate(R1.L):o.hide_render=not on;rr=1.0+2.4*q;o.location=(math.cos(an+.5*e)*rr,math.sin(an+.5*e)*rr*.8+.4,(.2+1.9*uu)*snap(min(1,max(0,e)/1.0))+.08*math.sin(e*3+i));o.rotation_euler=(ra*.3*e,rb_*.3*e,an)
        au(h,(0 if not on else 1) if on else a*.5,hit=(0,0,1.0),eye=h.hc.matrix_world@V((0,-h.D/2,0)),b=sw.basew(),tip=sw.tipw());FX['th']=TH;FX['blade']=sw.L
    def cm(t,u):
        if t<TH:q=t/TH;return((.02,-2.55+.45*q,1.32),(0,0,1.36))
        e=t-TH;k=snap(min(1,e/.55));return(V((.02-.5*k,-2.1-2.9*k-.25*e,1.32-.72*k))+shake(t,TH,.12,3),(0,.0,1.36+.55*k))
    return show(c,[A],cm,ex)
@shot(22)
def _():
    storm(front=.8);lowtown(R_=44,n=110);peaks(9,y=150,h=40,w=24);c=camera(25);C=Crag(5);sw=Little(None,1);sw.g.rotation_euler=(0,0,0);sw.g.location=(-13,-18,0);warmgiant((0,10,40),20000,6);l=light('POINT',(-13,-20,20),0,'#86c2ff',4);l2=light('POINT',(-13,-10,46),0,'#86c2ff',5);d1=dust(24,'#8fb8e0',6,.2)
    def ex(t,u):
        k=snap(min(1,t/.42));sw(max(.05,170*k),rust=0,w=20+26*math.exp(-t*5)+1.5*math.sin(t*31));l.data.energy=52000*k;l2.data.energy=60000*k;C(y=34+5*ss(t/.8),z=0,x=8,lean=-.12-.10*ss(t/.8),hp=-.15,hy=.25,yaw=.25,heat=1.6,brow=-.4,jaw=.5,Lp=1.7,Rp=1.5,Lo=.5,Ro=.6,Le=1.3,Re=1.1,Lf=.1,Rf=.1);d1(t+.05,(-13,-18,-1),24,2,2.8,2.2);FX['pts']={'b':(-13,-18,0),'top':(-13,-18,95)};FX['beam']=1
    return show(c,[],lambda t,u:(V((6,-92+6*u,11))+shake(t,0,.7,1.6),(-2,0,38+4*u)),ex)
@shot(23)
def _():
    storm(front=.5);c=camera(36);C=Crag(5);C(y=0,z=0);light('POINT',(-9,-24,40),30000,'#86c2ff',3);light('POINT',(9,-14,30),6500,'#ff8a40',2);sp=speak(type('q',(),{})(),'crag').vis
    def ex(t,u):C(y=1.5*ss(u),z=0,lean=-.08,hp=.02,hy=-.18*math.sin(max(0,t-.5)*7)*(t>.5)*math.exp(-max(0,t-.5)),heat=1.3,brow=-1.1,eye=1.55,jaw=.12+.5*sp(t)[0],Lp=2.1,Rp=2.1,Lo=.55,Ro=.55,Le=1.5,Re=1.5,Lf=.15,Rf=.15)
    return show(c,[],lambda t,u:((-3.5,-34+2*u,40),(0,0,43.6)),ex)
@shot(24)
def _():
    storm();lowtown(R_=44,n=110,cy=-6);peaks(9,y=150,h=40,w=24);c=camera(24);C=Crag(5);warmgiant((-6,16,44),26000,5);h=hero();sw=Little(h.arms[1][3],1.05);A=Act(h,yaw=pi).K(-1,'fists','angry' if 0 else 'cool',Lp=-.9,Rp=-.75,Lo=.35,Ro=.45,Le=.1,Re=.05,Ll=.1,Rl=-.45,Lk=.2,Rk=.9).go(lambda t,q:dict(x=pa(t)[0],y=pa(t)[1],z=pa(t)[2],pitch=1.05,roll=.10*math.sin(t*4)));h.pw=1;l=cyl_((0,0,0),160);st=streaks(26,'#bff6ff',1.2,2,.008,1.1)
    def pa(t):u=t/dur();k=.25*u+.75*u*u;return (1.6*math.sin(u*3.0),-62+82*k,7+31*k)
    def ex(t,u):
        p=V(pa(t));sw(5.5,rust=0,w=1.7);C(y=44,z=0,lean=.12,hp=.12-.1*u,heat=1.8,brow=.7,jaw=.5,Rp=1.2+.5*u,Ro=.2,Re=1.3-1.1*ss((u-.5)/.5),Rf=1,Lp=.6,Lo=.7,Le=1.0,twist=.35-.7*ss((u-.5)/.5));l.location=p+V((0,-1.2,1.0));st(t,p+V((0,2,1.2)),(0,-.93,-.35),2.6,8,3.2);au(h,1,m=p+V((0,.5,.4)),b=sw.basew(),tip=sw.tipw());FX['dash']=1
    return show(c,[A],lambda t,u:(V(pa(t))+V((-.9+.5*u,-4.9+.9*u,1.5)),V(pa(t))+V((0,8,1.9+.4*u)),-.12+.2*u),ex)
@shot(25)
def _():
    storm();lowtown(R_=44,n=110);peaks(9,y=150,h=40,w=24);c=camera(20);C=Crag(5);warmgiant((-14,2,40),22000,5);light('POINT',(16,2,34),16000,'#86c2ff',4);h=hero();sw=Little(h.arms[1][3],1.05);A=Act(h).K(-1,'fists','cool',Lp=-.6,Rp=1.2,Lo=.5,Ro=.9,Le=.2,Re=.05,Ll=.3,Rl=-.35,Lk=.4,Rk=.8).go();h.root.scale=(1.7,)*3;h.pw=1;l=cyl_((0,0,0),500);T3=dur()/3;R1=Rubble(60,11,(.3,1.5));fist=[o for o in C.arm[1][3].children_recursive]+[C.arm[1][3]]
    # each cut: path of Milo (start, end), the hit point and the camera
    def ex(t,u):
        i=min(2,int(t/T3));e=t-i*T3;v=e/T3;th=.34;k=min(1,e/th);af=max(0,e-th);a=snap(min(1,af/.5))
        for o in fist:o.hide_render=i>=1 or(i==0 and e>=th)
        for o in C.horn:o.hide_render=i==2 and e>=th
        if i==0:
            C(y=20,z=0,lean=.25-.30*a,twist=.35-.55*k,heat=1.9,brow=.9-1.2*a,jaw=.3+.3*a,Rp=1.45+.25*a,Ro=-.05,Re=.75-.6*k,Rf=1,Lp=.4,Lo=.7,Le=.9);H=C.P('R',(0,0,-.5));P0,P1=H+V((7,-14,-7)),H+V((-9,-1,7));yw,rl=2.4,-.9
        elif i==1:
            C(y=20,z=0,lean=-.05-.32*a,twist=-.1+.3*a,hp=-.1,heat=1.9+1.2*math.exp(-af*5)*(af>0),brow=-.3,jaw=.55,Rp=.9,Ro=.9,Re=.6,Lp=1.3-.6*a,Lo=.5+.5*a,Le=.9);H=C.P('bod' if 0 else 'chest',(0,-1.75,2.4));P0,P1=H+V((-13,-5,-7)),H+V((13,-3,7));yw,rl=-1.5,.6
        else:
            C(y=20,z=0,lean=-.10,hp=.05-.30*a,heat=1.7,brow=-.9,eye=1.35,jaw=.35,Rp=.6,Ro=.9,Re=.6,Lp=2.3,Lo=.5,Le=1.2);H=C.P('head',(0,.1,1.62));P0,P1=H+V((14,-6,2.0)),H+V((-14,-2,-.6));yw,rl=1.6,-.3
        s_=k**1.6*.5 if e<th else .5+.24*snap(min(1,af/.42));p=P0+(P1-P0)*s_;h.root.location=p;h.root.rotation_euler=(.9,rl,yw);sw(7.5 if i<2 else 10,rust=0,w=2.2);l.location=p+V((0,-2,1));R1(af if e>=th else 0,H,13,11,dir_=[(-8,-4,2),(0,-13,0),(-15,-4,5)][i]);bpy.context.view_layer.update()
        au(h,1,m=p+V((0,0,.6)),hit=H,p0=P0,p1=P1,b=sw.basew(),tip=sw.tipw());FX['th']=th;FX['cut']=i;FX['e']=e
        ex.c=[(H+V((-10,-19,-5+1*v)),H+V((1.0,0,0)),.12),(H+V((3,-31+3*v,-9)),H+V((0,0,1.5)),-.10),(H+V((-7,-21+2*v,-2.5)),H+V((0,0,-2.2)),.10)][i];ex.s=shake(e,th,.75,5)
    return show(c,[A],lambda t,u:(ex.c[0]+ex.s,ex.c[1],ex.c[2]),ex)
@shot(26)
def _():
    storm(front=.8);peaks(9,y=150,h=40,w=24);ground('#141a44');c=camera(29);keyl(-1.6,-13.4,44.4,40,'#cfe0ff',1.0,(-.4,-10,43.4));C=Crag(5);[setattr(o,'hide_render',True) for o in C.horn];h=speak(hero(),'kid');sw=Little(h.arms[1][3],1.05);Z=42.6;warmgiant((-11,-3,38),7000,3);light('POINT',(10,-3,48),6000,'#86c2ff',3);l=cyl_((-1.2,-1.6,Z+1),70);A=Act(h,x=-.42,y=-10,z=Z,yaw=.42).K(-1,'rest','dead4',Rp=.35,Ro=.25,Re=.1,Lp=-.1,Lo=.2,Le=.5,Ll=.15,Lk=.35,Rk=.15,talk=1).K(w('sir')-.05,hy=.15,hp=-.05).go(lambda t,q:dict(z=Z+.06*math.sin(t*2.6)));h.pw=.8;l.location=(.3,-12.4,Z+1.2)
    def ex(t,u):C(x=2.2,y=9,z=0,lean=-.05,hy=.12,hp=-.02,heat=1.1,brow=-1.0,eye=1.35,jaw=.10+.03*math.sin(t*22),hr=.03*math.sin(t*30),Rp=.5,Lp=.5,Ro=.4,Lo=.4);sw(1.7,rust=0,w=1.2);au(h,.55,m=(-.62,-10,Z+.7),b=sw.basew(),tip=sw.tipw())
    return show(c,[A],((.55,-14.6,Z+.75),(.02,-9,Z+.98),(.45,-14.1,Z+.75),(.02,-9,Z+1.0)),ex)
@shot(27)
def _():
    storm();lowtown(R_=44,n=110);peaks(9,y=150,h=40,w=24);c=camera(24);C=Crag(5);[setattr(o,'hide_render',True) for o in C.horn];warmgiant((-14,2,40),20000,5);h=hero();sw=Little(h.arms[1][3],1.05);th=1.05;A=Act(h,y=-14,z=46,yaw=pi).K(-1,'up','cool',Rp=1.9,Ro=-.10,Re=.0,Lp=1.9,Lo=-.15,Le=.05,Lk=.6,Ll=.3,Rl=-.1,Rk=.5,lean=-.15).K(th-.16,'up','cool',Rp=.05,Ro=-.05,Re=.0,Lp=.3,Lo=-.1,Le=.1,lean=.65,Ll=.2,Rl=-.5,Lk=.2,Rk=.4).go(lambda t,q:dict(z=46+1.4*ss(t/.8)-9*snap(min(1,max(0,t-th+.12)/.5))));h.root.scale=(1.7,)*3;h.pw=1;l=light('POINT',(0,-16,49),1300,'#86c2ff',1);l2=light('POINT',(0,-4,60),16000,'#86c2ff',4)
    def ex(t,u):
        e=max(0,t-th);a=ss(e/.9);sw(9+30*ss(t/.8),rust=0,w=3+3*ss(t/.8));C(y=22+2*a,z=-1.5*a,lean=-.12-.10*a,hp=-.25+.35*a,heat=1.7*(1-.8*a),brow=-1.1+.8*a,eye=1.4*(1-a)+.10,jaw=.6*(1-a)+.06,Lp=2.3-1.7*a,Rp=2.3-1.7*a,Lo=.4,Ro=.4,Le=1.4-.8*a,Re=1.4-.8*a,Lf=.2,Rf=.2)
        for o in [C.arm[1][3]]+list(C.arm[1][3].children_recursive):o.hide_render=True
        au(h,1,m=A.p.root.location+V((0,0,.6)),b=sw.basew(),tip=sw.tipw(),face=C.P('head',(0,-1,.7)));FX['th']=th;FX['last']=1
    return show(c,[A],lambda t,u:(V(lerp((.8,-22,44.4),(.6,-24.5,43),ss(u)))+shake(t,th,.5,2.5),(0,2,47.6-1.5*ss(u))),ex)
@shot(28)
def _():
    city(1,far=1);c=camera(24);C=Crag(5);[setattr(o,'hide_render',True) for o in C.horn];light('POINT',(-14,30,26),16000,'#7f9cff',5);g=warmgiant((0,48,34),16000,8);td=w('down')+.05;h=hero();A=Act(h,x=-.75,y=2.0,yaw=pi).K(-1,'fists','dead4',Lo=.8,Ro=.8,Lp=.3,Rp=.3).K(.42,'fists','dead4',Ll=.9,Rl=.9,Lk=1.4,Rk=1.4,lean=.5).K(.75,'rest','dead4',hp=-.12).go(lambda t,q:dict(z=max(0,5.5*(1-t/.42)) if t<.42 else (-.22*math.exp(-(t-.42)*6)*(t<.75))+.55*abs(math.sin(min(pi,max(0,(t-td)/.42*pi))))));sw=Little(h.arms[1][3],1.05);d1=dust(70,'#8078b0',7);d2=dust(10,'#9a92c8',8);R1=Rubble(40,13,(.4,1.8));H_=[(o,o.location.z,o.location.y) for o in bpy.data.objects if o.name.startswith('dup')]
    def ex(t,u):
        k=min(1,max(0,t/td))**2.0;a=max(0,t-td);C(y=56+0*k,z=-24.5*k+1.0*math.sin(min(pi,a*7))*math.exp(-a*3),lean=-.12+.24*k,hp=-.1+.2*k,heat=1.2*(1-k),brow=-.4,eye=max(0,1-1.15*k),jaw=.25*(1-k),Lp=.9-.55*k,Rp=.9-.55*k,Lo=.5,Ro=.5,Le=.8,Re=.8,Lf=.5,Rf=.5);C.mo.hide_render=k>.95;g.data.energy=16000*(1-k)+800;sw(.0 if t>.5 else 1.2*(1-t/.5),rust=1,w=1);d1(a,(0,48,-1),46,1.5,1.5,2.4,.35);d2(t-.40,(-.75,2,0),1.6,.2,.20,.8);R1(a,(0,58,1),16,20,z0=0)
        for o,z,y in H_:o.location.z=z+.55*max(0,math.sin(pi*min(1,max(0,(a-.004*(60-y))/.34))))
        FX['pts']={'hit':(0,58,4)};FX['th']=td;au(h,.7*(1-ss(t/.6)),m=(0,2,.8));FX['th']=td;FX['pts']={'hit':(0,58,4)}
    return show(c,[A],lambda t,u:(V((.0,-4.4,.8))+shake(t,td,.22,2.6)+shake(t,.42,.06,6),(0,20,8.2-1.6*ss(t/td))),ex)
# =============================================================== 29..34 the morning after
@shot(29)
def _():
    dawn7();slope(n=40,seed=2,sw=0);C=Crag(6);C.lid=Lids(C);asleep(C,y=46,z=-26);C.lid(1);c=camera(36);p=hero();rock((1.5,1.2,1.25),(0,1.15,.1),STN['slope'][0],None,471,taper=.3);sw=Little(None,1.0,(0,.74,1.25));sw.g.rotation_euler=(pi+.25,0,0);tp=w('found')+.02;A=Act(p,y=.02,yaw=pi).K(-1,'point','dead4',Rp=1.75,Ro=-.18,Re=.10,lean=.0).K(tp-.10,'point','cool',Rp=1.22,Ro=-.18,Re=.22,lean=.16).go();keyl(-2.4,-1.6,2.4,80)
    def ex(t,u):
        k=ss((t-tp+.12)/.14);h=V(hand(p));sw.g.location=lerp((0,h.y+.02,h.z-.12),(0,.80,.88),k) if k<1 else (0,.80,.88);FX['pts']={'hit':(0,.86,.72)};FX['th']=tp
    return show(c,[A],((-2.7,-1.2,1.35),(0,.45,1.16),(-2.2,-.8,1.25),(0,.60,1.08)),ex)
def bust(i,p,L=.34,a=None):
    g=fs(i,L,.24,e=.05);p_=g.children[0];v=np.array([x.co[:] for x in p_.data.vertices]);v[8]=(.05,0,L*.62);v[4][2]=L*.95;v[6][2]=L*.70;setv(p_,v);return holds(p,g,1)
@shot(30)
def _():
    dawn7();street(night=0,lit=0,seed=1,n=7);C=Crag(5);C.lid=Lids(C);asleep(C,y=60,z=-20,x=-5);C.lid(1);peaks(9,y=118,h=30,seed=5);c=camera(28);A=Act(hero(),x=.10).K(-1,'straps','cool',run=.5,swing=.0,Lp=.35,Rp=.35,Le=.5,Re=.5).K(1.0,hy=.35,gx=.6).go(lambda t,q:walk(t,q,1.1,-1.05));L=[A]
    for k,(i,x,y,yw) in enumerate(((0,-1.35,.6,.9),(3,1.55,.9,-.9),(9,-1.9,2.6,.8),(4,1.7,3.0,-.8),(6,-1.4,4.4,.6))):p=ppl(i);bust(k,p);L.append(Act(p,x=x,y=y,yaw=yw*.6).K(-1,'point','sad' if k%2 else 'cry',Rp=1.2,Ro=-.1,Re=.7,hp=.18,hy=.25 if x<0 else -.25).go())
    keyl(1.6,-3.8,2.4,110)
    return show(c,L,lambda t,u:((.25,-3.6-.35*t,.75),(.0,4,2.25)))
@shot(31)
def _():
    dawn7();street(night=0,lit=0,seed=2,n=7);c=camera(38);p=speak(rex(),'rex');g=busw(1.0,.95);[setattr(o,'hide_render',True) for o in g.children if o.location.z>.3];b=g.children[0];v=np.array([x.co[:] for x in b.data.vertices]);v[4]=(-.44,0,.95);v[5]=(-.1,-.11,.45);v[6]=(.44,0,.62);v[7]=(-.1,.11,.45);v[8]=(.12,0,.80);setv(b,v);holds(p,g,1);g.scale=(.40,)*3;A=Act(p,x=-.15,yaw=.10).K(-1,'point','worry',talk=1,Rp=1.15,Ro=.25,Re=.60,hp=.05).K(w('nothing')-.1,'point','shock',talk=1,Rp=1.0,Ro=.35,Re=.60,Lp=1.0,Lo=.5,Le=.9,hp=-.05).go();keyl(-1.4,-3,2.4,80)
    return show(c,[A],((.25,-4.0,1.65),(.12,0,1.62),(.2,-3.7,1.65),(.12,0,1.66)))
@shot(32)
def _():
    dawn7();street(night=0,lit=0,seed=1,n=7);c=camera(48,1.4);p=speak(hero(),'kid');A=Act(p,yaw=-.08).K(-1,'rest','dead4',talk=1).K(.12,'shrug','cool',talk=1,hr=.10,Lp=.6,Rp=.6,Lo=.7,Ro=.7,Le=1.3,Re=1.3).K(.62,'rest','cool',hr=0).go();keyl(-1.2,-2.2,1.9,60)
    return show(c,[A],lambda t,u:((.04,-2.7+.1*u,1.30),(0,0,1.30),0,2.4-.1*u))
def pathday():
    dawn7();ground('#7cc05a',y0=-40);C=Crag(5);C.lid=Lids(C);C.lid.o;r=random.Random(3);[dup(tree(i%3),(x,y,0),i,s) for i,(x,y,s) in enumerate([(-7,9,1.2),(8,10,1.3),(-12,18,1.6),(13,19,1.6),(-19,30,2.0),(20,32,2.1),(-26,40,2.4),(27,42,2.4)])];box((60,1.5,.05),(0,-.0,.01),mat('#d8bc8a',1,var=.12,bump=.5,bs=7),bev=.02);[flower(r.uniform(-4,4),r.choice([-1,1])*r.uniform(1.0,2.6)+.2,['#ff5a7a','#ffffff','#ffd23f'][i%3],.8) for i in range(26)];peaks(9,y=118,h=26,seed=5,sn=.7);return C
@shot(33)
def _():
    C=pathday();c=camera(26);A=Act(hero(),y=0,yaw=pi/2).K(-1,'straps','cool',run=.55,swing=.0,Lp=.35,Rp=.35,Le=.5,Re=.5).go(lambda t,q:dict(x=-1.5+1.35*t,ph=t*1.5));keyl(0,-4,2.6,120)
    def ex(t,u):asleep(C,y=44,z=-24);C.lid(1)
    return show(c,[A],((0,-6.0,1.2),(0,8,5.2),(0,-5.8,1.2),(0,8,5.4)),ex)
@shot(34)
def _():
    C=pathday();c=camera(30);tt=w('asleep')-.10;t2=2.35;A=Act(hero(),y=0,yaw=pi/2).K(-1,'straps','cool',run=.55,swing=0,Lp=.35,Rp=.35,Le=.5,Re=.5).K(tt-.12,'rest','dead4',run=0,yaw=pi/2+.9,hy=.8,hp=-.25).K(tt+1.15,'straps','cool',run=.55,swing=0,Lp=.35,Rp=.35,Le=.5,Re=.5,yaw=pi/2,hy=0,hp=0).go(lambda t,q:dict(x=-1.0+1.1*min(t,tt)+1.1*max(0,t-tt-1.2),ph=min(t,tt)*1.5+max(0,t-tt-1.2)*1.5));keyl(0,-4,2.6,120)
    def ex(t,u):
        o=ss(t/.22) if t<tt else (1-ss((t-tt)/.08));o2=ss((t-t2)/.25);v=max(o,o2);sn=.5-.5*math.cos(max(0,t-tt-.15)*4.6) if tt+.15<t<t2 else 0
        asleep(C,y=30,z=-25.5,eye=v,heat=.25*v,hp=.10+.05*sn,jaw=.22*sn,brow=-.12-.4*v,hy=.10*(min(1,t/tt)-.5) if v>.5 else 0);C.mo.hide_render=True;C.lid((1-v,1));C.ey[1][1].children[0].hide_render=True;C.ey[1][1].children[1].hide_render=True;C.lid.o[0][1].hide_render=v>.93;C.ey[0][1].children[1].location.x=-.05+.16*(max(-1,min(1,A.p.root.location.x/1.5)) if hasattr(A.p,'root') else 0)
    return show(c,[A],((0,-5.4,1.2),(0,9,5.7),(0,-5.2,1.2),(0,9,5.9)),ex)
