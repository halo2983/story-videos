"""Episode 2: living shadows, the Night (a star-filled giant Milo), sunrise."""
from kit2 import *
from shapely.geometry import Point,Polygon,LineString
from shapely import affinity as AF
from shapely.ops import unary_union,triangulate
SHOTS.clear()
def _v(o):o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False;return o
E_=lambda x,z,a,b,r=0:AF.rotate(AF.scale(Point(x,z).buffer(1,24),a,b),r)
PG=lambda *p:Polygon(p)
CP=lambda pts,w:LineString(pts).buffer(w,12)
def TP(pts,w0,w1,n=14):
    P_=crom([(x,z,0) for x,z in pts],n);w=np.linspace(w0,w1,n);return unary_union([LineString([P_[i][:2],P_[i+1][:2]]).buffer(float((w[i]+w[i+1])/2),10) for i in range(n-1)])
def flat(par,g,m,y=0):
    """flat piece of any shape, facing the camera (-y)"""
    gs=list(g.geoms) if hasattr(g,'geoms') else [g];V_=[];F_=[]
    for q in gs:
        if q.is_empty:continue
        c=list(q.exterior.coords)[:-1]
        if not q.exterior.is_ccw:c=c[::-1]
        k=len(V_);V_+=[(x,0,z) for x,z in c];F_.append(tuple(range(k,k+len(c))))
    o=_v(meshobj(V_,F_,m,par,smooth=False));o.location=(0,y,0);return o
def addglow(c,e):
    q=('ADDG',c,e)
    if q in MATS:return MATS[q]
    m=bpy.data.materials.new('addg');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;N.remove(N['Principled BSDF']);t=N.new('ShaderNodeBsdfTransparent');em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(*lin(c),1);em.inputs[1].default_value=e;a=N.new('ShaderNodeAddShader');L.new(t.outputs[0],a.inputs[0]);L.new(em.outputs[0],a.inputs[1]);L.new(a.outputs[0],N['Material Output'].inputs[0]);m.cycles.emission_sampling='NONE';MATS[q]=m;return m
INK='#07051c'
class Shade:
    """a living shadow: flat black pieces with a glowing rim; parts hang on joints"""
    def __init__(s,rim='#7a5cff',rw=.028,par=None,re_=1.3):
        s.g=empty(par);s.m=glow(INK,1.0);s.rm=glow(rim,re_);s.rw=rw;s.j={'root':s.g};s.eyes=[];s.off=0
    def joint(s,n,loc,par='root'):s.j[n]=empty(s.j[par],(loc[0],0,loc[1]));return s
    def add(s,g,j='root',rim=1):
        flat(s.j[j],g,s.m,0)
        if rim:flat(s.j[j],g.buffer(s.rw,8),s.rm,.012)
        return s
    def eye(s,x,z,a,b,j='root',c='#fff2c0',r=0,e=2.2):s.eyes.append(flat(s.j[j],E_(x,z,a,b,r),glow(c,e),-.006));return s
    def lit(s,g,j='root',c='#fff2c0',e=1.6):return flat(s.j[j],g,glow(c,e),-.006)
    def rot(s,n,a):s.j[n].rotation_euler=(0,a,0)
    def hide(s,h):
        for o in s.g.children_recursive:
            if o.type!='EMPTY':o.hide_render=h
    def at(s,x,y,z,k=1,sx=1,yaw=0,roll=0):s.g.location=(x,y,z);s.g.scale=(k*sx,k,k);s.g.rotation_euler=(0,roll,yaw)
