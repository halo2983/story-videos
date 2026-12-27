from kit3 import *
import ep1
from ep1 import baker,gcu,GI,streaks,puffs,shake,dstage,tophat,camel
SHOTS.clear()
WY=2.85
def pops(t,t0,k=1.0):e=t-t0;return .001 if e<0 else k*min(1,e*7)*(1+.18*math.exp(-e*7)*math.cos(e*20))
def cone(p,d,c='#fff0c0',L=2.2,r=.55,a=.10):
    o=_v(cyl(.05,r,L,(0,0,0),mat(c,1,em=.6,alpha=a),seg=24,bev=.001));o.location=p;o.rotation_euler=V(d).to_track_quat('Z','Y').to_euler();return o
from kit3 import _v
@shot(0)
def _():
    wall(w=16,h=6.6);c=camera(27);ct=cat(s=1.05);ct['g'].location=(0,-.1,0);ct['eyes'](1);L_=lion();b=bear();d=dragon();pool(0,.2,2.86,.16,.9);pool(-2.5,1.0,2.86,.25,.8);pool(2.6,1.0,2.86,.25,.8);A=Act(baker(),x=-2.35,y=.7,yaw=.15).K(-1,'hips','smile').go();B=Act(finch(),x=2.4,y=.7,yaw=-.15).K(-1,'rest','smile').go()
    def ex(t,u):
        g=ss(t/.55);L_.at(0,WY-.04,0,3.0*(.55+.45*g));L_.rot('head',.07*math.sin(t*3.4));b.at(-2.15,WY,0,2.2);bear_t(b,t);d.at(2.05,WY-.02,.1,1.75);dragon_t(d,t);ct['h'].rotation_euler=(-.05,.06*math.sin(t*5),0)
    return show(c,[A,B],lambda t,u:((0,-3.0-2.4*ss(u*1.2),.75+.45*u),(0,1,1.65+.45*ss(u*1.2)),0),ex)
@shot(1)
def _():
    wall();c=camera(32);b=bear();p=baker();rp=empty(p.arms[1][3],(0,-.10,-.32));cyl(.045,.045,.42,(-.0,0,-.21),D('#c89058'),rp,rot=(0,0,0));pool(-.35,.7,2.86,.28,1.2,.1);a=Act(p,x=-.35,y=.5).K(-1,'hips','grin').K(w('bear')-.12,'up','laugh',Lp=2.2,Rp=2.2,Lo=.7,Ro=.7,Le=1.0,Re=1.0).go()
    def ex(t,u):b.at(.1,WY,0,2.95*(1+.06*ss((t-w('bear'))/.12)));bear_t(b,t,1.5);r=ss((t-w('bear')+.1)/.15);b.rot('L',-.15-.5*r+.1*math.sin(t*12));b.rot('R',.15+.5*r+.1*math.sin(t*12))
    return show(c,[a],((.3,-4.9,1.2),(0,0,1.95),(.1,-4.3,1.1),(0,0,2.1)),ex)
@shot(2)
def _():
    wall(w=16);c=camera(29);d=dragon();p=finch();cane(p,1);pool(.95,.7,2.86,.26,1.0,.9);td=w('dragon')-.05;a=Act(p,x=.95,y=.45,yaw=-.2).K(-1,'rest','calm').K(td+.2,'peace').go()
    def ex(t,u):d.at(.62,WY,.1,2.0);dragon_t(d,t,1 if t>td else 0,1.15)
    return show(c,[a],((.2,-5.4,1.2),(0,0,2.25),(.0,-5.0,1.1),(-.1,0,2.35)),ex)
@shot(3)
def _():
    wall(w=16);c=camera(30);d=dragon();p=finch();cane(p,1);L=[Act(p,x=.95,y=.4,yaw=-.5).K(-1,'rest','smile').go()]
    st=empty(None,(1.95,.5,0));box((1.0,.7,.9),(0,0,.45),D('#c43a48'),st,bev=.04);[box((.17,.8,.05),(-.42+.17*i,-.02,1.95),D('#ff5a6a' if i%2 else '#ffffff'),st,bev=.02,rot=(.25,0,0)) for i in range(6)];[cyl(.025,.025,1.95,(q*.45,-.3,0),D('#fff6e2'),st) for q in(-1,1)];[ball(.08,(-.3+.2*i,-.1,.97),D('#d08a48'),st,seg=12) for i in range(4)]
    for i,x in enumerate((-.35,-1.15,-1.95)):L.append(Act(folk([2,1,0][i]),x=x,y=.4,yaw=-.35).K(-1,'rest',['shock','worry','shock'][i],hp=-.12,gy=.6).K(.35+.1*i,'straps','smile' if 0 else 'worry',lean=-.10).go(lambda t,q,x=x,i=i:dict(x=x-.28*ss((t-.25-.06*i)/.3),hx=.008*math.sin(t*50+i))))
    def ex(t,u):d.at(-.05,WY,.9,1.9);dragon_t(d,t+1.4,0);d.rot('neck',.22+.05*math.sin(t*4));d.rot('head',.25)
    return show(c,L,((-.2,-5.3,1.35),(0,0,1.85),(-.2,-4.9,1.3),(0,0,1.85)),ex)
def bset():
    wall();return bruno(),chicken()
@shot(4)
def _():
    p,h=bset();c=camera(32);tc=w('chicken')-.10;pool(-.62,.6,2.86,.36,.5,1.0);a=Act(p,x=-.62,y=.35).K(-1,'up','brag' if 'brag' in FACE else 'grin',Lp=1.9,Rp=1.9,Lo=1.0,Ro=1.0,Le=1.9,Re=1.9).K(tc+.25,'smile',hy=.0).K(tc+.45,'worry',hy=.7,hp=-.05,Lp=1.6,Rp=1.6,Le=1.4,Re=1.4).go(lambda t,q:dict(side=.05*math.sin(t*5)*(t<tc)))
    def ex(t,u):z=pops(t,tc,2.5) if t>tc else .001;h.at(1.10,WY,0,z*.94);chicken_t(h,t)
    return show(c,[a],((.1,-5.1,1.1),(0,0,1.5),(.05,-4.7,1.15),(.06,0,1.5)),ex)
@shot(5)
def _():
    p,h=bset();c=camera(46);a=Act(p,x=-.34,y=.35,yaw=.0).K(-1,'rest','flat',gx=.0).K(.35,'flat',gx=1.0).K(.75,'sad',gx=-.4,hp=.12,Rp=1.4,Re=1.7,Ro=-.1).go()
    def ex(t,u):h.at(.92,WY,1.20,1.45);chicken_t(h,t+.4)
    return show(c,[a],((.0,-3.9,1.55),(-.02,0,1.47),(.0,-3.4,1.55),(-.02,0,1.50)),ex)
