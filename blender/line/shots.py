from kit4 import *
SHOTS.clear()
def M_(t,t0,d=.3):return ss((t-t0)/d)
def folks(n=7,x0=-3.2,dx=1.05,y=-1.0,yaw=pi,face='shock',pose='rest',seed=0,**k):
    L=[]
    for i in range(n):
        p=[lambda:finch(),lambda:folk(1),lambda:folk(0),lambda:mum(1),lambda:folk(2),lambda:folk(5),lambda:folk(3),lambda:baker_()][(i+seed)%8]();L.append(Act(p,x=x0+i*dx,y=y+.45*(i%2),yaw=yaw).K(-1,pose,face,**k))
    return L
def baker_():return ep1.baker()
# --------------------------------------------------------------- 0 hook: Milo, the wave, the eye
@shot(0)
def _():
    b=beach('green',town=0,light_h=0);c=camera(33);a=milo4(stick=1);A=Act(a,y=.9,yaw=-.22).K(-1,'rest','open',hy=.10,Rp=.25,Ro=.12).go();a.pw=1;wv=Wave(y=24,h=36);e=Eye(2.65);dr=Drops(60,((-2.6,2.6),(.2,4),(.3,4)),(.012,.045));l=light('AREA',(-1.6,-2.4,2.2),120,'#b8fff0',1.6,look=(0,.9,1.1))
    def ex(t,u):b['sea'](t*.4);wv(t*.6);e(wv.spot(.503,.15,t=t*.6,out=6.5),1,gx=.0,gz=-.6,face=(0,-2,1));b['line'].set(1,1);dr(t)
    return show(c,[A],lambda t,u:((.45-.3*u,-3.5+.75*ss(u*1.3),.55),(0,1.2,1.78),.02),ex)
# --------------------------------------------------------------- 1 four years old
@shot(1)
def _():
    b=beach('day');b['line'].set(0);LN=Line([(x,YL+.03*math.sin(x*1.7),0) for x in np.linspace(-5,5,120)]);c=camera(34);k=milo4(s=.50,head=1.34,stick=1);k.stick.rotation_euler=(pi/2+.75,0,0);A=Act(k,y=1.55,yaw=1.2).K(-1,'rest','smile',Rp=.75,lean=.30,run=.5,hp=.2,Re=.1).go(lambda t,q:dict(x=-1.0+1.5*t/dur(),ph=t*2.4))
    def ex(t,u):b['sea'](t,dy=.05+.55*max(0,1-u*1.3));LN.set((-1.0+1.5*u+.35+5)/10)
    return show(c,[A],((.3,-1.5,.80),(-.35,1.7,.52),(.75,-1.1,.75),(.35,1.7,.52)),ex)
# --------------------------------------------------------------- 2 nobody believes me
@shot(2)
def _():
    b=beach('day',light_h=0);c=camera(36);L=[a.go(lambda t,q,i=i:dict(hz=.05*abs(math.sin(t*9+i)))) for i,a in enumerate(folks(7,-2.0,.68,1.0,0,'laugh','rest',lean=-.1))];A=Act(milo4(),y=-.5).K(-1,'rest','dead4').K(.55,gx=-1).go()
    return show(c,L+[A],((.0,-3.1,1.15),(0,1,1.22),(0,-2.6,1.15),(0,1,1.24)),lambda t,u:b['sea'](t))
@shot(3)
def _():
    b=beach('day',light_h=0);c=camera(30);m=mayor();A=Act(m,x=-.35,y=.8,yaw=.25).K(-1,'point','smile',Rp=2.75,Ro=.25,hp=-.30,gy=1).K(.7,'joy',hp=-.1).go();mo=ball(2.6,(5.6,40,27.5),mat('#f4f6ff',1,em=.55,bump=.8,bs=.5),seg=32);nov(mo)
    return show(c,[A],((.4,-3.7,.7),(.25,1,1.95),(.3,-3.3,.7),(.22,1,2.0)),lambda t,u:b['sea'](t))
@shot(4)
def _():
    b=beach('day',light_h=0);c=camera(33);g=empty(None,(.62,1.35,0));g.rotation_euler=(0,0,-.12);box((1.5,.08,1.05),(0,0,1.35),D('#1f5a48'),g,bev=.01)
    for q in(-1,1):box((.07,.10,2.0),(q*.76,0,1.0),D('#a8703c'),g,bev=.01)
    for z in(.82,1.88):box((1.6,.11,.07),(0,0,z),D('#a8703c'),g,bev=.01)
    w_=D('#ffffff');tube([(x,-.05,1.20+.10*math.sin(x*9)) for x in np.linspace(-.6,.6,24)],.012,6,w_,g);text('SEA = SAD?',.17,(0,-.05,1.64),w_,g,ext=.001);torus(.10,.010,(.42,-.05,1.02),w_,g,rot=(pi/2,0,0));tube([(-.5,-.05,1.0),(-.1,-.05,1.0)],.010,6,w_,g)
    A=Act(teacher(),x=-.72,y=.95,yaw=.35).K(-1,'point','smile',Rp=1.35,Ro=-.55).K(.7,'smug',Rp=2.3,Ro=.2,Re=.6).go();return show(c,[A],((.05,-3.7,1.3),(.02,1,1.32),(.05,-3.3,1.3),(.02,1,1.35)),lambda t,u:b['sea'](t))