def bear():
    s=Shade('#ff9a4a');s.joint('head',(0,1.06));s.joint('L',(-.40,.86)).joint('R',(.40,.86))
    s.add(unary_union([E_(0,.52,.46,.56),E_(-.24,.08,.19,.15),E_(.24,.08,.19,.15)]))
    for n,q in(('L',-1),('R',1)):s.add(unary_union([TP([(0,0),(q*.24,.16),(q*.34,.46)],.17,.13),E_(q*.35,.52,.15,.13)]+[PG((q*.35+d-.022,.60),(q*.35+d+.022,.60),(q*.35+d*1.3,.74)) for d in(-.09,-.03,.03,.09)]),n)
    s.add(unary_union([E_(0,.10,.34,.30),E_(-.25,.34,.12,.12),E_(.25,.34,.12,.12),E_(0,.0,.20,.17)]),'head');s.eye(-.13,.17,.045,.034,'head',r=-18).eye(.13,.17,.045,.034,'head',r=18)
    t=[(-.15,-.01)]+[(-.15+.3*i/8,-.01-(.05 if i%2 else 0)) for i in range(9)]+[(.15,-.01),(.10,-.12),(0,-.14),(-.10,-.12)];s.lit(Polygon(t).buffer(0),'head','#ffb04a',1.2);return s
def bear_t(s,t,k=1):s.rot('head',.08*math.sin(t*3.1));s.rot('L',-.15+.22*k*math.sin(t*4.2));s.rot('R',.15-.22*k*math.sin(t*4.2+.6))
def dragon():
    s=Shade('#36c8ff');s.joint('neck',(-.22,.62));s.joint('head',(-.42,.86),'neck');s.joint('jaw',(-.02,-.03),'head');s.joint('w1',(.02,.72)).joint('w2',(.14,.70)).joint('tail',(.42,.34))
    W=lambda k:Polygon([(0,0),(.10*k,.55),(.42*k,1.02),(.60*k,.98),(1.25*k,.92),(1.06*k,.66),(1.10*k,.42),(.84*k,.44),(.76*k,.18),(.55*k,.26),(.40*k,.0),(.2*k,.06)]).buffer(.012)
    s.add(W(.95),'w2');s.add(TP([(-.06,.0),(.24,-.14),(.52,-.06),(.74,.18),(.66,.36)],.17,.035).union(PG((.56,.32),(.80,.36),(.66,.56))),'tail')
    s.add(unary_union([E_(.12,.46,.42,.30,-10)]+[TP([(x,.32),(x+d,.16),(x-.02,.02)],.12,.07) for x,d in((-.10,.08),(.32,.10))]+[CP([(x-.02,.02),(x-.14,.0)],.045) for x in(-.10,.32)]))
    s.add(unary_union([TP([(.10,-.06),(-.20,.12),(-.22,.48),(-.40,.84)],.20,.10)]+[PG((x,z),(x+.10,z+.03),(x+.13,z+.16)) for x,z in((-.06,.26),(-.10,.44),(-.18,.62))]),'neck')
    s.add(CP([(.04,-.03),(-.42,-.09)],.05),'jaw')
    s.add(unary_union([E_(.02,.04,.20,.14),PG((.02,.14),(-.44,.08),(-.50,-.0),(-.42,-.03),(.02,-.04)),PG((.02,.12),(.12,.10),(.36,.34)),PG((-.06,.14),(.04,.13),(.20,.40)),PG((.12,.0),(.18,-.08),(.30,.02))]+[PG((-.40+.09*i,-.01),(-.34+.09*i,-.01),(-.37+.09*i,-.09)) for i in range(4)]),'head');s.eye(-.05,.075,.045,.026,'head','#8af4ff',r=-20)
    s.add(W(1.15),'w1');s.fire=[_v(ball(1,(0,0,-90),glow(c,1.5),seg=14)) for c in(['#36c8ff','#9af0ff','#ffffff']*6)];return s
def dragon_t(s,t,fire=0,k=1):
    f=math.sin(t*6.5);s.rot('w1',-.25+.42*f*k);s.rot('w2',-.05+.40*f*k);s.rot('neck',.07*math.sin(t*2.4));s.rot('head',.10*math.sin(t*2.4+1)-.18*fire);s.rot('jaw',-.10-.45*fire-.05*math.sin(t*5));s.rot('tail',.20*math.sin(t*2.8))
    bpy.context.view_layer.update();M=s.j['head'].matrix_world
    for i,o in enumerate(s.fire):
        u=(t*2.6+i/18)%1;o.hide_render=not fire
        if fire:p=M@V((-.50-1.5*u,-.03-.01*i/18,-.06+.22*u*math.sin(i*2.4+t*9)));o.location=p;z=(.05+.17*u)*(1-u**4)*M.to_scale().x+.001;o.scale=(z,.02,z)