@shot(6)
def _():
    wall();c=camera(34);ta=w('all')-.05;a=Act(milo(),y=.5).K(-1,'rest','dead').K(.6,hy=.55,gx=.4).K(ta+.12,hy=0,gx=0).go();q_=glow('#fff2c0',1.0);
    return show(c,[a],((.25,-2.9,.95),(0,0,1.08),(.05,-2.1,.95),(0,0,1.10)))
@shot(7)
def _():
    wall();c=camera(36);m=mum();torch(m);k=milo();tt=w('times')-.15;b=Act(k,x=.45,y=.7).K(-1,'rest','dead').K(tt,eo=.7).go();a=Act(m,x=-.85,y=.1,yaw=.95).K(-1,'rest','worry',Rp=1.45,Re=.1,Ro=0).K(.55,Rp=1.1,lean=.12).K(tt,'shock',Rp=1.6,lean=.25,mo=.3).go();l=light('SPOT',(0,0,0),260,'#fff0c0',.05,spot=.75);cn=cyl(.07,.40,1.05,(0,0,0),mat('#fff4c0',1,em=.5,alpha=.10),seg=24,bev=.001);cn.scale=(.7,.7,.62);cn.visible_shadow=False;ds=_v(cyl(.62,.62,.01,(.6,WY,1.3),mat('#fff0c0',1,em=.4,alpha=.16),rot=(pi/2,0,0),seg=48))
    def ex(t,u):
        M=m.arms[1][3].matrix_world;p=M@V((0,-.38,-.30));d=(V((.45+.12*math.sin(t*5),.7,.95+.12*math.cos(t*4)))-p).normalized();l.location=p;l.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cn.location=p;cn.rotation_euler=d.to_track_quat('Z','Y').to_euler();ds.location=(.75+.12*math.sin(t*5),WY,1.15+.12*math.cos(t*4))
    return show(c,[a,b],((-.1,-4.2,1.35),(-.1,0,1.18),(0,-3.7,1.3),(-.05,0,1.18)),ex)
def ncu(lens=48,f=1.0,seed=6,pin=1,red=0):
    ntown(seed,e=60);light('AREA',(-1.4,-2.8,2.0),70,'#ffc890',1.2,look=(0,0,1.05));return camera(lens,f),milo(pin,red=red)
@shot(8)
def _():
    c,p=ncu();speak(p,'kid');a=Act(p).K(-1,'rest','dead',talk=1).K(w('fine')-.05,'dead',talk=1,hp=.06).K(w('fine',2)+.1,'dead',hp=0).go();return show(c,[a],((.08,-1.95,1.10),(0,0,1.09),(.04,-1.65,1.10),(0,0,1.09)))
@shot(9)
def _():
    ntown(1,n=8,stars=5);c=camera(24);f=mat('#8a6a5a',.8,bump=.4);box((2.0,2.0,7.6),(0,17,3.8),mat('#7a6a8a',.85,bump=.4,bs=3),bev=.06);meshobj([(-1.3,15.7,7.6),(1.3,15.7,7.6),(1.3,18.3,7.6),(-1.3,18.3,7.6),(0,17,10.4)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],D('#5b3a7a'),smooth=False);_v(cyl(.78,.78,.08,(0,15.98,6.3),glow('#ffe9b0',1.2),rot=(pi/2,0,0),seg=40));k=glow('#1a1020',1);torus(.80,.07,(0,15.95,6.3),mat('#d8a03a',.3,metal=.7),rot=(pi/2,0,0))
    # two o'clock
    _v(box((.07,.03,.60),(0,15.86,6.56),k,bev=0));_v(box((.09,.03,.42),(.17,15.85,6.40),k,bev=0,rot=(0,math.radians(60),0)))
    L=[Act(folk(i),x=x,yaw=yw).K(-1,'rest','calm').go(lambda t,q,y=y,yw=yw,i=i:dict(y=y+(.9*t if yw else -.9*t),run=.6,ph=t*1.9+i*.3)) for i,(x,y,yw) in enumerate([(-.9,2.6,0),(.8,1.2,pi),(-1.4,6,pi),(1.2,7.5,0)])]+[Act(milo(),x=.05,y=-.6).K(-1,'rest','dead').go()]
    return show(c,L,lambda t,u:((0,-4.8+.2*u,.8+.5*u),(0,3,2.5+1.0*ss(u)),0))
@shot(10)
def _():
    ntown(4);c=camera(36);fl=mat('#ffd23f',.5,em=.15);p=folk(5);wc=empty(p.arms[1][3],(0,-.10,-.38));cyl(.10,.13,.20,(0,0,-.1),D('#4a78d8'),wc);sf_=empty(None,(.75,-.3,0));cyl(.02,.02,.75,(0,0,0),D('#4a8a4a'),sf_);he=empty(sf_,(0,-.03,.78));[ball(.09,(.17*math.cos(a),0,.17*math.sin(a)),fl,he,seg=10,scale=(1,.4,1)) for a in np.linspace(0,2*pi,11)[:-1]];cyl(.10,.10,.05,(0,.0,0),D('#6a3a1a'),he,rot=(pi/2,0,0));he.rotation_euler=(-.5,0,0)
    a=Act(p,x=-.35,y=-.1,yaw=-.65).K(-1,'rest','smile',Rp=1.15,Ro=-.1,Re=.3,lean=.12).K(.5,'calm',hp=-.3,gy=.8).K(.85,'smile',hp=.05,gy=0).go();b=Act(milo(),x=-1.0,y=2.0).K(-1,'rest','dead').go()
    lp=dup(lampost(1),(.95,-.05,0),0,.55);light('POINT',(.95,-.35,1.95),26,'#ffd9a0',.12)
    return show(c,[a,b],((.15,-4.0,1.35),(.1,0,1.12),(.15,-3.6,1.3),(.1,0,1.12)))
@shot(11)
def _():
    ntown(1,n=8,stars=5);c=camera(26);M=ball(3.3,(-6.5,55,27),mat('#fff4d8',1,em=.95,bump=.6,bs=.6),seg=48);M.visible_diffuse=False;h=ball(3.3*1.12,(-6.5,55.5,27),mat('#ffe9b0',1,em=.6,alpha=.18),seg=40);_v(h);B=bus();pf=puffs(14,'#ffd9a8',3,.5);fl=[_v(ball(.22,(0,0,-90),glow(k_,2),seg=12)) for k_ in('#ffffff','#ffd23f','#ff7a1c')*3]
    P_=[(-6.0,50,24),(3.8,34,15.5),(1.4,16,7.5),(.2,5.2,2.2)]
    def ex(t,u):
        k=min(1,u*1.02)**1.25;a_=np.array(crom(P_,60));i=min(58,int(k*59));f=k*59-i;p=a_[i]*(1-f)+a_[i+1]*f;d=V(a_[i+1]-a_[i]);B.location=p;B.rotation_euler=(d.to_track_quat('-Y','Z').to_euler());B.scale=(1.25,)*3
        n=d.normalized()
        for j,o in enumerate(fl):v=(t*5+j/9)%1;q=V(p)-n*(2.4+2.6*v)+V((0,0,.9));o.location=q+V((.12*math.sin(j*5+t*30),0,.12*math.cos(j*7+t*26)));z=1.3*(1-v)+.01;o.scale=(z,z,z)
    return show(c,[],lambda t,u:((0,-4.6,1.3),(-1.4*(1-ss(u))+0,10,6.0-3.0*ss(u)),.05*math.sin(t*4)),ex)