def stand(x=0,y=.9):
    g=empty(None,(x,y,0));wd=D('#b8783f',.7);box((1.75,.62,.80),(0,0,.40),wd,g,bev=.03);[box((1.76,.02,.012),(0,-.312,z),D('#7a4a24'),g,bev=0) for z in(.2,.4,.6)];box((1.9,.74,.07),(0,0,.83),D('#d8a060'),g,bev=.02)
    for q in(-1,1):cyl(.035,.035,1.55,(q*.86,.1,.8),wd,g)
    for i in range(8):box((.24,.95,.05),(-.84+.24*i,-.05,2.38),D('#ffd23f' if i%2 else '#ffffff'),g,bev=.02,rot=(.28,0,0));box((.24,.04,.17),(-.84+.24*i,-.50,2.16),D('#ffd23f' if i%2 else '#ffffff'),g,bev=.02)
    box((1.15,.04,.34),(0,-.335,.42),D('#fff6dc'),g,bev=.02);text('LEMONADE',.185,(0,-.362,.42),D('#e8433c'),g,ext=.001);gl=mat('#ffe45a',.08,em=.25,alpha=.88)
    cyl(.13,.16,.34,(.55,-.05,.87),gl,g);[cyl(.055,.068,.15,(-.62+.17*i,-.12,.87),gl,g) for i in range(2)];[ball(.065,(.22+.11*(i%2),.0+.09*(i//2),.93),D('#ffd91a'),g,seg=12,scale=(1.2,1,1)) for i in range(4)];return g
@shot(5)
def _():
    b=beach('day',light_h=0);stand();c=camera(37);A=Act(milo4(),y=1.55,z=.12).K(-1,'rest','dead4',Rp=.9,Re=.7,hy=.25,gx=.5).K(.7,'cool',hy=0,gx=0).go();return show(c,[A],((.2,-3.3,1.45),(0,1,1.30),(.05,-2.8,1.45),(0,1,1.33)),lambda t,u:b['sea'](t))
# --------------------------------------------------------------- 6 the fleet
@shot(6)
def _():
    b=beach('day',light_h=1);fl=fleet(5,13,24,(5.4,8.0),s=1.15);c=camera(24);A=Act(milo4(stick=1),x=-.1,y=.5,yaw=pi).K(-1,'rest','dead4').go();G_=[gull() for _ in range(4)];r=empty()
    def ex(t,u):
        b['sea'](t);fl(t)
        for i,(g,f) in enumerate(G_):f(t+i*.4);g.location=(-3+1.9*i+.9*t,7+i,4.6+.5*math.sin(i*2+t));g.rotation_euler=(0,.2,1.3)
        for o,p in fl.L:o.location.y=o.location.y
    return show(c,[A],((.9,-2.6,1.05),(0,8,1.6),(.5,-4.4,2.3),(0,8,2.7)),ex)
# --------------------------------------------------------------- 7 golden boots
@shot(7)
def _():
    b=beach('day',light_h=0,town=0);fl=fleet(3,9,20,(6,8));c=camera(27);v=vane();A=Act(v,yaw=0).K(-1,'fists','smug',run=.62,swing=.6).go(lambda t,q:dict(y=1.6-1.1*t,ph=t*1.35));ms=[Act(marine(i),x=x).K(-1,'fists','flat',run=.55,swing=.5).go(lambda t,q,x=x,i=i:dict(y=1.9-.25*(i>1)-1.1*t,ph=t*1.35)) for i,x in enumerate((-1.35,1.35,-2.6,2.6))];pf=puffs(10,'#f0d8a8',2,.1)
    def ex(t,u):
        b['sea'](t);fl(t)
    return show(c,[A]+ms,lambda t,u:((.5,-3.2-.5*t,.30),(.0,1.0,.85+.65*ss((t-.6)/.9)),.03),ex)
@shot(8)
def _():
    b=beach('day',light_h=0);fl=fleet(3,9,16,(5.6,8),s=1.1);c=camera(30);A=Act(vane(),x=0,y=.7,yaw=-.1).K(-1,'hips','smug',hp=-.10).K(.7,hy=.3).go();FL=[]
    for i,(x,cc) in enumerate([(-1.75,'#3a9af0'),(-.95,'#7ad04a'),(.95,'#ff8420'),(1.75,'#b06af0')]):
        m=Act(marine(i),x=x,y=1.8-.25*(i in(0,3)),yaw=0).K(-1,'rest','flat',Rp=1.2,Re=.4).go();FL.append(m);g=empty(m.p.arms[1][3],(0,-.08,-.29));g.rotation_euler=(1.6,0,0);cyl(.03,.03,2.6,(0,0,-.9),D('#8a5a38'),g);box((.85,.03,.55),(.44,0,1.35),D(cc),g,bev=.01);box((.24,.04,.24),(.44,0,1.35),D('#ffffff'),g,bev=.01,rot=(0,pi/4*(i%2),0))
    return show(c,[A]+FL,((-.5,-3.7,.5),(0,1,1.62),(.35,-3.4,.5),(0,1,1.68)),lambda t,u:(b['sea'](t),fl(t)))
def vcu(lens=42,mood='day',fl=1,yaw=0,x=0,**k):
    b=beach(mood,light_h=0,**k);f=fleet(3,9,16,(5.6,8),s=1.1) if fl else None;v=vane();speak(v,'vane');return b,f,v,camera(lens)
@shot(9)
def _():
    b,f,v,c=vcu(40);A=Act(v,y=.8).K(-1,'hugopen','brag',talk=1,Lp=.9,Rp=.9,Le=.7,Re=.7).K(w('place')-.1,'hips','smug',talk=1,lean=.12).go();return show(c,[A],((.4,-2.5,1.05),(0,1,1.72),(.25,-2.15,1.05),(0,1,1.76)),lambda t,u:(b['sea'](t),f(t)))
@shot(10)
def _():
    b=beach('day',light_h=0,back=1);c=camera(27);L=[]
    for i,a in enumerate(folks(6,-1.9,.78,.35,pi,'worry','rest')):
        q=.12+.07*((i*3)%7);a.k.base.update(yaw=pi+.06*(2.5-i));a.K(q,'point','shock',Rp=1.02,Ro=0,hp=.10).go();L.append(a)
    def ex(t,u):b['sea'](t);b['line'].set(1,0)
    return show(c,L,((0,6.4,1.7),(0,.2,.95),(0,5.7,1.5),(0,.4,.95)) if 0 else((.25,4.6,1.85),(0,0,.98),(.1,4.0,1.75),(0,0,1.02)),ex)
@shot(11)
def _():
    b,f,v,c=vcu(34);v.vis=None;A=Act(v,y=.8).K(-1,'rest','smug').K(.15,'hips','laugh',lean=-.22,hp=-.25).go(lambda t,q:dict(hz=.045*abs(math.sin(t*16)),lean=q['lean']+.05*math.sin(t*16),mo=.8+.4*math.sin(t*16)))
    def ex(t,u):
        b['sea'](t);f(t,k=1)
        for i,(o,p) in enumerate(f.L):z=M_(t,.8,.2);o.location.z+=z*.55*abs(math.sin(t*13+p));o.rotation_euler.y+=z*.18*math.sin(t*13+p)
    return show(c,[A],((.6,-3.2,.8),(0,1.2,1.75),(.3,-3.9,.9),(0,1.2,1.95)),ex)
def mcu4(lens=48,mood='day',x=0,y=.9,fl=0,**k):
    b=beach(mood,light_h=0,**k);a=milo4(stick=1);speak(a,'kid');return b,a,camera(lens,1.1)
@shot(12)
def _():
    b,a,c=mcu4();A=Act(a,y=.9,yaw=.10).K(-1,'rest','dead4',talk=1,hp=-.14,gy=.8).go();return show(c,[A],((.25,-1.55,1.10),(0,.9,1.17),(.12,-1.20,1.10),(0,.9,1.19)),lambda t,u:b['sea'](t))
@shot(13)
def _():
    b=beach('day',light_h=0);c=camera(40);k=milo4();v=vane();K_=Act(k,x=-.62,y=1.0,yaw=1.15).K(-1,'rest','dead4',hp=-.20,gy=.6).go();A=Act(v,x=.62,y=1.0,yaw=-1.15).K(-1,'hips','angry',lean=.10).K(.15,'hips','smug',lean=.42,hp=.05,Lp=-.4,Rp=-.4).go();return show(c,[K_,A],((.0,-3.5,1.25),(.0,1,1.32),(0,-3.0,1.25),(.0,1,1.34)),lambda t,u:b['sea'](t))
@shot(14)
def _():
    b=beach('day',light_h=0,line=0);c=camera(36);v=vane();v_=v;c_=Line([(x,YL+.03*math.sin(x*1.7),0) for x in np.linspace(-9,-.62,90)]);d_=Line([(x,YL+.03*math.sin(x*1.7),0) for x in np.linspace(.75,9,90)]);mid=Line([(x,YL+.03*math.sin(x*1.7),0) for x in np.linspace(.75,-.62,40)])
    A=Act(v,x=.55,y=2.02,yaw=0).K(-1,'fists','smug',Rl=-.0,Ll=0).go(lambda t,q:dict(x=.75-.55*ss((t-.35)/.7),Ll=0,roll=0,Lk=0,twist=0));sm=mat('#dcbc84',.95,bump=.9,bs=5);patch=box((1.45,.42,.03),(.05,YL,.012),sm,bev=.012);G=[(ball(.02+.02*(i%3),(0,0,-9),mat('#e8cc96',.95),seg=8),i) for i in range(46)];r=random.Random(3);P=[(r.uniform(-1,-.2),r.uniform(-.5,.3),r.uniform(.5,1.6),r.random()) for _ in G]
    def ex(t,u):
        b['sea'](t*max(0,1-M_(t,1.0,.3)*.0));e=ss((t-.35)/.7);x=.75-1.37*e;patch.scale=(max(.001,e),1,1);patch.location.x=.75-.72*e;mid.set(1);mid.dk.hide_render=False
        n=mid.n;k=np.clip(np.arange(n)/(n-1),e*.999,1);
        P_=np.stack([np.interp(k*(n-1),np.arange(n),mid.P[:,j]) for j in range(3)],1);setv(mid.dk,np.vstack([P_+mid.S*mid.w+[0,0,.004],P_-mid.S*mid.w+[0,0,.004]]));[setv(o,tube_v(P_+mid.S*(q*mid.w*1.25),.030*r_*(k>e),8,up=(0,0,1))) for q,r_,o in mid.rg]
        for (o,i),(vx,vy,vz,p) in zip(G,P):q=t-.4-p*.55;o.location=(.75-1.37*ss(p*.55/.7)+vx*q*1.4,YL+vy*q,.05+vz*q*1.2-3.6*q*q) if 0<q<.6 else (0,0,-9)
    return show(c,[A],((-.5,-.35,1.05),(.05,2,.12),(-.35,.05,1.0),(-.05,2,.08)),ex)
# --------------------------------------------------------------- 15..19 the world stops, the sea leaves, the wave stands up
@shot(15)
def _():
    b=beach('day',light_h=1);c=camera(36);G_=[(gull(),p,y) for p,y in(((0,1.2,2.0),.7),((-1.5,4.2,2.7),.4),((1.6,5.5,3.3),1.0),((-.9,8,4.3),.8),((2.6,9,4.6),.5),((-3.6,10,4.9),.9))]
    def ex(t,u):
        k=t if t<.32 else .32
        b['sea'](k)
        for i,((g,f),p,y) in enumerate(G_):f(k+i*.23);g.location=V(p)+V((-.8*(.32-k)*3,0,0));g.rotation_euler=(0,.12,y+.4)
    return show(c,[],lambda t,u:((-1.0+1.7*ss(u),-1.7+.25*u,1.72),(0,1.5,2.0),0),ex)
def breaker(x=0,y=3.6,w=9,h=1.15):
    wv=Wave(y=y,w=w,h=h,curl=1.6,base='#0c6a8a',mid='#1fb0c0',top='#b8fff4',em=.25,nx=80,nz=40);wv.o.location.x=x;return wv
@shot(16)
def _():
    b=beach('day',light_h=0);c=camera(32);wv=breaker(y=4.6,w=12,h=1.9);dr=Drops(110,((-3,3),(.6,4.0),(.3,3.0)),(.012,.055));ts=.22
    def ex(t,u):k=min(t,ts);b['sea'](k);wv(k);dr(0 if t<ts else t,off=(0,-.5*(ts-k),0),k=.012)
    return show(c,[],lambda t,u:((-1.5+2.3*ss(u),-.9,1.05+.25*u),(0,3.6,1.35),0),ex)
def dry(b):b['sea'].wall and None
@shot(17)
def _():
    b=beach('day',light_h=1);fl=fleet(3,9,24,(5.6,8.5),s=1.15);c=camera(26);A=Act(vane(),x=1.05,y=.6,yaw=pi-.2).K(-1,'fists','shock').K(.5,'hugopen',Lp=.6,Rp=.6,lean=-.1).go();K_=Act(milo4(stick=1),x=-.85,y=.7,yaw=pi+.1).K(-1,'rest','dead4').go();r=random.Random(2);fs=[]
    for i in range(16):g=empty(None,(r.uniform(-4,4),r.uniform(3.2,10),-.24));ball(1,(0,0,0),mat(['#ff8a4a','#5ab4f0','#ffd23f'][i%3],.3,coat=1),g,seg=14,scale=(.20,.07,.12));meshobj([(.17,0,0),(.32,0,.10),(.32,0,-.10)],[(0,1,2)],mat(['#ff8a4a','#5ab4f0','#ffd23f'][i%3],.3),g,smooth=False);fs.append((g,r.uniform(0,6)))
    def ex(t,u):
        e=max(0,t-.15);d=2+20*e*e*.75+5*e;b['sea'](-t*2,dy=d,z=.3+.35*min(1,e*2));
        fl(t,k=1.6)
        for (o,p) in fl.L:q=ss((d+2-o.location.y+4)/6);o.location.z=.05*(1-q)-.30*q;o.rotation_euler.y=(o.rotation_euler.y)*(1-q)+q*.42*(1 if p>3.1 else -1)
        for g,p in fs:k=abs(math.sin(t*9+p));g.location.z=-.20+.30*k*(g.location.y<d);g.rotation_euler=(0,1.2*math.sin(t*9+p),p)
    return show(c,[A,K_],((.1,-4.6,1.9),(0,5,1.4),(.1,-4.2,2.2),(0,8,1.6)),ex)
@shot(18)
def _():
    b=beach('day',light_h=0,town=0,sea=0,line=0);c=camera(28);sm=shipmesh();L=[(-3.4,9,.55,.4),(3.4,9.5,-.62,-.5),(-.6,14,.45,.1),(5.8,14,-.5,.3),(-6.5,16,.6,-.3),(1.8,21,.5,.2),(-3.4,24,-.55,.1),(6,25,.5,0),(-9,27,-.5,0),(11,24,.4,.2)];S=[]
    for x,y,ry,rz in L:o=dup(sm,(x,y,-.25),rz,1.12);S.append((o,ry))
    m=[Act(marine(i),x=x,y=y,yaw=yw,z=-.30).K(-1,'up','shock').go(lambda t,q,i=i:dict(z=-.30+.12*abs(math.sin(t*9+i)))) for i,(x,y,yw) in enumerate([(-.95,5.0,.3),(.35,6.0,-.4),(1.35,5.2,-.2)])];pd=[cyl(r_,r_,.012,(x,y,-.295),mat('#8fd0e8',.03,em=.12),seg=30,bev=.002) for x,y,r_ in((-1.6,3.2,.7),(1.2,3.0,.5),(-.2,6.2,.9),(3.3,4.6,.8),(-3.4,5,.6))]
    def ex(t,u):
        for i,(o,ry) in enumerate(S):e=min(1,max(0,t-.05*i)/.45);o.rotation_euler.y=ry*(e*e*(1+.25*math.sin(min(1,e)*pi))) 
    return show(c,m,((.3,1.0,.9),(0,8,1.9),(.1,1.4,.9),(0,8,2.0)),ex)
@shot(19)
def _():
    b=beach('green',sea=0);c=camera(22);wv=Wave(y=46,w=170,h=52,curl=.8);sm=shipmesh();[dup(sm,(x,y,-.25),rz,1.0) for x,y,rz in((-6,15,.3),(3,13,-.4),(8,20,.2),(-1.5,22,.1),(-11,24,.3),(12,29,0))]
    A=Act(vane(),x=.75,y=.4,yaw=pi).K(-1,'rest','shock').K(1.0,'limp',lean=-.18,hp=-.35).go();K_=Act(milo4(stick=1),x=-.75,y=.5,yaw=pi).K(-1,'rest','dead4').K(.8,hp=-.25).go()
    def ex(t,u):e=ss(t/(dur()*.92));h=3+50*e**1.25;wv(t*1.6,h=h,curl=.15+.75*e)
    return show(c,[A,K_],lambda t,u:((.2+.03*shake(t,.4,1,.6)[0] if 0 else .2,-4.6-1.2*ss(u),1.05),(0,8,1.7+4.6*ss(u*1.05)),0),ex)
@shot(20)
def _():
    b=beach('green',sea=0,light_h=0,town=1);lh=lighthouse(-2.2,7,1.0);c=camera(20);wv=Wave(y=34,w=130,h=54,curl=1.0);cl=[cloud(x,y,z,s,'#e8fff4',seed=i,em=.35) for i,(x,y,z,s) in enumerate([(-8,27,22,2.6),(7,26,27,3.0),(-3,25,33,2.4),(13,28,18,2.4)])]
    def ex(t,u):wv(t*1.3)
    return show(c,[],lambda t,u:((1.4,-3.8,.6),(-.6,7,3.2+13.5*ss(u*1.02)),.03),ex)
@shot(21)
def _():
    W=world('#021f22','#0f6a62',.6);wv=Wave(y=20,w=90,h=40,curl=.7,em=.42);c=camera(30);light('SUN',(0,0,0),1.5,'#7dffd8',.1,look=(0,-.9,-.5));sn=ball(1,(0,0,0),glow('#fff4b0',2.0),seg=40);nov(sn);sm=bpy.data.materials.new('sun');sm.use_nodes=True;sn.data.materials[0]=sm;I=sm.node_tree.nodes['Principled BSDF'].inputs;I['Base Color'].default_value=(0,0,0,1);I['Specular IOR Level'].default_value=0;I['Emission Strength'].default_value=2.0;hs_=[softdisc('#ffe890',1.6,.9,None,1.5),softdisc('#6affa8',1.6,.95,None,1.4)];ry=[nov(meshobj([(-.10,0,0),(.10,0,0),(.9,0,-14),(-.9,0,-14)],[(0,1,2,3)],mat('#a8ffd0',1,em=.8,alpha=.09),smooth=False)) for _ in range(9)]
    def ex(t,u):
        wv(t);k=M_(t,.15,.5);sn.location=(0,6.5,12.4);q=1.9*(1+.03*math.sin(t*9));sn.scale=(q,.05,q);I['Emission Color'].default_value=(*[a+(b_-a)*k for a,b_ in zip(lin('#fff4b0'),lin('#a8ffb8'))],1)
        for h,z in zip(hs_,(max(.01,9*(1-k)),9.5*k+.01)):h.location=(0,6.9,12.4);h.scale=(z,1,z)
        for i,o in enumerate(ry):o.location=(0,6.3,12.4);o.rotation_euler=(0,(i-4)*.26+.05*math.sin(t*2+i),0);o.scale=(k+.001,1,k+.001)
    return show(c,[],((0,-9,4),(0,9,12.5),(0,-7,4),(0,9,13.2)),ex)
@shot(22)
def _():
    b=beach('green',town=0,light_h=0);c=camera(27);wv=Wave(y=20,w=90,h=38,curl=.95);e=Eye(4.3);A=Act(vane(),x=.55,y=.2,yaw=pi).K(-1,'fists','shock').K(1.3,'limp',lean=-.20,hp=-.3).go();dr=Drops(50,((-3,3),(.8,6),(.4,6)))
    to=w('opened')-.15
    def ex(t,u):b['sea'](t*.5);wv(t*.5);o=ss((t-to)/.42);e(wv.spot(.5,.175,t=t*.5,out=7.5),.02+.98*o,gx=.0+.45*M_(t,to+.85,.12)*0,gz=-.9*M_(t,to+.9,.10),face=(0,-4,2));dr(t)
    return show(c,[A],lambda t,u:((.0,-5.2+.9*u,.72),(0,6,4.6),.02),ex)
@shot(23)
def _():
    b,f,v,c=vcu(44,'green',fl=0,back=1,gs=.9);A=Act(v,y=-.6,yaw=pi).K(-1,'cheeks' if 0 else 'fists','shock',talk=1,hp=-.22,gy=1).go(lambda t,q:dict(hx=.012*math.sin(t*55)));l=light('AREA',(1.4,2.4,2.6),70,'#d0fff0',1.5,look=(0,-.6,1.7))
    return show(c,[A],((.25,2.45,1.42),(0,-.6,1.78),(.15,2.1,1.42),(0,-.6,1.82)),lambda t,u:b['sea'](t))
@shot(24)
def _():
    b,a,c=mcu4(44,'green',town=0);wv=Wave(y=22,w=90,h=36);e=Eye(1.75);A=Act(a,x=.0,y=.9,yaw=.05).K(-1,'rest','dead4',talk=1,hp=-.05).K(w('touch') if 0 else .9,hy=.12).go();l=light('AREA',(-1.5,-1.9,2.2),70,'#fff0d8',1.4,look=(0,.9,1.1))
    def ex(t,u):b['sea'](t*.5);wv(t*.5);e(wv.spot(.4835,.105,t=t*.5,out=3),1 if not .95<t<1.10 else .06,gx=.55,gz=-.55,face=(0,0,1))
    return show(c,[A],((.45,-1.75,1.02),(-.12,.9,1.26),(.35,-1.40,1.02),(-.10,.9,1.28)),ex)
@shot(25)
def _():
    b=beach('green',town=0,light_h=0,sea=0,line=0,back=0);c=camera(40);g=sword();v=vane();A=Act(v,x=.35,y=1.6).K(-1,'fists','shock').go(lambda t,q:dict(hx=.01*math.sin(t*50)));pf=[(ball(.03,(0,0,-9),mat('#e8cc96',.95),seg=8),i) for i in range(24)]
    def ex(t,u):
        th=.42;e=min(1,t/th);g.location=(-.42,1.25,2.2*(1-e*e)+.62 if e<1 else .60);g.rotation_euler=(pi+(.0 if e<1 else .10*math.exp(-5*(t-th))*math.sin((t-th)*38)),.12,.2)
        for o,i in pf:q=t-th;a=i*.9;o.location=(-.42+math.cos(a)*q*(1+.3*(i%3)),1.25+math.sin(a)*q,.02+(1.5+.3*(i%4))*q-5*q*q) if 0<q<.7 else(0,0,-9)
    return show(c,[A],((-.1,-1.6,.55),(-.02,1.3,.58),(-.05,-1.3,.52),(-.02,1.3,.55)),ex)
@shot(26)
def _():
    b=beach('green',town=0,light_h=0,back=0);c=camera(36);wv=Wave(y=22,w=90,h=36);wv(.3);a=milo4();s_=stickof(empty());s_.parent.location=(0,0,0);q_=s_.parent;q_.location=(-.30,.42,.06);q_.rotation_euler=(0,0,.5);tg=.42;h=stickof(a.arms[1][3]);A=Act(a,x=.12,y=.85,yaw=-.05).K(-1,'rest','dead4').K(.05,lean=.95,Rp=.30,Rk=.75,Lk=.75,Rl=.55,Ll=.55,hz=-.10,hp=-.5).K(tg+.05,'rest','open',lean=0,Rp=.35,Ro=.15,Rk=0,Lk=0,Rl=0,Ll=0,hz=0,hp=0).go()
    def ex(t,u):
        for g,k in((q_,t>tg),(h,t<=tg)):
            for o in g.children_recursive:o.hide_render=k
        b['sea'](t*.5)
    return show(c,[A],((-.35,-2.5,.75),(0,.8,.78),(-.2,-2.2,.8),(0,.8,.95)),ex)
@shot(27)
def _():
    b=beach('green',town=0,light_h=0,back=0);wv=Wave(y=22,w=90,h=36);c=camera(62);a=milo4();A=Act(a,y=.9).K(-1,'rest','open',hp=.16).K(.25,hp=0).go();dr=Drops(40,((-1.2,1.2),(-.6,1.6),(.6,2.2)),(.008,.026));dr.L=[(o,V((p.x+(.75 if p.x>=0 else -.75)*(abs(p.x)<.45),max(p.y,.35),p.z)),r_,h_) for o,p,r_,h_ in dr.L];l=light('POINT',(0,-.25,1.25),0,'#7dffee',.2);TH=46.05-F[27];au=[(softdisc('#3dffe0',1.5,.95,None,1.1),.2,1.35,.16),(softdisc('#c8fff6',1.6,.9,None,1.9),.2,.85,.10)]
    def ex(t,u):
        k=M_(t,w('color')-.1,.35);h=max(0,t-TH);z=1.0*math.exp(-h*4.5) if h>0 else 0;wob=.06*math.sin(h*17.8) if h>0 else 0;a.pw=(.55*k if h<=0 else .95+wob)+.75*z*min(1,h/.05);l.data.energy=5*k+(9+26*z if h>0 else 0);b['sea'](t*.4+1.2*h);wv(t*.4+2.0*h);dr(t,off=(0,0,.06*t+1.9*h*min(1,h/.15)),k=.02)
        for q,(o,s0,s1,d_) in enumerate(au):g=ss(h/d_);o.hide_render=h<=0;v=s0+(s1-s0)*g+wob*.5;o.location=(0,1.9+.1*q,1.22);o.scale=(v,1,v*1.12)
    return show(c,[A],((.10,-2.1,1.28),(0,.9,1.30),(.03,-1.15,1.28),(0,.9,1.30)),ex)
@shot(28)
def _():
    b=beach('green',town=0,light_h=0);c=camera(25);wv=Wave(y=17,w=90,h=36);e=Eye(2.6);a=milo4(stick=1);a.pw=1;A=Act(a,x=-.35,yaw=pi).K(-1,'rest','open',run=.55,swing=.4).go(lambda t,q:dict(y=.1+.85*t,ph=t*1.15));B=Act(vane(),x=.95,y=.9,yaw=-2.0).K(-1,'straps','shock',hz=-.32,Ll=1.35,Rl=1.35,Lk=1.5,Rk=1.5,lean=.05,hp=-.2).go(lambda t,q:dict(hx=.01*math.sin(t*48)));dr=Drops(70,((-3,3),(.6,6),(.3,4.5)))
    def ex(t,u):b['sea'](t*.4);wv(t*.5);e(wv.spot(.5,.12,t=t*.5,out=5),1,gz=-.8,face=(0,-2,1));dr(t);b['line'].set(1,1)
    return show(c,[A,B],((.25,-3.8,.85),(0,6,3.6),(.15,-3.1,.85),(0,6,3.9)),ex)
# --------------------------------------------------------------- 29.. the new line
def circle(cx,cy,r,n=160,a0=-pi/2):return [(cx+r*math.cos(a0+a)*(1+.02*math.sin(a*5)),cy+r*math.sin(a0+a)*(1+.02*math.sin(a*5)),0) for a in np.linspace(0,2*pi,n)]
@shot(29)
def _():
    b=beach('green',town=0,light_h=0,sea=0,line=0);c=camera(30);l1=Line(circle(0,0,1.55),w=.085);a=milo4(stick=1);a.pw=1;a.stick.rotation_euler=(pi/2+.75,0,0);B=Act(vane(),x=0,y=0,yaw=-.5).K(-1,'straps','shock',hp=-.3).go(lambda t,q:dict(hx=.01*math.sin(t*48),yaw=-pi/2+2*pi*ss(t/(dur()*.80))+pi/2));A=Act(a).K(-1,'rest','open',Rp=.7,lean=.25,run=.6,swing=.2).go(lambda t,q:(lambda an:dict(x=2.02*math.cos(an),y=2.02*math.sin(an),yaw=an+pi,ph=t*2.6))(-pi/2+.15+2*pi*ss(t/(dur()*.80))))
    lt=light('POINT',(0,0,.6),45,'#7dffee',.5)
    return show(c,[A,B],lambda t,u:((0,-2.2-.6*u,8.6+.9*u),(0,.1,.4),.25*u),lambda t,u:l1.set(ss(t/(dur()*.80)),1))
@shot(30)
def _():
    b=beach('green',sea=0,light_h=1);c=camera(21);wv=Wave(y=26,w=120,h=44,curl=1);a=milo4(stick=1);a.pw=1;A=Act(a,x=0,y=.4,yaw=pi).K(-1,'rest','open',Rp=.4).K(.25,'point',Rp=2.7,Ro=.1).K(.95,Rp=.9).go();dr=Drops(90,((-5,5),(-1,9),(.5,9)),(.02,.09))
    def ex(t,u):e=max(0,t-.45)/1.2;q=min(1.0,e*e*1.2);wv.y=26-15*q;wv(t*2.2,h=44*(1-.50*q),curl=1+1.5*q);dr(t,off=(0,0,-5*q),k=.05)
    return show(c,[A],lambda t,u:((.05*math.sin(t*60)*u,-4.8,.9+.03*math.sin(t*47)*u),(0,6,5.2-1.2*ss((t-.7)/.9)),0),ex)
def ringwall(r0,h,mt,n=120,out=1):
    a=np.linspace(0,2*pi,n);return meshobj([(r0*math.cos(q),r0*math.sin(q),z) for z in(-.3,h) for q in a],gridfaces(2,n,closed=False,cap=False),mt)
@shot(31)
def _():
    b=beach('day',back=1);c=camera(27);L=[a.K(.35,'up','joy').go(lambda t,q,i=i:dict(z=.16*abs(math.sin(t*8+i))*M_(t,.35))) for i,a in enumerate(folks(7,-2.6,.88,-1.2,pi,'shock','limp'))];A=Act(milo4(stick=1),x=0,y=.75,yaw=pi).K(-1,'rest','cool').go();rb=[nov(tube([(17*math.cos(a),0,17*math.sin(a)) for a in np.linspace(0,pi,40)],.36,8,mat(cc,1,em=.7,alpha=.55))) for cc in()];dr=Drops(60,((-4,4),(-3,2),(.2,4)),(.01,.035))
    return show(c,L+[A],((-1.6,-6.2,2.6),(0,0,1.0),(-.4,-5.9,2.1),(0,0,1.15)) if 0 else((.4,4.3,1.5),(0,-1.5,1.35),(.1,3.7,1.35),(0,-1.5,1.4)),lambda t,u:(b['sea'](t),dr(t,off=(0,0,-1.8*t),on=t<1.4)))
class Hole:
    """open sea with a round dry hole in it"""
    def __init__(s,r=1.75,h=1.5,mood=None):
        s.r,s.h=r,h;s.na,s.nr=150,90;R_=r+(np.linspace(0,1,s.nr)**2.6)*110;s.A,s.R=np.meshgrid(np.linspace(0,2*pi,s.na),R_);s.sea=Sea(wall=0,y0=0);m=s.sea.o.active_material;m.node_tree.nodes;s.sea.o.hide_render=True;s.o=meshobj(np.zeros((s.na*s.nr,3)),gridfaces(s.nr,s.na,closed=False,cap=False),m)
        wm=mat('#3fe0cc',.05,em=.30,alpha=.80,coat=.6);nz_bump(wm,2.2,.5,.10,(1,1,.35));s.wm=wm;s.wl=ringwall(r,h,wm);s.wl2=ringwall(r+.55,h,mat('#0f6a9a',.2,em=.18));s.fo=meshobj(np.zeros((s.na*8,3)),gridfaces(s.na,8),mat('#ffffff',.9,em=.4));cyl(r+.5,r+.5,.06,(0,0,-.06),sandmat(),seg=60,bev=.001);s.a=np.linspace(0,2*pi,s.na)
        cr=[n for n in m.node_tree.nodes if n.bl_idname=='ShaderNodeSeparateXYZ'][0];N=m.node_tree.nodes;L=m.node_tree.links;ln=N.new('ShaderNodeVectorMath');ln.operation='LENGTH';tc=[n for n in N if n.bl_idname=='ShaderNodeTexCoord'][0];L.new(tc.outputs['Object'],ln.inputs[0])
        for lk in list(L):
            if lk.from_node==cr:to=lk.to_socket;L.remove(lk);L.new(ln.outputs['Value'],to)
    def __call__(s,t,h=None):
        h=s.h if h is None else h;X,Y=s.R*np.cos(s.A),s.R*np.sin(s.A);Z=h+(.05*np.sin(X*1.3+t*1.7)+.05*np.sin(Y*1.1-t*2+X*.4)+.10*np.sin(Y*.34-t*1.2+.12*X)*np.minimum(1,s.R/9));setv(s.o,np.stack([X,Y,Z],-1).reshape(-1,3));s.sea.fn.inputs['W'].default_value=t*.55;s.sea.bn.inputs['W'].default_value=t*.8
        P_=np.stack([X[0],Y[0],Z[0]+.01],1);setv(s.fo,tube_v(P_,.07+.03*np.sin(s.a*21+t*3),8,up=(0,0,1)))
        for o in(s.wl,s.wl2):v=np.vstack([np.stack([np.cos(np.linspace(0,2*pi,120))*(s.r if o==s.wl else s.r+.55),np.sin(np.linspace(0,2*pi,120))*(s.r if o==s.wl else s.r+.55),np.full(120,-.3)],1),np.stack([np.cos(np.linspace(0,2*pi,120))*(s.r if o==s.wl else s.r+.55),np.sin(np.linspace(0,2*pi,120))*(s.r if o==s.wl else s.r+.55),np.interp(np.linspace(0,2*pi,120),s.a,Z[0])-(0 if o==s.wl else .25)],1)]);setv(o,v)
def hday():
    beach('day',town=0,light_h=0,line=0,sea=0,palms=0,sand=0)
@shot(32)
def _():
    hday();H_=Hole(1.7,2.55);l1=Line(circle(0,0,1.50),w=.06);v=vane();hatless=0;A=Act(v,y=.35,yaw=0).K(-1,'straps','peace').K(.45,'limp','shock',hp=0,gx=-1).K(.85,gx=1,hy=.35).go();c=camera(18);light('AREA',(0,-1.2,2.3),7,'#d8fff8',1.0,look=(0,0,1.2));l1.set(1,1)
    return show(c,[A],((.35,-1.48,.95),(0,.2,1.45),(.15,-1.52,1.05),(0,.2,1.52)),lambda t,u:H_(t))
@shot(33)
def _():
    hday();H_=Hole(1.7,1.4);l1=Line(circle(0,0,1.50),w=.06);A=Act(vane()).K(-1,'limp','shock').K(.9,'up',hp=-.6,gy=1).go();c=camera(27);G_=[gull() for _ in range(2)]
    def ex(t,u):
        H_(t);l1.set(1,1)
        for i,(g,f) in enumerate(G_):f(t+i);g.location=(-3+2.4*t+i*2.6,1.2+i,7.5+i);g.rotation_euler=(0,0,1.57)
    return show(c,[A],lambda t,u:((0,-3.4-9*ss(u*1.05),3.6+17*ss(u*1.05)),(0,.6+1.5*u,.9),.0),ex)
@shot(34)
def _():
    hday();H_=Hole(1.7,1.55);v=vane();wg=mat('#f0eef6',.7,bump=.4,bs=18);[box((.34-.06*i,.10,.20),(0,-v.D/2-.01,-.19-.13*i),wg,v.hc,bev=.05) for i in range(4)];A=Act(v,x=.0,y=.55,yaw=-.5).K(-1,'rest','tired',hp=-.30,hy=-.2).K(.7,'up','tearsmile',Lp=1.9,Rp=1.9,Lo=.1,Ro=.1).go();bt=empty();wd=mat('#c8553a',.6,bump=.4,bs=6);n=16;st_=np.linspace(0,1,n);yy=-1.15+2.3*st_;ww=.55*np.sin(pi*np.clip(st_*.86+.10,0,1))**.6;V_=[(ww[i]*np.sign(a)*abs(a)**.6,yy[i],.42*abs(a)**2-.10+.18*(2*st_[i]-1)**2) for i in range(n) for a in np.linspace(-1,1,9)];h_=meshobj(V_,gridfaces(n,9,closed=False,cap=False),wd,bt);[tube([(q*ww[i],yy[i],.32+.18*(2*st_[i]-1)**2) for i in range(n)],.035,8,D('#fff6dc'),bt) for q in(-1,1)];box((.8,.24,.05),(0,.25,.18),D('#d8a060'),bt,bev=.02)
    a=milo4();a.root.parent=bt;K_=Act(a,x=0,y=.28,z=-.30,yaw=1.35).K(-1,'rest','cool',Ll=1.45,Rl=1.45,Lk=1.2,Rk=1.2,hp=.25,Rp=.8).K(.35,Rp=1.15,Re=.1,Ro=-.1,lean=.25).go();gl=mat('#ffe45a',.08,em=.35,alpha=.92);cp=empty(a.arms[1][3],(0,-.05,-.34));cp.rotation_euler=(1.2,0,0);cyl(.075,.095,.22,(0,0,-.08),gl,cp);cyl(.012,.012,.34,(.03,0,-.02),D('#ff4d5a'),cp);c=camera(28)
    def ex(t,u):H_(t);bt.location=(-2.45,.25,1.55+.04*math.sin(t*2));bt.rotation_euler=(.03*math.sin(t*1.7),.05*math.sin(t*1.3),.15)
    return show(c,[A,K_],((-.9,-5.4,3.9),(-1.15,.4,1.75),(-1.0,-4.8,3.6),(-1.15,.4,1.80)),ex)
# --------------------------------------------------------------- 35.. what the line is for
@shot(35)
def _():
    b=beach('dusk',town=0,light_h=0);lighthouse(-4.2,13);c=camera(28);A=Act(milo4(stick=1),x=.0,y=1.35,yaw=pi).K(-1,'rest','cool').go()
    def ex(t,u):b['sea'](t*.7)
    return show(c,[A],((1.0,-3.6,1.0),(-.5,6,1.9),(.2,-3.0,1.0),(-.5,6,1.9)),ex)
@shot(36)
def _():
    b=beach('dusk',town=0,light_h=0,palms=0);c=camera(52,1.0);a=milo4();A=Act(a,x=0,y=1.2,yaw=1.2).K(-1,'rest','cool').K(.25,hy=-.55,gx=-.4).K(.6,'smile',hy=-.7,ms=.7).go();return show(c,[A],((.4,-1.3,1.16),(0,1.2,1.22),(.35,-1.0,1.16),(0,1.2,1.23)),lambda t,u:b['sea'](t*.7))
@shot(37)
def _():
    b=beach('night',town=0,light_h=0,palms=0);c=camera(24);A=Act(milo4(stick=1),x=-.0,y=1.05,yaw=pi).K(-1,'rest','cool').K(1.0,hp=-.35).go();h=her(2.5);H_=softdisc('#3fffe0',1.0,.8,None,1.2);l=light('POINT',(0,7,3),300,'#6affe8',2);dr=Drops(60,((-5,5),(4,9),(0,6)),(.02,.09))
    def ex(t,u):
        e=ss((t-.35)/1.5);z=-4.8+7.6*e;b['sea'](t*.8);h['g'].location=(0,11.5,z);h['g'].rotation_euler=(.10*(1-e),0,.02*math.sin(t*2));H_.location=(0,14,z);H_.scale=(11,1,9);b['line'].set(1,min(1,e*2));dr(t,off=(0,0,-2.5+3*e-2*max(0,t-1)),on=t>.5)
    return show(c,[A],((.5,-3.9,.95),(0,6,2.4),(.25,-3.6,.85),(0,6,3.1)),ex)
@shot(38)
def _():
    b=beach('night',town=0,light_h=0,palms=0);c=camera(30);a=milo4();speak(a,'kid');A=Act(a,x=-.86,y=1.25,yaw=1.15).K(-1,'rest','cool',talk=1,hy=.25).K(.12,'point','peace' if 0 else 'smile',talk=1,Rp=1.55,Lp=1.55,Lo=0,Le=.1,Ro=-.05,Re=.1).go(lambda t,q:dict(Ro=-.05+.16*math.sin(t*7),Lp=1.55+.18*math.sin(t*7)));h=her(1.12);HB=hearts(7,'#7dffe0',.09);light('AREA',(-1.2,-1.6,2.6),90,'#ffe0b8',1.6,look=(.2,2,1.1));light('POINT',(1.0,2.6,2.8),60,'#6affe8',.6);ld=[]
    def ex(t,u):b['sea'](t*.8);h['g'].location=(1.02,3.95,1.12+.05*math.sin(t*2.2));h['g'].rotation_euler=(-.05+.05*math.sin(t*2.2),.10*math.sin(t*3.2),-.16);h['j'].rotation_euler=(.06,0,0);b['line'].set(1,1);HB(t,(.9,1.9,2.2),c,on=t>.45,sp=1.0,rise=1.2)
    return show(c,[A],((.0,-4.1,1.35),(.12,2,1.40),(.0,-3.3,1.30),(.08,2,1.40)),ex)
