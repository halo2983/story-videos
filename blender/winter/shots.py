from kit10 import *
SHOTS.clear()
def milk(y=-1.6,z=2.2,x=-1.4,e=26,c='#ffd8b0',look=(0,0,1.1)):return keyl(x,y,z,e,c,1.1,look)
def voice(who):
    sp=speak(type('q',(),{})(),who).vis;return lambda t:sum(sp(t+k)[0]*w_ for k,w_ in((-.06,.2),(-.03,.25),(0,.3),(.03,.25)))*1.1
def area(p,e,c,s,look):return light('AREA',p,e,c,s,look=look)
def tri(t,T,d=.11):
    """1 at every hit in T, quick before, slower after"""
    v=0
    for a in T:v=max(v,seg(t,a-d,a)**2 if t<a else math.exp(-(t-a)*9))
    return v
DN=(0,.35,-.94)
def lids(t,L):return max([pulse(t,a,a+.18) for a in L]+[0])
@shot(0)
def _():
    S=yard('night',au=.8,moon=0,town=0,nb=1);c=camera(20.5,0);W=Winter(arms=(1,1));SN=Snow(1700,((-6,6),(-10,6),(0,13)),3);KN=[1.42,1.68,1.94];area((-7,-8,9),1500,'#8ac8ff',4,(0,4,12));fall=[Splash(70,10+i,(.05,.20),'#ffffff') for i in range(2)]
    def ex(t,u):
        S.t(t);k=tri(t,KN);q=ss(t/1.15);W((-3.0,13.6,0),0,t,lean=.30+.05*q,hx=.10,hr=.06*math.sin(t*1.2),look=(-.05,-1),lid=.05,ba=.55,L=((-6.6,2.5,4.0+.1*math.sin(t*2)),(0,-.5,-.85),(.6,0,-.7),.25),R_=(L3((3.4,-4.2,9.0),(-.62,-3.85+1.12*k,4.45-.22*k),q),(-.12,.62,-.77),(0,-.77,-.62),(1.0,.22)))
        SN(t);[f(t-a-.02,(x,-.3,3.4),.8,.8,9,.6,(0,-1,0)) for f,a,x in zip(fall,(KN[0],KN[2]),(-1.4,1.3))]
        for l,_e in zip([o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT'][:2],(1,1)):l.data.energy=26*(1-.6*k)
        FX['pts']={'k':(.3,-.5,1.3)};FX['kn']=KN
    return show(c,[],lambda t,u:(L3((-1.5,-12.6,1.0),(-.9,-10.9,1.15),ss(u))+hh(t)+sum((shake(t,a,.05,8) for a in KN),V((0,0,0))),L3((-.3,0,7.4),(-.55,0,6.7),ss(u)),-.02),ex)
@shot(1)
def _():
    S=yard('night',house=0,town=0,au=1.1,moon=0);c=camera(45,0);W=Winter();SN=Snow(1500,((-6,6),(-14,8),(-1,12)),5);r=random.Random(5);H=[]
    for i,(x,y,k) in enumerate(((-9,20,1),(8.5,22,3),(-1.5,25,2),(-14,29,4),(15,29,5),(6,34,0),(-6.5,35,3),(1.5,41,1))):o=dup(cottage(k),(x,y,float(townhf(x,y))-.1),-x*.02);H.append(o);z=float(townhf(x-2,y-3));nov(ball(.16,(x-2.6,y-3,z+2.4),glow('#ffc060',9),None,seg=10))
    KN=[.55,.85,1.15]
    def ex(t,u):k=tri(t,KN);S.t(t+3);W((2.2-.5*(1-ss(t/.5)),51,15.4),.0,t+2,lean=.42,hx=.05,look=(-.1,-1),lid=0,ba=.5,R_=((3.0,38.0+1.6*k,18.4-.4*k),(-.1,.5,-.86),(0,-.86,-.5),(1,.2)),L=((-4.5,44,17.5),(0,-.4,-.9),(1,0,0),.4));SN(t)
    return show(c,[],lambda t,u:(V((-1.5+.8*u,-10,.6+1.6*u))+hh(t),(.7,40,19.0),0),ex)
@shot(2)
def _():
    S=yard('night',house=0,town=0,au=.8,moon=0);c=camera(22,0);W=Winter();SN=Snow(1700,((-8,12),(-10,6),(0,12)),7);X=[-9.5,-2.2,5.2,12.6];H=[dup(cottage(k),(x,2.5,float(townhf(x,2.5))-.02),0) for x,k in zip(X,(1,3,2,4))];on=[o.data for o in H];of=[cottage(k,0).data for k in(1,3,2,4)];L=[light('POINT',(x,1.0,1.6),40,'#ffb45a',.5) for x in X];T_=[-1,.42,1.10,9];area((-3,-9,12),1500,'#8ac8ff',5,(3,10,12))
    def ex(t,u):
        S.t(t);x=-4.2+8.6*ss(t/1.5);k=tri(t,[.42,1.10]);i=1 if t<.75 else 2;W((x-2.6,16.0,0),.0,t*1.6,lean=.34+.03*math.sin(t*8),hy=.10,look=(.1,-1),lid=.05,ba=.5,R_=((X[i]-.72+(1-ss((t-(0 if i==1 else .75))/.25))*1.5,-.9+.65*k,4.25+1.6*(1-ss((t-(0 if i==1 else .75))/.25))),(-.1,.55,-.8),(0,-.8,-.55),(1,.2)),L=((x-7.5,7,4.0),(0,-.5,-.85),(.6,0,-.7),.3));SN(t)
        for o,a,b,l,tt in zip(H,on,of,L,T_):off=t>tt+.05;o.data=b if off else a;l.data.energy=0 if off else 40
    return show(c,[],lambda t,u:(V((-2.6+5.4*ss(u),-12.5,1.2))+hh(t)+shake(t,.42,.05,7)+shake(t,1.10,.05,7),(-1.0+5.2*ss(u),2,6.6),0),ex)
@shot(3)
def _():
    world('#5a4a48','#6a4a38',.5);grade(hd=0,bloom=.12,ev=.95,sat=1.05,warm=1.1);c=camera(44,2.0);b=baker8();wl=plankmat('#b88858','#7a5030',w=.30,axis=2);dk=plankmat('#6a4024','#3a2010',w=.5,axis=1);box((6,.1,4),(0,.75,1.5),wl,None,bev=0);box((5,.62,.09),(0,-.20,1.02),dk,None,bev=.02);box((5,.10,.75),(0,-.46,.66),dk,None,bev=.02);box((5,.55,.08),(0,.45,2.18),dk,None,bev=.02)
    cr=pbr('crust','#b8682a',.55,Subsurface_Weight=.1,Coat_Weight=.15);N=cr.node_tree.nodes;L=cr.node_tree.links;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=5;n.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],n.inputs['Vector']);cc=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],cc.inputs[0]);cc.color_ramp.elements[0].position=.35;cc.color_ramp.elements[0].color=(*lin('#8a4418'),1);cc.color_ramp.elements[1].position=.65;cc.color_ramp.elements[1].color=(*lin('#e0a050'),1);L.new(cc.outputs[0],N['Principled BSDF'].inputs['Base Color']);fl=pbr('flour','#fff4e0',.9)
    def loaf(x,y,z,s=1,rot=0,par=None):
        g=empty(par,(x,y,z));g.rotation_euler=(0,0,rot);g.scale=(s,)*3;v=[];u=np.linspace(-1,1,22);t=np.linspace(0,2*np.pi,30,endpoint=False);R_=np.array([np.stack([np.full(30,a*.24),np.cos(t)*.125*(1-abs(a)**3.5)**.5,(.105+np.sin(t)*np.where(np.sin(t)>0,.125,.10))*(1-abs(a)**4*.5)*(1+.05*np.sin(a*20))],1) for a in u*.985]);uvloft(R_,cr,g)
        for i in range(3):o=ball(1,((i-1)*.13,-.03,.222-.012*abs(i-1)),fl,g,seg=16,scale=(.018,.075,.014));o.rotation_euler=(0,0,.5)
        return g
    r=random.Random(2)
    for i,x in enumerate((-1.35,-.82,.80,1.32)):loaf(x,-.22,1.07,1.0+.08*(i%2),r.uniform(-.15,.15))
    for i,x in enumerate((-1.1,-.58,.60,1.08)):loaf(x,-.20,1.30 if i in(0,3) else 1.29,.9,r.uniform(-.2,.2))
    for i,x in enumerate((-1.2,-.6,0,.6,1.2)):loaf(x,.42,2.22,1.0,r.uniform(-.2,.2))
    bg=loaf(0,.0,0,1.0);bg.scale=(1.9,.75,.75);bg.parent=b.hc;bg.location=(.02,-b.D/2-.10,b.H*.27);bg.rotation_euler=(0,.10,.05);tg=box((.30,.015,.17),(.03,-b.D/2-.09,-b.H*.44),pbr('tag','#fff8e6',.6),b.hc,bev=.01,rot=(-.1,.08,0));text('2.50',.10,(0,-.012,0),pbr('tagt','#c8202c',.5),tg,ext=.001)
    milk(-2.2,2.6,-1.0,75,'#ffd8a8',look=(0,0,1.4));bl=light('POINT',(1.8,-1.4,2.2),0,'#6ac8ff',.5)
    A=Act(b,y=.02,z=.02,yaw=0).K(-1,'rest','flat',eyes='dot',gx=-.2,hp=0).K(.40,gx=1.0,bh=.5).K(.95,gx=-1.0).K(1.35,gx=0,bh=.0,eyes='shut').go()
    def ex(t,u):bl.data.energy=30*pulse(t,.2,1.5);b.root.location.x=.012*math.sin(t*46)*pulse(t,.35,1.2)
    return show(c,[A],lambda t,u:(V((-.10+.12*u,-3.3+.35*u,1.62))+hh(t,.6),(0,0,1.52),0,3.2-.3*u),ex)