@shot(12)
def _():
    ntown(3);c=camera(28);B=bus();B.location=(.55,2.3,0);B.rotation_euler=(0,0,-.62);B.scale=(1.35,)*3;tl=.32;g=giant(1.35);pf=puffs(14,'#c8c4e0',5,.15);a=Act(g,x=-.75,y=.1).K(-1,'rest','angry').K(tl,'fists','angry',sq=.88).K(tl+.18,'hips','angry',sq=1).go(lambda t,q:dict(z=1.4*max(0,1-t/tl)*(1.0+t),x=-.75))
    def ex(t,u):e=max(0,t-tl);B.location=(.55,2.3,.16*math.exp(-e*5)*abs(math.sin(e*18))+(0 if t>tl else -.12));B.rotation_euler=(0,.05*math.exp(-e*4)*math.sin(e*20),-.62);pf(e*1.4,(-.75,0,.02),1.7,.30,.4,.8)
    return show(c,[a],lambda t,u:(V((-.1,-5.0+.4*u,1.0))+shake(t,tl,.10,6),(-.05,0,1.55)),ex)
@shot(13)
def _():
    wall(w=20,h=9.5);c=camera(26);g=speak(giant(1.25),'giant');m=monster();ts=w('shadows')-.10;pool(0,.2,2.86,.5,1.7);a=Act(g,y=-.1).K(-1,'fists','brag',talk=1,**GI).K(ts,'up','brag',talk=1,Lp=2.3,Rp=2.3,Lo=.9,Ro=.9,Le=.4,Re=.4,hp=-.12,**GI).go(lambda t,q:dict(fs=.4*math.sin(t*7),hx=.010*math.sin(t*50)*(t>ts)))
    def ex(t,u):k=4.0+2.2*ss((t-ts+.05)/.22)+.15*math.sin(t*30)*math.exp(-max(0,t-ts)*4)*(t>ts);m.at(0,WY,0,k);monster_t(m,t,.75*ss((t-ts)/.15),1,arms=.9*ss((t-ts)/.18))
    return show(c,[a],lambda t,u:(V((.2,-5.4-.5*u,.9))+shake(t,ts,.12,5),(0,0,2.45+1.0*ss(u))),ex)
def duel(mk,fn,k=2.6,flip=1):
    wall(w=20,h=8.2);m=monster();s=mk();return m,s
@shot(14)
def _():
    m,b=duel(bear,0);c=camera(27);tp=w('first')-.02;st_=[_v(meshobj([(0,0,0)]+[(math.cos(a)*(1 if i%2 else .45),0,math.sin(a)*(1 if i%2 else .45)) for i,a in enumerate(np.linspace(0,2*pi,17)[:-1])],[(0,1+i,1+(i+1)%16) for i in range(16)],glow('#fff6d8',2.4),smooth=False))];A=Act(baker(),x=1.25,y=-1.2,yaw=-2.7).K(-1,'fists','angry').K(tp+.1,'cheeks','shock').go()
    def ex(t,u):
        r=ss((t-.05)/(tp-.1));e=max(0,t-tp);b.at(-2.6+1.25*r-3.6*ss(e/.35)*(e>0),WY-.02,.0+1.6*math.sin(min(1,e/.45)*pi)*.8*(e>0),2.0,1,roll=-4.5*e if e>0 else .10*math.sin(t*20));bear_t(b,t*2,1.6);m.at(1.55-.45*ss((t-tp+.12)/.1)*(1-ss(e/.25)),WY,0,2.75);monster_t(m,t,.2);m.rot('L',.9-2.0*ss((t-tp+.10)/.09)+1.3*ss(e/.35))
        z=1.5*pops(t,tp)*(1-ss((e-.12)/.15)) if e>0 else .001;st_[0].location=(-.75,WY-.06,1.9);st_[0].scale=(z+.001,)*3;st_[0].rotation_euler=(0,e*3,0)
    return show(c,[A],lambda t,u:(V((0,-5.9,1.5))+shake(t,tp,.20,6),(0,0,2.0)),ex)
@shot(15)
def _():
    m,d=duel(dragon,0);c=camera(27);tp=w('dragon')+.10;A=Act(finch(),x=1.25,y=-.2,yaw=-.9).K(-1,'point','angry',Rp=1.5).K(tp+.1,'cheeks','shock').go()
    def ex(t,u):
        e=max(0,t-tp);d.at(1.25+.4*math.sin(e*16)*math.exp(-e*2)*(e>0),WY-.02,.25+1.1*ss(e/.3),1.45,1,roll=.25*math.sin(e*22)*(e>0));dragon_t(d,t,1 if t<tp else 0,1.4);m.at(-1.55+.75*ss((t-tp+.15)/.15),WY,0,2.75,1);monster_t(m,t,.15+.55*(e>0));m.rot('R',-.2-1.25*ss((t-tp+.12)/.12))
    return show(c,[A],lambda t,u:(V((0,-5.9,1.5))+shake(t,tp,.14,6),(0,0,2.05)),ex)
@shot(16)
def _():
    m,h=duel(chicken,0);c=camera(27);tc=w('chicken')-.05;A=Act(bruno(),x=-1.35,y=-1.5,yaw=2.6).K(-1,'fists','worry').K(tc,'cheeks','strain').go()
    def ex(t,u):
        r=ss((t-.35)/.7);h.at(3.0-1.85*r,WY-.02,.10*abs(math.sin(t*15))*(r<1),1.15,1);chicken_t(h,t,1,1 if .05<r<.98 else 0);m.at(-1.15,WY,0,2.9);monster_t(m,t,.12);m.rot('head',.22*ss((t-tc)/.2))
    return show(c,[A],lambda t,u:((.1,-5.9+.9*ss(u),1.5),(.1,0,2.0-.25*ss(u)),0),ex)
