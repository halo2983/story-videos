"""Episode 5 kit (action look): Old Crag the walking mountain, storm night, peaks with eyes, rubble, bolts. All original designs."""
from kit5 import *
from kit3 import bruno,bus,flower
SHOTS.clear()
AUR=('#8ffcff','#35d6ff','#f0ffff')
FX={}                                                    # what comp.py needs to know about this frame
def KF(t,L,e=ss):
    """keyed dict: [(time,{..}),..] smooth in between"""
    q=dict(L[0][1])
    for (a,_),(b,d) in zip(L,L[1:]):
        u=e(min(1,max(0,(t-a)/(b-a+1e-6))));q.update({k:q.get(k,0)+(v-q.get(k,0))*u for k,v in d.items()})
    return q
snap=lambda u:1-(1-u)**4
def punch(u):return u**3
# ---------------------------------------------------------------- stone
STN={}
def stone(c='#565a80',c2='#30324f',lava='#ff6a1c',snow=.0,sc_=1.0,key='a',moss=None,ck=.55):
    if key in STN:return STN[key]
    m=bpy.data.materials.new('stone');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;I['Roughness'].default_value=.85;I['Specular IOR Level'].default_value=.25
    tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc_,)*3;L.new(tc.outputs['Object'],mp.inputs[0]);co=mp.outputs[0]
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.62;L.new(co,n.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.34;e[0].color=(*lin(c2),1);e[1].position=.66;e[1].color=(*lin(c),1);col=cr.outputs[0]
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.75;bp.inputs['Distance'].default_value=.09/sc_;L.new(n.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],I['Normal'])
    # cracks
    wv=N.new('ShaderNodeTexNoise');wv.inputs['Scale'].default_value=1.8;L.new(co,wv.inputs['Vector']);mx=N.new('ShaderNodeMixRGB');mx.inputs[0].default_value=.30;L.new(co,mx.inputs[1]);L.new(wv.outputs['Color'],mx.inputs[2]);vo=N.new('ShaderNodeTexVoronoi');vo.feature='DISTANCE_TO_EDGE';vo.inputs['Scale'].default_value=ck;L.new(mx.outputs[0],vo.inputs['Vector'])
    mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.006;mr.inputs['From Max'].default_value=.042;mr.inputs['To Min'].default_value=1;mr.inputs['To Max'].default_value=0;L.new(vo.outputs['Distance'],mr.inputs[0]);pw=N.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=1.7;L.new(mr.outputs[0],pw.inputs[0])
    gm=N.new('ShaderNodeMath');gm.operation='MULTIPLY';ms=N.new('ShaderNodeMapRange');ms.inputs['From Min'].default_value=.40;ms.inputs['From Max'].default_value=.56;L.new(wv.outputs['Fac'],ms.inputs[0]);L.new(pw.outputs[0],gm.inputs[0]);L.new(ms.outputs[0],gm.inputs[1])
    ht=N.new('ShaderNodeValue');ht.outputs[0].default_value=1.0;st=N.new('ShaderNodeMath');st.operation='MULTIPLY';L.new(gm.outputs[0],st.inputs[0]);L.new(ht.outputs[0],st.inputs[1]);lr=N.new('ShaderNodeValToRGB');L.new(gm.outputs[0],lr.inputs[0]);q=lr.color_ramp.elements;q[0].color=(*lin(lava),1);q[1].color=(*lin('#ffe08a'),1);q[0].position=.25;L.new(lr.outputs[0],I['Emission Color']);L.new(st.outputs[0],I['Emission Strength'])
    if snow or moss:
        g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],s.inputs[0]);ad=N.new('ShaderNodeMath');ad.operation='ADD';nn=N.new('ShaderNodeMath');nn.operation='MULTIPLY';nn.inputs[1].default_value=.8;L.new(n.outputs['Fac'],nn.inputs[0]);L.new(s.outputs['Z'],ad.inputs[0]);L.new(nn.outputs[0],ad.inputs[1]);k=N.new('ShaderNodeMapRange');k.inputs['From Min'].default_value=1.42-snow;k.inputs['From Max'].default_value=1.52-snow;L.new(ad.outputs[0],k.inputs[0]);mc=N.new('ShaderNodeMixRGB');L.new(k.outputs[0],mc.inputs[0]);L.new(col,mc.inputs[1]);mc.inputs[2].default_value=(*lin(moss or '#dfe8ff'),1);col=mc.outputs[0]
    L.new(col,I['Base Color']);m.cycles.emission_sampling='NONE';STN[key]=(m,ht.outputs[0]);return STN[key]