@shot(4)
def _():
    sky10('night');c=camera(40,1.8);p=teacher8();wl=plankmat('#7a6a8a','#4a3e5a',w=.26,axis=2);tr=pbr('trimc','#4a2e1e',.6);w_,h_=1.25,1.15;z0=1.25
    box((3,.16,1.25),(0,0,.60),wl,None,bev=0);box((3,.16,2),(0,0,z0+h_+1.0),wl,None,bev=0);[box((2,.16,1.3),(q*(w_/2+1.0),0,z0+h_/2),wl,None,bev=0) for q in(-1,1)];[box((.13,.24,h_+.2),(q*(w_/2+.03),-.02,z0+h_/2),tr,None,bev=.02) for q in(-1,1)];box((w_+.3,.24,.13),(0,-.02,z0+h_+.03),tr,None,bev=.02);box((w_+.4,.36,.10),(0,-.06,z0-.04),tr,None,bev=.02);meshobj([(-2,1.6,0),(2,1.6,0),(2,1.6,3.5),(-2,1.6,3.5)],[(0,1,2,3)],glow('#ff9a48',.8),None,smooth=False);[box((.24,.06,h_+.1),(q*(w_/2-.10),.16,z0+h_/2),cloth8('#c84a5a','cotton'),None,bev=.02) for q in(-1,1)]
    v,n=snowslab(w_+.42,.40,.16,3,.03);meshobj(v+np.array((0,-.08,z0)),gridfaces(n,n,closed=False,cap=False),snowmat(),None);sg=sign8('WE\nMOVED',None,1.0,.62,1,.23);sg.location=(.05,-.20,z0-.34);sg.rotation_euler=(-.05,.06,0);light('POINT',(0,.75,2.3),30,'#ffc080',.2);milk(-2.0,2.4,-1.4,34,'#a8d0ff',look=(0,0,1.6));light('POINT',(1.0,-1.0,1.0),10,'#ffb060',.3);SN=Snow(700,((-1.6,1.6),(-2.6,-.3),(0,3.4)),4,.7);bl=light('AREA',(2.5,-1.8,3),0,'#6ac8ff',1,look=(0,0,1.5))
    A=Act(p,y=.42,z=0,yaw=0).K(-1,'rest','worry').K(.30,'rest','worry',gx=-.6).K(.75,'rest','shock',gx=.9,gy=.7,hy=.25).go(lambda t,q:dict(z=-.42+.72*back(seg(t,.10,.38),1.2)-1.1*ss((t-1.12)/.16)))
    def ex(t,u):SN(t);bl.data.energy=160*seg(t,.7,1.0);sg.rotation_euler=(-.05,.06+.05*math.sin(t*5),0)
    return show(c,[A],lambda t,u:(V((-.35+.2*u,-3.2+.2*u,1.55))+hh(t,.6),(0,0,1.50),0,3.3),ex)
def rexpose(a,z=0,**k):return a.K(-1,'rest','yell',Rp=1.55,Ro=.10,Re=.15,Rf=.05,Lp=.55,Lo=.9,Le=.9,Lf=.1,Ll=.55,Lk=.35,Rl=-.35,Rk=.25,lean=-.12,hp=-.08,z=z,**k)
@shot(5)
def _():
    S=yard('night',house=0,town=0,au=.9,moon=0);c=camera(31,2.4);p=rex8();iceblock(p,2.55,1.75,1.75);A=rexpose(Act(p,y=.25,yaw=.15),.12).go();dup(cottage(5),(-1.4,6.5,0),.12);dup(cottage(2),(7.5,9,.1),-.3);light('POINT',(-1.2,5.3,1.8),60,'#ffb45a',.4);SN=Snow(1100,((-3,3),(-3.4,7),(0,5)),5);area((-2.8,-2.6,3.4),110,'#d8ecff',1.6,(0,0,1.2));light('POINT',(1.6,1.5,1.6),60,'#5ab8ff',.3);lampsnow(2.7,2.2,0,80,-.4);pass
    return show(c,[A],lambda t,u:(L3((-1.7,-4.6,.75),(-.6,-4.9,.95),ss(u))+hh(t),(.10,0,1.30),.03*(1-u),4.6),lambda t,u:(S.t(t),SN(t)))
@shot(6)
def _():
    S=yard('night',house=0,town=0,au=.9,moon=0);c=camera(37,1.8);sg=sign8('BACK ON\nTHURSDAY',None,1.25,.62,1,.19);sg.location=(.42,-1.55,.66);sg.rotation_euler=(-.08,.07,-.10);cyl(.035,.035,.7,(.42,-1.50,0),woodmat(),None,seg=10);p=rex8();iceblock(p,2.55,1.75,1.75);A=rexpose(Act(p,y=.25,yaw=0),.12).K(.20,gx=-1).K(.62,gx=1,gy=-.3).K(.98,gx=.1,gy=-1).go();dup(cottage(5),(-1.4,6.5,0),.12);light('POINT',(-1.2,5.3,1.8),60,'#ffb45a',.4);SN=Snow(700,((-2,2),(-2.4,5),(0,4)),8);area((-2.2,-2.4,3.0),80,'#d8ecff',1.3,(0,0,1.5));light('POINT',(1.5,1.0,1.8),40,'#5ab8ff',.3);d=dog8(.55,1);d((.12,.20,2.72),.5,0,wag=0,sit=.9)
    def ex(t,u):S.t(t);SN(t);d((.15,.15,2.74),-.25,t,hr=.25*ss((t-.5)/.2),wag=1,sit=.9,ear=.2*pulse(t,.4,.8))
    return show(c,[A],lambda t,u:(V((.05,-5.0+.35*u,1.75))+hh(t,.6),(.06,0,1.66),0,4.3),ex)
def den(t0=0,pl=1,gx=-1.15,gy=2.75,yw=.42,n=760,h=1.05,door=1,cx=.85,cy=1.35):
    S=room10(door=door);g=granny();S.ch=armchair(gx,gy+.12,yw);N_=Needles(g);H=None
    if pl:H=Scarf(n,.62,.06,100,f=1.8,st=1.7,sw=.30);H(*pile(n,cx,cy,1.55,1.0,h,17))
    B=Act(g,x=gx,y=gy,yaw=yw,hz=-.02);S.g=g;S.N=N_;S.H=H;S.B=B;return S
KNIT=dict(**SITP,Lp=.75,Rp=.75,Le=1.25,Re=1.25,Lo=-.10,Ro=-.10)
def knitwork(t,q):k=math.sin(t*16.3);return dict(Le=1.25+.10*k,Re=1.25-.10*k,Lp=.75-.05*k,Rp=.75+.05*k)
@shot(7)
def _():
    S=den();c=camera(26,1.8);p=milo8();M_=Mug(1.0);tp=(.95,1.45,1.02)
    A=Act(p,x=tp[0],y=tp[1],z=tp[2]-.42,yaw=.15).K(-1,'rest','flat',Ll=1.45,Rl=1.45,Lk=.6,Rk=.8,Rp=.9,Re=1.5,Ro=-.05,Rf=.6,hy=.5).K(1.5,hy=.1,hp=.05).go();S.B.K(-1,'rest','calm',**KNIT,hp=.24).go(knitwork)
    def ex(t,u):S.t(t);S.N(t,end=(-.35,1.45,.75));M_(tuple(p.hands[1].g.matrix_world@V((0,-.03,-.10))),t)
    return show(c,[A,S.B],lambda t,u:(L3((-1.0,.55,1.12),(.45,-3.25,1.80),ss((t-.55)/1.55))+hh(t,.6),L3((-1.12,2.6,1.05),(.26,1.9,1.15),ss((t-.55)/1.4)),0,L3((2.1,0,0),(4.9,0,0),ss((t-.55)/1.5)).x),ex)
@shot(8)
def _():
    S=den(cx=.5,cy=1.2,gx=-.85);c=camera(31,1.6);p=speak(milo8(),'x');M_=Mug(1.0);milk(-1.4,2.2,1.5,16,'#ffd0a0',look=(.6,1.3,1.4))
    A=Act(p,x=.62,y=1.05,z=.62,yaw=-.05).K(-1,'rest','dead4' if 'dead4' in FACE else 'flat',Ll=1.45,Rl=1.45,Lk=.6,Rk=.8,Rp=.95,Re=1.55,Ro=-.05,Rf=.6,hy=-.55,gx=-.8).K(.95,hy=.05,gx=0,hp=.02).K(1.55,hr=.08,bh=.25).go();S.B.K(-1,'rest','calm',**KNIT,hp=.24).K(.85,hp=.05,hy=.45,gx=.8).K(1.45,hp=.24,hy=0,gx=0).go(knitwork)
    def ex(t,u):S.t(t);S.N(t,end=(-.3,1.45,.75));M_(tuple(p.hands[1].g.matrix_world@V((0,-.03,-.10))),t)
    return show(c,[A,S.B],lambda t,u:(V((.30+.05*u,-1.45+.2*u,1.55))+hh(t,.6),(.26,1.3,1.42),0,2.5-.2*u),ex)
KS=[2.02,2.30,2.58]
@shot(9)
def _():
    S=den(cx=-.9,cy=.9);c=camera(26,2.2);bl=light('AREA',(S.dx,4.9,.2),0,'#5ac0ff',1.0,look=(S.dx,2,.2));b2=light('POINT',(S.dx,4.35,.12),0,'#6ac8ff',.05);du=Splash(80,9,(.012,.05),'#c8a888');wn=S.win.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];p=milo8();M_=Mug(1);S.B.K(-1,'rest','calm',**KNIT,hp=.24).go(knitwork)
    A=Act(p,x=-.50,y=.85,z=.72,yaw=pi-.55).K(-1,'rest','flat',Ll=1.45,Rl=1.45,Lk=.6,Rk=.8,Rp=.95,Re=1.5,Rf=.6,hy=.0).go()
    def ex(t,u):
        k=tri(t,KS,.04);S.t(t);S.N(t,end=(-1.0,1.6,.6));S.door.rotation_euler=(0,0,-.045*k);S.door.location.y=4.62-.05*k;bl.data.energy=150*seg(t,1.2,2.0)*(1+k);b2.data.energy=26*seg(t,1.2,2.0)*(1+2*k);wn.default_value=.55*(1-.75*seg(t,.9,1.5));du(t-KS[0]-.02 if t<KS[2] else t-KS[2]-.02,(S.dx,4.2,3.25),1.0,.2,6,.7,(0,-.6,0));S.ck.rotation_euler=(0,.12*k,0);M_(tuple(p.hands[1].g.matrix_world@V((0,-.03,-.10)))+() if 1 else 0,t,jig=k)
        A.p.root.location.z+=.05*k;S.g.root.location.z+=.02*k;S.l.data.energy=110*(1-.45*k)
        FX['kn']=KS;FX['pts']={'k':(S.dx,4.4,1.1)}
    return show(c,[A,S.B],lambda t,u:(L3((-.10,-2.4,1.75),(.35,-1.0,1.65),ss(u))+hh(t,.6)+sum((shake(t,a,.035,8) for a in KS),V((0,0,0))),L3((-.1,2.5,1.35),(S.dx-.48,4.5,1.42),ss((t-.6)/1.3)),0,L3((3.6,0,0),(5.4,0,0),ss(t/1.6)).x),ex)