@shot(17)
def _():
    wall(w=20,h=8.2);c=camera(27);m=monster();S=[bear(),dragon(),chicken()];te=w('ate')-.18
    def ex(t,u):
        e=max(0,t-te);o=ss(e/.14)*(1-ss((e-.75)/.12));m.at(0,WY,0,3.7*(1+.10*ss((e-.80)/.12)-.04*math.sin(e*26)*(e>.8)*math.exp(-(e-.8)*5)));monster_t(m,t,1.15*o,1,arms=.7*o)
        for i,s in enumerate(S):
            v=min(1,max(0,(e-.10*i)/.55));p0=[(-2.3,.5),(2.2,.8),(.2,-.0)][i];k0=[1.35,1.25,1.0][i];q=v*v;a=v*(5+i)*(1 if i%2 else -1);s.at(p0[0]*(1-q)*math.cos(q*1.5),WY-.03,p0[1]*(1-q)+3.75*q,k0*(1-.93*q)+.001,1,roll=a);s.hide(v>=1)
        bear_t(S[0],t*4,2);dragon_t(S[1],t*2);chicken_t(S[2],t,1,1)
    return show(c,[],lambda t,u:(V((0,-5.9+.5*u,1.6))+shake(t,te+.8,.12,6),(0,0,2.45)),ex)
def gn(lens=40,s=1.0,k=1.0):
    night2(1.0,stars=4);field();A_=army(3,12,6,.62,ban=5) if 0 else [];light('AREA',(-1.8,-3.2,1.2),150*k,'#ffb870',1.4,look=(0,0,1.3));light('AREA',(2.4,1.6,2.6),160*k,'#7a9aff',1.6,look=(0,0,1.4))
    for q in(-1,1):
        for j in range(3):dup(hs((j*2+(q>0))%6,1),(q*(4.4+.4*j),5+4.6*j,0),pi/2*(1 if q<0 else -1))
    return camera(lens),giant(s)
@shot(18)
def _():
    c,g=gn(38);speak(g,'giant');tk=w('this')-.05;a=Act(g).K(-1,'hips','glee',talk=1,lean=-.12,hp=-.15).K(tk,'pyell','brag',talk=1,lean=.12,**GI).K(w('mine')-.05,'hips','grin',talk=1,hp=-.08).go(lambda t,q:dict(z=.05*abs(math.sin(t*21))*(t<tk),fs=.5*math.sin(t*9)));return show(c,[a],((.2,-3.4,.55),(0,0,1.45),(.05,-2.8,.6),(0,0,1.50)))
@shot(19)
def _():
    ntown(1,n=7);c=camera(26);g=giant(4.6);a=Act(g,y=6.0).K(-1,'hips','angry',hp=.0).K(w('saw')-.05,'worry',hp=.42,lean=.22,ba=.6).go();b=Act(milo(),y=-.9,yaw=pi).K(-1,'rest','dead',hp=-.30).go();light('AREA',(-3,-2,3.5),420,'#ffb870',2.5,look=(0,6,6));return show(c,[a,b],((.5,-4.0,.55),(0,3,3.0),(.35,-3.6,.50),(0,3,3.15)))
@shot(20)
def _():
    c,g=gn(44);speak(g,'giant');t1=w('little')-.05;t2=w('where')-.05;a=Act(g).K(-1,'point','angry',talk=1,Rp=1.35,hp=.10,**GI).K(t1,'smug',talk=1,lean=.20,hp=.14,gy=-.8).K(t2,'shrug','brag',talk=1,lean=.16,hp=.05,hr=.10,gy=-.7).K(w('shadow',2)+.05,'smug',hr=.14).go(lambda t,q:dict(fs=.3*math.sin(t*4)));return show(c,[a],((.15,-3.1,1.05),(0,0,1.48),(.0,-2.4,1.15),(0,0,1.52)))
@shot(21)
def _():
    c,p=ncu(48,1.0,1);speak(p,'kid');ts=w('standing')-.05;a=Act(p).K(-1,'rest','dead',talk=1,hp=-.10,gy=.5).K(w('sir')-.05,'dead',talk=1,hp=-.05,gy=.5).K(ts,'dead',talk=1,hp=.0,gy=.0).K(w('it',2)+.12,'dead',hp=-.02,bh=.3).go();return show(c,[a],((.15,-2.5,1.06),(0,0,1.10),(.02,-1.45,1.10),(0,0,1.09)))
@shot(22)
def _():
    c,g=gn(38);speak(g,'giant');a=Act(g).K(-1,'shrug','brag',talk=1,**GI).K(w('just')-.05,'up','laugh' if 0 else 'brag',talk=1,Lp=2.5,Rp=2.5,Lo=.7,Ro=.7,hp=-.32,gy=1).K(w('night',2)+.05,'grin',hp=-.05,gy=-.4).go(lambda t,q:dict(fs=.4*math.sin(t*5)));return show(c,[a],((.1,-3.6,.6),(0,0,1.55),(.0,-3.2,.6),(0,0,1.62)))
@shot(23)
def _():
    c,p=ncu(44,.9,1);speak(p,'kid');k=glow('#1a1020',1);box((.8,.8,4.2),(1.25,6.5,2.1),mat('#7a6a8a',.85),bev=.05);_v(cyl(.62,.62,.05,(1.25,6.05,3.3),glow('#ffe9b0',1.1),rot=(pi/2,0,0),seg=40));_v(box((.06,.03,.48),(1.25,5.98,3.5),k,bev=0));_v(box((.08,.03,.34),(1.25+.135,5.97,3.38),k,bev=0,rot=(0,math.radians(60),0)));c.data.dof.aperture_fstop=2.2;ta=w('two')-.10;wa=empty(p.arms[1][3],(0,0,-.20));torus(.135,.03,(0,0,0),D('#ff3f38'),wa,n=20,k=8,scale=(1,1,1));cyl(.075,.075,.03,(0,-.14,0),glow('#ffe9b0',.9),wa,rot=(pi/2,0,0))
    a=Act(p,x=-.15).K(-1,'rest','dead',talk=1).K(w('it')-.10,'dead',talk=1,Rp=1.15,Ro=-.30,Re=1.15,hp=.18,gy=-1).K(ta+.45,'dead',talk=1,hp=.0,gy=0).K(w('afternoon',2)+.15,'rest','dead').go();return show(c,[a],((.1,-2.9,1.22),(.12,0,1.20),(.05,-2.5,1.22),(.12,0,1.20)))
def nightsky_face(s=34,y=62,z=-26,**k):
    N_=nightmilo(s,**k);return N_