def rockv(size,seed,cuts=26,sub=4,rough=.05,taper=0):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1);P_=np.array([v.co[:] for v in bm.verts]);F_=[tuple(v.index for v in f.verts) for f in bm.faces];bm.free();r=np.random.default_rng(seed)
    P_=np.sign(P_)*abs(P_)**.62;P_/=abs(P_).max()                     # a rounded block, then chiselled flat
    for _ in range(cuts):
        n=r.normal(size=3);n/=np.linalg.norm(n);d=r.uniform(.74,.98)*np.abs(P_@n).max();o=P_@n-d;P_-=np.outer(np.clip(o,0,None),n)
    P_+=rough*.35*np.stack([np.sin(P_[:,1]*7+seed)*np.cos(P_[:,2]*5),np.sin(P_[:,2]*6+seed*2)*np.cos(P_[:,0]*6),np.sin(P_[:,0]*7+seed)*np.cos(P_[:,1]*5)],1)
    if taper:P_[:,:2]*=(1-taper*(P_[:,2:3]+1)/2)
    return P_*np.array(size)/2,F_
def rock(size,loc,m,par=None,seed=0,rot=None,cuts=26,sub=4,taper=0):
    v,f=rockv(size,seed,cuts,sub,taper=taper);o=meshobj(v,f,m,par,smooth=False,name='rock');o.location=loc
    if rot:o.rotation_euler=rot
    return o
def pine(par,p,s=1,k=0):
    c=['#1f6a58','#2a7a5a','#1a5a54'][k%3];g=empty(par,p);g.scale=(s,)*3;cyl(.05,.04,.35,(0,0,-.05),D('#4a3040'),g,seg=8);m=mat(c,.9,var=.2)
    for j in range(3):cyl(.30-.075*j,.02,.42,(0,0,.18+.22*j),m,g,seg=9,bev=.01)
    return g