def chicken():
    s=Shade('#ffd23f',.024);s.joint('head',(-.22,.66));s.joint('wing',(.06,.46)).joint('L',(-.04,.20)).joint('R',(.12,.20))
    for n in 'LR':s.add(unary_union([CP([(0,0),(0,-.17)],.018)]+[CP([(0,-.17),(d,-.19)],.015) for d in(-.09,-.03,.05)]),n)
    s.add(unary_union([E_(.04,.38,.30,.22),TP([(-.12,.42),(-.20,.56),(-.22,.68)],.15,.10)]+[TP([(.26,.42),(.42,.56),(.40+d,.74+.05*i)],.07,.03) for i,d in enumerate((.12,.02,-.08))]))
    s.add(unary_union([E_(0,.05,.115,.115),PG((-.10,.07),(-.25,.02),(-.09,.0)),E_(-.04,.17,.04,.05),E_(.02,.19,.04,.05),E_(.07,.16,.035,.045),E_(-.10,-.06,.03,.05)]),'head');s.eye(-.035,.075,.026,.026,'head')
    s.add(unary_union([E_(.12,-.02,.17,.09,-14)]),'wing');return s
def chicken_t(s,t,k=1,run=0):
    s.rot('head',.30*max(0,math.sin(t*7))*k);s.rot('wing',-.5*abs(math.sin(t*22))*k)
    for n,q in(('L',0),('R',pi)):s.rot(n,.75*run*math.sin(t*26+q))
def lion():
    s=Shade('#ffb02e');s.joint('head',(0,.82));mane=Polygon([(math.cos(a)*(.42+.09*(i%2)),math.sin(a)*(.42+.09*(i%2))) for i,a in enumerate(np.linspace(0,2*pi,33)[:-1])]).buffer(.02)
    s.add(unary_union([E_(0,.34,.36,.36),E_(-.20,.06,.16,.10),E_(.20,.06,.16,.10),TP([(.28,.24),(.58,.20),(.66,.52)],.06,.04),E_(.67,.60,.09,.11)]));s.add(mane.union(unary_union([E_(-.24,.34,.11,.11),E_(.24,.34,.11,.11)])),'head');s.eye(-.13,.08,.052,.036,'head',r=-16).eye(.13,.08,.052,.036,'head',r=16)
    s.lit(PG((-.05,-.02),(.05,-.02),(0,-.07)),'head');s.lit(Polygon([(-.16,-.13),(-.10,-.17),(-.06,-.13),(0,-.16),(.06,-.13),(.10,-.17),(.16,-.13),(.10,-.27),(0,-.30),(-.10,-.27)]).buffer(0),'head','#ffb02e',1.1);return s
def monster():
    """the giant's shadow: horns, huge grin, claws and his feather"""
    s=Shade('#ff3f6a',.030,re_=1.5);s.joint('head',(0,1.10));s.joint('jaw',(0,-.05),'head');s.joint('L',(-.55,1.02)).joint('R',(.55,1.02));s.joint('fe',(0,.36),'head');s.joint('a',(-.20,.18)).joint('b',(.20,.18))
    for n in 'ab':s.add(unary_union([CP([(0,0),(0,-.10)],.13),E_(0,-.14,.17,.07)]),n)
    s.add(unary_union([Polygon([(-.66,1.06),(-.40,1.22),(.40,1.22),(.66,1.06),(.46,.40),(.34,.10),(-.34,.10),(-.46,.40)]).buffer(.05)]))
    for n,q in(('L',-1),('R',1)):s.add(unary_union([TP([(0,0),(q*.34,-.16),(q*.46,-.52)],.17,.13),E_(q*.47,-.58,.17,.15)]+[PG((q*.47+d-.035,-.66),(q*.47+d+.035,-.66),(q*.47+d*1.25+q*.02,-.90)) for d in(-.12,-.04,.04,.12)]),n)
    s.add(TP([(0,0),(.05,.22),(.24,.46),(.50,.50)],.09,.03),'fe')
    s.add(unary_union([E_(0,.12,.38,.29),PG((-.36,.16),(-.22,.32),(-.62,.56)),PG((.36,.16),(.22,.32),(.62,.56))]),'head');s.add(Polygon([(-.34,.02),(.34,.02),(.28,-.16),(.12,-.24),(-.12,-.24),(-.28,-.16)]).buffer(.02),'jaw')
    s.eye(-.15,.17,.085,.040,'head','#ffdf6a',-22,2.4).eye(.15,.17,.085,.040,'head','#ffdf6a',22,2.4)
    x=np.linspace(-.27,.27,13);s.m1=s.lit(Polygon([(-.29,.05)]+[(a,(.06 if i%2 else -.03)) for i,a in enumerate(x)]+[(.29,.05),(.18,-.06),(0,-.09),(-.18,-.06)]).buffer(0),'head','#ff5a4a',1.5);return s