@shot(24)
def _():
    night2(1.0,stars=2.5);field();street(night=1,lit=1,seed=1,n=8);lampglow(e=60);c=camera(21);N_=nightmilo(62,sc_=.30,eye=3.4,rim='#7a92ff');N_.pin.scale=(.92,)*3;N_.pin.location.z-=.024;to=w('opened')-.10;a=Act(N_,y=84,z=-47).K(-1,'rest','sleep',blink=0).K(to,'dead',eo=.25,ez=1.35,blink=0).K(to+.30,'dead',eo=1.35,ez=1.45,blink=0).K(to+1.1,hy=-.05,gx=-.2).go(lambda t,q:dict(z=-47+2.0*ss((t-to)/1.6)))
    sm=starmat(.30,'#7a92ff');I=sm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];body=[o for o in N_.root.children_recursive if o.type=='MESH'];ey_=[f.o for e in N_.face.E for f in (e[1],e[2],e[3])];lids=[e[6].o for e in N_.face.E]+[e[3].o for e in N_.face.E]
    k=milo();b=Act(k,x=.0,y=-.9,yaw=0).K(-1,'rest','dead').go();ey=light('AREA',(0,24,26),0,'#fff2cc',12,look=(0,0,0));sf_=[Act(folk(i),x=x,y=y,yaw=pi).K(-1,'rest','shock',hp=-.4).go() for i,x,y in((1,-1.35,1.4),(0,1.35,1.5))]
    def ex(t,u):
        e=ss((t-to)/.45);b_=ss((t-to-.45)/.7);ey.data.energy=11000*e;I.default_value=.10+.97*b_
        for o in body:
            if o in ey_ or o in lids:
                if t<to-.02:o.hide_render=True
            else:
                if o not in [f.o for f in (N_.face.m1,N_.face.m2,N_.face.m3,N_.face.m4)]:o.hide_render=t<to+.42
                elif b_<=.3:o.hide_render=True
        for o in N_.pin.children_recursive:
            if o.type=='MESH':o.hide_render=b_<.35
    return show(c,[a,b]+sf_,lambda t,u:(V((0,-4.7-.4*u,.70))+shake(t,to,.10,1.4),(0,10,7.6+1.5*ss(u*1.3)),0),ex)
@shot(25)
def _():
    c,g=gn(44);speak(g,'giant');ey=light('AREA',(0,-5,5.5),500,'#fff2cc',3,look=(0,0,1.4));a=Act(g).K(-1,'rest','shock',hp=-.42,gy=1,ez=1.25,mo=.2).K(w('oh')-.05,'cheeks','worry',talk=1,hp=-.35,gy=1,ez=1.3).go(lambda t,q:dict(hx=.012*math.sin(t*46),fs=.2*math.sin(t*20)));return show(c,[a],((.1,-2.6,2.5),(0,0,1.50),(.03,-2.2,2.7),(0,0,1.50)))
@shot(26)
def _():
    # hero shot: the Night is Milo; bright day all around him
    W_=day(3.2,.95,clouds=1,mount=1);gr=mat('#7cd05a',1);meshobj([(-140,-40,-.03),(140,-40,-.03),(140,120,-.03),(-140,120,-.03)],[(0,1,2,3)],gr);N_=nightmilo(15.5,sc_=1.1,eye=2.2,rim='#6a86ff');c=camera(24)
    ds=_v(meshobj([(9.5*math.cos(a),21+5.5*math.sin(a),.02) for a in np.linspace(0,2*pi,49)[:-1]],[tuple(range(48))],glow('#0a0e34',1.0),smooth=False))
    r=random.Random(3);H_=[]
    for i in range(22):
        a=r.uniform(0,2*pi);q=r.uniform(.45,1.0);x,y=9.0*q*math.cos(a),20.5+5.0*q*math.sin(a)
        if abs(x)<5.2 and y>18.5:y=17.2-r.random()*1.5
        H_.append(dup(hs(i%6,1),(x,y,0),r.uniform(-.25,.25),.34))
    [dup(tree(i%3),(r.uniform(-16,16),r.uniform(6,14),0),i,.45) for i in range(26)]
    g=giant(1.25,feather=1);tu=w('picked')-.05
    a=Act(N_,y=25,z=-2.2).K(-1,'rest','dead',blink=0,hp=.10,Rp=.7,Re=.3,Ro=-.0).K(.05,Rp=1.45,Ro=.22,Re=.55).K(tu+.25,Rp=1.75,Ro=.30,Re=.75,hy=-.22,hp=.02,gx=.6).go()
    b=Act(g).K(-1,'up','wail',tr=0,Lo=.8,Ro=.8).go(lambda t,q:dict(Ll=.6*math.sin(t*17),Rl=-.6*math.sin(t*17),fd=-1.6,fs=.0))
    def ex(t,u):
        bpy.context.view_layer.update();h=N_.arms[1][3].matrix_world@V((0,-.02,-.36));g.root.location=V((h.x,h.y-1.2,h.z-2.95));g.root.rotation_euler=(0,.18*math.sin(t*6),.2)
    return show(c,[b,a],((1.5,-9.5,1.9),(.6,10,8.0),(1.2,-8.5,1.7),(.6,10,8.8)),ex)
@shot(27)
def _():
    night2(1.0,stars=4);c=camera(30);light('AREA',(-2.5,-4,3),260,'#ffc890',2,look=(0,0,2.2));light('AREA',(3,2,4),260,'#7a9aff',2,look=(0,0,2.2));[dup(hs(i,1),(-5.2+2.6*i,7,-1.2),0,.62) for i in range(5)]
    h,A_,B_=starfingers();h.scale=(1.5,)*3;g=giant(1.15);S=[bear(),dragon(),chicken()];ts=w('shook')-.05;tf=w("everybody's")-.10
    b=Act(g).K(-1,'up','wail',tr=0,Lo=1.0,Ro=1.0).go(lambda t,q:dict(Ll=.8*math.sin(t*33),Rl=-.8*math.sin(t*33),Lk=.5,Rk=.5))
    def ex(t,u):
        k=ss((t-ts)/.1)*(1-ss((t-dur()+.12)/.1));x=.42*k*math.sin(t*27);z=.16*k*math.sin(t*54);g.root.location=(x,0,1.35+z);g.root.rotation_euler=(0,.38*k*math.sin(t*27-.6),0);g.fe.set([(0,-.02,g.H/2+.27+.0),(0,-.03,g.H/2+.55),(0,-.03,g.H/2+.80),(0,-.02,g.H/2+1.05),(0,-.02,g.H/2+1.30)])
        bpy.context.view_layer.update();p=g.hc.matrix_world@V((0,-.02,g.H/2+1.12));h.location=(p.x+.05,p.y-.02,p.z);h.rotation_euler=(0,-.55,0)
        for i,s in enumerate(S):
            e=t-tf-.22*i;q=[-1.05,1.1,-.35][i]
            if e<0:s.hide(True);continue
            s.hide(False);s.at(x+q*min(1.25,e*2.0),-.55-.1*i,1.9+1.0*e-3.3*e*e,[.85,.85,.80][i]*min(1,e*8)+.001,1,roll=.5*math.sin(e*9+i));
        bear_t(S[0],t*4,2);dragon_t(S[1],t*2);chicken_t(S[2],t,1,1)
    def cam_(t,u):return ((.0,-6.3,1.9),(.10,0,2.75),0)
    f=show(c,[b],cam_,None)
    def run(t,u):f(t,u);ex(t,u);bpy.context.view_layer.update()
    return run