class Crag:
    """Old Crag, about 10 units tall at k=1, looks towards -y"""
    B=dict(x=0,y=0,z=0,yaw=0,lean=0,twist=0,side=0,hp=0,hy=0,hr=0,jaw=.0,brow=.5,eye=1,heat=1.4,Lp=.12,Lo=.16,Le=.30,Lf=.35,Rp=.12,Ro=.16,Re=.30,Rf=.35,Ll=0,Rl=0,Lk=0,Rk=0)
    def __init__(s,k=5,trees=1,sub=4):
        s.k=k;m,s.heat=stone(key='crag',ck=.62);sn,h2=stone(key='cragsnow',snow=.42,ck=.62);s.h2=h2;gs,h3=stone(key='cragmoss',snow=.40,moss='#2f6a5c',ck=.62);s.h3=h3;R_=lambda *a,**q:rock(*a,**{'sub':sub,**q})
        s.root=empty();s.root.scale=(k,)*3;s.pel=empty(s.root,(0,0,3.9));R_((2.7,1.9,1.5),(0,0,.1),m,s.pel,1);s.bod=empty(s.pel,(0,0,.5))
        R_((3.2,2.2,2.0),(0,0,.75),m,s.bod,2);R_((4.5,2.8,2.7),(0,-.05,2.35),gs,s.bod,3);R_((1.9,.7,1.5),(-.95,-1.20,2.45),m,s.bod,4,rot=(-.12,.1,.12));R_((1.9,.7,1.5),(.95,-1.20,2.45),m,s.bod,5,rot=(-.12,-.1,-.12))
        s.nk=empty(s.bod,(0,-.35,3.55));s.hd=empty(s.nk,(0,-.25,.25));R_((1.95,1.75,1.75),(0,0,.75),sn,s.hd,6,taper=.18);s.hh=s.hd
        s.br=[];s.ey=[];lv=glow('#ff7a22',3.2);wh=glow('#fff0b0',4.5)
        for q in(-1,1):
            b=empty(s.hd,(q*.42,-.86,1.02));R_((.92,.42,.34),(0,0,0),m,b,8+q);s.br.append((q,b));e=empty(s.hd,(q*.42,-.872,.80));o=nov(box((.52,.10,.17),(0,0,0),lv,e,bev=.05));o2=nov(box((.24,.05,.085),(q*-.05,-.05,0),wh,e,bev=.03));s.ey.append((q,e))
        R_((.36,.50,.62),(0,-.98,.62),m,s.hd,11,taper=.3)
        s.mo=nov(box((.98,.30,.52),(0,-.62,.20),glow('#ff5a14',1.7),s.hd,bev=.08));s.jw=empty(s.hd,(0,-.10,.22));R_((1.45,1.45,.55),(0,-.22,-.22),m,s.jw,12);[R_((.17,.16,.22),(x,-.86,.06),m,s.jw,30+i,sub=2) for i,x in enumerate((-.42,-.15,.13,.41))]
        R_((1.62,.55,.30),(0,-.70,.40),m,s.hd,13)
        s.horn=[]
        for i,(x,y,z,a) in enumerate([(-.55,.1,1.62,.25),(0,.25,1.80,.3),(.55,.05,1.60,.25)]):s.horn.append(R_((.62,.62,.9+a),(x,y,z),sn,s.hd,14+i,taper=.65,sub=3))
        s.arm=[]
        for i,q in enumerate((-1,1)):
            a=empty(s.bod,(q*2.45,0,3.0));R_((1.75,1.75,1.55),(q*.10,0,.18),gs,a,20+i);R_((1.10,1.15,1.7),(q*.12,0,-.85),m,a,22+i);e=empty(a,(q*.12,0,-1.65));R_((1.45,1.45,1.95),(0,0,-.80),m,e,24+i,taper=-.18);h=empty(e,(0,0,-1.95));R_((1.45,1.05,.95),(0,0,-.35),m,h,26+i);fg=[]
            for j in range(4):
                f=empty(h,((j-1.5)*.36,-.10,-.76));R_((.34,.42,.55),(0,0,-.22),m,f,40+j+8*i,sub=2);g=empty(f,(0,0,-.46));R_((.31,.38,.48),(0,0,-.20),m,g,60+j+8*i,sub=2);fg.append((f,g))
            th=empty(h,(-q*.74,-.12,-.20));R_((.38,.42,.75),(0,0,-.30),m,th,80+i,sub=2);s.arm.append((q,a,e,h,fg,th))
            if trees:
                r=random.Random(i);[pine(a,(q*.10+r.uniform(-.6,.6),r.uniform(-.55,.55),.80+r.uniform(-.06,.04)),r.uniform(.6,1.0),j) for j in range(6)]
        s.leg=[]
        for i,q in enumerate((-1,1)):
            l=empty(s.pel,(q*.85,0,-.35));R_((1.35,1.40,1.9),(0,0,-.75),m,l,90+i);n=empty(l,(0,0,-1.65));R_((1.55,1.60,1.75),(0,0,-.75),m,n,92+i,taper=-.15);R_((1.75,2.2,.65),(0,-.25,-1.55),gs,n,94+i);s.leg.append((q,l,n))
    def __call__(s,**kw):
        p={**s.B,**kw};s.p=p;s.root.location=(p['x'],p['y'],p['z']);s.root.rotation_euler=(p.get('pitch',0),p.get('roll',0),p['yaw']);s.bod.rotation_euler=(p['lean'],p['side'],p['twist']);s.nk.rotation_euler=(p['hp'],p['hr'],p['hy']);s.jw.rotation_euler=(p['jaw'],0,0);s.jw.location=(0,-.10,.22-.25*p['jaw'])
        for h in(s.heat,s.h2,s.h3):h.default_value=p['heat']
        for q,b in s.br:b.rotation_euler=(0,q*-p['brow']*.55,0);b.location.z=1.05-.05*p['brow']
        s.mo.hide_render=False
        for q,e in s.ey:
            for o in e.children:o.hide_render=p['eye']<.04
        for q,e in s.ey:e.scale=(1,1,max(.02,p['eye']));e.rotation_euler=(0,q*-p['brow']*.35,0)
        for (q,a,e,h,fg,th),n in zip(s.arm,'LR'):
            a.rotation_euler=(MX.Rotation(q*min(1,max(0,(p[n+'p']-.3)/.9))*p[n+'o'],3,'Z')@MX.Rotation(-q*p[n+'o']*(1-min(1,max(0,(p[n+'p']-.3)/.9))),3,'Y')@MX.Rotation(-p[n+'p'],3,'X')).to_euler();e.rotation_euler=(-p[n+'e'],0,0);h.rotation_euler=(-p.get(n+'w',0),0,0)
            for f,g in fg:f.rotation_euler=(-1.5*p[n+'f'],0,0);g.rotation_euler=(-1.6*p[n+'f'],0,0)
            th.rotation_euler=(-.9*p[n+'f'],q*-.7*(1-p[n+'f'])*-1,q*.6*p[n+'f'])
        for (q,l,n_),n in zip(s.leg,'LR'):l.rotation_euler=(-p[n+'l'],0,0);n_.rotation_euler=(p[n+'k'],0,0)
        bpy.context.view_layer.update()
    def put(s,part,target,off=(0,0,-.5)):
        d=V(target)-s.P(part,off);s.root.location=s.root.location+d;bpy.context.view_layer.update()
    def P(s,part,off=(0,0,0)):
        o=dict(head=s.hd,chest=s.bod,L=s.arm[0][3],R=s.arm[1][3],Le=s.arm[0][2],Re=s.arm[1][2])[part];return o.matrix_world@V(off)