def monster_t(s,t,open_=0,k=1,run=0,arms=0):
    s.j['jaw'].location.z=-.05-.30*open_;s.m1.scale=(1,1,1+3.4*open_);s.m1.location.z=-.02-.05*open_;s.rot('head',.06*math.sin(t*3));s.rot('L',.12*math.sin(t*3.4)*k+arms*1.5);s.rot('R',-.12*math.sin(t*3.4+.5)*k-arms*1.5);s.rot('fe',.25*math.sin(t*4))
    for n,q in(('a',0),('b',pi)):s.rot(n,.8*run*math.sin(t*20+q))
# ------------------------------------------------------------------ night town
def night2(k=1.0,fill=1.0,stars=3.0):
    return dusk(k=.52*k,fill=.52*fill,front=1.3,stars=stars,sun=(-.45,-.9,-.5),c=('#060a30','#1a2a7a','#4a66cc'),cl=('#3a50b0','#222f7c'),warm='#8fb0ff')
def lampglow(ys=(1,5.9),e=70,x=2.72):
    for y in ys:
        for q in(-1,1):light('POINT',(q*x*.96,y+.0,3.3),e,'#ffb45a',.25)
def ntown(seed=1,n=7,k=1.0,e=70,**kw):
    r=night2(k,**kw);street(night=1,lit=1,seed=seed,n=n);lampglow(e=e);return r
def wall(y=3.0,w=14,h=6.2,k=1.0,c='#d8b890',roof=1):
    """big pale wall lit by a warm lamp: the shadow stage"""
    night2(.9);meshobj([(-30,-20,0),(30,-20,0),(30,y,0),(-30,y,0)],[(0,1,2,3)],mat('#6a6a86',.9,bump=.5,bs=3,var=.10));m=mat(c,.95,bump=.5,bs=5,var=.05);box((w,.5,h),(0,y+.25,h/2),m,bev=.03)
    st=[box((1.25,.10,.52),(-w/2+.65+1.3*i+(.65 if j%2 else 0),y-.01,.35+.62*j),mat('#c8a47c',.95,bump=.5,bs=6),bev=.05) for j in range(2) for i in range(int(w/1.3))];join(st);box((w+.4,.8,.28),(0,y+.2,h+.1),mat('#8a6a7a',.9),bev=.06)
    [box((.62,.85,.5),(-w/2+.6+1.25*i,y+.2,h+.45),mat('#a88a90',.9),bev=.05) for i in range(int(w/1.25))]
    light('AREA',(-1.6,-4.6,2.4),560*k,'#ffc47a',1.4,look=(0,y,2.4));light('AREA',(2.6,-3.6,1.6),110*k,'#8fa8ff',2,look=(0,1,1.2));dup(lampost(1),(-3.0,1.6,0));light('POINT',(-3.0,1.4,3.4),60*k,'#ffb45a',.2)
def pool(x0,y0,y1,w0,w1,x1=None):
    """dark strip on the ground from the feet to the wall"""
    x1=x0 if x1 is None else x1;o=_v(meshobj([(x0-w0,y0,.012),(x0+w0,y0,.012),(x1+w1,y1,.012),(x1-w1,y1,.012)],[(0,1,2,3)],glow(INK,1.0),smooth=False));return o
