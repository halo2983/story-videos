"""Cinematic dusk kit: sky with glowing clouds, giant, army, wind, moon. Original designs."""
from old2 import *
import old2,block
SHOTS.clear()
def dusk(k=1.0,fill=1.0,front=1.0,stars=1.2,sun=(-.55,-.95,-.34),c=('#231c5e','#a04a9c','#ff9a62'),cl=('#ff9c86','#6a3f8c'),warm='#ff9a50'):
    W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;N=W.node_tree.nodes;L=W.node_tree.links;b=N['Background'];b.inputs[1].default_value=.78*k;W.cycles.sampling_method='NONE'
    tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],s.inputs[0]);cr=N.new('ShaderNodeValToRGB');L.new(s.outputs['Z'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=0;e[0].color=(*lin(c[2]),1);e[1].position=.62;e[1].color=(*lin(c[0]),1);x=e.new(.20);x.color=(*lin(c[1]),1);W['ramp']=1
    mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3.4);L.new(tc.outputs['Generated'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.6;n.inputs['Detail'].default_value=5;n.inputs['Roughness'].default_value=.56;L.new(mp.outputs[0],n.inputs['Vector'])
    m=N.new('ShaderNodeMapRange');m.inputs['From Min'].default_value=.50;m.inputs['From Max'].default_value=.64;L.new(n.outputs['Fac'],m.inputs['Value'])
    cc=N.new('ShaderNodeValToRGB');L.new(s.outputs['Z'],cc.inputs[0]);q=cc.color_ramp.elements;q[0].position=.05;q[0].color=(*lin(cl[0]),1);q[1].position=.65;q[1].color=(*lin(cl[1]),1)
    mx=N.new('ShaderNodeMixRGB');L.new(m.outputs[0],mx.inputs[0]);L.new(cr.outputs[0],mx.inputs[1]);L.new(cc.outputs[0],mx.inputs[2]);out=mx.outputs[0]
    if stars:
        v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=60;L.new(tc.outputs['Generated'],v.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs['From Max'].default_value=.05;r.inputs['To Min'].default_value=stars;r.inputs['To Max'].default_value=0;L.new(v.outputs['Distance'],r.inputs['Value'])
        z=N.new('ShaderNodeMapRange');z.inputs['From Min'].default_value=.25;z.inputs['From Max'].default_value=.6;L.new(s.outputs['Z'],z.inputs['Value']);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(r.outputs[0],mu.inputs[0]);L.new(z.outputs[0],mu.inputs[1]);lp=N.new('ShaderNodeLightPath');m2=N.new('ShaderNodeMath');m2.operation='MULTIPLY';L.new(mu.outputs[0],m2.inputs[0]);L.new(lp.outputs['Is Camera Ray'],m2.inputs[1])
        ad=N.new('ShaderNodeMixRGB');ad.blend_type='ADD';ad.inputs[0].default_value=1;L.new(out,ad.inputs[1]);L.new(m2.outputs[0],ad.inputs[2]);out=ad.outputs[0]
    L.new(out,b.inputs[0]);light('SUN',(0,0,0),4.6*k,warm,.03,look=sun);light('SUN',(0,0,0),2.0*fill,'#ffd6c8',.35,look=(.42,.9,-.55));light('SUN',(0,0,0),.7*front,'#9ab0ff',.4,look=(-.8,.5,-.2));return W,mp,cr
def skydrift(mp,v):mp.inputs['Location'].default_value=v
# ---- textured cloth
_P=block.P
def P2(c,**k):
    if k.get('r',0)>=.6:k={**k,'bump':.55,'bs':46,'sheen':.35}
    return _P(c,**k)
block.P=P2
def cam2(lens,f=0):return camera(lens,f)
# ---- hero
def milo(pin=1,s=.62,head=1.34,red=0,**k):
    p=Person('milo',**{**dict(skin='#e6a878',hair='#23222e',top='#f2b21e',cuff='#d8920e',pants='#2a4a78',shoe='#f6f2ea',s=s,head=head,style='kid',short=False,freck=1,mz=-.128,ez=.016),**k});c=P2('#d8920e',r=.6);box((p.tw*.66,p.td*1.12,.13),(0,0,p.tor+.02),c,p.bod,bev=.05,seg=4)
    w=D('#ffffff',.7)
    for i in range(4):box((.075,.012,.075),(-.195+.13*i,-p.td/2-.004,.30),w,p.bod,bev=0,rot=(0,pi/4,0))
    f=p.D;p.nose=ball(.030*head,(0,-f/2-.012,-.052*head),mat('#e6a878' if not red else '#ff5a48',.5),p.hc,seg=20,scale=(1.05,.9,.9));p.pin=clothespin(p.hc,(0,-f/2-.045,-.056*head),head*.80) if pin else None;return p
def clothespin(par,loc,s=1):
    g=empty(par,loc);g.scale=(s,s,s);g.rotation_euler=(0,.16,0);m=mat('#ff3f38',.4,coat=.4);mm=mat('#dfe5ee',.2,metal=.9)
    for q in(-1,1):box((.215,.040,.026),(.075,0,q*.021),m,g,bev=.010,rot=(0,q*-.10,0));box((.05,.042,.012),(-.022,0,q*.026),m,g,bev=.004,rot=(0,q*.2,0))
    torus(.022,.0065,(.055,-.022,0),mm,g,rot=(pi/2,0,0),n=20,k=8);torus(.022,.0065,(.055,.022,0),mm,g,rot=(pi/2,0,0),n=20,k=8);return g
# ---- giant
TE='#12808a'
class Feather:
    """huge soft feather along a curve given by control points; bends every frame"""
    def __init__(s,par,w=.13,c='#ff7a1c',c2='#ffd08a',n=30):
        s.n=n;s.w=w;s.o=[];m=[mat(c,.6,bump=.3,bs=40,sheen=.4),mat('#d4520c',.6)]
        for q in(-1,1):s.o.append((q,meshobj(np.zeros((2*n,3)),[(i,i+1,n+i+1,n+i) for i in range(n-1)],m[0],par,smooth=True)))
        s.sp=meshobj(np.zeros((n*8,3)),gridfaces(n,8),mat(c2,.5),par)
    def set(s,P_,side=(1,0,0),curl=.35):
        P_=crom(P_,s.n);T_=np.gradient(P_,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None]+1e-9;S_=np.tile(np.asarray(side,float),(s.n,1));S_-=T_*(S_*T_).sum(1)[:,None];S_/=np.linalg.norm(S_,axis=1)[:,None]+1e-9;U=np.cross(T_,S_);u=np.linspace(0,1,s.n);ww=s.w*(np.sin(np.pi*np.clip(u*.93+.05,0,1))**.55)*(1+.10*np.sin(u*58))
        for q,o in s.o:setv(o,np.vstack([P_,P_+S_*(q*ww)[:,None]+U*(curl*ww)[:,None]-T_*(.5*ww)[:,None]]))
        setv(s.sp,tube_v(P_,s.w*.075*(1-.7*u),8))
def giant(s=1.0,feather=1,**k):
    p=Person('giant',**{**dict(skin='#e89a78',hair='#b8431c',top=TE,cuff='#e8dcc4',pants='#4a3a34',shoe='#8a5a38',s=s,head=1.12,style=None,short=False,wid=1.42,tor=.66,leg=.42,mz=-.142,brow='#b8431c',bw=.013,ez=.022,ex=.082),**k})
    cu=mat('#d8803a',.28,metal=.75,em=.04);fur=mat('#f2e6cc',.95,bump=1.0,bs=30,sheen=.5);g=p.hc;b=p.bod;hr=mat('#c84e20',.6,bump=.7,bs=26)
    for a in np.linspace(0,2*pi,13)[:-1]:ball(.115,(math.cos(a)*p.tw*.42,math.sin(a)*p.td*.54,p.tor-.045),fur,b,seg=14)
    for q in(-1,1):
        ball(.20,(q*(p.tw/2+.12),0,p.tor-.05),cu,b,seg=24,scale=(1,1,.8));[ball(.028,(q*(p.tw/2+.12)+.15*math.cos(a),-.15*abs(math.sin(a))-.03,p.tor-.02),mat('#ffd9a0',.3,metal=.6),b,seg=10) for a in(.4,1.57,2.7)]
        box((p.tw*.50,.40,.14),(0,0,-p.leg*.24),fur,p.legs[0 if q<0 else 1][2],bev=.06,seg=4)
        box((.29,.29,.12),(0,0,-.17),fur,p.arms[0 if q<0 else 1][3],bev=.05,seg=4)
    box((p.tw*1.06,p.td*1.12,.13),(0,0,.10),D('#5a3420',.6),b,bev=.03);cyl(.12,.12,.05,(0,-p.td*.56-.01,.10),cu,b,rot=(pi/2,0,0));cyl(.07,.07,.06,(0,-p.td*.56-.02,.10),mat('#ff7a1c',.3,coat=.5),b,rot=(pi/2,0,0))
    # helmet
    H=p.H/2;box((p.W*1.16,p.D*1.16,.10),(0,0,H-.045),cu,g,bev=.04,seg=4);d=ball(.5,(0,0,H-.03),cu,g,scale=(p.W*1.10,p.D*1.10,.62),seg=36);box((.07,p.D*1.10,.05),(0,0,H+.26),mat('#a85a22',.3,metal=.7),g,bev=.02)
    for i in range(7):ball(.024,(-p.W*.5+p.W*i/6,-p.D*.585,H-.045),mat('#ffd9a0',.3,metal=.6),g,seg=10)
    for q in(-1,1):box((.09,p.D*.62,.30),(q*p.W*.565,.03,H-.20),cu,g,bev=.035,seg=4)
    # beard and moustache
    for q in(-1,1):
        box((.20,.10,.085),(q*.095,-p.D/2-.035,-.062),hr,g,bev=.04,rot=(0,q*.30,0),seg=4);box((.12,.09,.075),(q*.21,-p.D/2-.03,-.115),hr,g,bev=.035,rot=(0,q*.75,0),seg=4);box((.075,.24,.24),(q*(p.W/2+.005),-p.D*.28,-.11),hr,g,bev=.03,seg=4)
    box((p.W*1.04,.12,.11),(0,-p.D/2+.02,-p.H/2-.015),hr,g,bev=.05,seg=4);[box((.15,.13,.20),(x,-p.D/2-.005,-p.H/2-.085-.05*(x==0)),hr,g,bev=.05,seg=4,rot=(0,x*-1.2,0)) for x in(-.17,0,.17)]
    box((.11,.09,.09),(0,-p.D/2-.035,-.015),mat('#f08a72',.5),g,bev=.04,seg=4)
    p.fe=Feather(g,.13) if feather else None
    if p.fe:
        cyl(.055,.045,.10,(0,-.02,H+.27),mat('#a85a22',.3,metal=.7),g)
        def ex(s_,q,t):
            a=q.get('fs',0);d_=q.get('fd',0);z=.05*math.sin(t*2.2);p.fe.set([(0,-.02,H+.30),(a*.2,.10,H+.62+z*.3),(a*.5+z,-.10-.10*d_,H+.86-.10*d_),(a*.8+z*1.5,-.45-.15*d_,H+.84-.35*d_),(a+z*2,-.74-.12*d_,H+.60-.75*d_)])
        p.extra=ex
    return p
BASE['fs']=0;BASE['fd']=0
# ---- soldiers (one mesh, instanced)
def soldier():
    if 'sol' not in _HH:
        t=mat(TE,.65,bump=.4,bs=40);cu=mat('#d8803a',.3,metal=.7);sk=mat('#eab08a',.5);ink=mat('#1d1412',.5);O=[box((.60,.34,.58),(0,0,.80),t,bev=.05),box((.62,.36,.08),(0,0,.58),D('#5a3420'),bev=.02),box((.50,.46,.44),(0,0,1.34),sk,bev=.07,seg=4),ball(.31,(0,0,1.50),cu,scale=(1,.95,.85),seg=20),box((.60,.56,.07),(0,0,1.50),cu,bev=.03),box((.05,.05,.22),(0,0,1.83),mat('#ff7a1c',.6),bev=.02,rot=(.3,0,0))]
        for q in(-1,1):O+=[box((.26,.30,.52),(q*.15,0,.26),D('#4a3a34'),bev=.04),box((.21,.21,.56),(q*.41,-.03,.78),t,bev=.05),box((.18,.18,.14),(q*.41,-.03,.47),sk,bev=.04),box((.045,.02,.075),(q*.095,-.232,1.37),ink,bev=.01),box((.10,.02,.022),(q*.095,-.234,1.445),ink,bev=.004,rot=(0,q*.2,0))]
        O.append(box((.12,.02,.02),(0,-.234,1.24),ink,bev=.004));_HH['sol']=hidden(join(O,'soldier'))
    return _HH['sol']
_HH={}
def banner():
    if 'ban' not in _HH:_HH['ban']=hidden(join([cyl(.035,.03,3.1,(0,0,0),D('#6a4a30'),seg=10),box((.95,.03,1.15),(.50,0,2.45),mat(TE,.7),bev=.01),box((.16,.05,.62),(.50,0,2.45),mat('#ff7a1c',.6),bev=.06,rot=(0,.35,0)),ball(.08,(0,0,3.14),mat('#d8803a',.3,metal=.7),seg=12)],'banner'))
    return _HH['ban']
def army(rows=8,cols=12,y0=0,gap=1.05,x0=0,ban=4,clear=0):
    o=[];r=random.Random(2)
    for j in range(rows):
        for i in range(cols):
            x=(i-(cols-1)/2)*gap+x0+r.uniform(-.06,.06);y=y0+j*gap*1.1+r.uniform(-.06,.06)
            if abs(x)<clear:continue
            o.append((dup(soldier(),(x,y,0),r.uniform(-.06,.06)),x,y,r.random()))
            if ban and (i*3+j*5)%ban==0:o.append((dup(banner(),(x+.42,y,0)),x+.42,y,r.random()))
    return o
def field(k=1.0):
    meshobj([(-120,-40,-.02),(120,-40,-.02),(120,120,-.02),(-120,120,-.02)],[(0,1,2,3)],mat('#5a7a3e',1,var=.25));m=mat('#3e5a48',1)
    for x,y,s in[(-30,70,20),(6,80,24),(40,72,21),(-60,85,28),(66,90,30)]:ball(s,(x,y,-s*.70),m,scale=(1.5,1,.95),seg=36)
def dtown(seed=0,n=7,lit=1,**k):r=dusk(**k);street(seed=seed,lit=lit,n=n);return r
# ---- wind
def streaks(n=40,c='#ffffff',e=.9,seed=1,w=.012,l=.9):
    r=random.Random(seed);m=glow(c,e);L=[(box((w,l,w),(0,0,0),m,bev=0),r.uniform(0,2*pi),r.uniform(.25,1),r.random(),r.uniform(.7,1.3)) for _ in range(n)]
    for o,*_ in L:o.visible_shadow=False;o.visible_diffuse=False
    def f(t,target,dirn=(0,-1,0),R_=2.4,D_=7,speed=1.6,on=1,out=0):
        """streaks run into (or out of) target from direction dirn"""
        T_=V(target);d=V(dirn).normalized();a=d.cross(V((0,0,1)));a=a.normalized() if a.length>.01 else V((1,0,0));b=d.cross(a)
        for o,th,rr,p,v in L:
            u=(t*speed*v+p)%1;o.hide_render=not on
            if not on:continue
            z=u if out else 1-u;q=T_+d*(D_*z+.15)+(a*math.cos(th+u*1.2)+b*math.sin(th+u*1.2))*(R_*rr*(z**1.15)+.05);dr=(q-T_).normalized();o.location=q;o.rotation_euler=dr.to_track_quat('Y','Z').to_euler();s_=min(1,u*6)*min(1,(1-u)*6)+.001;h_=min(1.0,max(.12,((q-sc.camera.location).length-.6)/4.5));o.scale=(s_*h_,s_*min(1,h_*1.6),s_*h_)
    return f
def puffs(n=16,c='#fff0e4',seed=1,em=.25):
    r=random.Random(seed);m=mat(c,1,em=em);L=[(ball(1,(0,0,-50),m,seg=16),r.uniform(0,2*pi),r.uniform(.5,1),r.random()) for _ in range(n)]
    def f(e,pos,R_=1.5,s=.35,up=.5,life=1.0,flat=.4):
        for o,a,q,p in L:
            u=(e-p*.12)/life
            if u<=0 or u>=1:o.hide_render=True;continue
            o.hide_render=False;k=1-(1-u)**3;o.location=(pos[0]+math.cos(a)*R_*q*k,pos[1]+math.sin(a)*R_*q*k*flat*2,pos[2]+up*p*k+.1);z=s*(.5+.8*p)*min(1,u*8)*(1-u*u)+.001;o.scale=(z,z,z*.9)
    return f
def shake(t,t0,a=.10,d=4.0):
    e=t-t0
    if e<0:return V((0,0,0))
    k=a*math.exp(-e*d);return V((k*math.sin(e*71),0,k*math.sin(e*59+1)))
def pot(par,p,c='#c8d0dc'):
    g=empty(par,(0,0,p.H/2));m=mat(c,.25,metal=.6);cyl(p.W*.60,p.W*.62,.27,(0,0,-.05),m,g,bev=.03);torus(p.W*.61,.022,(0,0,-.045),m,g,n=36,k=8);box((.42,.055,.035),(p.W*.60+.2,0,.13),D('#2a2a34',.5),g,bev=.015);return g
def crowd(L):
    """list of (person,x,y,yaw,face) -> acts"""
    return [Act(p,x=x,y=y,yaw=yw).K(-1,'rest',f) for p,x,y,yw,f in L]
def leanall(k,axis='X',names=('dup',)):
    for o in bpy.data.objects:
        if o.name.startswith('dup') and not o.hide_render:
            if 'r0' not in o:o['r0']=o.rotation_euler.z
            o.rotation_euler=(MX.Rotation(k,3,axis)@MX.Rotation(o['r0'],3,'Z')).to_euler()
def moonworld():
    W=world('#05060f','#0a0c1c',.6,stars=5,mid=.5);light('SUN',(0,0,0),4.6,'#fff2dc',.01,look=(.75,.55,-.42));light('SUN',(0,0,0),.9,'#8aa8ff',.4,look=(-.5,.8,-.3))
    g=mat('#b8b6c4',1,bump=.9,bs=1.6,var=.18);n=60;r=random.Random(4);C=[(r.uniform(-9,9),r.uniform(1.5,22),r.uniform(.5,1.7)) for _ in range(26)]+[(-2.7,-1.4,.7),(2.6,-.8,.6)]
    v=[];X=np.linspace(-14,14,n);Y=np.linspace(-7,24,n)
    for y in Y:
        for x in X:
            z=-.012*(x*x+(y-2)**2*.6)*.35+.05*math.sin(x*1.3)*math.sin(y*1.1)
            for a,b,q in C:
                d=math.hypot(x-a,y-b)/q
                if d<1.35:z+=q*(.28*math.exp(-((d-1)/.17)**2)-.30*max(0,1-d*d))
            v.append((x,y,z))
    meshobj(v,gridfaces(n,n,closed=False,cap=False),g)
def earth(loc,s):
    m=bpy.data.materials.new('earth');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.7;n.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],n.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.50;e[0].color=(*lin('#1a62c8'),1);e[1].position=.53;e[1].color=(*lin('#4aa850'),1);x=e.new(.66);x.color=(*lin('#d8c078'),1)
    n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=2.8;n2.inputs['Detail'].default_value=6;n2.inputs['Distortion'].default_value=1.2;L.new(tc.outputs['Object'],n2.inputs['Vector']);mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.54;mr.inputs['From Max'].default_value=.66;L.new(n2.outputs['Fac'],mr.inputs['Value']);mx=N.new('ShaderNodeMixRGB');L.new(mr.outputs[0],mx.inputs[0]);L.new(cr.outputs[0],mx.inputs[1]);mx.inputs[2].default_value=(1,1,1,1);L.new(mx.outputs[0],b.inputs['Base Color']);L.new(mx.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.22;b.inputs['Roughness'].default_value=.8
    o=ball(1,loc,m,seg=64);o.scale=(s,s,s);h=ball(1,loc,mat('#6ab4ff',1,em=1.0,alpha=.16),seg=48);h.scale=(s*1.06,)*3;return o