@shot(10)
def _():
    S=den(cx=1.5,cy=1.4);c=camera(44,1.6);speak(S.g,'G');milk(.6,2.0,-.2,15,'#ffe0b8',look=(-1.15,2.7,1.2));b=light('AREA',(1.2,4.2,1.0),60,'#5ac0ff',1.0,look=(-1.1,2.7,1.2));S.B.K(-1,'rest','flat',**KNIT,hp=.20,talk=1,ms=.1).K(1.15,hp=.16,hr=.05,talk=1).go(knitwork)
    return show(c,[S.B],lambda t,u:(V((-.35-.05*u,.10+.22*u,1.38))+hh(t,.5),(-1.10,2.6,1.13),0,2.45-.2*u),lambda t,u:(S.t(t),S.N(t,end=(-.4,1.55,.6))))
@shot(11)
def _():
    S=den(cx=-1.3,cy=.6,h=.7);c=camera(21,0);p=milo8();dx=S.dx;to=1.02;W=Winter(arms=(0,0),pines=0);[setattr(e_[5].data.materials[0].node_tree.nodes['Principled BSDF'].inputs[n_],'default_value',v_) for e_ in W.eye for n_,v_ in(('Coat Weight',0),('Roughness',1),('Specular IOR Level',0))];SN=Snow(1500,((-3,3),(-1,8),(0,3.2)),6);S.B.K(-1,'rest','calm',**KNIT,hp=.24).go(knitwork);bl=light('AREA',(dx,4.75,1.2),0,'#5ac8ff',1.1,look=(dx,1,.6));M_=Mug(1);DV=[0]
    A=Act(p,x=dx,y=1.4,yaw=pi).K(-1,'rest','flat',Rp=.8,Re=1.4,Rf=.6).K(.72,Lp=1.25,Le=.35,Lo=.1,Lf=.6,hp=-.05).K(1.10,Lp=.5,Le=.5,hp=-.12,lean=-.05).go(lambda t,q:dict(y=1.1+2.35*seg(t,0,.80)-.28*ss((t-to)/.3),x=dx-.12-.50*ss((t-to-.12)/.35),run=.55*(1-ss((t-.62)/.2)),ph=t*2.4))
    def ex(t,u):
        o=back(seg(t,to-.08,to+.30),.9);S.t(t);S.N(t,end=(-1.2,1.4,.5));S.door.rotation_euler=(0,0,-1.75*o);e=max(0,t-to);bl.data.energy=520*seg(t,to-.05,to+.12);k=ss(e/.35)
        W.root.scale=(2,)*3;W((dx+2.05,17.5-.7*ss((t-to)/1.0),-29.0+.05*math.sin(t*2)),0,t,lean=0,sway=.2,look=(-.1*math.sin(t*3),-.15),lid=.0+.95*lids(t,[1.62]),slid=.0,ba=.4,hr=.03*math.sin(t))
        v=(0,-9*k,-.5);SN(t,d=(0,-9*max(0,e-.05),-.8*t),vel=v if e>0 else (0,-.1,-.5),cen=(0,0,0));SN.o.hide_render=e<=.02;p.blow(t,(0,.14*k,.05*k),2.5);M_(tuple(p.hands[1].g.matrix_world@V((0,-.03,-.10))),t);S.f1.data.energy*=1-.55*k;S.l.data.energy=110*(1-.55*k)
        FX['pts']={'k':(dx,4.8,1.3)};FX['op']=to
    return show(c,[A,S.B],lambda t,u:(L3((.65,-.9,1.35),(1.25,.45,1.10),ss((t-.1)/1.7))+hh(t,.6)+shake(t,to,.06,4),L3((dx-.25,4,1.25),(dx-.10,4.6,1.36),ss(t/1.2)),.03*ss(t-1)),ex)