@shot(28)
def _():
    wall(w=20,h=7);c=camera(28);m=monster();sc_=empty();k=glow(INK,1.0);r_=glow('#ff3f6a',1.5);flat(sc_,Polygon([(-.30,0),(.30,0),(.30,.40),(-.30,.40)]).buffer(.03),k,0);flat(sc_,Polygon([(-.30,0),(.30,0),(.30,.40),(-.30,.40)]).buffer(.055),r_,.012);flat(sc_,LineString([(-.10,.42),(-.10,.54),(.10,.54),(.10,.42)]).buffer(.025),k,0)
    A=Act(giant(1.05),x=-.85,y=.9).K(-1,'rest','shock',hy=.9,hp=-.05).K(.6,'worry',Rp=1.5,Ro=.4).go()
    def ex(t,u):
        x=-.4+3.0*t;m.at(x,WY,.10*abs(math.sin(t*20)),1.9,1,roll=.12);monster_t(m,t,.35,1,run=1);m.rot('R',-.1);sc_.location=(x+1.05,WY-.03,.12+.10*abs(math.sin(t*20+.6)));sc_.rotation_euler=(0,.15*math.sin(t*20),0);sc_.scale=(1.5,)*3
    return show(c,[A],lambda t,u:((.1+.5*u,-5.3,1.3),(.25+.7*u,0,1.65),0),ex)
@shot(29)
def _():
    night2(1.0,stars=4);field();c=camera(28);lampglow((2,),0);g=speak(giant(1.0),'giant');m=monster();light('AREA',(-2,-5,2.5),260,'#ffc890',2,look=(0,2,1));rk=mat('#8a8aa8',1,bump=.6,bs=2);box((40,.4,3.2),(0,5.2,1.6),mat('#c8a888',.95,bump=.5,bs=4),bev=.05);[dup(hs(i%6,1),(-14+4.4*i,9,0)) for i in range(8)]
    a=Act(g,yaw=1.15).K(-1,'up','wail',talk=1,tr=.6,Lp=1.6,Rp=1.6,lean=.22).go(lambda t,q:dict(x=-1.9+1.9*t,y=.3,run=1.35,ph=t*3.2,swing=.3,z=.04))
    def ex(t,u):m.at(.8+2.5*t,4.95,.12*abs(math.sin(t*22)),1.5,1,roll=.14);monster_t(m,t,.4,1,run=1)
    return show(c,[a],lambda t,u:((-.4+1.3*t,-5.0,1.1),(-.3+1.35*t,0,1.35),0),ex)
@shot(30)
def _():
    ntown(1,n=7,stars=4);c=camera(34);f=speak(finch(),'gp');k=milo();td=w('that')-.10;a=Act(f,x=-.62,y=.15,yaw=.45).K(-1,'rest','worry',talk=1,hy=.25,hp=.10).K(td,'point','shock',talk=1,Rp=2.75,Ro=.05,hp=-.32,hy=0,gy=.8).K(td+.45,'worry',talk=1,hp=.05,hy=.35).go();b=Act(k,x=.42,y=-.15,yaw=-.15).K(-1,'rest','dead',hy=-.35).K(td+.1,hp=-.3,gy=.8).K(td+.6,hp=0,gy=0).go();L=[Act(folk(i),x=x,y=y).K(-1,'rest','shock',hp=-.25).go() for i,x,y in((1,1.35,1.4),(0,-1.55,1.7))];light('AREA',(-1.5,-3.2,2.4),110,'#ffc890',1.4,look=(0,0,1.2));return show(c,[a,b]+L,((.1,-4.2,1.35),(-.05,0,1.30),(.05,-3.8,1.3),(-.05,0,1.32)))
@shot(31)
def _():
    c,p=ncu(50,1.0,1);speak(p,'kid');a=Act(p).K(-1,'rest','dead',talk=1,hy=-.30).K(w('asked')-.05,'dead',talk=1,hy=-.10,bh=.25).K(w('asked',2)+.12,'dead',bh=0).go();return show(c,[a],((-.1,-1.9,1.10),(0,0,1.09),(-.03,-1.55,1.10),(0,0,1.09)))
@shot(32)
def _():
    fw,sn=sunrise_world();street(night=1,lit=1,seed=1,n=8);lampglow(e=60);c=camera(24);k=milo();N_=nightmilo(30,sc_=.62,eye=2.6,rim='#7a92ff');tb=w('bent')-.05;lace=[tube([V((q*.05,0,0)),V((q*.12,-.03,.05)),V((q*.15,-.04,-.01))],.010,6,D('#ff5a5a')) for q in(-1,1)]
    BD=dict(lean=1.05,hz=-.16,Ll=1.35,Rl=.25,Lk=1.6,Rk=.9,Lp=1.25,Rp=1.25,Lo=-.15,Ro=-.15,Le=.15,Re=.15,hp=.25)
    a=Act(k,x=.0,y=-.6).K(-1,'rest','dead').K(tb,**BD).go();b=Act(N_,y=56,z=-13).K(-1,'rest','dead',blink=0).K(tb+.10,**BD,eyes='shut',blink=0).go();gl=light('SUN',(0,0,0),0,'#ffd08a',.05,look=(0,-1,-.35));gd=_v(ball(11,(0,100,3),glow('#ffe2a0',1.6),seg=48));ry=rays(14,'#ffd890',.5,90);gd.visible_diffuse=False
    def ex(t,u):
        e=ss((t-tb-.15)/.8);gl.data.energy=2.6*e;gd.location=(0,100,6+30*e);gd.hide_render=e<=0;ry.location=(0,99,6+30*e);ry.rotation_euler=(0,.2*t,0);fw(.45*e,.0);[setattr(o,'hide_render',e<=.05) for o in ry.children]
        for i,l in enumerate(lace):l.location=(-.10,-.80,.10)
    return show(c,[a,b],((.5,-4.4,.75),(0,5,3.3),(.35,-4.0,.65),(0,5,3.5)),ex)
def sweepset(seed=1,n=8,people=1):
    f,sun=sunrise_world();street(lit=0,seed=seed,n=n);return f,sun
@shot(33)
def _():
    f,sun=sweepset();c=camera(38,2.8);t0=.35;L=[]
    for i,(p,x,y) in enumerate([(finch(),-.62,.0),(folk(1),.42,-.15),(folk(0),1.25,.7),(baker(),-1.45,.9),(bruno(),.1,1.5)]):L.append(Act(p,x=x,y=y).K(-1,'rest','worry',hp=-.1).K(t0+.12*i,'shock',hp=-.18,ez=1.15).K(t0+.75+.08*i,'cheeks' if i%2 else 'rest','joy' if i%2 else 'grin').go())
    occ=box((60,60,.1),(0,0,30),D('#000000'),bev=0);occ.visible_camera=False;occ.visible_diffuse=False;occ.visible_glossy=False
    def ex(t,u):e=ss((t-t0)/.9);f(.12+.88*e,1.0);d=V((-.35,.85,-.75)).normalized();occ.location=V((0,0,1.0))-d*34+V((0,-30-4.5+12*(-e),0)) if 0 else V((0,0,1.0))-d*34+V((-4-60*e,0,0))
    return show(c,L,((-.1,-3.9,1.45),(0,0,1.42),(.0,-3.3,1.4),(0,0,1.45)),ex)