# ------------------------------------------------------------------ the Night itself
_SM={}
def starmat(sc_=1.0,rim='#5a78ff',e=1.0):
    k=(sc_,rim,e)
    if k in _SM:return _SM[k]
    m=bpy.data.materials.new('stars');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];I=b.inputs;I['Base Color'].default_value=(0,0,0,1);I['Roughness'].default_value=1;I['Specular IOR Level'].default_value=0;I['Emission Strength'].default_value=e
    g=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc_,)*3;L.new(g.outputs['Position'],mp.inputs[0])
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.09;n.inputs['Detail'].default_value=4;L.new(mp.outputs[0],n.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],cr.inputs[0]);q=cr.color_ramp.elements;q[0].position=.36;q[0].color=(*lin('#05061e'),1);q[1].position=.70;q[1].color=(*lin('#3a2a8a'),1);x=q.new(.52);x.color=(*lin('#0e1450'),1)
    out=cr.outputs[0]
    for s_,r_,c in((.55,.10,(1,1,1,1)),(1.3,.09,(.75,.85,1,1))):
        v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=s_;L.new(mp.outputs[0],v.inputs['Vector']);mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=r_*.35;mr.inputs['From Max'].default_value=r_;mr.inputs['To Min'].default_value=1;mr.inputs['To Max'].default_value=0;L.new(v.outputs['Distance'],mr.inputs['Value']);mx=N.new('ShaderNodeMixRGB');mx.blend_type='ADD';L.new(mr.outputs[0],mx.inputs[0]);L.new(out,mx.inputs[1]);mx.inputs[2].default_value=c;out=mx.outputs[0]
    lw=N.new('ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.28;pw=N.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=1.6;L.new(lw.outputs['Facing'],pw.inputs[0]);mx=N.new('ShaderNodeMixRGB');mx.blend_type='ADD';L.new(pw.outputs[0],mx.inputs[0]);L.new(out,mx.inputs[1]);mx.inputs[2].default_value=(*[min(1,c*1.0) for c in lin(rim)],1);L.new(mx.outputs[0],I['Emission Color']);m.cycles.emission_sampling='NONE';_SM[k]=m;return m
def nightmilo(s=30,sc_=None,eye=2.6,rim='#5a78ff'):
    """Milo made of the night sky: same shape, glowing eyes, red clothespin of light"""
    p=milo(s=s,ink='#fff4cf');sm=starmat(sc_ or 14/s*1.0,rim);ink=mat('#fff4cf',.5);W_=glow('#fff4cf',eye);red=glow('#ff3a4a',1.1)
    pin=set(p.pin.children_recursive)
    for o in p.root.children_recursive:
        if o.type!='MESH':continue
        _v(o)
        ms=o.data.materials
        for i in range(len(ms)):
            if o in pin:ms[i]=red if 'metal' not in ms[i].name else red
            elif ms[i]==ink:ms[i]=W_
            else:ms[i]=sm
    p.pin.location.z-=.022;return p
def starfingers():
    from ep1 import fingers
    g,A_,B_=fingers();sm=starmat(1.6)
    for o in g.children_recursive:
        if o.type=='MESH':
            _v(o)
            for i in range(len(o.data.materials)):o.data.materials[i]=sm
    return g,A_,B_
def bruno(**k):
    p=Person('bruno',**{**dict(skin='#d8925e',hair='#2a1a14',top='#ff4d5a',pants='#2c3a70',shoe='#f4f2ee',style='side',wid=1.55,tor=.72,leg=.44,head=.92,s=1.08,short=True,brow='#2a1a14',bw=.011),**k})
    for q in(-1,1):box((.13,.06,.05),(q*.06,-p.D/2-.02,-.060),mat('#2a1a14',.6),p.hc,bev=.02,rot=(0,q*.25,0))
    for a in p.arms:box((.34,.32,.26),(0,0,-.05),p.sk,a[2],bev=.10,seg=4);box((.30,.29,.24),(0,0,-.17),p.sk,a[3],bev=.09,seg=4)
    box((p.tw*1.03,p.td*1.08,.10),(0,0,.09),D('#2a2430'),p.bod,bev=.02);cyl(.10,.10,.04,(0,-p.td*.55,.09),mat('#ffd23f',.3,metal=.7),p.bod,rot=(pi/2,0,0));return p
def bus():
    g=empty();y=mat('#ffc21a',.3,coat=.6,em=.16);k=D('#23242e',.5);w=glow('#ffe6a0',1.2);box((1.5,3.6,1.35),(0,0,1.02),y,g,bev=.16,seg=4);box((1.54,3.3,.10),(0,0,.80),k,g,bev=.02);box((1.2,.06,.62),(0,-1.80,1.28),w,g,bev=.05);box((1.0,.06,.20),(0,-1.81,1.60),k,g,bev=.02);text('MOON',.17,(0,-1.85,1.60),glow('#ffd23f',1.4),g,ext=.001)
    for q in(-1,1):
        for i in range(4):box((.05,.60,.50),(q*.76,-1.25+i*.80,1.28),w,g,bev=.03)
        for y_ in(-1.1,1.1):cyl(.32,.32,.24,(q*.72+(.0 if q>0 else -.0)-.12,y_,.34),k,g,rot=(0,pi/2,0))
        ball(.11,(q*.52,-1.80,.72),glow('#fff6d8',2.2),g,scale=(1,.5,1),seg=16)
    return g
# ------------------------------------------------------------------ day comes back
def sunrise_world():
    """world that can slide between night (0) and golden morning (1)"""
    W,mp,cr=dusk(k=.42,fill=.42,front=1.0,stars=2.0,sun=(-.45,-.9,-.5),c=('#050722','#14205e','#3c55b4'),cl=('#2c3f96','#1c2766'),warm='#8fb0ff');N=W.node_tree.nodes;cc=[n for n in N if n.type=='VALTORGB' and n!=cr][0];st=[n for n in N if n.type=='MAP_RANGE' and abs(n.inputs['To Min'].default_value-2.0)<.01 and n.inputs['To Max'].default_value==0]
    sun=light('SUN',(0,0,0),0,'#ffd9a0',.02,look=(-.35,.85,-.75));fl=light('SUN',(0,0,0),0,'#cfe4ff',.4,look=(.6,.7,-.4));a=[lin(x) for x in('#3c55b4','#14205e','#050722')];b=[lin(x) for x in('#ffe2a8','#7ec4ff','#1f7af0')];ca=[lin(x) for x in('#2c3f96','#1c2766')];cb=[lin(x) for x in('#fff0d8','#ffffff')]
    def f(u,sweep=None):
        L_=lambda p,q:(*[x+(y-x)*u for x,y in zip(p,q)],1);e=cr.color_ramp.elements
        for i in range(3):e[i].color=L_(a[i],b[i])
        q=cc.color_ramp.elements;q[0].color=L_(ca[0],cb[0]);q[1].color=L_(ca[1],cb[1]);N['Background'].inputs[1].default_value=.33+.60*u
        for n in st:n.inputs['To Min'].default_value=2.0*(1-u)
        s_=u if sweep is None else sweep;sun.data.energy=4.6*s_;fl.data.energy=1.0*s_
    return f,sun
def rays(n=9,c='#ffe6a8',e=.55,L=60):
    g=empty();o=[]
    for i in range(n):
        a=2*pi*i/n;m=addglow(c,e*.24);w=.10+.06*(i%3);q=_v(meshobj([(math.cos(b_)*q_,0,math.sin(b_)*q_) for q_,b_ in((14,a-w),(L*3,a-w),(L*3,a+w),(14,a+w))],[(0,1,2,3)],m,g,smooth=False));o.append(q)
    return g
def flower(x,y,c,s=1):
    g=empty(None,(x,y,0));g.scale=(s,s,s);cyl(.012,.012,.22,(0,0,0),D('#3fae4a'),g,seg=8);[ball(.045,(.05*math.cos(a),-.01,.24+.05*math.sin(a)),D(c),g,seg=8,scale=(1,.5,1)) for a in np.linspace(0,2*pi,6)[:-1]];ball(.03,(0,-.03,.24),D('#ffd23f'),g,seg=8);return g