def porch(mood='night',fz=0,au=.7,w=1,open_=1,mug=1,keep=None,**k):
    S=yard(mood,au=au,big=1,**k);S.D=DoorOut();S.D(open_);S.W=Winter() if w else None;S.p=milo8();S.M=Mug(1.0) if mug else None;S.F=None
    if fz:
        S.F=Frozen(keep=keep);S.F(9);S.h.data=cottage(0,0,1,1).data
        for o in [o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT'][:2]:o.data.energy=0
    return S
def hold_(S,t,i=1,jig=0,steam=1):S.M(tuple(S.p.hands[i].g.matrix_world@V((0,-.03,-.10))),t,jig=jig,steam=steam)
MUGP=dict(Rp=.85,Re=1.45,Ro=.02,Rf=.6)
@shot(12)
def _():
    S=porch(moon=0,nb=0);c=camera(20,0);v=voice('W');SN=Snow(1800,((-5,5),(-12,-.4),(0,12)),4);A=Act(S.p,x=.35,y=-4.3,yaw=-.30).K(-1,'rest','flat',**MUGP,hp=-.35).K(1.4,hp=-.55,**MUGP).go();area((-8,-4,11),2600,'#9ad4ff',4,(0,-9,12));area((3.5,-1.5,2.0),60,'#ffb060',1.5,(0,-6,6))
    def ex(t,u):j=v(t);q=ss(t/2.2);S.t(t);S.W((0,-22.0+.5*q,0),pi,t,lean=.10+.34*q,jaw=j,hx=.05-.05*j,look=(-.05,-.9),lid=0,ba=.6,L=((-6.2,-12.5,4.6-1.2*q),(-.2,.45,-.85),(.8,.2,-.5),.30),R_=((6.2,-12.5,5.4-1.2*q),(.2,.45,-.85),(-.8,.2,-.5),.30));SN(t);hold_(S,t);S.p.blow(t,(.03*j,.05*j,.02),2)
    return show(c,[A],lambda t,u:(V((1.25-.15*u,-1.15-.25*u,.72))+hh(t,.8),L3((.25,-10,5.9),(.2,-10,5.5),ss(u)),.02),ex)
@shot(13)
def _():
    S=porch(moon=0,mug=0,open_=0,nb=0);c=camera(30,0);S.p.root.hide_render=True;[setattr(o,'hide_render',True) for o in S.p.root.children_recursive];v=voice('W');SN=Snow(1200,((-5,5),(-9,1),(6,18)),4);area((-7,-3,12),900,'#9ad4ff',3,(0,-9,13));area((5,0,8),300,'#ffb060',2,(0,-8,12))
    def ex(t,u):j=v(t);S.t(t);S.W((0,-16.1,0),pi,t,lean=.40,jaw=j,hx=-.02,hr=.16*ss(t/.7),hy=-.06,look=(0,-.6),lid=.12+.25*ss((t-.4)/.4),slid=.25*ss((t-.4)/.4),ba=.45,bh=.4*ss(t/.8));SN(t)
    return show(c,[],lambda t,u:(V((-1.0,2.0-.5*u,9.6))+hh(t),(0,-9,12.6),0),ex)
@shot(14)
def _():
    S=porch(w=0,moon=1);c=camera(36,1.7);speak(S.p,'M');SN=Snow(1300,((-2.6,2.6),(-4.2,0),(0,3.6)),4);A=Act(S.p,x=.05,y=-.85,yaw=-.10).K(-1,'rest','flat',**MUGP,hp=-.22,talk=1,eyes='tired').K(.62,hp=-.18,hr=.09,talk=1,**MUGP).go();milk(-3.4,2.3,-1.7,48,'#a8d8ff',look=(0,-.8,1.3));light('POINT',(.9,-.45,1.7),16,'#ffb060',.2)
    def ex(t,u):S.t(t);SN(t,vel=(-3.4,2.2,-.7));hold_(S,t);S.p.blow(t,(-.07-.03*math.sin(t*13),.05,.03),2.5)
    return show(c,[A],lambda t,u:(V((-.45+.1*u,-3.75+.25*u,1.16))+hh(t,.6),(.03,-.8,1.22),0,2.9-.25*u),ex)
@shot(15)
def _():
    S=porch('storm',moon=0,mug=0,au=0,nb=0);c=camera(21,0);v=voice('W');SN=Snow(2600,((-7,7),(-13,0),(0,17)),4,1.2);A=Act(S.p,x=.35,y=-4.3,yaw=-.30).K(-1,'rest','flat',hp=-.5,**MUGP).go();k1=area((-9,-5,12),2600,'#8ad0ff',4,(0,-11,13));k2=light('POINT',(0,-11,11),0,'#6ae0ff',1.0)
    def ex(t,u):
        j=v(t);q=ss(t/.35);S.t(t);S.W((0,-21.0,0),pi,t,lean=.10-.10*q+.42*ss((t-.45)/.3),jaw=max(j,.95*pulse(t,.45,2.0))+.05*math.sin(t*50)*j,hx=-.16*q+.10*ss((t-.45)/.3),hr=.03*math.sin(t*37)*j,look=(0,-.7),lid=0,ba=.9,wind=(.25*math.sin(t*15)*j,.4*j,0),L=((-7.0,-15.0,8+5*q),(-.5,.2,.8),(.7,.5,0),.25),R_=((7.0,-15.0,8+5*q),(.5,.2,.8),(-.7,.5,0),.25));SN(t,vel=(2+9*j,13*j+2,-1.5));k2.data.energy=3000*j;S.p.blow(t,(.02,.12*j,.04),3);FX['pts']={'m':tuple(S.W.P((0,-.45,-.28)))}
    return show(c,[A],lambda t,u:(V((1.25,-1.3-.3*u,.72))+hh(t)+V((.03*math.sin(t*47),0,.03*math.sin(t*53)))*v(t)*1.4,L3((.2,-10,5.7),(.2,-10,6.6),ss(t/.6)),-.03),ex)
@shot(16)
def _():
    S=porch('storm',w=0,moon=0,au=0);c=camera(22,0);S.F=Frozen(t0=.42);S.F2=Spikes([(-2.35,-5.3,0,1.0,.1,-.25,.45),(-1.75,-6.3,0,.62,.1,-.3,.36),(-2.9,-4.2,0,1.5,0,-.2,.62),(1.15,-5.7,0,.70,.1,.3,.42),(1.75,-4.7,0,1.15,0,.25,.55),(2.4,-3.7,0,1.6,0,.2,.68),(-.95,-6.9,0,.40,.2,-.2,.30),(.55,-6.7,0,.42,.2,.2,.33)],7);S.F.ic.scale=(1,1,.01);A=Act(S.p,x=0,y=-1.0,yaw=0).K(-1,'rest','dead4',**MUGP,hp=-.1).go();G1=Gust(1500,5,1.5);SN=Snow(2200,((-6,6),(-11,1),(0,8)),4,1.2);pl=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT'][:4];e0=[o.data.energy for o in pl];off=cottage(0,0,1,1).data;kb=area((-6,-10,9),900,'#7accff',4,(0,0,2));mm=S.F.ic
    def ex(t,u):
        k=ss(t/.3);S.t(t);S.F(t);S.F2(t);G1(t,(1.5,-18,13),(-.09,1,-.70),on=.0,off=1.75,L_=21,sp=30,w0=.6,w1=5.5);SN(t,vel=(-2,17*(1-.8*ss((t-1.7)/.4)),-5));mm.scale=(1,1,max(.01,ss((t-1.15)/.5)));mm.location.z=5.6*(1-mm.scale.z)*.62
        if t>1.42:S.h.data=off
        for o,e in zip(pl,e0):o.data.energy=e*(0 if t>1.42 else 1-.5*(math.sin(t*41)>.2)*k)
        hold_(S,t);S.p.blow(t,(-.03,.30*k*(1-ss((t-1.7)/.4)),.05),3.5);S.D.l.data.energy=60*(1-.5*ss((t-1.3)/.3))
    return show(c,[A],lambda t,u:(V((-1.9+.5*u,-8.8+.9*u,.95))+hh(t)+V((.03*math.sin(t*43),0,.03*math.sin(t*51)))*(1-ss((t-1.7)/.3)),(.05,0,2.25),.03),ex)
@shot(17)
def _():
    S=porch(w=0,fz=1,moon=1,nb=0);c=camera(34,1.8);SN=Snow(700,((-2.6,2.6),(-4.2,0),(0,3.6)),9);A=Act(S.p,x=.0,y=-.9,yaw=-.05).K(-1,'rest','dead4',**MUGP,hp=.02).K(.45,'rest','dead4',Rp=1.30,Re=1.72,Ro=-.22,Rf=.6,hp=-.05).K(.72,'rest','peace',Rp=1.36,Re=1.80,Ro=-.26,Rf=.6,hp=-.12).K(1.30,'rest','dead4',**MUGP,hp=.0).go();milk(-3.2,2.4,-1.6,34,'#b8dcff',look=(0,-.8,1.2));light('POINT',(.9,-.5,1.7),14,'#ffb060',.2)
    def ex(t,u):S.t(t);SN(t,vel=(0,0,-.5));q=ss((t-.45)/.25)*(1-ss((t-1.15)/.2));S.M(tuple(S.p.hands[1].g.matrix_world@V((0,-.03,-.10))),t,rot=(.0,0,0),steam=1)
    return show(c,[A],lambda t,u:(V((-.30,-4.5+.45*u,1.05))+hh(t,.5),(.03,-.8,1.18),0,3.6-.45*u),ex)
@shot(18)
def _():
    S=porch(w=0,fz=1,moon=1);c=camera(26,0);speak(S.p,'M');SN=Snow(900,((-3.6,3.6),(-6,0),(0,5)),9);tc=1.10;A=Act(S.p,x=.0,y=-.9,yaw=0).K(-1,'rest','dead4',**MUGP,talk=1,hp=-.2).K(.75,'rest','flat',**MUGP,hp=-.05).go(lambda t,q:dict(y=-.9+.75*ss((t-.78)/.26),yaw=0));milk(-4.6,2.6,-2,42,'#b8dcff',look=(0,-.5,1.2))
    def ex(t,u):
        S.t(t);SN(t,vel=(0,0,-.5));o=1-seg(t,tc-.20,tc)**2;S.D(o);hold_(S,t)
        hd_=t>tc-.03
        for q in list(S.p.root.children_recursive)+list(S.M.g.children_recursive):
            if hd_:q.hide_render=True
        S.F.ic.rotation_euler=(.02*spr(t-tc,6,6),0,0)
    return show(c,[A],lambda t,u:(V((-.7,-6.2,1.25))+hh(t,.6)+shake(t,tc,.03,8),(0,-.3,1.75),0),ex)
@shot(19)
def _():
    S=yard('night',au=.8,house=0,lamps=0,moon=0);c=camera(31,0);W=Winter();SN=Snow(900,((-5,5),(-9,2),(6,18)),4);area((-7,-1,12),850,'#9ad4ff',3,(0,-9,13));area((5,2,9),340,'#ffb878',2,(0,-8,12))
    def ex(t,u):S.t(t);lk=-.9*ss((t-.50)/.10)+1.8*ss((t-.92)/.12);W((0,-16.2,0),pi,t,lean=.34,jaw=.10*ss(t/.4),hr=.10*ss((t-.1)/.3)-.22*ss((t-1.1)/.25),look=(lk,-.35),lid=max(.05,.97*lids(t,[.12,.33])),ba=.45-1.0*ss((t-.2)/.4),bh=.6*ss((t-.2)/.4));W.mood(0,.62) if t>.0 else 0;SN(t,vel=(0,0,-.5))
    return show(c,[],lambda t,u:(V((-.9,2.9-.3*u,10.6))+hh(t),(0,-9,12.6),0),ex)
@shot(20)
def _():
    S=porch(w=0,fz=1,mug=1,moon=1,nb=0);c=camera(24,0);speak(S.p,'M');SN=Snow(900,((-4,4),(-9,0),(0,5)),9);SC=Scarf(180,1.25,.13,26,f=4,st=2.4);to=.22;HID=[];A=Act(S.p,yaw=0).K(-1,'rest','angry',Lp=1.5,Le=1.9,Lo=.1,Lf=.9,lean=.28,talk=1,**MUGP).K(1.05,'rest','dead4',Lp=1.5,Le=1.9,Lo=.1,Lf=.9,lean=.02,talk=1,hp=-.22,**MUGP).go(lambda t,q:dict(y=.35-4.6*ss((t-to)/.95),x=.05,run=.9*seg(t,to,to+.1)*(1-ss((t-1.0)/.2)),ph=t*3.1));milk(-7.0,3.0,-2.4,90,'#b8dcff',look=(0,-3,1.2));light('POINT',(.9,-.9,1.9),30,'#ffb060',.3)
    def ex(t,u):
        S.t(t);SN(t,vel=(0,0,-.5));S.D(back(seg(t,to-.16,to+.10),1.4));hold_(S,t);p=S.p;h=p.hands[0].g.matrix_world@V((0,0,-.06));b=p.root.location;q=[(.05,.9,.55),(.05,.2,.35)]
        if b.y<-1.2:q+=[(.10+.25*math.sin(t*3),(b.y+.4)*.35,.10),(.05,(b.y+.6)*.72,.16+.10*math.sin(t*20))]
        q+=[(b.x-.15,b.y+.62,.75),(b.x-.30,b.y+.30,1.28),(h.x-.02,h.y-.02,h.z+.05),(h.x+.0,h.y-.10,h.z-.22)];P_=sampled(crom(q,200),180);w=np.interp(np.linspace(0,1,180),[0,.62,.86,.95,1],[1.15,1.15,.34,.20,.24]);SC(P_,(1,.0,.12),w=w);p.blow(t,(0,.08*(1-ss((t-.9)/.3)),.02),2)
        if b.y>-.45:                                       # still behind the glowing doorway
            for o in list(p.root.children_recursive)+list(S.M.g.children_recursive)+[SC.o]+SC.fr:
                if not o.hide_render:HID.append(o);o.hide_render=True
        else:
            for o in HID:o.hide_render=False
            HID.clear()
    return show(c,[A],lambda t,u:(L3((-1.6,-8.6,.75),(-.9,-8.0,.85),ss(u))+hh(t)+shake(t,to-.05,.05,6),(.02,-1.8,1.45),-.02),ex)
@shot(21)
def _():
    S=yard('night',au=.8,house=0,lamps=0,moon=0);c=camera(33,0);W=Winter();v=voice('W');SN=Snow(900,((-5,5),(-9,2),(6,18)),4);area((-7,-1,12),850,'#9ad4ff',3,(0,-9,13));area((4,1,7),420,'#ff6a50',2,(0,-8,12));W.mood(0,.5)
    def ex(t,u):j=v(t);q=back(seg(t,0,.28),1.2);S.t(t);W((0,-16.2-1.3*q,0),pi,t,lean=.36-.26*q,jaw=.10+j,hx=.05,hr=-.10*q,look=(.05,-.9),lid=0,ba=-.45,bh=.8*q,L=((-4.6,-9.6,11.2),(-.1,.55,.8),(.2,.8,-.5),.05),R_=((4.4,-9.4,11.8),(.1,.55,.8),(-.2,.8,-.5),.05));SN(t,vel=(0,0,-.5))
    return show(c,[],lambda t,u:(V((-.7,.2,10.6))+hh(t),(0,-9,13.0),0),ex)
def trail(SC,S,A_,tail=((.05,.9,.5),(.05,-.1,.3)),w=1.15,mid=()):
    """the scarf from the door to his left hand"""
    p=S.p;h=p.hands[0].g.matrix_world@V((0,0,-.06));b=p.root.location;q=list(tail)+list(mid)+[(b.x+.25,b.y+.75,.14),(b.x-.18,b.y+.48,.80),(h.x-.02,h.y+.06,h.z+.04),(h.x,h.y-.08,h.z-.22)];P_=sampled(crom(q,200),SC.n);SC(P_,(1,0,.12),w=np.interp(np.linspace(0,1,SC.n),[0,.55,.84,.94,1],[w,w,.32,.20,.24]))
SCH=dict(Lp=1.0,Le=1.7,Lo=.25,Lf=.9)
@shot(22)
def _():
    S=porch('night',fz=1,moon=0,nb=0,open_=1);c=camera(19,0);A=Act(S.p,x=.35,y=-4.3,yaw=-.30).K(-1,'rest','flat',**SCH,**MUGP,hp=-.5).go();SC=Scarf(120,1.25,.13,14,f=4,st=2.4);SN=Snow(1800,((-5,5),(-12,-.4),(0,14)),4,1.1);area((-8,-4,12),2600,'#9ad4ff',4,(0,-9,12))
    def ex(t,u):
        q=ss(t/.42);f=seg(t,.55,1.10)**2.2;S.t(t);R0=L3((5.4,-18,13.5),(9.0,-16.5,18.5),q);S.W((0,-21.0,0),pi,t,lean=.12-.10*q+.42*f,jaw=.75,hx=.0,look=(-.05,-.8),lid=0,ba=.9,wind=(.1,.3*f,0),R_=(None,)*4 if 0 else (L3(R0,(.30,-5.4,4.9),f),(-.05,.25+.1*f,-.95),(0,-.95,-.25),1.0),L=((-6.5,-15,8),(-.3,.4,.6),(.6,.5,0),.8));SN(t,vel=(0,6*f,-3));hold_(S,t);trail(SC,S,A)
        S.p.blow(t,(0,.06+.10*f,-.03*f),2.5);FX['pts']={'f':(.3,-5.2,3.0)};FX['sp']=.9*f
    return show(c,[A],lambda t,u:(V((1.45,-1.2,.60))+hh(t),L3((.2,-10,7.2),(.25,-10,5.2),ss((t-.6)/.45)),.05*ss(t/.4)),ex)
@shot(23)
def _():
    S=porch('night',fz=1,moon=1,nb=1,keep=lambda x,y:x<1.0 or y>-2.2);c=camera(25,0);tq=.30;SC=Scarf(120,1.25,.13,14,f=4,st=2.4);SN=Snow(1700,((-6,6),(-8,3),(0,7)),4,1.1);sp=[Splash(230,31+i,(.07,.30),'#ffffff') for i in range(2)];sn=Splash(120,37,(.05,.16),'#bfe8ff');A=Act(S.p,x=.0,y=-2.4,yaw=.30).K(-1,'rest','dead4',**SCH,Rp=2.55,Re=.30,Ro=.50,Rf=.6,hp=-.10).K(tq+.75,'rest','flat',**SCH,Rp=2.55,Re=.30,Ro=.50,Rf=.6,hp=-.10,hy=.15).go(lambda t,q:dict(hz=-.07*math.exp(-abs(t-tq-.03)*10)));area((6,-7,4.5),620,'#b8e0ff',3,(0,-2,1.8));light('POINT',(.9,-.9,1.9),30,'#ffb060',.3);l=light('POINT',(0,-3.2,2.2),0,'#c8f0ff',.4)
    def ex(t,u):
        e=t-tq;S.t(t);bpy.context.view_layer.update();h=S.p.hands[1].g.matrix_world@V((0,-.02,-.10));z=h.z+.02;k=(1-seg(t,0,tq))**1.2;S.M((h.x,h.y,h.z-.02),t,jig=math.exp(-max(0,e)*3)*(e>0),steam=e>.3);wz=z+.17+2.50+7.5*k+.10*spr(e,5,6)*(e>0);S.W((0,-17.0,0),pi,t,lean=.42,jaw=.2,ba=.8,look=(0,-1),R_=((h.x+.10,h.y-.45*k-.05,wz),(.0,.10,-1),(0,-1,-.1),1.0),L=((-7,-11,7),(0,.4,-.8),(.6,.2,-.6),.4));trail(SC,S,A)
        SN(t,vel=(0,0,-.5),push=((0,-2.4,1.4),1+9*max(0,e),.8*math.exp(-max(0,e)*1.2)) if e>0 else None);sp[0](e,(0,-2.4,.05),7.5,4.6,10,1.0);sp[1](e-.05,(0,-2.4,.05),10,2.6,9,1.6);sn(e,(0,-2.4,2.3),4,3,7,.3);S.p.blow(t,(.0,.0,-.10*math.exp(-abs(e)*5)),2);l.data.energy=500*math.exp(-max(0,e)*7)*(e>0)
        FX['pts']={'hit':(h.x,h.y,h.z+.25),'gr':(0,-2.4,.05)};FX['th']=tq
    return show(c,[A],lambda t,u:(L3((4.6,-6.6,.85),(2.3,-5.6,1.45),ss((t-tq-.1)/1.3))+hh(t)+shake(t,tq,.14,3.5),L3((.1,-2.2,2.3),(.12,-2.3,1.98),ss((t-tq-.1)/1.3)),.03),ex)
@shot(24)
def _():
    S=porch('night',fz=1,moon=0,nb=0,au=.9);c=camera(30,2.2);speak(S.p,'M');TH=w('still')+.12;SC=Scarf(120,1.25,.13,14,f=4,st=2.4);SN=Snow(2300,((-4,4),(-9,0),(0,6)),9,1.0);l=light('POINT',(0,-3.4,1.4),0,'#c8ecff',.4);l2=light('POINT',(0,-1.2,1.0),0,'#9ae4ff',.4);milk(-5.2,2.3,-1.4,34,'#c8dcff',look=(0,-2.4,1.2));light('POINT',(1.0,-1.4,1.8),18,'#ffb060',.2);sp=Splash(170,4,(.02,.06),'#ffffff')
    HU=dict(Rp=2.55,Re=.30,Ro=.50,Rf=.6)
    A=Act(S.p,x=0,y=-2.4,yaw=0).K(-1,'rest','dead4',**SCH,**HU,hp=-.05,eyes='shut',talk=1).K(.62,eyes='tired',hp=-.02,talk=1,**SCH,**HU).K(TH-.02,'rest','angry',**{**SCH,'Lp':.75,'Lo':.45},**HU,hp=-.05,lean=-.03,Ls=.10).go(lambda t,q:dict(z=.10*ss((t-TH)/.8)))
    def ex(t,u):
        e=t-TH;on=e>=0;p=S.p;a=ss((t-TH+1.0)/.9)*.30;p.pw=1 if on else a;S.t(t);h=p.hands[1].g.matrix_world@V((0,-.02,-.10));S.M((h.x,h.y,h.z-.02),t);S.W((0,-17,0),pi,t,lean=.42,look=(0,-1),R_=((h.x+.1,h.y-.05-1.5*ss(e/1.0),h.z+2.72+.03*math.sin(t*31)*(not on)+3.0*ss(e/.7)),(0,.10,-1),(0,-1,-.1),1.0-.6*ss(e/.4)),L=((-7,-11,7),(0,.4,-.8),(.6,.2,-.6),.4));trail(SC,S,A)
        p.blow(t,(.02*math.sin(t*7),.02,(.10+.03*math.sin(t*11))*(1 if on else .15*a)),3 if on else 1);l.data.energy=(44+190*math.exp(-e*7)) if on else 10*a;l2.data.energy=(110+420*math.exp(-e*4)) if on else 0;SN(t,d=(0,0,-.5*min(t,TH)+(2.6*max(0,e)**1.2)),vel=(0,0,2.0) if on else (0,0,-.5),push=((0,-2.4,1.1),.6+4.2*(1-math.exp(-max(0,e)*3)),.75) if on else None);sp(e,(0,-2.4,.1),3.0,5.0,3.0,.5)
        FX['aura']=[(p,1.0 if on else a*.5)];FX['pts']={'hit':(0,-2.4,.9)};FX['th']=TH
    def cm(t,u):
        if t<TH:q=t/TH;return(V((-.05,-5.15+.35*q,1.20))+hh(t,.5),(0,-2.4,1.36),0,2.6-.35*q)
        e=t-TH;k=back(e/.55,.8);return(V((-.45*k,-4.8-1.9*k+.55*ss((e-.5)/1.4),1.20-.62*k))+shake(t,TH,.12,3)+hh(t),(0,-2.4,1.36+.20*k),.03*k,2.3+2.0*k)
    return show(c,[A],cm,ex)
def armtop(W,u,off=.0,i=1):
    """a place on top of his arm: u = 0 shoulder .. 1 wrist"""
    P_=getattr(W,'AP%d'%i);x=min(38.99,max(0,u*39));j=int(x);p=V(P_[j])*(1-(x-j))+V(P_[j+1])*(x-j);T_=(V(P_[min(39,j+2)])-V(P_[max(0,j-2)])).normalized();up=V((0,0,1));up=(up-T_*up.dot(T_)).normalized();return p+up*(float(np.interp(u,[0,.25,.52,.8,1],[2.1,1.55,1.30,1.02,.86]))+off),T_,up
RUNP=dict(Rp=-.7,Re=.5,Ro=.4,Rf=1,Lp=-.9,Le=.3,Lo=.35,Lf=.9)
def dashset(lean=.16):
    S=porch('night',fz=1,moon=0,nb=0,au=1.1,mug=0,open_=1,lamps=0,keep=lambda x,y:x<0);S.SC=Scarf(300,1.15,.13,34,f=4,st=2.4);S.arm=lambda t:dict(lean=lean+.03*math.sin(t*5),jaw=.5,look=(.35,-.7),lid=0,ba=-.2,bh=.4,L=((-7.5,-12,9),(-.3,.4,.6),(.6,.5,0),.3));return S
@shot(25)
def _():
    S=dashset();c=camera(24,0);SN=Snow(1700,((-12,6),(-18,0),(0,16)),4,1.6);area((14,-1,14),4200,'#a8dcff',5,(0,-10,8));l=light('POINT',(0,0,0),120,'#c8ecff',.4);tj=.22;PA=[];sp=Splash(150,8,(.06,.22),'#ffffff')
    def R(t):return((.6+2.2*ss(t/1.4),-4.4-1.0*ss(t/1.4),4.6+3.4*ss(t/1.4)),(.1,.45,-.88),(0,-.88,-.45),.7)
    def at(t):
        S.W((0,-17,0),pi,t,R_=R(t),**S.arm(t))
        g=V((0,-2.4,.0))
        if t<tj:return g,1.0,0
        q=seg(t,tj,tj+.32);a,T_,up=armtop(S.W,.96-.62*max(0,seg(t,tj+.22,1.45)));return (a if q>=1 else L3(g,a,q)+V((0,0,3.2*4*q*(1-q)*.5))),q,1
    A=Act(S.p,yaw=pi).K(-1,'rest','angry',**RUNP,lean=.25,Ll=.9,Lk=1.5,Rl=.4,Rk=1.4,hz=-.16).K(tj,'rest','angry',**RUNP,lean=.45,Ll=0,Rl=0,Lk=.4,Rk=.4).go(lambda t,z:(lambda P,q,on:dict(x=P.x,y=P.y,z=P.z,yaw=pi-.15,run=1.15*(q>=1),ph=t*4.2))(*at(t)))
    def ex(t,u):
        S.t(t);S.p.pw=1;p=S.p;P0=[tuple(at(max(0,t-.05-.045*i))[0]+V((0,0,.55+.35*math.sin(i*.8-t*14)))) for i in range(int(t/.045)+1)][::-1];at(t);q=[(.05,.9,.5),(.05,-.3,.4),(.2,-1.5,.4)]+P0;S.SC(sampled(q,300),(.25,.1,1),w=np.interp(np.linspace(0,1,300),[0,.86,.97,1],[1.15,1.15,.5,.25]));l.location=p.root.location+V((1.6,1.0,1.8));p.blow(t,(0,.16,-.03),3);sp(t-tj,(0,-2.4,0),4,4,9,.5);SN(t,vel=(0,2,-.6));FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(p.root.location+V((0,0,.7)))};FX['speed']=1
    def cm(t,u):
        P=V((0,0,0))
        for k in(-.10,-.05,0,.05,.10):P=P+at(max(0,t+k))[0]/5
        at(t);k=ss(t/1.2);return(P+L3((7.2,1.0,1.6),(8.8,3.6,2.4),k)+hh(t,2)+shake(t,tj,.08,5),P+L3((-.2,-1.0,1.6),(-1.2,-3.2,2.7),k),-.06)
    return show(c,[A],cm,ex)