@shot(34)
def _():
    f,sun=sunrise_world();c=camera(22);meshobj([(-140,-40,-.02),(140,-40,-.02),(140,140,-.02),(-140,140,-.02)],[(0,1,2,3)],mat('#7cd05a',1,var=.12));r=random.Random(5);[ball(q,(x,y,-q*.80),mat('#5cb84a',1),scale=(1.6,1,.95),seg=36) for x,y,q in((-26,70,20),(24,74,22),(0,84,16))];rd=D('#e8d8b0',.95);meshobj([(-1.2,-12,.0),(1.2,-12,.0),(.7,30,.0),(-.7,30,.0)],[(0,1,2,3)],rd)
    for i in range(34):
        q=1 if i%2 else -1;dup(hs(i%6),(q*(5.2+r.random()*10),5+i*1.15,0),-q*(.35+.5*r.random()),1.0)
    [dup(tree(i%3),(r.choice((-1,1))*r.uniform(1.8,20),r.uniform(2,40),0),i,.9) for i in range(40)]
    S_=_v(ball(9.0,(0,95,0),glow('#fff0b8',1.7),seg=56));S_.visible_diffuse=False;H_=[_v(ball(9.0*k,(0,96+k,0),addglow('#ffc060',a*.55),seg=48)) for k,a in((1.35,.22),(1.9,.12),(2.8,.06))];R_=rays(12,e=.6,L=90)
    F_=[flower(r.uniform(-2.6,2.6),r.uniform(-3.4,1.5),r.choice(['#ff7ab8','#ffffff','#ff9a4a','#b08aff']),r.uniform(.9,1.5)) for _ in range(34)];B_=[]
    for i in range(9):
        g=empty();m=D('#ffffff');ws=[]
        for q in(-1,1):e=empty(g);box((.42,.16,.03),(q*.20,0,0),m,e,bev=.01);ws.append((q,e))
        box((.09,.32,.09),(0,0,0),m,g,bev=.03);B_.append((g,ws,r.uniform(-4,4),r.uniform(3,8),r.random()))
    a=Act(milo(),x=0,y=-1.2,yaw=pi).K(-1,'rest','dead',lean=.95,hz=-.14,Ll=1.3,Rl=.2,Lk=1.6,Rk=.8,Lp=1.2,Rp=1.2).go()
    def ex(t,u):
        e=ss(t/1.7);f(.10+.90*e,.15+.85*e);z=-10+31*ss(t/2.3);S_.location.z=z;R_.location=(0,94.5,z);R_.rotation_euler=(0,.18*t,0)
        for o in H_:o.location.z=z
        for o in R_.children:o.hide_render=e<.15
        for g,ws,x,z0,p_ in B_:
            g.location=(x*.9+2.2*(t-.6)*(1 if x>0 else -1),8+p_*6-1.0*t,.8+z0*ss((t-.2)/1.6)*.8);g.rotation_euler=(0,0,(-.6 if x>0 else .6))
            for q,w_ in ws:w_.rotation_euler=(0,-q*.8*math.sin(t*17+p_*9),0)
        for i,fl in enumerate(F_):k=pops(t,.35+.03*i,1.15);fl.scale=(k,k,k)
    return show(c,[a],lambda t,u:((0,-5.2+.3*u,.75+1.1*ss(u)),(0,10,4.6-.2*u),0),ex)
def dayset(seed=1):day(4.3);street(seed=seed)
@shot(35)
def _():
    dayset(1);c=camera(38);f=speak(finch(),'gp');g_=[box((.155,.03,.10),(q*.094,-f.D/2-.03,.006),D('#15131c',.12),f.hc,bev=.03) for q in(-1,1)];box((.06,.02,.02),(0,-f.D/2-.03,.02),D('#15131c'),f.hc,bev=.005);a=Act(f,x=-.1).K(-1,'rest','smile',talk=1,Rp=2.3,Ro=-.1,Re=1.25,hp=-.12).K(w('bright')-.05,'worry',talk=1,Rp=2.3,Ro=-.1,Re=1.25,hp=-.05,hr=.08).go();L=[a]+[Act(p,x=x,y=y,yaw=yw).K(-1,'cheeks','strain',Lp=2.0,Rp=2.0,Lo=-.3,Ro=-.3,Le=1.2,Re=1.2).go() for p,x,y,yw in((folk(2),-1.25,1.2,.2),(folk(1),1.05,1.0,-.2),(bruno(),.35,2.4,0))];return show(c,L,((.1,-3.9,1.5),(0,0,1.42),(.05,-3.2,1.5),(0,0,1.46)))
@shot(36)
def _():
    W_,mp,cr=dusk(k=.42,fill=.42,front=1.0,stars=2,c=('#050722','#14205e','#3c55b4'),cl=('#2c3f96','#1c2766'),warm='#8fb0ff');street(lit=1,seed=1);lampglow(e=0);c=camera(38);k=speak(milo(),'kid');sun=light('SUN',(0,0,0),4,'#fff1d6',.03,look=(-.5,.95,-.95));N=W_.node_tree.nodes;dk=[lin(x) for x in('#3c55b4','#14205e','#050722')];dy=[lin(x) for x in('#bfe6ff','#7ec4ff','#1f86f0')];td=.18
    a=Act(k,y=-.2).K(-1,'rest','dead',lean=.95,hz=-.14,Ll=1.3,Rl=.2,Lk=1.6,Rk=.8,Lp=1.2,Rp=1.2).K(td-.05,'rest','dead',lean=0,hz=0,Ll=0,Rl=0,Lk=0,Rk=0,talk=1).K(w('sorry',2)+.2,'dead',hr=.05).go();L=[a]+[Act(p,x=x,y=y).K(-1,'rest','joy').K(td+.25+.08*i,'rest','flat').go() for i,(p,x,y) in enumerate([(finch(),-1.0,1.0),(folk(1),1.0,1.1),(baker(),-.35,2.0)])]
    ls=[light('POINT',(q*2.6,y,3.3),0,'#ffb45a',.25) for y in(1,5.9) for q in(-1,1)]+[light('AREA',(-1.4,-3.0,2.0),0,'#ffc890',1.2,look=(0,0,1.0))]
    def ex(t,u):
        e=ss((t-td)/.28);q=cr.color_ramp.elements
        for i in range(3):q[i].color=(*[x+(y-x)*(1-e) for x,y in zip(dk[i],dy[i])],1)
        N['Background'].inputs[1].default_value=.33+.6*(1-e);sun.data.energy=4*(1-e)
        for i,l in enumerate(ls):l.data.energy=(70 if i<4 else 75)*e
    return show(c,L,((.05,-3.6,1.15),(0,0,1.10),(.0,-3.0,1.12),(0,0,1.10)),ex)