# ---------------------------------------------------------------- places
def storm(k=1.0,front=1.0,hor='#ff6a4a',rim=1.0,stars=1.5):
    """deep blue night, purple middle, ember horizon"""
    r=dusk(k=.62*k,fill=.0,front=0,stars=stars,sun=(.35,-.9,-.42),c=('#070a30','#3a2286',hor),cl=('#8a3f96','#1b2a78'),warm='#7f9cff');light('SUN',(0,0,0),.95*front,'#9ab4ff',.3,look=(-.45,.85,-.60));return r
def sunrim(e=3,c='#5f8cff',look=(-.6,-.8,-.3)):return light('SUN',(0,0,0),e,c,.05,look=look)
def peaks(n=9,y=95,h=30,eyes=0,seed=3,w=17,x0=None,sn=.44):
    """a row of real rock mountains; eyes=1 gives each of them a face"""
    m,ht=stone('#5a5f92','#2a2c58',snow=sn,sc_=.11,key='peak%d'%eyes,ck=.5);ht.default_value=.0;r=random.Random(seed);L=[]
    for i in range(n):
        x=(i-(n-1)/2)*w+r.uniform(-3,3);yy=y+r.uniform(-7,9)+(i%2)*9;hh=h*r.uniform(.75,1.25);v,f=rockv((w*1.75,w*1.3,hh*2),seed*50+i,cuts=46,sub=4,taper=.0);z=np.clip(v[:,2]/hh,0,1);v[:,:2]*=(1-.86*z**.85)[:,None]*1.15+.02;v[:,0]+=.6*np.sin(v[:,2]*.7+i);o=meshobj(v,f,m,None,smooth=False);o.location=(x,yy,-1);E_=[]
        if eyes:
            for q in(-1,1):
                g=empty(None,(x+q*hh*.115,yy-(w*.62*(1-.86*.60**.85)*1.15)-1.0,hh*.60));e=nov(ball(1,(0,0,0),glow('#ff7a22',3.0),g,scale=(hh*.080,.5,hh*.034),seg=20));e.rotation_euler=(0,q*-.32,0);c_=nov(ball(1,(q*-.3,-.35,0),glow('#fff0b0',4.0),g,scale=(hh*.030,.4,hh*.017),seg=14));g.scale=(1,1,.001);E_.append(g)
        L.append((o,E_,V((x,yy,hh)),hh))
    return L