@shot(26)
def _():
    S=dashset(.12);c=camera(23,0);SN=Snow(1500,((-9,9),(-15,0),(2,16)),4,1.4);l=light('POINT',(0,0,0),130,'#c8ecff',.4);area((9,2,14),2600,'#a8dcff',4,(3,-7,9))
    RR=((4.2,-4.8,6.2),(.05,.55,-.8),(0,-.8,-.55),.7);uu=lambda t:.71-.24*t/1.15
    def at(t):S.W((0,-17,0),pi,t*.6,R_=RR,**S.arm(t));return armtop(S.W,uu(t))
    A=Act(S.p,yaw=pi).K(-1,'rest','angry',**RUNP,lean=.42).go(lambda t,z:(lambda P,T_,up:dict(x=P.x,y=P.y,z=P.z,yaw=yaw_(P,P-T_),run=1.2,ph=t*4.4))(*at(t)))
    def ex(t,u):
        S.t(t);p=S.p;p.pw=1;P,T_,up=at(t);H_=[];
        for i in range(26):a,b,cc=armtop(S.W,min(1,uu(t)+.022*i+.02));k=i/25;sd=b.cross(cc);H_.append(tuple(a+cc*(.85+.45*math.sin(i*.55-t*15)*min(1,i/4))+sd*(.45*math.sin(i*.4-t*11)*k)))
        H_=[tuple(V(H_[-1])+V((0,2.2,-3))),*[H_[-1-j] for j in range(23)]];S.SC(sampled(crom(H_,300),300),(0,.3,1),w=np.interp(np.linspace(0,1,300),[0,.8,.97,1],[1.15,1.1,.42,.30]));l.location=P+up*2.2+V((1.2,.4,0));p.blow(t,(0,.18,-.02),3.5);SN(t,vel=(0,7,-2));FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(P+up*.7)};FX['speed']=1
    def cm(t,u):P,T_,up=at(t);sd=T_.cross(up);return(P-T_*(3.1-.5*u)+up*(1.5+.35*u)+sd*(1.05-.5*u)+hh(t,2)+V((0,0,.05*math.sin(t*37))),P+up*.95,.12*math.sin(t*5))
    return show(c,[A],cm,ex)