def park():
    day(4.4,look=(-.35,.55,-1.0));meshobj([(-90,-30,-.02),(90,-30,-.02),(90,80,-.02),(-90,80,-.02)],[(0,1,2,3)],mat('#7cd05a',1,var=.12));r=random.Random(8)
    for i in range(7):dup(hs(i%6),(-13+4.4*i,17+(i%2)*2,0),0,1)
    [dup(tree(i%3),(q*r.uniform(3.6,13),r.uniform(6,15),0),i,1) for i,q in enumerate((-1,1)*8)]
    [flower(r.uniform(-4,4),r.uniform(-3.2,4),r.choice(['#ff7ab8','#ffffff','#ff9a4a','#b08aff']),r.uniform(.8,1.3)) for _ in range(60)]
def hammock():
    wd=D('#a8683a',.8);[cyl(.07,.06,1.7,(q*1.35,.2,0),wd) for q in(-1,1)];n=14;m=7;P_=[]
    for i in range(n):
        u=i/(n-1);x=-1.30+2.6*u;z=1.42-.80*math.sin(pi*u)**.8
        for j in range(m):v=(j/(m-1)-.5);wd_=.95*math.sin(pi*u)**.5+.04;P_.append((x,.2+v*wd_,z+.55*v*v*math.sin(pi*u)))
    for k,c in enumerate(('#ff5a78','#fff4e0')):
        F_=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(n-1) for j in range(m-1) if (i%2)==k];meshobj(P_,F_,D(c,.9))
def nap(p,t0=-1,**k):return Act(p,x=.62,y=.2,z=.62,yaw=0).K(t0,'rest','peace',blink=0,**k)
def lie(p,x=.52,z=.70,t=0):
    """lies along x with the head to the left, face up and toward the camera"""
    p.root.rotation_euler=(MX.Rotation(-.62,3,'X')@MX.Rotation(-1.36,3,'Y')).to_euler();p.root.location=(x,.10,z+.015*math.sin(t*2))
def zzz():
    L=[(text('z',.34,(0,0,-9),glow('#2f4fd0',1.0),ext=.002),i) for i in range(4)]
    for o,_ in L:_v(o)
    def f(t,p):
        for o,i in L:u=(t*.55+i/4)%1;o.location=(p[0]-.15*u+.12*math.sin(u*7),p[1]-.2,p[2]+1.1*u);z=(.4+1.1*u)*min(1,u*5)*min(1,(1-u)*4)+.001;o.scale=(z,z,z)
    return f
@shot(37)
def _():
    park();hammock();c=camera(36);k=milo();a=Act(k).K(-1,'rest','peace',blink=0,Lo=.25,Ro=.25,Lp=.6,Le=1.3,Rp=.6,Re=1.3).go();z=zzz();sg=empty(None,(-1.75,-.3,0));box((.07,.05,1.1),(0,.03,.55),D('#8a5a38'),sg,bev=.01);plate('SHHH!',(0,0,1.15),.17,'#e2303a',w=.80,h=.34,par=sg)
    f=show(c,[a],((.2,-4.7,1.75),(-.05,0,1.05),(.1,-4.2,1.65),(-.05,0,1.05)))
    def run(t,u):f(t,u);lie(k,t=t);z(t,(-.55,0,1.25));bpy.context.view_layer.update()
    return run
@shot(38)
def _():
    park();hammock();c=camera(28);k=milo();a=Act(k).K(-1,'rest','peace',blink=0,Lo=.25,Ro=.25,Lp=.6,Le=1.3,Rp=.6,Re=1.3).go();z=zzz();ts=w('sunday')-.05
    # his real shadow, asleep under the hammock
    sh=empty(None,(0,-1.05,.02));sm=starmat(5.0);bl=_v(meshobj([(1.30*math.cos(a_)*(1+.05*math.sin(5*a_)),.80*math.sin(a_),0) for a_ in np.linspace(0,2*pi,41)[:-1]],[tuple(range(40))],sm,sh,smooth=False));ew=glow('#fff4cf',2.4);E1=[_v(meshobj([(0,0,0)]*40,[(i,i+1,21+i,20+i) for i in range(19)],ew,sh,smooth=False)) for _ in(0,1)]
    P_=[(finch(),-2.0,2.4,.4,'peace'),(folk(1),2.0,2.3,-.4,'joy'),(baker(),2.55,4.2,-.3,'joy'),(folk(0),-2.7,4.4,.3,'joy'),(bruno(),-.9,5.2,.1,'joy'),(mum(),1.0,5.4,-.1,'joy')];L=[]
    for i,(p,x,y,yw,fc) in enumerate(P_):
        L.append(Act(p,x=x,y=y,yaw=yw,hz=-.34 if i<2 else 0).K(-1,'rest',fc,**(dict(Ll=1.45,Rl=1.45,Ls=.2) if i<2 else dict(Lp=2.7,Rp=2.7,Lo=.6,Ro=.6))).go(lambda t,q,i=i:dict(z=.16*abs(math.sin(t*7+i)) if i>=2 else 0)))
    box((1.5,1.1,.02),(-2.0,2.2,.01),D('#ff5a5a'),bev=0);box((1.5,1.1,.02),(2.0,2.1,.01),D('#4a9af0'),bev=0);ct=cat(s=.9);ct['g'].location=(1.75,-.5,0);ct['g'].rotation_euler=(0,0,-.5);ct['eyes'](0);bl_=[ball(.24,(0,0,-9),mat(c_,.3,coat=.5),seg=20) for c_ in('#ff5a78',)]
    f=show(c,[a]+L,lambda t,u:((.1,-6.4+1.3*ss(u),2.05+.35*ss(u)),(0,.0,1.05-.30*ss(u)),0))
    def run(t,u):
        f(t,u);lie(k,t=t);z(t,(-.55,0,1.25));br=1+.035*math.sin(t*2.2);sh.scale=(br,br,1);wk=ss((t-ts-.75)/.18)
        for q,o in zip((-1,1),E1):
            x=np.linspace(-1,1,20);op=wk if q>0 else 0;up=np.stack([q*.42+x*.27,-.02+(1-x*x)*(.24*op)-(1-x*x)*.12*(1-op),np.full(20,.006)],1);dn=np.stack([q*.42+x*.27,-.085-(1-x*x)*(.17*op)-(1-x*x)*.12*(1-op),np.full(20,.006)],1);setv(o,np.vstack([up,dn]))
        b_=(t*1.1)%1;bl_[0].location=(-.3+2.0*(b_ if int(t*1.1)%2==0 else 1-b_)-.6,4.7,1.9+1.4*b_*(1-b_)*2);bpy.context.view_layer.update()
    return run