def ground(c='#1c2450',y0=-60,y1=260,w=220,z=-.03):return meshobj([(-w,y0,z),(w,y0,z),(w,y1,z),(-w,y1,z)],[(0,1,2,3)],mat(c,1,var=.2))
def tower(h=9,w=2.2,c='#5a4a86'):
    k=('tw',h,w,c)
    if k not in _H_:
        O=[box((w,w,h),(0,0,h/2),mat(c,.9,bump=.6,bs=5,var=.12),bev=.06)];win=glow('#ffc45a',1.7);r=random.Random(int(h*10))
        for z in np.arange(1.6,h-.8,1.35):
            for x in(-w*.24,w*.24):
                for q in(0,1):
                    if r.random()<.72:O.append(box((.42,.06,.66),(x,-w/2-.01,z),win,bev=.01) if q==0 else box((.06,.42,.66),((-1 if x<0 else 1)*(w/2+.01),x,z),win,bev=.01))
        O.append(box((w*1.12,w*1.12,.3),(0,0,h),mat('#3a2e60',.9),bev=.05));O.append(cyl(w*.80,.03,w*1.5,(0,0,h+.1),mat('#a83a5c',.8,bump=.4,bs=9),seg=4,bev=.01,rot=(0,0,pi/4)));_H_[k]=hidden(join(O,'tower'))
    return _H_[k]