@shot(27)
def _():
    S=den(pl=0);c=camera(23,1.8);dx=S.dx;n=760;P0,W0=pile(1500,-.2,1.35,1.35,.95,.95,26);out=crom([tuple(P0[-1]),(.5,1.9,1.55),(dx-.1,3.6,1.25),(dx,5.0,1.3),(dx,9,3)],260);LP=np.concatenate([P0,out]);d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(LP,axis=0),axis=1))]);WW=np.concatenate([W0/np.linalg.norm(W0,axis=1)[:,None],np.stack([.35*np.cos(np.linspace(0,9,260)),np.zeros(260),np.ones(260)],1)]);SC=Scarf(1100,.62,.06,120,f=1.8,st=1.7,sw=.30);bl=area((dx,4.75,1.2),420,'#5ac8ff',1.1,(dx,1,.6));SN=Snow(900,((-3,3),(-1,8),(0,3.2)),6);S.door.rotation_euler=(0,0,-1.75);meshobj([(-1,9,-1),(4,9,-1),(4,9,5),(-1,9,5)],[(0,1,2,3)],glow('#1c4a78',.6),None,smooth=False)
    S.B.K(-1,'rest','calm',**KNIT,hp=.24).K(.42,**KNIT,Ll=1.75,Rl=1.75) if 0 else S.B.K(-1,'rest','calm',**KNIT,hp=.24).K(.30,hp=.02,hy=.5,gx=.6,bh=.3).K(.95,hp=.24,hy=0,gx=0,bh=0)
    S.B.go(lambda t,q:{**knitwork(t,q),'Ll':1.5+.28*ss((t-.25)/.2),'Rl':1.5+.28*ss((t-.25)/.2),'Lk':1.5-.75*ss((t-.25)/.2),'Rk':1.5-.75*ss((t-.25)/.2)})
    def ex(t,u):
        S.t(t);S.N(t,end=(-.75,1.9,.9));v=15*t;s0=min(d[-1]-1,8+v);s=np.linspace(s0,d[-1]-.02,1100);P_=np.stack([np.interp(s,d,LP[:,i]) for i in range(3)],1);w_=np.stack([np.interp(s,d,WW[:,i]) for i in range(3)],1);k=np.clip((s-d[1450])/3,0,1);P_[:,2]+=k*.22*np.sin(s*2.2-t*34)-(1-k)*.45*t*np.clip(P_[:,2],0,1);P_[:,0]+=k*.10*np.sin(s*1.7-t*27)+(1-k)*.03*np.sin(s*3-t*40);P_[:,2]=np.maximum(P_[:,2],.05);SC(P_,w_);SN(t,vel=(0,-7,-.8));S.l.data.energy=90
    return show(c,[S.B],lambda t,u:(V((-.15+.25*u,-1.95+.2*u,1.45))+hh(t)+V((0,0,.012*math.sin(t*41))),(-.10,2.6,1.15),.02,4.4),ex)
@shot(28)
def _():
    S=yard('night',au=1.3,moon=0,big=1,nb=0);DO=DoorOut();DO(1);c=camera(22,0);W=Winter();p=milo8();SC=Scarf(420,1.30,.30,90,f=6,st=2.8);SN=Snow(2000,((-11,11),(-24,-2),(5,20)),4,1.7);l=light('POINT',(0,0,0),260,'#c8ecff',.5);area((-9,-2,17),3600,'#a8dcff',5,(0,-14,12));area((10,-6,9),1600,'#ffb878',4,(0,-14,12));cn=V((0,-14.1,0));a0=1.35;TT=3.15
    def ang(t):q=t/2.40;return a0+2*pi*TT*(.35*q+.65*(ss(q)*.6+q*.4))
    zz=lambda a:9.8+2.3*(a-a0)/(2*pi*TT)
    def at(t):a=ang(t);return cn+V((math.cos(a)*7.0,math.sin(a)*6.9,zz(a)+1.0))
    A=Act(p).K(-1,'rest','angry',Rp=2.4,Re=.2,Ro=.5,Rf=1,Lp=-.9,Le=.2,Lo=.3,Lf=.9,lean=.55,Ll=.4,Lk=1.1,Rl=-.3,Rk=.7).go(lambda t,z:(lambda P,a:dict(x=P.x,y=P.y,z=P.z,yaw=a+pi))(at(t),ang(t)))
    def ex(t,u):
        S.t(t);a=ang(t);dz=a%(2*pi);W((0,-16.45,0),pi,t,lean=.04,jaw=.45,hy=.25*math.sin(a),hr=.12*math.cos(a),look=(-.9*math.cos(a),.2*math.sin(a)-.3),lid=0,ba=-.55,bh=.7,wind=(.10*math.sin(a),.1*math.cos(a),0),L=((-9.5,-13.0,7.0+.6*math.sin(t*9)),(-.6,.5,.2),(.5,.7,0),.1),R_=((9.5,-13.0,7.0-.6*math.sin(t*9)),(.6,.5,.2),(-.5,.7,0),.1));W.mood(0,.55)
        b=np.linspace(a0-.0,a-.10,360) if a>a0+.15 else np.linspace(a0-.0,a0+.05,360);lag=a-b;r=np.interp(lag,[0,.5,1.6,3.2,60],[6.9,6.2,5.2,4.45,4.25])+.12*np.sin(b*5-t*20)*np.exp(-lag*.3);z=np.array([zz(x) for x in b])+np.interp(lag,[0,1.0,3],[1.7,.7,0]);H_=np.stack([cn.x+np.cos(b)*r,cn.y+np.sin(b)*r*.99,z],1);tl=crom([(.05,.6,1.0),(.0,-2.2,1.6),(1.2,-5.0,6.0),tuple(H_[0])],50)[:-1];SC(sampled(np.concatenate([tl,H_,[tuple(p.hands[0].g.matrix_world@V((0,0,-.06)))]]),420),(0,.05,1),w=np.concatenate([np.full(405,1.3),np.linspace(1.3,.35,15)]))
        p.pw=1;l.location=p.root.location+V((math.cos(a)*1.6,math.sin(a)*1.6,1.6));p.blow(t,(0,.18,.0),3);SN(t,vel=(-6*math.sin(a),6*math.cos(a),-1));FX['aura']=[(p,1.0)];FX['pts']={'m':tuple(p.root.location+V((0,0,.7)))};FX['speed']=1
    def cm(t,u):b=2.05-.85*ss(u);return(cn+V((math.cos(b)*17.5,math.sin(b)*16.8,8.4+4.4*u))+hh(t,3),cn+V((0,.5,12.2)),.07*math.sin(t*2.6))
    return show(c,[A],cm,ex)
