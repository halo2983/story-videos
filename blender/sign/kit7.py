"""Swords, Rex, the mountain asleep, the real blade. All original designs."""
from kit6 import *
SHOTS.clear()
GD=lambda:mat('#ffc83a',.25,metal=.75,em=.1)
def steel(c='#dfe8f8',e=.10):return mat(c,.28,metal=.35,em=e,coat=.5)
def sword2(L=1.0,w=.12,c='#dfe8f8',gc='#ffc83a',grip='#3a2430',th=None,par=None,e=.10,gem=None,k=1):
    """blade along +z from the guard at 0"""
    g=empty(par);g.scale=(k,)*3;th=th or w*.24;m=steel(c,e);v=[(-w/2,0,0),(0,-th/2,0),(w/2,0,0),(0,th/2,0),(-w*.46,0,L*.80),(0,-th/2,L*.80),(w*.46,0,L*.80),(0,th/2,L*.80),(0,0,L)];meshobj(v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8)],m,g,smooth=False)
    gd=mat(gc,.3,metal=.7,em=.1);hl=max(.18,min(.34,L*.22));box((w*2.5,th*1.9,w*.34),(0,0,-w*.12),gd,g,bev=w*.10);cyl(w*.17+.012,w*.17+.012,hl,(0,0,-hl-w*.2),D(grip),g,seg=12);ball(w*.26+.012,(0,0,-hl-w*.3),gd,g,seg=14)
    if gem:ball(w*.20,(0,-th,-w*.12),glow(gem,1.6),g,seg=12)
    return g