_H_={}
def city(seed=1,n=7,far=1,lamps=70,towers=1,pk=1,**k):
    storm(**k);street(night=1,lit=1,seed=seed,n=n)
    if lamps:
        for y in(1,5.9,10.8):
            for q in(-1,1):light('POINT',(q*2.62,y,3.3),lamps,'#ffae52',.25)
    ground()
    if far:
        r=random.Random(seed+5)
        for i in range(34):
            x=r.uniform(-46,46);y=r.uniform(8,44)
            if abs(x)<9+0*y:x+=math.copysign(9,x)
            if towers and i%3==0:dup(tower([8,11,14][i%9//3],2.4),(x,y,0),r.uniform(-.3,.3))
            else:dup(hs(i%6,1),(x,y,0),r.choice([0,pi/2,-pi/2]),1.15)
    if pk:peaks(9,y=125,h=34)
def lowtown(z=0,R_=46,n=120,seed=2,cx=0,cy=0):
    """the whole town seen from above: warm windows in the dark"""
    r=random.Random(seed);meshobj([(cx-300,cy-300,z-.05),(cx+300,cy-300,z-.05),(cx+300,cy+300,z-.05),(cx-300,cy+300,z-.05)],[(0,1,2,3)],mat('#18204a',1,var=.25));P_=[]
    while len(P_)<n:
        a=r.uniform(0,2*pi);d=R_*math.sqrt(r.random());p=(cx+d*math.cos(a),cy+d*math.sin(a))
        if all((p[0]-q[0])**2+(p[1]-q[1])**2>20 for q in P_):P_.append(p)
    for i,(x,y) in enumerate(P_):
        o=dup(tower([8,11,14][i%3],2.4) if i%7==0 else hs(i%6,1),(x,y,z),r.uniform(0,6.3),1)
    lm=glow('#ffb45a',3.0);[nov(ball(.22,(cx+R_*math.sqrt(r.random())*math.cos(a),cy+R_*math.sqrt(r.random())*math.sin(a),z+3),lm,seg=8)) for a in np.linspace(0,6.28,70)]
def cloudsea(z=0,w=130,c='#c8d4ff',seed=1,amp=3.4,em=.10):
    n=130;x=np.linspace(-w,w,n);y=np.linspace(-26,w*2-26,n);X,Y=np.meshgrid(x,y);r=np.random.default_rng(seed);Z=0*X
    for i in range(46):cx,cy=r.uniform(-w,w),r.uniform(-20,w*2-26);s=r.uniform(4,15);d=np.hypot(X-cx,(Y-cy)*1.3)/s;Z=np.maximum(Z,np.sqrt(np.clip(1-d*d,0,1))*s*.42)
    Z=Z*(amp/4)+.5*np.sin(X*.5+seed)*np.cos(Y*.4);m=mat(c,1,em=em,bump=.6,bs=.5);o=meshobj(np.stack([X,Y,Z+z],-1).reshape(-1,3),gridfaces(n,n,closed=False,cap=False),m);return o
# ---------------------------------------------------------------- broken things
class Rubble:
    """rocks thrown out from a point"""
    def __init__(s,n=40,seed=1,sz=(.08,.42),m=None,par=None,shard=0):
        r=random.Random(seed);m=m or stone('#7a78a0','#3a3a5c',key='rub')[0];stone('#7a78a0','#3a3a5c',key='rub')[1].default_value=0;s.L=[]
        for i in range(n):k=r.uniform(*sz)*(1 if i%5 else 1.5);o=rock((1,.85,.8),(0,0,-90),m,None,200+i%12,sub=2,cuts=14);o.scale=(k,)*3 if not shard else (k*.55,k*.12,k*1.7);s.L.append((o,k,r.uniform(0,2*pi),r.uniform(.25,1),r.uniform(.35,1),r.uniform(-7,7),r.uniform(-7,7)))
    def __call__(s,e,pos,v=7,up=7,g=9.8,z0=None,dir_=None,sp=1.0):
        for o,k,a,q,u,ra,rb_ in s.L:
            o.hide_render=e<=0
            if e<=0:continue
            d=V((math.cos(a)*q*v*sp,math.sin(a)*q*v*sp,up*u));d=d+V(dir_)*(.5+.5*q) if dir_ is not None else d;p=V(pos)+d*e+V((0,0,-.5*g*e*e))
            if z0 is not None and p.z<z0+k*.3:p.z=z0+k*.3;o.rotation_euler=(ra,rb_,a)
            else:o.rotation_euler=(a+ra*e,rb_*e,a)
            o.location=p
class Slabs:
    """the street broken into plates that tilt up around a hit"""
    def __init__(s,R0=1.2,R1=4.2,rings=3,seed=1,c='#59618c'):
        r=random.Random(seed);s.L=[];m=mat(c,.9,bump=.6,bs=6,var=.12)
        for j in range(rings):
            n=9+4*j;rr=R0+(R1-R0)*(j+.5)/rings
            for i in range(n):a=2*pi*(i+.5*(j%2)+r.uniform(-.2,.2))/n;o=box(((R1-R0)/rings*r.uniform(.8,1.05),2*pi*rr/n*r.uniform(.75,.98),.22),(0,0,-9),m,bev=.02,seg=1);s.L.append((o,a,rr*r.uniform(.95,1.06),r.uniform(.15,.55)*(1.1-.25*j),r.uniform(-.2,.2)))
    def __call__(s,u,pos=(0,0,0)):
        for o,a,rr,tl,q in s.L:o.hide_render=u<=0.01;tl=tl*(.18 if math.sin(a)<-.15 else 1);o.location=(pos[0]+math.cos(a)*rr,pos[1]+math.sin(a)*rr,pos[2]-.09+u*rr*0.02+u*tl*.45);o.rotation_euler=(MX.Rotation(a,3,'Z')@MX.Rotation(-tl*u,3,'Y')@MX.Rotation(q*u,3,'X')).to_euler()
def dust(n=22,c='#6a62a0',seed=1,em=.06):return puffs(n,c,seed,em)
def hero(**k):return milo4(pwc=AUR,**k)
def warmgiant(p,e=9000,r=6):return light('POINT',p,e,'#ff7a30',r)