@shot(29)
def _():
    S=yard('night',au=1.3,moon=0,house=0,lamps=0);c=camera(24,0);W=Winter();Z=Worn(W);p=milo8();th=.62;SC=Scarf(90,1.30,.28,9,f=6,st=2.8);SN=Snow(2600,((-10,10),(-18,2),(4,20)),4,1.6);sp=[Splash(70,40+i,(.08,.34),'#ffffff') for i in range(2)];area((-9,0,17),3000,'#a8dcff',5,(0,-12,12));area((9,-2,9),1500,'#ffb878',4,(0,-12,12));l=light('POINT',(0,-7,13),0,'#e0f8ff',1);Z.t[1].hide(1)
    A=Act(p,yaw=pi).K(-1,'rest','strain',Lp=1.10,Rp=1.10,Lo=-.10,Ro=-.10,Le=.5,Re=.5,Lf=1,Rf=1,lean=-.25,Ll=.7,Lk=1.1,Rl=.3,Rk=.8).K(th-.02,'rest','yell',Lp=1.0,Rp=1.0,Le=1.5,Re=1.5,Lf=1,Rf=1,lean=-.55,Ll=.9,Rl=.6,Lk=.4,Rk=.5).K(th+.7,'rest','flat',Lp=1.0,Rp=1.0,Le=.9,Re=.9,Lf=1,Rf=1,lean=-.05).go(lambda t,q:dict(x=-.35,y=-7.2+2.2*seg(t,0,th)+1.5*ss((t-th)/.18)-.4*ss((t-th-.2)/.7),z=11.3+1.0*math.sin(min(1,t/th)*1.6)-1.1*ss((t-th)/1.1)))
    def ex(t,u):
        e=t-th;S.t(t,.9+1.0*ss(e/.7));k=ss(e/.09);W((0,-17.2+.55*k*math.exp(-max(0,e)*3),0),pi,t,lean=.05+.10*k*math.exp(-max(0,e)*2.5),jaw=.35+.5*k*math.exp(-max(0,e)*3),hx=-.05,look=(0,-.6),lid=0,ba=-.6,bh=.8+.4*k,wind=(0,-.2*k*math.exp(-max(0,e)*3),0),L=((-6.6,-10,10.6),(-.4,.5,.7),(.5,.7,0),.05),R_=((6.6,-10,10.6),(.4,.5,.7),(-.5,.7,0),.05));W.mood(0,.5);Z.g.scale=(1.20-.20*k+.05*spr(e,4,6),)*2+(1+.12*k*math.exp(-max(0,e)*5),);Z(t,sq=1+.35*math.exp(-max(0,e)*7)*(e>0));Z.t[1].hide(1);bpy.context.view_layer.update()
        a=Z.kn.matrix_world@V((0,-.6,0));h=(p.hands[0].g.matrix_world@V((0,0,-.06))+p.hands[1].g.matrix_world@V((0,0,-.06)))/2;sg_=(1.1*(1-seg(t,0,th))+.0)+1.6*ss((e-.25)/.7);u_=np.linspace(0,1,90)[:,None];P_=np.array(a)[None]*(1-u_)+np.array(h)[None]*u_;P_[:,2]-=(sg_*4*u_*(1-u_))[:,0];P_[:,0]+=(.10*np.sin(u_*12+t*30)*np.sin(pi*u_))[:,0];P_=np.concatenate([P_[:80],P_[80:]]);SC(P_,(1,0,.0),w=np.interp(np.linspace(0,1,90),[0,.60,.93,1],[1.2,1.0,.26,.22]))
        p.pw=1;p.blow(t,(0,-.10*k,.05),2.5);SN(t,vel=(0,3*k*math.exp(-max(0,e)*2),-.6),push=((0,-9.5,11.5),1+15*max(0,e),.8*math.exp(-max(0,e))) if e>0 else None);[s_(e-.02*i,(0,-11-3*i,11.0),15-2*i,4,10,4.2,(0,0,0)) for i,s_ in enumerate(sp)];l.data.energy=9000*math.exp(-max(0,e)*6)*(e>0);FX['aura']=[(p,1.0)];FX['pts']={'hit':tuple(a)};FX['th']=th
    return show(c,[A],lambda t,u:(L3((-4.6,-1.4,11.0),(-3.6,2.2,11.4),back(seg(t,th,th+.5),.8))+L3((0,0,0),(.6,0,0),u)+hh(t,2)+shake(t,th,.22,3),L3((-.2,-8,12.6),(0,-10,12.9),ss((t-th)/.5)),-.05+.05*u),ex)
def soft(house=0,au=1.5,**k):
    S=yard('night',au=au,moon=0,house=house,lamps=house,**k);S.W=Winter();S.Z=Worn(S.W);S.SN=Snow(1100,((-7,7),(-14,3),(4,20)),4,1.5);area((-8,0,15),1900,'#c0e0ff',4,(0,-10,13));area((7,1,9),1100,'#ffb878',3,(0,-10,12));return S
@shot(30)
def _():
    S=soft();c=camera(28,0);ts=1.02;v=voice('W')
    def ex(t,u):
        j=v(t);S.t(t);q=ss((t-.25)/.6);k=ss((t-ts)/.35);S.W((0,-17.0,0),pi,t,lean=.08,jaw=.06+.8*j,hx=.18*q-.10*k,hr=.10*k,look=(0,-1.0+.35*k),lid=max(.05,.95*lids(t,[.55,1.05])),ba=-.35-.45*k,bh=.5+.2*k,L=(L3((-6.4,-10,9.0),(-2.7,-8.6,9.6),q),L3((-.3,.5,-.6),(.75,.15,.55),q).normalized(),L3((.6,.4,-.4),(0,-1,.1),q),.35),R_=((6.4,-10.5,5.5),(.1,.3,-.9),(-.9,.2,0),.3));S.W.mood(0,1.0+.45*k);S.Z(t,wind=(.12*math.sin(t),.0));S.SN(t,vel=(0,0,-.55))
    return show(c,[],lambda t,u:(V((-1.8+.6*u,3.6-1.6*ss(u),11.2))+hh(t),(0,-10,12.7),0),ex)
@shot(31)
def _():
    S=soft(au=1.6);c=camera(36,0);v=voice('W');p=milo8();PM=(-3.9,-6.4,10.75);A=Act(p,x=-2.35,y=-6.15,z=11.12,yaw=pi+.75).K(-1,'rest','smile',Ll=1.45,Rl=1.45,Lk=1.3,Rk=1.5,hp=-.2,Lp=.2,Rp=.2,Lo=.35,Ro=.35).go();milk(-4.6,13.6,-3.6,60,'#ffd8b0',look=(-2.3,-6.7,12.8))
    def ex(t,u):
        j=v(t);S.t(t);cl=ss((t-1.28)/.25);S.W((.9,-17.0,0),pi,t,lean=.10,jaw=.04+.75*j,hx=.02,hy=.16,hr=-.07,look=(-.55,-.45),lid=.12+.85*cl,slid=.25*cl,ba=-.75,bh=.55,L=(PM,(.90,.30,.0),(0,0,1),.12),R_=((6.8,-10.5,5.5),(.1,.3,-.9),(-.9,.2,0),.3));S.W.mood(0,1.45);S.Z(t,wind=(.12*math.sin(t),0));S.SN(t,vel=(0,0,-.55));p.root.location.z=11.12+.012*math.sin(t*1.7)
    return show(c,[A],lambda t,u:(V((-2.6+.4*u,2.6-.5*u,12.2))+hh(t),(-.95,-9,13.0),0),ex)
@shot(32)
def _():
    S=yard('night',au=1.3,big=1,moon=1);DO=DoorOut();DO(1);c=camera(36,1.8);g=speak(granny(),'G');SN=Snow(700,((-2.6,2.6),(-4.2,0),(0,3.6)),4);milk(-3.6,2.4,-1.6,46,'#c8e0ff',look=(0,-.8,1.2));light('POINT',(.9,-.5,1.7),16,'#ffb060',.2);A=Act(g,y=-.85,yaw=-.12).K(-1,'hips','flat',hp=-.42,talk=1).K(.55,'hips','flat',hp=-.40,hr=.16,talk=1,bh=.2).K(1.45,'hips','calm',hp=-.30,hr=-.05).go()
    return show(c,[A],lambda t,u:(V((-.35,-3.8+.25*u,.80))+hh(t,.5),(.02,-.8,1.16),0,2.95-.25*u),lambda t,u:(S.t(t),SN(t),g.blow(t)))
def sitting():
    S=yard('night',au=1.5,moon=0,nb=0);S.W=Winter();S.Z=Worn(S.W);S.p=milo8();S.g=granny();return S
@shot(33)
def _():
    S=sitting();c=camera(23,0);bench(-.2,-2.9,.0);SN=Snow(1500,((-9,12),(-13,2),(0,14)),4,1.3);M_=Mug(1);SB=dict(Ll=1.5,Rl=1.5,Lk=1.5,Rk=1.5);A=Act(S.p,x=.25,y=-3.0,yaw=.0,hz=-.05).K(-1,'rest','flat',**SB,**MUGP,hy=.45,hp=-.25).go();B=Act(S.g,x=-.62,y=-3.0,yaw=.0,hz=-.03).K(-1,'hold','smile',**SB,hy=.40,hp=-.25).go();area((-6,-12,9),900,'#c0e0ff',4,(5,0,8));area((1,-9,3),160,'#ffc890',2,(0,-3,1))
    def ex(t,u):S.t(t);S.W((9.4,3.4,-6.2),-.42,t,lean=.06,hy=-.30,hx=.10,hr=-.10+.02*math.sin(t*1.5),look=(-.5,-.6),lid=.18,ba=-.6,bh=.3,L=((4.4,-2.9,1.6),(-.6,-.5,-.3),(.1,0,-1),.35),R_=((12.6,-3.5,1.2),(.2,-.8,-.3),(0,0,-1),.3));S.W.mood(0,1.4);S.Z(t,wind=(.15*math.sin(t*1.2),0));SN(t,vel=(0,0,-.55));M_(tuple(S.p.hands[1].g.matrix_world@V((0,-.03,-.10))),t)
    return show(c,[A,B],lambda t,u:(V((2.6,-17.8+.8*u,2.0+.2*u))+hh(t),(4.7,0,5.6),0),ex)