def rustmat():
    if 'rust' not in STN:
        m=bpy.data.materials.new('rust');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;I['Roughness'].default_value=.95;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=16;n.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],n.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.36;e[0].color=(*lin('#3e2a26'),1);e[1].position=.64;e[1].color=(*lin('#8c5432'),1);x=e.new(.52);x.color=(*lin('#8d8a92'),1);L.new(cr.outputs[0],I['Base Color']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=1;b.inputs['Distance'].default_value=.012;L.new(n.outputs['Fac'],b.inputs['Height']);L.new(b.outputs[0],I['Normal'])
        v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=17;L.new(tc.outputs['Object'],v.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.01;r.inputs['From Max'].default_value=.10;r.inputs['To Min'].default_value=1;r.inputs['To Max'].default_value=0;L.new(v.outputs['Distance'],r.inputs[0]);h=N.new('ShaderNodeValue');h.outputs[0].default_value=0;mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(r.outputs[0],mu.inputs[0]);L.new(h.outputs[0],mu.inputs[1]);I['Emission Color'].default_value=(*lin('#8ffcff'),1);L.new(mu.outputs[0],I['Emission Strength']);m.cycles.emission_sampling='NONE';STN['rust']=(m,h.outputs[0])
    return STN['rust']
class Little:
    """Milo's sword: tiny, rusty, chipped; the real blade of light inside it can grow (len in units)"""
    def __init__(s,par=None,k=1.0,loc=(0,-.02,-.27)):
        s.g=empty(par,loc);s.g.scale=(k,)*3;s.g.rotation_euler=(pi/2,0,0);m,s.ck=rustmat();s.b=empty(s.g);n=16;z=np.linspace(0,.50,n);r=np.random.default_rng(4);wl=.052*(1-.25*z/.5)-.007*(r.random(n)>.72);wr=.052*(1-.25*z/.5)-.012*(r.random(n)>.80);wl[-1]=.012;wr[-1]=.004;v=[]
        for i in range(n):v+=[(-wl[i],0,z[i]),(0,-.016,z[i]),(wr[i],0,z[i]),(0,.016,z[i])]
        s.rust=meshobj(v,gridfaces(n,4),m,s.b,smooth=False);box((.20,.045,.040),(0,0,-.015),m,s.g,bev=.012);cyl(.026,.026,.17,(0,0,-.20),D('#6a4a34',.95),s.g,seg=12);[torus(.027,.007,(0,0,-.17+.035*i),D('#8a6a4a',.95),s.g,rot=(.3,0,0),n=14,k=6) for i in range(4)];ball(.036,(0,0,-.215),m,s.g,seg=12)
        s.lb=empty(s.g);s.core=nov(box((.050,.014,1),(0,0,.5),glow('#f4ffff',3.2),s.lb,bev=.004));s.edge=nov(box((.105,.030,1.0),(0,.004,.5),mat('#35d6ff',1,em=2.0,alpha=.42),s.lb,bev=.01));s.tip=nov(meshobj([(-.0525,0,0),(.0525,0,0),(0,0,.16)],[(0,1,2)],glow('#d8ffff',2.4),s.lb,smooth=False));s.lt=None;s(0)
    def __call__(s,L=0,rust=1,crack=0,w=1.0):
        h=L<.02;s.L=L;s.w=w
        for o in(s.core,s.edge,s.tip):o.hide_render=h
        s.rust.hide_render=not rust;s.ck.default_value=crack
        if not h:s.core.scale=(w,w,L);s.edge.scale=(w,w,L);s.core.location.z=L/2;s.edge.location.z=L/2;s.tip.location.z=L;s.tip.scale=(w,1,w)
    def tipw(s):return s.g.matrix_world@V((0,0,max(s.L,.5)))
    def basew(s):return s.g.matrix_world@V((0,0,0))
def holds(p,sw,i=1,rx=pi/2,loc=(0,-.02,-.27)):sw.parent=p.arms[i][3];sw.location=loc;sw.rotation_euler=(rx,0,0);return sw
def onback(p,sw,a=.6):sw.parent=p.bod;sw.location=(.26,p.td/2+.09,p.tor+.10);sw.rotation_euler=(MX.Rotation(pi+a,3,'Y')).to_euler();return sw
FL=[('#dfe8f8','#ffc83a',None),('#ffd9e6','#ff4d8a','#ff4d8a'),('#d8ffe8','#38b878','#38ff9a'),('#e8dcff','#8a5af0','#b48aff'),('#fff0d0','#e07a2a','#ffb03a'),('#d8f0ff','#3a8af0','#5ac8ff')]
def fs(i,L=1.0,w=.12,**k):c,g,j=FL[i%6];return sword2(L,w,c,g,gem=j,**k)
class Fire:
    """a flame running along a blade"""
    def __init__(s,par,L=1.0,w=.10,n=11):s.L=L;s.w=w;s.o=[nov(meshobj(np.zeros((9*8,3)),gridfaces(9,8),glow(c,e),par)) for c,e in(('#ff6a1a',1.7),('#ff9a2a',2.0),('#ffd23f',2.4),('#fff3b0',2.8)) for _ in range(5)]
    def __call__(s,t):
        for i,o in enumerate(s.o):
            j=i//5;k=i%5;z0=s.L*(k+.2)/5;h=(.62-.11*j)*(1+.25*math.sin(t*13+i*2.1));u=np.linspace(0,1,9);x=.07*np.sin(t*11+u*4+i)*u;y=-.012*j+0*u;setv(o,tube_v(np.stack([x,y,z0+u*h],1),(s.w*(1.05-.22*j))*np.sin(pi*np.clip(u*.8+.2,0,1))**.8+.002,8,.6,(0,-1,0)))
def rex(**k):
    """tall, golden hair, white coat with red, a big smile"""
    c={**dict(skin='#f2be96',hair='#ffcf3a',top='#f4f2f8',cuff='#e8304a',pants='#7a1a34',shoe='#2a1a2a',s=1.08,head=1.0,style=None,short=False,leg=.74,tor=.68,wid=1.12,brow='#b8801a',bw=.012,mz=-.110,ez=.0),**k};p=round_person(1.8,'rex',**c);b=p.bod;y=-p.td/2;rd=P2('#e8304a',r=.6);gd=GD()
    box((.20,.03,p.tor*.98),(0,y-.004,p.tor*.49),rd,b,bev=.01);[ball(.022,(q*.07,y-.024,.12+.13*i),gd,b,seg=10) for i in range(4) for q in(-1,1)]
    for q,a,u,e in p.arms:box((.33,.34,.13),(q*.02,0,.13),gd,u,bev=.05,seg=4);box((.30,.31,.09),(q*.02,0,.05),rd,u,bev=.03)
    box((p.tw*1.04,p.td*1.10,.10),(0,0,.06),D('#2a1a2a'),b,bev=.02);box((.15,.05,.11),(0,y-.03,.06),gd,b,bev=.02)
    n=12;p.cp=meshobj(np.zeros((n*7,3)),gridfaces(n,7,closed=False,cap=False),P2('#e8304a',r=.7),b)
    g=p.hc;w,d,h=p.W/2,p.D/2,p.H/2;m=mat('#ffcf3a',.4,coat=.2,bump=.3,bs=14);m2=mat('#ffb51f',.4,coat=.2,bump=.3,bs=14);box((p.W*1.08,p.D*.66,p.H*.60),(0,d*.42,h*.42),m,g,bev=.07,seg=4);r=random.Random(3)
    for i in range(7):x=-w*.9+i*w*.30;lock([V(a) for a in((x,-d*.70,h*.92),(x*1.05,-d*1.10,h*1.30),(x*1.1+.04,-d*.6,h*(1.85+.12*(i%2))),(x*1.15+.10,d*.3,h*1.95))],.085,m if i%2 else m2,g,flat=.6,n=14)
    for i in range(6):x=-w*.8+i*w*.32;lock([V(a) for a in((x,-d*.1,h*1.1),(x*1.1,d*.3,h*1.75),(x*1.2+.03,d*1.1,h*1.6),(x*1.2+.05,d*1.7,h*1.0))],.085,m,g,flat=.6,n=14)
    def ex(p_,q_,t):
        z=np.linspace(0,1,n)[:,None]*np.ones((1,7));x=(np.linspace(-1,1,7)[None])*(p.tw*.52)*(1+.35*z);y_=p.td/2+.05+z*(.34+.10*np.sin(t*4+z*3))+.05*np.sin(x*9+t*6)*z;setv(p.cp,np.stack([x,y_,p.tor-.04-z*1.12],-1).reshape(-1,3))
    p.extra=ex;return p
def busw(L=6.2,w=1.15,par=None,k=1):
    """Rex's sword: as long as a bus"""
    g=sword2(L,w,'#e8eefc','#ffc83a','#8a1a34',th=.22,par=par,gem='#ff4060',k=k);gd=GD();[box((w*.16,.25,L*.62),(q*w*.20,0,L*.36),mat('#ff4d62',.4,em=.35),g,bev=.02) for q in(-1,1)];[cyl(.10,.10,.27,(0,.135,.7+i*.95),gd,g,rot=(pi/2,0,0),seg=14) for i in range(5)];cyl(.05,.05,.5,(0,0,-.72),D('#8a1a34'),g,seg=12);return g
# ---------------------------------------------------------------- the mountain asleep
def asleep(C,y=70,z=-27.5,eye=0,x=0,**k):
    C(**{**dict(x=x,y=y,z=z,heat=.0,eye=eye,brow=-.12,jaw=0,hp=.10,lean=.12,Lp=.35,Rp=.35,Lo=.30,Ro=.30,Le=.5,Re=.5,Lf=.8,Rf=.8),**k})
    for q,e in C.ey:
        for o in e.children:o.hide_render=eye<.04
    C.mo.hide_render=eye<.04
class Lids:
    def __init__(s,C):
        m=stone(key='crag',ck=.62)[0];s.o=[(q,rock((.60,.20,.22),(q*.42,-.90,.80),m,C.hd,300+q,sub=3)) for q in(-1,1)];dk=mat('#14142a',.9);s.l=[nov(box((.50,.06,.030),(q*.42,-1.02,.765),dk,C.hd,bev=.01)) for q in(-1,1)]
    def __call__(s,shut):
        for (q,o),l in zip(s.o,s.l):v=shut if not isinstance(shut,(tuple,list)) else shut[0 if q<0 else 1];o.scale=(1,1,max(.02,v));o.location.z=.80+.10*(1-v);l.hide_render=v<.9
def slope(C=None,mood='dusk',n=60,seed=1,sw=1):
    """the foot of the mountain, full of swords"""
    m=stone('#7c78a8','#46447a',snow=.0,key='slope',sc_=.6,ck=.5);m[1].default_value=0;m=m[0];ground('#3f5a5a' if mood!='storm' else '#1c2450',y0=-40);r=random.Random(seed);L=[]
    for i in range(26):
        a=r.uniform(-1,1);y=r.uniform(2.2,11);x=a*(4+y*.9);h=.6+y*.42+r.uniform(-.3,.6);L.append((x,y,h));rock((r.uniform(2.6,4.2),r.uniform(2.2,3.4),h*2),(x,y,0),m,None,400+i,sub=3,taper=.25)
    if sw:
        for i in range(n):
            x,y,h=L[i%26];g=fs(i,r.uniform(.8,2.0),r.uniform(.10,.24));g.location=(x+r.uniform(-1,1),y-1.0+r.uniform(-.6,.4),h*.80+r.uniform(-.1,.7));g.rotation_euler=(pi+r.uniform(.2,.9)*-1,r.uniform(-.5,.5),r.uniform(-.5,.5))
    return L
def eve(k=1.0):
    """gold evening before the mountain wakes"""
    return dusk(k=.92*k,fill=.95,front=1.1,stars=0,sun=(.75,.62,-.42),c=('#3450b8','#b56ab8','#ffb46a'),cl=('#ffd0a8','#c08ac8'),warm='#ffc484')
def evetown(seed=1,n=7,sleeper=1,lit=1):
    eve();street(night=0,lit=lit,seed=seed,n=n);C=None
    if sleeper:C=Crag(5);C.lid=Lids(C);asleep(C);C.lid(1);peaks(9,y=118,h=30,seed=5)
    return C
def dawn7():return dusk(k=.98,fill=1.05,front=1.0,stars=0,sun=(-.65,.70,-.45),c=('#4a86e8','#ffb8c8','#ffe2a0'),cl=('#fff2dc','#ffd8dc'),warm='#ffdca8')
def ppl(i):return [lambda:folk(0,s=.95),lambda:finch(),lambda:folk(1,s=.92),lambda:folk(2,s=1.0),lambda:mum(1),lambda:folk(5,s=.98),lambda:folk(3,s=.95),lambda:teacher(),lambda:folk(4,s=.96),lambda:bruno()][i%10]()
def keyl(x=-1.4,y=-2.6,z=2.2,e=70,c='#ffe0c0',s=1.4,look=(0,0,1.0)):return light('AREA',(x,y,z),e,c,s,look=look)