@shot(34)
def _():
    S=sitting();[setattr(o,'hide_render',True) for o in S.g.root.children_recursive];c=camera(30,0);SN=Snow(900,((-6,7),(-12,-3),(0,9)),4,1.1);A=Act(S.p,x=.05,y=-9.0,yaw=2.30).K(-1,'rest','flat',Rp=1.9,Re=.15,Ro=.0,Rf=.1,Lp=.1,hp=-.35).K(.9,'rest','smile',Rp=2.05,Re=.10,Rf=.1,hp=-.40).go(lambda t,q:dict(Rp=q['Rp']+.10*math.sin(t*7)));area((-6,-13,8),650,'#c8e4ff',3,(1,-4,3));area((5,-11,3),260,'#ffb878',2.5,(1,-5,2.5))
    def ex(t,u):cl=ss((t-.95)/.4);S.t(t);S.W((1.35,-1.6,-11.6),.0,t,lean=0,hy=-.10,hr=-.08+.05*cl,look=(-.75,-.35),lid=.15+.80*cl,slid=.35*cl,ba=-.85,bh=.45,jaw=.03,L=((-4.6,-7.0,.9),(.55,-.7,-.2),(0,0,-1),.25),R_=((6.8,-7.4,.8),(-.6,-.6,-.2),(0,0,-1),.25));S.W.mood(0,1.5);S.Z(t);SN(t,vel=(0,0,-.5))
    return show(c,[A],lambda t,u:(V((-1.5+.5*u,-16.3+.7*u,1.7))+hh(t),(.75,-6,3.0),0),ex)
@shot(35)
def _():
    S=meadow(house=0);grade(hd=230,hs=40,hmax=.40,haze=(.90,.95,1.0),bloom=.08,ev=.16,sat=1.14);c=camera(25,0);W=Winter();Z=Worn(W);BN=Scarf(90,1.45,.32,17,f=7,st=2.6);p=milo8();g=granny();G=Grass(46000,-13,13,-22,1.2,h=(.12,.34),c=('#4a8a2a','#b8d84a'),hf=lambda x,y:townhf(x,y)+.0,near=1.4,wind=.8,r=.006);r=random.Random(4);FP=[]
    fx=lambda i:2.6+1.6*math.sin(i*.35)+(1.5 if i%2 else -1.5)
    for i in range(7):
        y=-6-4.6*i;x=fx(i)
        for _ in range(46):a=r.uniform(0,6.28);d=r.random()**.5;xx,yy=x+math.cos(a)*d*1.25,y+math.sin(a)*d*2.0;FP.append((xx,yy,float(townhf(xx,yy))+.02))
    flowers(FP,2,1.5);flowers([(x:=r.uniform(-9,9),y:=r.uniform(-18,-2),float(townhf(x,y))) for _ in range(120)],3,1.1)
    A=Act(p,x=-1.25,y=-1.5,yaw=.22).K(-1,'rest','flat',Rp=.1).K(.5,'rest','flat',Rp=2.25,Ro=1.35,Re=.15,Rf=.0).go(lambda t,q:dict(yaw=.12+0*t,Ro=q['Ro']+.25*math.sin(t*12)*ss((t-.5)/.3)));B=Act(g,x=-2.25,y=-1.4,yaw=.2).K(-1,'hold','smile').go()
    def ex(t,u):
        d=3.3*t;yw=2.15;x,y=-3.6+.84*d,-31+.45*d;st=t*1.35;z0=float(townhf(x,y))-1.2+.55*abs(math.sin(st*pi));wv=ss((t-.75)/.35);sd=V((math.cos(yw),math.sin(yw),0));fw=V((math.sin(yw),-math.cos(yw),0));bp=V((x,y,z0));hd_=bp+sd*(6.4+.9*math.sin(t*11)*wv)+V((0,.6,17.2));lo=bp+sd*6.6+fw*3.2*math.sin(st*pi)+V((0,0,4.4));W((x,y,z0),yw+.05*math.sin(st*pi),t,lean=.06,hy=.10+.35*wv,hr=.05*math.sin(st*pi)+.08*wv,look=(.5*wv,-.3),lid=.2,ba=-.6,bh=.4,R_=(bp-sd*6.6-fw*3.2*math.sin(st*pi)+V((0,0,4.4)),(0,0,-1),tuple(sd),.3),L=(L3(lo,hd_,wv),tuple(L3((0,0,-1),(0,-.1,1),wv)+V((.05,0,0))),tuple(L3(-sd,(-.1,1,0),wv)),.3-.25*wv),wind=(.15,.1,0));W.mood(0,1.45);u_=np.linspace(0,1,90);M_=np.array(W.b.matrix_world);bn=np.stack([1.2+3.2*np.sin(np.minimum(1,u_*3.2)*pi/2)+.5*np.sin(u_*7-t*5)*u_,-5.2+5.2*np.minimum(1,u_*3.2)**1.3+13*np.clip(u_-.30,0,1),12.3-.2*u_-.9*np.sin(u_*8-t*6.5)*u_],1);BN(bn@M_[:3,:3].T+M_[:3,3],np.array((0,0,1.0))+np.stack([.35*np.sin(u_*6-t*5),0*u_,0*u_],1));Z(t,wind=(1.15+.1*math.sin(t*3),.55));G(t);p.blow(t,(.05,0,.01),1.5)
    return show(c,[A,B],lambda t,u:(V((-1.9+.3*u,3.4-.4*u,2.1+.3*u))+hh(t),L3((-2.6,-30,8.6),(1.2,-30,8.6),ss(u)),0),ex)
@shot(36)
def _():
    S=meadow(house=0);dup(cottage(5,0,0),(-2.2,7.5,0),.12);dup(cottage(2,0,0),(7.8,9,.1),-.3);[dup(blossom(i),(x,y,0),i,1.5) for i,(x,y) in enumerate(((3.4,6.5),(-6.5,8),(12,12)))];c=camera(24.5,2.4);p=rex8();m=milo8();G=Grass(60000,-7,7,-3.6,9,h=(.10,.28),c=('#4a8a2a','#b8d84a'),near=1.3,wind=.7,r=.005,skip=lambda x,y:(x*x+(y-.1)**2)<.95);pd=meshobj([(math.cos(a)*(1.05+.12*math.sin(a*3)),math.sin(a)*(.85+.1*math.cos(a*4))+.05,.03) for a in np.linspace(0,2*pi,60)[:-1]],[tuple(range(59))],pbr('pud','#6a9ac8',.02,Coat_Weight=1,Specular_IOR_Level=1),None);r=random.Random(4);flowers([(x:=r.uniform(-4,4),y:=r.uniform(-2.6,6),0) for _ in range(150) if 1],3,1.1);flowers([(r.uniform(-1.6,1.6),-3.0+r.uniform(-.25,.25),0) for _ in range(16)],6,1.6);dr=Splash(40,3,(.02,.05));tf=1.22
    sg=sign8('BACK ON\nTHURSDAY',None,1.25,.62,1,.19);sg.location=(.90,-.75,.62);sg.rotation_euler=(-.08,.07,-.18);cyl(.035,.035,.7,(.90,-.70,0),woodmat(),None,seg=10)
    A=rexpose(Act(p,x=-.05,yaw=.15),0).K(.55,eyes='shut').K(.72,eyes='dot',mo=.2,gx=-.6).K(1.02,gx=.8).go(lambda t,q:dict(pitch=-1.45*seg(t,tf,tf+.42)**2+.05*spr(t-tf-.42,4,7),z=.02));B=Act(m,x=-1.05,y=.35,yaw=.12).K(-1,'rest','flat',talk=1,hy=.45).K(.45,hy=.0,talk=1).K(tf+.30,hy=.65,hp=.10).go();speak(m,'M')
    def ex(t,u):G(t);m.blow(t,(.03,0,.01),1.3);dr((t*1.6)%.7,(0,0,1.2),.6,.4,8,.3)
    return show(c,[A,B],lambda t,u:(V((-.7+.2*u,-4.9+.2*u,.78))+hh(t,.7),(-.10,0,1.05),0,4.7),ex)
@shot(37)
def _():
    S=den(pl=0);c=camera(25,2.0);dx=S.dx;KQ=[.22,.48,.74];speak(S.g,'G');p=milo8();M_=Mug(1);or_=light('AREA',(dx,4.9,.15),0,'#ff8a20',1.0,look=(dx,2,.15));o2=light('POINT',(dx,4.35,.10),0,'#ff9a30',.05);rim=[box(b,l,glow('#ffb040',7,'gap'),None,bev=0) for b,l in(((1.14,.02,.05),(dx,4.70,.02)),((.03,.02,2.14),(dx-.575,4.70,1.07)),((.03,.02,2.14),(dx+.575,4.70,1.07)),((1.14,.02,.03),(dx,4.70,2.15)))];we=S.win.data.materials[0].node_tree.nodes['Principled BSDF'].inputs;S.N.sc.o.data.materials[0]=knit10('#f2b81e','#ff7a2a',1.8,.9)
    A=Act(p,x=.45,y=1.55,yaw=-.15).K(-1,'rest','dead4',**MUGP,hy=.1).K(.40,'rest','flat',**MUGP,hy=-1.0,hp=-.05).K(1.75,'rest','flat',**MUGP,hy=-.35,gx=-.6).K(2.95,'rest','dead4',**MUGP,hy=.10,gx=0,hp=.02).go();S.B.K(-1,'rest','calm',**KNIT,hp=.24,talk=1).go(knitwork);we['Emission Color'].default_value=(*lin('#ffa030'),1)
    def ex(t,u):
        k=tri(t,KQ,.04);S.t(t);q=.55+.45*ss(t/1.5);S.N(t,end=(-.55,1.7,.05),mid=None);S.door.rotation_euler=(0,0,-.03*k);or_.data.energy=260*q*(1+k);o2.data.energy=46*q*(1+k);we['Emission Strength'].default_value=1.6*q;M_(tuple(p.hands[1].g.matrix_world@V((0,-.03,-.10))),t,jig=k);A.p.root.location.z+=.03*k;FX['kn']=KQ;FX['pts']={'k':(dx,4.4,1.1)}
    return show(c,[A,S.B],lambda t,u:(L3((.25,-2.3,1.55),(.12,-1.15,1.45),ss(u))+hh(t,.6)+sum((shake(t,a,.02,8) for a in KQ),V((0,0,0))),L3((-.02,2.4,1.28),(.02,2.4,1.25),ss(u)),0,L3((4.2,0,0),(2.85,0,0),ss((t-2.3)/.7)).x),ex)
def yaw_(a,b):d=V(b)-V(a);return math.atan2(d.x,-d.y)
