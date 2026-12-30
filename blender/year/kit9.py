"""Episode 7: a rainy street that mirrors every light, rain that can stop in mid-air, cars, ducks, a sign with two sides, and the thing that never stopped"""
from kit8 import *
from kit8 import _ex
SHOTS.clear()
def NM(N,L):
    def M(op,*a,cl=0):
        n=N.new('ShaderNodeMath');n.operation=op;n.use_clamp=bool(cl)
        for i,x in enumerate(a):
            if isinstance(x,(int,float)):n.inputs[i].default_value=x
            else:L.new(x,n.inputs[i])
        return n.outputs[0]
    return M
class Road:
    """wet asphalt: puddles are mirrors, drops make rings, white stripes at the crossing"""
    def __init__(s,x0=-3.6,x1=3.6,y0=-90,y1=140,cy=0,cw=1.5,wet=1.0,rain=1.0):
        m=bpy.data.materials.new('road');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;M=NM(N,L);g=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],sp.inputs[0]);X,Y=sp.outputs[0],sp.outputs[1]
        def noise(sc_,d=4,r=.6):n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc_;n.inputs['Detail'].default_value=d;n.inputs['Roughness'].default_value=r;L.new(g.outputs['Position'],n.inputs['Vector']);return n.outputs['Fac']
        def rng(x,a,b,c=0,d=1):q=N.new('ShaderNodeMapRange');q.interpolation_type='SMOOTHSTEP';q.inputs['From Min'].default_value=a;q.inputs['From Max'].default_value=b;q.inputs['To Min'].default_value=c;q.inputs['To Max'].default_value=d;L.new(x,q.inputs[0]);return q.outputs[0]
        big=noise(.42,3);fine=noise(60,3);mid=noise(4,5);pud=rng(big,.545-.06*wet,.60-.06*wet)
        st=M('MULTIPLY',rng(M('ABSOLUTE',M('SUBTRACT',M('FLOORED_MODULO',M('ADD',X,.25),1.0),.5)),.245,.255),rng(M('ABSOLUTE',M('SUBTRACT',Y,cy)),cw+.01,cw-.01));dash=M('MULTIPLY',M('MULTIPLY',rng(M('ABSOLUTE',X),.075,.065),rng(M('ABSOLUTE',M('SUBTRACT',M('FLOORED_MODULO',Y,4.0),2.0)),1.01,1.0)),rng(M('ABSOLUTE',M('SUBTRACT',Y,cy)),cw+1.2,cw+1.21));pt=M('MULTIPLY',M('MAXIMUM',st,dash),rng(mid,.30,.48,.55,1))
        c=N.new('ShaderNodeMixRGB');L.new(pt,c.inputs[0]);a=N.new('ShaderNodeMixRGB');L.new(mid,a.inputs[0]);a.inputs[1].default_value=(.010,.011,.016,1);a.inputs[2].default_value=(.040,.042,.052,1);L.new(a.outputs[0],c.inputs[1]);c.inputs[2].default_value=(.62,.62,.60,1);L.new(c.outputs[0],I['Base Color'])
        ro=M('ADD',M('MULTIPLY',M('SUBTRACT',1.0,pud),.20+.25*(1-wet)),.025);L.new(M('ADD',ro,M('MULTIPLY',mid,.06)),I['Roughness']);I['IOR'].default_value=1.45;I['Specular IOR Level'].default_value=.95;I['Coat Weight'].default_value=.6*wet;I['Coat Roughness'].default_value=.05
        # rings from drops: one cell, one drop, its own beat
        h=M('MULTIPLY',M('MULTIPLY',M('SUBTRACT',1.0,pud),fine),.35);s.T=[]
        for sc_,ra in((1.7,1.1),(3.1,1.5)):
            v=N.new('ShaderNodeTexVoronoi');v.voronoi_dimensions='2D';v.inputs['Scale'].default_value=sc_;L.new(g.outputs['Position'],v.inputs['Vector']);cs=N.new('ShaderNodeSeparateColor');L.new(v.outputs['Color'],cs.inputs[0]);tm=N.new('ShaderNodeValue');s.T.append((tm,ra));ph=M('FRACT',M('ADD',tm.outputs[0],M('MULTIPLY',cs.outputs[0],7.0)));d=v.outputs['Distance'];w_=M('SUBTRACT',d,M('MULTIPLY',ph,.62));env=M('MULTIPLY',M('EXPONENT',M('MULTIPLY',M('MULTIPLY',w_,w_),-260.0)),M('SUBTRACT',1.0,ph));h=M('ADD',h,M('MULTIPLY',M('MULTIPLY',M('SINE',M('MULTIPLY',w_,46.0)),env),.75*rain))
        # one great ring (a step, a hit)
        s.cen=N.new('ShaderNodeCombineXYZ');vm=N.new('ShaderNodeVectorMath');vm.operation='DISTANCE';L.new(g.outputs['Position'],vm.inputs[0]);L.new(s.cen.outputs[0],vm.inputs[1]);s.R=N.new('ShaderNodeValue');s.A=N.new('ShaderNodeValue');q=M('SUBTRACT',vm.outputs['Value'],s.R.outputs[0]);h=M('ADD',h,M('MULTIPLY',M('MULTIPLY',M('SINE',M('MULTIPLY',q,9.0)),M('EXPONENT',M('MULTIPLY',M('MULTIPLY',q,q),-1.6))),s.A.outputs[0]))
        b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=.02;L.new(h,b.inputs['Height']);L.new(b.outputs[0],I['Normal']);L.new(b.outputs[0],I['Coat Normal']);s.o=meshobj([(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],[(0,1,2,3)],m,smooth=False)
    def __call__(s,t,ring=None):
        for tm,ra in s.T:tm.outputs[0].default_value=t*ra
        s.A.outputs[0].default_value=0
        if ring:p,r,a=ring;s.cen.inputs[0].default_value,s.cen.inputs[1].default_value=p[:2];s.R.outputs[0].default_value=r;s.A.outputs[0].default_value=a
def stonemat(c='#6a6878',wet=1):
    k=('STN',c,wet)
    if k in MATS:return MATS[k]
    m=pbr('stn'+c,c,.45-.2*wet,Specular_IOR_Level=.7);N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeNewGeometry');b=N.new('ShaderNodeTexBrick');b.inputs['Scale'].default_value=1.25;b.inputs['Mortar Size'].default_value=.012;b.inputs['Color1'].default_value=(*lin(c),1);b.inputs['Color2'].default_value=(*[x*.7 for x in lin(c)],1);b.inputs['Mortar'].default_value=(.01,.01,.015,1);L.new(tc.outputs['Position'],b.inputs['Vector']);L.new(b.outputs['Color'],I['Base Color']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.01;bp.invert=True;L.new(b.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],I['Normal']);MATS[k]=m;return m
def plaster(c):
    k=('PLS',c)
    if k in MATS:return MATS[k]
    m=pbr('pls'+c,c,.62,Specular_IOR_Level=.4);N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.4,1.4,.35);L.new(tc.outputs['Object'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=8;n.inputs['Roughness'].default_value=.65;L.new(mp.outputs[0],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],r.inputs[0]);e=r.color_ramp.elements;e[0].position=.34;e[0].color=(*[x*.38 for x in lin(c)],1);e[1].position=.60;e[1].color=(*lin(c),1);L.new(r.outputs[0],I['Base Color']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.4;b.inputs['Distance'].default_value=.02;L.new(n.outputs['Fac'],b.inputs['Height']);L.new(b.outputs[0],I['Normal']);MATS[k]=m;return m
WALL=['#b8685a','#d8b078','#5a7a94','#c88a8a','#7a9a7c','#a898b8','#d89a5a','#6a6a92'];TRIM=['#f0e2c8','#8a4a3a','#e8e4da','#f4e8d8','#e8d8b0','#4a3a5a','#5a3a2a','#e8dcc8'];AWN=[('#d83a3a','#f8f0e0'),('#2a8a7a','#f4ecd8'),('#e8a02a','#5a2a1a'),('#3a5ac0','#f4f0e8')]
SGN=[('BAKERY','#ffb050'),('NOODLES','#ff4a5a'),('TEA','#5affc0'),('HOTEL','#ff5ab8'),('BOOKS','#ffd860'),('SOCKS','#5ab8ff'),('CAFE','#ff8a4a'),('TOYS','#b87aff')]
_B={}
def bldg(i,day=0):
    """one house, front at y=0 looking towards -y"""
    i%=8;k_=(i,day)
    if k_ in _B:return _B[k_]
    r=random.Random(i*7+1);w=[5.6,6.4,4.8,6.0,5.2,6.6,5.0,5.8][i];fl=[3,4,3,4,3,3,4,3][i];fh=2.7;g0=3.1;h=g0+fl*fh;O=[];pl=plaster(WALL[i]);tr=pbr('trim%d'%i,TRIM[i],.5);dk=pbr('iron9','#1c1a20',.35,Metallic=.7);gl=pbr('glass9','#0c1420',.05,Coat_Weight=1.0,Specular_IOR_Level=1.0)
    lit=[glow(c,e*(.25 if day else 1),'win') for c,e in(('#ffc060',2.6),('#ffd88a',1.9),('#ff9a4a',2.1),('#ffe8b8',1.5),('#9ad0ff',1.1))]
    O.append(box((w,6,h),(0,3,h/2),pl,None,bev=.03));O.append(box((w+.16,.34,.22),(0,.02,g0),tr,None,bev=.03));O.append(box((w+.30,.50,.30),(0,.0,h-.05),tr,None,bev=.05));O.append(box((w+.1,6.1,.5),(0,3,h+.2),pbr('roof9','#2c2834',.5),None,bev=.05))
    n=[3,3,2,3,2,3,2,3][i];sx=w/n
    for f in range(fl):
        for j in range(n):
            x=-w/2+sx*(j+.5);z=g0+fh*f+1.42;a,b=.92,1.45;on=r.random()<.62;q=r.choice(lit) if on else gl;O.append(box((a+.22,.16,b+.22),(x,-.02,z),tr,None,bev=.02));O.append(box((a,.10,b),(x,-.075,z),q,None,bev=.0));O.append(box((.05,.05,b),(x,-.135,z),tr,None,bev=.008));O.append(box((a,.05,.05),(x,-.135,z+.22),tr,None,bev=.008));O.append(box((a+.42,.30,.09),(x,-.13,z-b/2-.14),tr,None,bev=.02))
            if on and r.random()<.7:
                cu=pbr('cur%d'%(i%3),['#c84a3a','#e8b070','#4a5a9a'][i%3],.9,Emission_Color=['#c84a3a','#e8a050','#4a6ac8'][i%3],Emission_Strength=.35*(1-day));[O.append(box((.20,.03,b-.06),(x+qq*(a/2-.11),-.132,z),cu,None,bev=.01)) for qq in(-1,1)]
            if f==1 and (i+j)%2==0:                          # a small balcony with leaves
                O.append(box((sx*.86,.62,.08),(x,-.38,z-b/2-.22),tr,None,bev=.02));[O.append(cyl(.012,.012,.62,(x-sx*.40+c_*sx*.08,-.66,z-b/2-.18),dk,None,seg=6,bev=.002)) for c_ in range(11)];O.append(box((sx*.86,.04,.04),(x,-.66,z-b/2+.45),dk,None,bev=.01))
                for c_ in range(5):O.append(ball(.13,(x-sx*.32+c_*sx*.16,-.60,z-b/2+.05+.03*(c_%2)),pbr('leaf9',['#2e6a34','#4a8a3a'][c_%2],.6),None,seg=12,scale=(1,.8,.9)))
    for q_ in lit:q_['lamp']=1
    sh=glow('#ffdca0',2.2 if not day else .6,'shop');sh['lamp']=1;fr=pbr('shopf%d'%i,['#3a1c18','#1c3a34','#2a2238','#4a2a14'][i%4],.3,Coat_Weight=.6);O.append(box((w-.5,.16,2.35),(0,-.02,1.30),fr,None,bev=.02))
    dx=(-1 if i%2 else 1)*(w/2-1.05);O.append(box((w-1.95,.06,1.55),(-dx*.36,-.105,1.45),sh,None,bev=0));O.append(box((.95,.08,2.1),(dx,-.10,1.12),pbr('door%d'%i,['#8a2a24','#24584a','#7a5a24','#2a4a8a'][i%4],.35,Coat_Weight=.5),None,bev=.02));O.append(box((.58,.05,.85),(dx,-.15,1.52),sh,None,bev=.01));O.append(ball(.045,(dx+.34,-.17,1.05),GD(),None,seg=12))
    [O.append(box((.05,.05,1.6),(-dx*.36-(w-1.95)/2+(w-1.95)*q/3,-.14,1.45),fr,None,bev=.01)) for q in range(4)]
    for q in range(5):O.append(ball(.13+.04*(q%2),(-dx*.36-(w-2.4)/2+(w-2.4)*q/4,-.13,.86),pbr('ware%d'%q,['#c8542a','#e8c04a','#5a8a4a','#a84a6a','#e8e0d0'][q],.5),None,seg=12,scale=(1,.3,1)))
    c1,c2=AWN[i%4];ns=10
    for q in range(ns):v=[(-w/2+.2+(w-.4)*(q+a)/ns,y,z) for a in(0,1) for y,z in((-.12,2.98),(-1.05,2.46),(-1.06,2.26))];O.append(meshobj(v,[(0,1,4,3),(1,2,5,4)],pbr('awn%s'%(c1 if q%2 else c2),c1 if q%2 else c2,.7),None,smooth=False))
    s,c=SGN[i];nx=w/2-.30;sg=glow(c,5.5 if not day else 1.0,'neon');sg['lamp']=1;n_=len(s);hh_=.50*n_+.25;O.append(box((.14,.72,hh_),(nx,-.55,g0+.75+hh_/2),pbr('sgb','#14121c',.4),None,bev=.03));O.append(box((.05,.05,hh_*.7),(nx,-.1,g0+.75+hh_/2),dk,None,bev=.01))
    for q,ch in enumerate(s):
        for sd in(-1,1):t_=text(ch,.52,(nx+sd*.085,-.55,g0+.75+hh_-.37-.50*q),sg,None,rot=(pi/2,0,sd*pi/2),ext=.012);O.append(t_)
    O.append(cyl(.05,.05,h-.4,(-w/2+.12,-.09,.2),dk,None,seg=10));j=join(O,'house9');j.hide_render=True;_B[k_]=(j,w);return _B[k_]
_L={}
def lamp9(day=0):
    if day in _L:return _L[day]
    dk=pbr('iron9','#1c1a20',.35,Metallic=.7);gm=glow('#ffcc7a',14 if not day else .8,'lamp');gm['lamp']=1;O=[cyl(.13,.10,.35,(0,0,0),dk,None,seg=18),cyl(.055,.045,3.9,(0,0,.3),dk,None,seg=14),tube(crom([(0,0,4.1),(0,-.05,4.5),(0,-.45,4.72),(0,-.85,4.62)],14),.035,10,dk,None),cyl(.06,.26,.20,(0,-.88,4.38),dk,None,seg=20),ball(.17,(0,-.88,4.36),gm,None,seg=18,scale=(1,1,.75)),torus(.075,.02,(0,0,1.2),dk,None,n=20,k=8)];j=join(O,'lamp9');j.hide_render=True;_L[day]=j;return j
def street9(mood='night',rain=1,dim=0,cy=0,y0=-60,y1=66,gap=0,far=1,lamps=((-1,-6),(1,3.5),(-1,12),(1,21)),e=150,wires=1,skip=(),moon=1,wet=1.0):
    """road along y, houses on both sides, the end of the street open to the mountains"""
    S=type('S',(),{})();day=mood=='morning'
    if mood=='night':dusk(k=.50,fill=0,front=0,stars=.5,sun=(0,1,-1),c=('#070c2c','#16295a','#4a6a8c'),cl=('#5a7a98','#18204a'),warm='#000000');light('SUN',(0,0,0),3.4,'#a8c4ff',.05,look=(-.30,-.80,-.52));light('SUN',(0,0,0),.8,'#a89cff',.4,look=(.6,.6,-.6));grade(hd=70,hs=9,hmax=.72,haze=(.11,.17,.30),bloom=.13,ev=.95,sat=.96)
    elif day:dusk(k=1.75,fill=0,front=0,stars=0,sun=(0,1,-1),c=('#4a86e0','#ffc0b0','#ffe0a0'),cl=('#fff4e4','#f0b8c0'),warm='#000000');light('SUN',(0,0,0),7.5,'#ffcf98',.04,look=(-.50,-.80,-.60));light('SUN',(0,0,0),1.2,'#b8ccff',.5,look=(.5,.7,-.6));grade(hd=150,hs=20,hmax=.55,haze=(1.05,.80,.62),bloom=.12,ev=.70)
    if mood=='fog':dusk(k=1.15,fill=0,front=0,stars=0,sun=(0,1,-1),c=('#8a949c','#a4adb0','#b8bfbe'),cl=('#b0b8ba','#98a2a8'),warm='#000000');light('SUN',(0,0,0),1.0,'#dfe8ea',.6,look=(-.3,-.5,-.8));grade(hd=17,hs=2.5,hmax=.94,haze=(.42,.47,.48),bloom=.06,ev=.35,sat=.55,warm=.2);day=True;kb=0
    S.lp=[];S.lo=[];S.wi=[];S.road=Road(cy=cy,rain=rain,wet=wet);kb=stonemat('#8a8698' if not day else '#b0a89c',wet)
    for q in(-1,1):box((2.3,230,.16),(q*4.75,25,.02),kb,None,bev=.03);box((.16,230,.19),(q*3.66,25,.02),pbr('kerb','#9a98a8',.3),None,bev=.03)
    i=0;S.B=[]
    for q in(-1,1):
        y=y0;j=0 if q<0 else 3
        while y<y1:
            m,w=bldg(j*5+(q>0)*3+j//8,day)
            if not any(a<y+w/2<b and s_ in(0,q) for a,b,s_ in skip):o=dup(m,(q*5.85,y+w/2,.08),q*-pi/2);S.B.append(o)
            y+=w+.02+(gap if j%4==3 else 0);j+=1
    for q in(-1,1):
        for y in np.arange(y0+4,y1,9.0):S.lo.append((y+(4.5 if q>0 else 0),dup(lamp9(day),(q*3.95,y+(4.5 if q>0 else 0),.1),q*-pi/2),q))
    if not day:
        S.lp=[(y,light('POINT',(q*2.9,y,4.05),e,'#ffb45a',.18),e) for q,y in lamps]
        for q,y,c in((-1,1.5,'#ff5a78'),(1,9,'#4ad0ff'),(1,-3,'#ffa04a'),(-1,17,'#c07aff')):S.lp.append((y,light('POINT',(q*4.7,y,5.4),e*.42,c,.4),e*.42))
    if wires:
        for y in np.arange(-22,40,8.5):
            u=np.linspace(-1,1,15);z=6.6+.9*(u**2);tube(np.stack([u*5.7,np.full(15,y)+u*1.2,z],1),.012,5,pbr('wire','#0c0a10',.6),None);S.wi.append((y,[nov(ball(.062,(a*5.7,y+a*1.2,b-.09),glow(['#ffd070','#ff8a5a','#8ae0ff','#ffd070'][n_%4],9 if not day else 1.5,'bulb'),None,seg=8)) for n_,(a,b) in enumerate(zip(u[1:-1],z[1:-1]))]))
    if far:
        mountains(y=170,w=420,h=80,seed=3,dip=.35);mountains(y=-260,w=420,h=70,seed=6,dip=.3)
        if moon and not day:S.mn=nov(ball(17,(26,330,118),glow('#fff4d8',5)))
    S.t=lambda t,ring=None:S.road(t,ring);_dark(S,day);return S
def _dark(S,day):
    """S.dark(y): every light further away than y is out"""
    offm={}
    def off(me):
        if me.name in offm:return offm[me.name]
        n=me.copy()
        for i,m in enumerate(n.materials):
            if m and m.get('lamp'):n.materials[i]=pbr('dead','#0b0d16',.12,Coat_Weight=.8)
        offm[me.name]=n;return n
    on={}
    def dark(y,keep=None,flick=1.0):
        for a,l,e in S.lp:l.data.energy=(e if a<y else 0)*flick
        for a,o in [(o.location.y,o) for o in S.B]+[(a,o) for a,o,_ in S.lo]:
            on.setdefault(o.name,o.data);k=a<y;o.data=on[o.name] if k else off(on[o.name])
        for a,L in S.wi:
            for o in L:o.hide_render=not a<y
    S.dark=dark;S.moon=None
class Rain:
    """n drops in a box round a point. k=1 falling streaks, k=0 every drop hangs still and round"""
    def __init__(s,n=2600,box_=((-5,5),(-3,14),(0,7)),seed=1,big=1.0,glass=0):
        g=np.random.default_rng(seed);n=int(n*(1 if HQ['hair']>.9 else .5));s.b=np.array(box_,float);s.p=g.random((n,3));s.sz=g.uniform(.6,1.35,n)*big;s.sp=g.uniform(.85,1.15,n)
        bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1);v=np.array([x.co[:] for x in bm.verts]);f=np.array([[a.index for a in q.verts] for q in bm.faces]);bm.free();glass=glass or big>1.2;s.sz=s.sz/(big if big>1.2 else 1)*(1.15 if big>1.2 else 1);s.v=v;s.n=n;F_=(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,3)
        m=pbr('rain9','#cfe4ff',.03,Transmission_Weight=.95,IOR=1.33,Emission_Color='#a8ccff',Emission_Strength=.035) if glass else pbr('rain8','#a8ccf4',.05,Coat_Weight=1,Emission_Color='#b8d4ff',Emission_Strength=.22,Alpha=.75);me=bpy.data.meshes.new('rain');me.vertices.add(n*len(v));me.loops.add(len(F_)*3);me.polygons.add(len(F_));me.loops.foreach_set('vertex_index',F_.ravel().astype(np.int32));me.polygons.foreach_set('loop_start',np.arange(0,len(F_)*3,3,dtype=np.int32));me.polygons.foreach_set('loop_total',np.full(len(F_),3,np.int32));me.polygons.foreach_set('use_smooth',[True]*len(F_));me.update();me.materials.append(m);s.o=link(bpy.data.objects.new('nomask_rain',me));s.o.visible_shadow=False;s.o.visible_diffuse=False
    def __call__(s,fall,k=1.0,wind=.10,push=None,near=.7):
        """fall = how far the rain has fallen so far (metres); k = 1 streak .. 0 round drop"""
        lo,hi=s.b[:,0],s.b[:,1];z=(s.p[:,2]*(hi[2]-lo[2])-fall*s.sp)%(hi[2]-lo[2])+lo[2];P_=np.stack([s.p[:,0]*(hi[0]-lo[0])+lo[0]+wind*(z-lo[2])*k,s.p[:,1]*(hi[1]-lo[1])+lo[1],z],1);sc_=np.ones(s.n)
        if push:                                            # (centre, radius of the empty shell, how strongly)
            c,r,a=push;d=P_-np.array(c);l=np.linalg.norm(d,axis=1)+1e-6;q=np.where(l<r,(r-l)*a,0);P_+=d/l[:,None]*q[:,None]
        cm=np.array(sc.camera.location) if sc.camera else np.zeros(3);dc=np.linalg.norm(P_-cm,axis=1);sc_=np.clip((dc-near*.5)/near,0,1);w=(.0042+.0135*(1-k)**1.5)*s.sz*sc_;ln=(.0145*(1-k)**1.5*1.25+.20*k)*s.sz*sc_
        if k>.02:far_=np.clip(dc/9,.7,2.0);w=w*far_
        V_=s.v[None]*np.stack([w,w,ln],1)[:,None,:]
        if k<.6:V_[...,0]*=1-.30*np.clip(s.v[None,:,2],0,1)*(1-k);V_[...,1]*=1-.30*np.clip(s.v[None,:,2],0,1)*(1-k)
        V_[...,0]+=wind*k*V_[...,2];setv(s.o,(P_[:,None]+V_).reshape(-1,3))
# ---------------------------------------------------------------- the sign
class Paddle:
    """STOP on one side, GO on the other. It follows his right hand"""
    def __init__(s,p,i=1,k=1.0):
        s.p=p;s.i=i;s.g=empty();s.show_go=0;s.f=empty(s.g);s.g.scale=(k,)*3;n=8;a=np.arange(8)*pi/4+pi/8;wh=pbr('sgw','#fff8ee',.35,Emission_Color='#fff8ee',Emission_Strength=.06,Coat_Weight=.5)
        def octo(R0,d,y,m):v=[(math.cos(b)*R0,y+q*d/2,math.sin(b)*R0) for q in(-1,1) for b in a];return meshobj(v,[tuple(range(8))[::-1],tuple(range(8,16))]+[(j,(j+1)%8,8+(j+1)%8,8+j) for j in range(8)],m,s.h,smooth=False)
        s.h=empty(s.f,(0,0,.62));octo(.305,.034,0,wh);s.red=pbr('sgr','#e01822',.28,Emission_Color='#ff1a1a',Emission_Strength=.30,Coat_Weight=.8);s.gr=pbr('sgg','#12a848',.28,Emission_Color='#1aff6a',Emission_Strength=.45,Coat_Weight=.8);octo(.268,.012,-.0135,s.red);octo(.268,.012,.0135,s.gr);w2=pbr('sgt','#ffffff',.4,Emission_Color='#ffffff',Emission_Strength=.22);text('STOP',.215,(0,-.0215,-.004),w2,s.h,ext=.004).data.offset=.0045;ru=pbr('rustb','#2c2422',.7,Metallic=.4);NN=ru.node_tree.nodes;nz_=NN.new('ShaderNodeTexNoise');nz_.inputs['Scale'].default_value=9;nz_.inputs['Detail'].default_value=8;rr_=NN.new('ShaderNodeValToRGB');rr_.color_ramp.elements[0].position=.38;rr_.color_ramp.elements[0].color=(.010,.010,.012,1);rr_.color_ramp.elements[1].position=.66;rr_.color_ramp.elements[1].color=(.12,.040,.016,1);ru.node_tree.links.new(nz_.outputs['Fac'],rr_.inputs[0]);ru.node_tree.links.new(rr_.outputs[0],NN['Principled BSDF'].inputs['Base Color']);s.cov=octo(.300,.010,.0270,ru);text('GO',.30,(0,.0215,-.004),w2,s.h,rot=(pi/2,0,pi),ext=.004).data.offset=.006;cyl(.0165,.0165,.52,(0,0,-.16),woodmat(),s.f,seg=16,bev=.004);ball(.026,(0,0,-.17),pbr('sgk','#e01822',.4),s.f,seg=16);p.also=getattr(p,'also',[])+[o for o in s.g.children_recursive if o.type=='MESH']
    def __call__(s,yaw=0,pitch=0,roll=0,turn=0,off=(0,0,0),em=.30,back=.02,at=None):
        """yaw: where STOP looks (0 = towards -y); pitch: top leans back; roll; turn = pi shows GO"""
        h=(V(at) if at is not None else V(s.p.hands[s.i].g.matrix_world@V((0,0,-.065))))+V(off);s.g.location=h;s.g.rotation_euler=(MX.Rotation(yaw,3,'Z')@MX.Rotation(pitch,3,'X')@MX.Rotation(roll,3,'Y')).to_euler();s.f.rotation_euler=(0,0,turn);s.cov.hide_render=bool(s.show_go)
        for m,v in((s.red,em),(s.gr,back)):m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
    def tip(s):return s.g.matrix_world@V((0,0,.62))
# ---------------------------------------------------------------- cars
def loftY(K,m,par,n=40,k=56,name='car'):
    """keys (y, half width, z low, z high, corner exponent) -> smooth shell along y"""
    y,a,z0,z1,e=smoothz(K,n);t=np.linspace(0,2*np.pi,k,endpoint=False);C,S_=np.cos(t),np.sin(t);R_=[]
    for i in range(n):q=2/e[i];x=np.sign(C)*abs(C)**q*a[i];z=np.sign(S_)*abs(S_)**q*(z1[i]-z0[i])/2+(z1[i]+z0[i])/2;R_.append(np.stack([x,np.full(k,y[i]),z],1))
    return uvloft(np.array(R_)[::-1],m,par,name=name)
def paint9(c):return pbr('paint9'+c,c,.22,Coat_Weight=1.0,Coat_Roughness=.03,Metallic=.25,Specular_IOR_Level=.7)
CH=lambda:pbr('chrome9','#d8dce4',.10,Metallic=1.0)
def wheel9(par,x,y,r=.33,w=.20):
    g=empty(par,(x,y,r));q=1 if x>0 else -1;ty=pbr('tyre','#0e0d10',.7);h=empty(g);torus(r-.075,.085,(0,0,0),ty,h,rot=(0,pi/2,0),n=40,k=14,scale=(1,1,1.25));cyl(r*.60,r*.60,.10,(q*.0,0,0),pbr('hub','#c8ccd4',.2,Metallic=.9),h,seg=28,rot=(0,q*pi/2,0));ball(r*.26,(q*.10,0,0),CH(),h,seg=16,scale=(.5,1,1));[box((.03,r*.95,.045),(q*.095,0,0),CH(),h,bev=.008,rot=(a,0,0)) for a in(0,pi/3,2*pi/3)];return h
def car9(c='#e83a3a',lights=1,top=1,seat=0):
    """a small round car, front towards -y. top=0: open car"""
    g=empty();b=empty(g);m=paint9(c);gl=pbr('glassc','#101826',.03,Coat_Weight=1.0,Specular_IOR_Level=1.0,Alpha=.82);s=type('C',(),{})();s.g=g;s.b=b
    loftY([(-1.78,.40,.34,.52,3),(-1.74,.62,.28,.66,3.2),(-1.50,.76,.24,.82,3.4),(-.90,.81,.22,.93,3.6),(0,.83,.21,.97,3.8),(.95,.82,.22,.96,3.6),(1.52,.76,.26,.88,3.3),(1.78,.60,.34,.72,3),(1.82,.38,.42,.60,3)],m,b)
    if top:loftY([(-.72,.52,.84,.90,3),(-.62,.60,.84,1.02,3),(-.28,.66,.84,1.38,3.2),(.05,.67,.84,1.46,3.2),(.70,.66,.84,1.45,3.2),(1.12,.61,.84,1.18,3),(1.32,.52,.84,.90,3)],gl,b,name='glass');loftY([(-.32,.55,1.375,1.42,3),(-.22,.60,1.36,1.475,3),(.10,.625,1.36,1.52,3),(.66,.62,1.36,1.51,3),(.86,.57,1.33,1.43,3)],m,b,n=20);[tube(crom(P_,8),.030,8,m,b) for q in(-1,1) for P_ in([(q*.60,-.62,.93),(q*.60,-.42,1.20),(q*.575,-.24,1.42)],[(q*.665,.28,.92),(q*.665,.28,1.20),(q*.60,.28,1.45)],[(q*.60,1.16,.93),(q*.61,1.0,1.20),(q*.575,.80,1.42)])]
    else:loftY([(-.62,.60,.90,.96,3),(-.5,.64,.70,.985,3),(.9,.64,.70,.985,3),(1.02,.60,.90,.96,3)],pbr('inside','#2a1614',.6),b,n=16);tube(crom([(-.62,-.60,.92),(-.60,-.42,1.26),(.60,-.42,1.26),(.62,-.60,.92)],24),.022,8,CH(),b);box((1.12,.012,.30),(0,-.50,1.09),pbr('wind9','#bfe0ff',.02,Alpha=.18,Coat_Weight=1),b,bev=0,rot=(-.35,0,0));torus(.16,.016,(-.30,-.28,1.04),pbr('wheel_','#1a1214',.4),b,rot=(1.0,0,0),n=30,k=8);box((1.12,.20,.42),(0,.62,1.02),pbr('seat','#e8dcc8',.5),b,bev=.08)
    s.w=[wheel9(g,q*.72,y) for q in(-1,1) for y in(-1.12,1.12)]
    for q in(-1,1):
        cyl(.155,.165,.06,(q*.50,-1.70,.62),CH(),b,seg=30,rot=(pi/2,0,0));ball(.130,(q*.50,-1.735,.62),glow('#fff0c8',lights*9+.6,'head'),b,seg=22,scale=(1,.45,1));ball(.085,(q*.58,1.76,.64),glow('#ff2a1a',3.0,'tail'),b,seg=16,scale=(1,.4,1));ball(.045,(q*.70,-1.52,.52),glow('#ff9a2a',1.6),b,seg=12);box((.03,.16,.03),(q*.85,.10,.74),CH(),b,bev=.01);ball(.075,(q*.84,-.46,.98),m,b,seg=14,scale=(1,.6,.8))
        for y in(-1.12,1.12):torus(.385,.045,(q*.775,y,.36),m,b,rot=(0,pi/2,0),n=36,k=10)
    tube(crom([(-.66,-1.66,.34),(-.40,-1.84,.34),(.40,-1.84,.34),(.66,-1.66,.34)],24),.05,12,CH(),b);tube(crom([(-.66,1.66,.38),(-.40,1.88,.38),(.40,1.88,.38),(.66,1.66,.38)],24),.05,12,CH(),b);[box((.42,.03,.022),(0,-1.76,.48+.055*i),CH(),b,bev=.006) for i in range(3)]
    def f(pos=(0,0,0),rot=(0,0,0),dive=0,spin=0,bz=0):
        g.location=pos;g.rotation_euler=rot;b.rotation_euler=(dive,0,0);b.location=(0,0,bz)
        for h in s.w:h.rotation_euler=(spin,0,0)
    s.f=f;return s
def truck9(c='#e8e2d4',c2='#d8482a'):
    g=empty();b=empty(g);s=type('T',(),{})();s.g=g;s.b=b;m=paint9(c2);m2=paint9(c);ch=CH();box((2.3,2.2,1.25),(0,1.1,1.05),m,b,bev=.14,seg=5);box((2.2,1.7,1.35),(0,1.30,2.25),m,b,bev=.20,seg=5);box((1.96,.06,.92),(0,.45,2.30),pbr('glassc','#101826',.03,Coat_Weight=1.0),b,bev=.03,rot=(-.10,0,0));box((2.2,.42,.10),(0,.36,2.88),m,b,bev=.03,rot=(.2,0,0));box((2.45,5.6,2.75),(0,5.3,2.25),m2,b,bev=.06);box((2.46,5.0,.32),(0,5.3,1.55),m,b,bev=.02);text('SOCKS',.95,(-1.236,5.3,2.55),pbr('trt','#d8482a',.4),b,rot=(pi/2,0,-pi/2),ext=.01,font='/home/claude/kit/mont.ttf');text('SOCKS',.95,(1.236,5.3,2.55),pbr('trt','#d8482a',.4),b,rot=(pi/2,0,pi/2),ext=.01,font='/home/claude/kit/mont.ttf')
    [box((1.15,.06,.045),(0,-.03,.82+.095*i),ch,b,bev=.012) for i in range(8)];box((1.32,.05,.86),(0,.005,1.15),pbr('grd','#120f14',.5),b,bev=.02);box((2.4,.16,.30),(0,-.06,.52),ch,b,bev=.06)
    for q in(-1,1):
        for z in(1.02,1.42):cyl(.165,.175,.08,(q*.88,.02,z),ch,b,seg=30,rot=(pi/2,0,0));ball(.142,(q*.88,-.05,z),glow('#fff0c8',10,'head'),b,seg=22,scale=(1,.4,1))
        cyl(.06,.06,1.7,(q*1.02,2.12,2.1),ch,b,seg=16);box((.06,.20,.44),(q*1.26,.50,2.25),ch,b,bev=.03);tube([(q*1.1,.55,2.0),(q*1.26,.50,2.1)],.018,8,ch,b)
    s.w=[wheel9(g,q*.98,y,.50,.3) for q in(-1,1) for y in(1.05,4.6,6.4)]
    def f(pos=(0,0,0),rot=(0,0,0),dive=0,spin=0):
        g.location=pos;g.rotation_euler=rot;b.rotation_euler=(dive,0,0);b.location=(0,0,-.10*abs(dive)/.06*(dive>0))
        for h in s.w:h.rotation_euler=(spin,0,0)
    s.f=f;return s
# ---------------------------------------------------------------- ducks
def duck9(k=1.0,baby=0,seed=0):
    g=empty();g.scale=(k,)*3;b=empty(g,(0,0,.23));c1,c2=(('#f0b820','#ffe878') if baby else('#e8e4dc','#ffffff'));m=pbr('dk%d'%baby,c2,.85);orr=pbr('beak','#ff8a1c',.35,Coat_Weight=.4);bk=pbr('dogk','#17100e',.12,Coat_Weight=1.0)
    y,a,c,cz=smoothz([(-.20,.03,.03,.02),(-.16,.11,.11,.01),(-.02,.165,.150,0),(.14,.135,.115,.02),(.25,.06,.05,.07),(.29,.012,.012,.10)],22);t=np.linspace(0,2*np.pi,30,endpoint=False);R_=np.array([np.stack([np.cos(t)*p,np.full(30,q),np.sin(t)*r+z],1) for q,p,r,z in zip(y,a,c,cz)])[::-1];o=uvloft(R_,m,b);furball(o,c1,c2,7000 if baby else 9000,.050 if baby else .034,seed=seed,par=b,flow=(0,1,-.1),droop=.5 if baby else .85)
    nk=.10 if baby else .22;h=empty(b,(0,-.13,.10+nk))
    if not baby:o=tube(crom([(0,-.10,.04),(0,-.15,.14),(0,-.14,.26),(0,-.13,.32)],14),np.linspace(.085,.062,14),18,m,b);furball(o,c1,c2,2600,.026,seed=2,par=b,flow=(0,.4,-1))
    hr=.115 if baby else .098;o=ball(hr,(0,-.01,.05),m,h,seg=26,scale=(1,1.05,.98));fo=furball(o,c1,c2,5200 if baby else 4200,.036 if baby else .022,seed=3,par=h,flow=(0,1,.3),droop=.5);fo.location=o.location;j=empty(h,(0,-hr*.82,.035));bu=uvloft(np.array([np.stack([np.cos(t)*w_,np.full(30,-q),np.sin(t)*h_+.006*q/.1],1) for q,w_,h_ in((-.02,.044,.030),(.03,.046,.022),(.075,.050,.013),(.10,.040,.009),(.112,.012,.004))]),orr,j);jl=empty(j,(0,0,-.012));uvloft(np.array([np.stack([np.cos(t)*w_,np.full(30,-q),np.sin(t)*h_-.008],1) for q,w_,h_ in((-.02,.036,.012),(.03,.038,.010),(.07,.038,.007),(.088,.010,.003))]),orr,jl)
    for q in(-1,1):ball(.0205 if baby else .0165,(q*hr*.74,-hr*.66,.072),bk,h,seg=16);nov(ball(.006,(q*hr*.74+.004,-hr*.66-.015,.080),glow('#ffffff',3),h,seg=8))
    W=[];L_=[]
    for q in(-1,1):
        w_=empty(b,(q*.135,-.05,.04));o=ball(.10,(q*.012,.07,-.01),m,w_,seg=20,scale=(.30,1.25,.75));fo=furball(o,c1,c2,5200,.050,seed=5,par=w_,flow=(0,1,-.15),droop=.6);fo.location=o.location;W.append((q,w_));l=empty(g,(q*.070,.01,.14));cyl(.013,.011,.12,(0,0,-.125),orr,l,seg=8);ft=meshobj([(0,.02,0),(-.055,-.085,0),(-.018,-.075,0),(0,-.10,0),(.018,-.075,0),(.055,-.085,0),(0,.02,.014),(-.055,-.085,.008),(0,-.10,.008),(.055,-.085,.008)],[(0,1,2,3,4,5),(6,9,8,7),(0,6,7,1),(5,9,6,0),(1,7,8,3,2),(3,8,9,5,4)],orr,l,smooth=False);ft.location=(0,0,-.133);L_.append((q,l))
    def f(pos=(0,0,0),yaw=0,t=0,walk=1,hx=0,hy=0,hr_=0,q_=0,flap=0,fr=4.2,wet=0,pitch=0,roll=0,ph=0):
        a=t*fr*pi+seed*1.3+ph;g.location=(pos[0],pos[1],pos[2]+walk*.012*abs(math.sin(a)));g.rotation_euler=(pitch,roll+.16*walk*math.sin(a),yaw+.07*walk*math.sin(a));h.rotation_euler=(hx+.06*walk*math.sin(a*2),hr_-.12*walk*math.sin(a),hy);jl.rotation_euler=(q_*.55,0,0);b.scale=(1,1,1)
        for q,l in L_:l.rotation_euler=(walk*.60*math.sin(a+(0 if q>0 else pi)),0,0)
        for q,w_ in W:w_.rotation_euler=(0,q*(-flap*(.9+.6*math.sin(t*38))),0)
    f.g=g;f.h=h;return f
class Family:
    """mother and n little ones in a row walking along x"""
    def __init__(s,n=5,k=1.0,mum=1):s.m=duck9(1.15*k) if mum else None;s.b=[duck9(.62*k*(1 if i<n-1 else .78),1,i+1) for i in range(n)]
    def __call__(s,x,y,t,dir_=1,v=.42,gap=.40,lag=None,walk=1,look=0,**k):
        X=x+dir_*v*t*walk
        if s.m:s.m((X,y,0),dir_*pi/2,t,walk=walk,hy=look,**k)
        for i,d in enumerate(s.b):d((X-dir_*(.52+gap*i)-(dir_*lag if lag and i==len(s.b)-1 else 0),y+.05*math.sin(i*2.3),0),dir_*pi/2+.1*math.sin(t*2+i),t,walk=walk,fr=5.4,hy=look*(1 if i%2 else .7),**k)

# ---------------------------------------------------------------- the thing that never stopped
def nosemat():
    m=pbr('bnose','#6e3a38',.34,Coat_Weight=.8,Coat_Roughness=.12,Subsurface_Weight=.08)
    if 'dn' not in m:
        m['dn']=1;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=95;L.new(tc.outputs['Object'],v.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=.05;L.new(v.outputs['Distance'],b.inputs['Height']);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=14;n.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[0].color=(*lin('#1c0c0e'),1);r.color_ramp.elements[1].position=.66;r.color_ramp.elements[1].color=(*lin('#5e302c'),1);L.new(n.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],I['Base Color']);L.new(b.outputs[0],I['Normal'])
    return m
class Beast:
    """a shaggy runner as tall as the houses. Own units: shoulder about 1.0 high, looks towards -y"""
    def __init__(s,k=13.0,fur=1.0,junk=1,c=('#3a1e14','#c07a3e'),hq=1):
        s.k=k;s.root=empty();s.root.scale=(k,)*3;g=s.g=empty(s.root,(0,0,.92));und=pbr('und','#3e2214',.9);s.fl=[];t=np.linspace(0,2*np.pi,52,endpoint=False)
        def lof(K,par,m=und,n=30,e=2.3,cx=0):
            y,a,zt,zb,cz=smoothz(K,n);R_=[];C,S_=np.cos(t),np.sin(t)
            for i in range(n):q=2/e;x=np.sign(C)*abs(C)**q*a[i];z=np.sign(S_)*abs(S_)**q*np.where(S_>0,zt[i],zb[i]);R_.append(np.stack([x+cx,np.full(52,y[i]),z+cz[i]],1))
            return uvloft(np.array(R_)[::-1],m,par,name='beast')
        def fz(o,n,l,par,flow,seed,r=.0030,droop=.7,cc=None):f=furball(o,*(cc or c),int(n*fur),l,r=r,seed=seed,par=par,flow=flow,droop=droop);s.fl.append(f);return f
        s.ch=empty(g,(0,-.16,0));o=lof([(-.52,.05,.05,.05,.02),(-.46,.24,.24,.24,.02),(-.24,.335,.36,.33,.03),(.0,.325,.33,.30,.03),(.12,.27,.27,.26,.02),(.16,.10,.10,.10,.02)],s.ch);fz(o,15000,.15,s.ch,(0,.55,-1),1)
        s.hp=empty(g,(0,.16,0));o=lof([(-.30,.10,.10,.10,.02),(-.26,.26,.27,.26,.02),(-.10,.30,.30,.29,.01),(.14,.30,.28,.30,-.01),(.32,.22,.20,.22,-.02),(.40,.05,.05,.05,-.02)],s.hp);fz(o,13000,.14,s.hp,(0,.7,-1),2)
        s.legs=[]
        hoof=pbr('hoof','#1c1412',.25,Coat_Weight=.6)
        for i,(q,fr) in enumerate(((-1,1),(1,1),(-1,0),(1,0))):
            par=s.ch if fr else s.hp;a=empty(par,(q*.20,-.18 if fr else .14,-.10));z,r1,r2=smoothz([(.10,.05,.06),(.05,.115,.14),(-.12,.105,.13),(-.30,.075,.085),(-.40,.060,.065),(-.43,.03,.03)],18);o=uvloft(rings(z,r1,r2,30,2.2),und,a);fz(o,4200,.13,a,(0,.2,-1),3+i,droop=.85);b=empty(a,(0,0,-.40));z,r1,r2=smoothz([(.04,.03,.03),(.01,.062,.066),(-.16,.052,.054),(-.32,.064,.068),(-.345,.05,.05)],14);o=uvloft(rings(z,r1,r2,26,2.2),und,b);fz(o,3000,.10,b,(0,.1,-1),9+i,droop=.95);h=empty(b,(0,0,-.345))
            for w_ in(-1,1):o=uvloft(np.array([np.stack([np.cos(t[::2])*.044*sc_+w_*.040,np.sin(t[::2])*.080*sc_-.018,np.full(26,z_)],1) for z_,sc_ in((.02,.55),(.0,.85),(-.05,1.05),(-.070,1.08),(-.076,.95))]),hoof,h)
            s.legs.append((q,fr,a,b,h))
        s.nk=empty(s.ch,(0,-.40,.10));o=lof([(-.30,.07,.07,.07,.06),(-.26,.17,.18,.19,.05),(-.08,.22,.24,.26,.02),(.10,.22,.24,.24,.0),(.14,.08,.08,.08,0)],s.nk,n=20);fz(o,9000,.16,s.nk,(0,.5,-1),20);H=s.h=empty(s.nk,(0,-.26,.06))
        o=lof([(-.34,.05,.05,.05,-.05),(-.31,.13,.09,.07,-.05),(-.20,.155,.12,.075,-.04),(-.10,.165,.15,.085,-.01),(.0,.185,.19,.12,.0),(.12,.17,.18,.14,.0),(.18,.06,.06,.06,0)],H,n=34,e=2.4);fz(o,11000,.055,H,(0,1,-.45),21,r=.0008,droop=.85);s.skull=o
        ns=nosemat();u=uvloft(np.array([np.stack([np.cos(t)*a_,np.full(52,y),np.sin(t)*b_-.035],1) for y,a_,b_ in((-.300,.128,.070),(-.335,.132,.078),(-.365,.120,.072),(-.382,.085,.050),(-.388,.02,.012))]),ns,H,name='nose')
        for q in(-1,1):ball(.030,(q*.056,-.378,-.030),pbr('nostr','#1a0a0a',.5),H,seg=20,scale=(1.0,.45,.80))
        s.j=empty(H,(0,-.02,-.085));mo=pbr('maw9','#5a1428',.35,Coat_Weight=.5);o=lof([(-.30,.05,.02,.03,0),(-.28,.105,.025,.045,0),(-.16,.125,.025,.055,0),(.0,.135,.03,.06,0),(.04,.06,.02,.03,0)],s.j,n=22);fz(o,3600,.10,s.j,(0,.15,-1),22,droop=.9);lof([(-.285,.03,.006,.02,.012),(-.27,.088,.010,.02,.015),(-.14,.105,.010,.02,.017),(.02,.10,.012,.02,.017)],s.j,mo,n=14);tn=ball(.07,(0,-.17,.030),pbr('btong','#c84a60',.3,Coat_Weight=.7),s.j,seg=24,scale=(1,1.55,.24));ball(.12,(0,-.06,-.085),mo,H,seg=24,scale=(1.0,1.5,.35));iv=pbr('btooth','#f4e6c4',.25,Coat_Weight=.6)
        for i in range(8):x=(i-3.5)*.026;box((.023,.018,.034),(x,-.300+.35*x*x*8,-.118),iv,H,bev=.005);box((.023,.018,.036),(x,-.268+.35*x*x*8,.026),iv,s.j,bev=.005)
        s.eye=[]
        for q in(-1,1):
            e=empty(H,(q*.142,-.150,.066));e.scale=(1.42,)*3;e.rotation_euler=(0,0,q*.30);ball(.060,(0,.012,0),und,e,seg=24,scale=(1.15,.9,1.1));w=nov(ball(.046,(0,-.022,0),pbr('ball9','#fff4dc',.08,Coat_Weight=1),e,seg=30));gw=nov(ball(.0466,(0,-.022,0),glow('#ffa01a',4.2,'rage'),e,seg=30));ir=nov(ball(.030,(0,-.046,0),pbr('iris9','#7a3c10',.1,Coat_Weight=1),e,seg=26,scale=(1,.7,1)));pu=nov(ball(.021,(0,-.058,0),pbr('eyep','#0a0812',.05,Coat_Weight=1),e,seg=24,scale=(1,.55,1)));hl=nov(ball(.0065,(q*-.010+.006,-.072,.014),glow('#ffffff',5),e,seg=10));up=empty(e,(0,-.022,0));dom=lambda lo:np.array([[(math.cos(b)*math.cos(a)*.0505,math.cos(b)*math.sin(a)*.0505,math.sin(b)*.0505) for a in np.linspace(0,2*pi,36,endpoint=False)] for b in np.linspace(lo,pi/2-.04,12)]);uvloft(dom(-.02),und,up,name='lid');dn=empty(e,(0,-.022,0));dn.rotation_euler=(pi,0,0);d2=empty(dn);uvloft(dom(-.02),und,d2,name='lid');s.eye.append((q,e,w,gw,ir,pu,hl,up,d2))
        # the fringe over his eyes
        fg=np.random.default_rng(31);n=int(9000*fur*max(.2,HQ['fuzz']));a=fg.uniform(-1,1,n);d=fg.uniform(0,1,n);P0=np.stack([a*.125,-.06+.13*d,.150+.045*(1-a*a)-.02*d],1);L_=fg.uniform(.13,.25,n);dx=a*.75+fg.normal(size=n)*.16;u=np.linspace(0,1,6);P_=np.stack([np.stack([P0[:,0]+dx*L_*(q*.62),P0[:,1]-L_*(.80*q-.18*q*q),P0[:,2]+L_*(.34*q-1.02*q*q)],1) for q in u],1);s.fr0=P_;s.fr=curves(P_,.0012*np.array([1,1,.95,.8,.55,.12]),leafmat(c[0],'#e0a060','fur2',.06),H,'fringe')
        hm=pbr('horn','#c8b48a',.35,Coat_Weight=.4);s.hn=[]
        for q in(-1,1):
            P_=crom([(q*.13,.06,.12),(q*.25,.05,.15),(q*.38,.02,.17),(q*.47,-.03,.26),(q*.49,-.06,.39)],26);rr=np.linspace(.046,.006,26)*(1+.05*np.sin(np.arange(26)*2.2));tube(P_,rr,18,hm,H);r_=empty(H,(q*.165,.085,.07));o=uvloft(np.array([np.stack([np.full(24,q*x),np.cos(t[:24]*52/24*1.0)*w_,np.sin(t[:24]*52/24)*w_*.45-.10*x],1) for x,w_ in((.0,.022),(.05,.050),(.11,.052),(.16,.030),(.19,.005))]),und,r_);fz(o,1700,.085,r_,(q*.8,0,-1),25);s.hn.append((q,r_))
        s.tl=empty(s.hp,(0,.36,.10));o=tube(crom([(0,0,0),(0,.10,.02),(0,.16,-.10),(0,.17,-.30)],14),np.linspace(.045,.030,14),14,und,s.tl);fz(o,2600,.16,s.tl,(0,.3,-1),26)
        if junk:                                             # what he has run through
            j=empty(H,(.47,-.03,.27));m=empty(j);m.scale=(1/k,)*3;cn=pbr('cone','#ff6a1a',.4);cyl(.55,.10,1.7,(0,0,-.1),cn,m,seg=26);cyl(.44,.30,.4,(0,0,.45),pbr('conew','#ffffff',.4),m,seg=26)
            m=empty(H,(-.40,.01,.19));m.scale=(1/k,)*3;m.rotation_euler=(.2,.5,.3);q=lamp9(0);o=bpy.data.objects.new('dup',q.data);link(o,m);o.scale=(1.0,)*3;o.rotation_euler=(.6,.9,0)
            m=empty(s.hp,(.10,.02,.30));m.scale=(1/k,)*3;cyl(.10,.07,2.6,(0,0,-.4),pbr('bark','#4a3328',.95),m,seg=10);[furball(ball(r_,(x,y_,z_),pbr('leafb','#2a5a30',.8),m,seg=16),'#24502a','#6aa048',500,.30,r=.012,seed=int(z_*9),par=None,flow=(0,0,-1)) and 0 for x,y_,z_,r_ in((0,0,2.7,.95),(.7,.1,2.2,.65),(-.6,-.2,2.3,.7))]
            m=empty(s.ch,(-.27,-.02,.24));m.scale=(1/k,)*3;m.rotation_euler=(.1,-.5,.4);cyl(.05,.05,3.0,(0,0,-.8),CH(),m,seg=10);box((1.5,.06,.55),(.3,-.06,1.8),pbr('st9','#2a6ac0',.4),m,bev=.02);text('SLOW',.42,(.3,-.10,1.8),pbr('stw','#ffffff',.5),m,font='/home/claude/kit/mont.ttf')
        s.mood(1)
    def mood(s,rage,p=1.0):
        """1 = burning eyes; 0 = big brown eyes"""
        for q,e,w,gw,ir,pu,hl,up,dn in s.eye:gw.hide_render=not rage;ir.hide_render=bool(rage);hl.hide_render=bool(rage);w.hide_render=bool(rage);pu.scale=(.42,.75,1.35) if rage else (1.05*p,.6,1.05*p)
    def __call__(s,pos=(0,0,0),yaw=0,t=0,run=0,ph=0,pitch=0,roll=0,z=0,hx=0,hy=0,hr=0,nx=0,jaw=0,lid=.25,low=0,feet=None,walk=0,sit=0,bow=0,look=(0,0),fringe=0,tail=0,ear=0,squash=0):
        a=2*pi*ph;b_=run*.055*math.cos(a);s.root.location=pos;s.root.rotation_euler=(0,0,yaw);s.g.location=(0,0,.92+z-.34*bow+b_+.006*math.sin(t*1.6)-.36*sit);s.g.rotation_euler=(pitch+bow*.42+run*.13*math.sin(a+.6)-sit*.62,roll,0);s.ch.rotation_euler=(-run*.18*math.sin(a),0,0);s.hp.rotation_euler=(run*.26*math.sin(a)+sit*.35,0,0);s.ch.scale=(1+squash,1,1-squash)
        G_=MX.LocRotScale(s.g.location,s.g.rotation_euler,None)
        for i,(q,fr,u,l,h) in enumerate(s.legs):
            f=a+(0 if fr else pi*.80)+(.5 if q>0 else 0);A_=run*(.92*math.sin(f)-(.10 if fr else -.05));B_=run*(1.15*max(0,math.cos(f+.25))+.12);C_=run*(.5*math.sin(f+1.2));F1=(-A_,B_,-C_)
            par=s.ch if fr else s.hp;M=G_@MX.LocRotScale(par.location,par.rotation_euler,None);P0=M@V(u.location);phi=s.g.rotation_euler.x+par.rotation_euler.x;w_=2*pi*walk+(0 if (q>0)==(fr>0) else pi);ty=(-.34 if fr else .30)+bow*(-.42 if fr else -.02)+sit*(-.16 if fr else -.36)+(.17*math.cos(w_) if walk else 0);tz=.0+(.085*max(0,-math.sin(w_)) if walk else 0)
            if feet and feet[i]:ty+=feet[i][0];tz+=feet[i][1]
            d=V((0,ty-P0.y,tz+.076-P0.z));L1,L2=.40,.345;D_=min(L1+L2-.002,max(.12,d.length));al=math.atan2(d.y,-d.z);a1=math.acos(max(-1,min(1,(L1*L1+D_*D_-L2*L2)/(2*L1*D_))));be=pi-math.acos(max(-1,min(1,(L1*L1+L2*L2-D_*D_)/(2*L1*L2))));sg=1 if fr else -1;t1=al-sg*a1;F2=(t1-phi,sg*be,-(t1+sg*be));k_=min(1,run*1.6)
            r1,r2,r3=[x*k_+y*(1-k_) for x,y in zip(F1,F2)];u.rotation_euler=(r1,0,0);l.rotation_euler=(r2,0,0);h.rotation_euler=(r3,0,0)
        s.nk.rotation_euler=(nx+bow*.86+low*.75+run*.12*math.sin(a+2)+sit*.45,0,hy*.5);s.h.rotation_euler=(hx-bow*1.20-low*.55-run*.10*math.sin(a+2.4),hr,hy*.5);s.j.rotation_euler=(jaw,0,0);s.tl.rotation_euler=(-run*1.0+tail*0,0,.25*math.sin(t*2.2)+tail*math.sin(t*9))
        for q,r_ in s.hn:r_.rotation_euler=(0,q*(.10*math.sin(t*2+q)+ear+run*.35*math.sin(a*1+1)),0)
        for q,e,w,gw,ir,pu,hl,up,dn in s.eye:
            o=1-lid;up.rotation_euler=(-.15+1.35*lid*0-.0+(-1.05*o+.05),0,0);dn.rotation_euler=(min(.98,1.9*o+.02),0,0);lx,lz=look;ir.location=(lx*.018,-.0520+.004*abs(lx),lz*.016);pu.location=(lx*.023,-.0655+.006*abs(lx),lz*.020);hl.location=(lx*.020+.011,-.0800+.005*abs(lx),lz*.016+.014)
        P_=s.fr0.copy();u=np.linspace(0,1,6)[None,:]**1.6;ph_=s.fr0[:,:1,0]*60;P_[...,0]+=u*(.012*np.sin(t*2.3+ph_)+.02*hy);P_[...,1]+=u*(.10*fringe+.03*run*math.sin(a));P_[...,2]+=u*(.14*fringe+.010*np.sin(t*3.1+ph_)+run*.05*math.cos(a));setc(s.fr,P_);return s
    def P(s,x,part='h'):return getattr(s,part).matrix_world@V(x)

def carmesh(c,kind=0):
    k=('CM',c,kind)
    if k in _B:return _B[k]
    q=car9(c,lights=.25) if not kind else truck9();j=join([o for o in q.g.children_recursive if o.type in('MESH','FONT')],'carj');j.hide_render=True;_B[k]=j;return j
CARC=['#c8323a','#2a6ab0','#e0a82a','#3a8a6a','#d8d4c8','#7a4a9a','#d86a2a']
def gran8():
    p=HD('gran',skin='#f0c8a8',top='#a8507a',cuff='#84365c',pants='#5a4a6c',pantk='cotton',shoe='#3a2a30',s=.80,brow='#c8c4c0',lash=1,wid=1.0);cap8(p,'#b8b4b0');nose8(p,'#e8b090',.030);p.groom(capguides(p.W,p.D,p.H,'bun',2),'#e4e2de',n=200);gm=pbr('frame','#e8b84a',.25,Metallic=.9)
    for q in(-1,1):torus(.082,.0075,(q*p.face.x,-p.D/2-.030,p.face.z),gm,p.hc,rot=(pi/2,0,0),n=36,k=8)
    h=empty(p.arms[1][3],(0,-.03,-.30));box((.10,.30,.22),(0,0,-.22),cloth8('#6a2a34','leather'),h,bev=.04);torus(.10,.010,(0,0,-.09),GD(),h,rot=(0,pi/2,0),n=30,k=8);return _ex(p)
class It:
    """tall, thin, wrong. No face. The rain does not touch it"""
    def __init__(s,k=1.0):
        s.g=empty();s.g.scale=(k,)*3;m=s.m=pbr('it','#030305',.42,Specular_IOR_Level=.30);s.sp=[]
        z,a,b=smoothz([(2.3,.16,.12),(2.6,.20,.13),(3.4,.13,.10),(4.3,.24,.13),(4.55,.20,.11),(4.68,.07,.07)],30);uvloft(rings(z,a,b,30,2.1),m,s.g);s.nk=empty(s.g,(0,0,4.62));uvloft(rings(*smoothz([(-.05,.055,.055),(.38,.045,.045),(.42,.04,.04)],8),18,2),m,s.nk);s.hd=empty(s.nk,(0,-.02,.52));ir=pbr('itl','#08080b',.30,Metallic=.6);s.hd.scale=(1.35,)*3;tube(crom([(0,.02,-.14),(0,.03,.10),(0,.01,.30),(0,-.12,.43),(0,-.30,.40),(0,-.36,.30)],26),np.linspace(.040,.026,26),12,ir,s.hd);cyl(.055,.045,.07,(0,-.36,.235),ir,s.hd,seg=20,bev=.01);cyl(.215,.060,.17,(0,-.36,.075),ir,s.hd,seg=36,bev=.01);torus(.212,.014,(0,-.36,.080),ir,s.hd,n=40,k=8);ball(.085,(0,-.36,.075),pbr('itb','#0c0e14',.08,Coat_Weight=1),s.hd,seg=22,scale=(1,1,.9));s.bulb=nov(ball(.092,(0,-.36,.070),glow('#dfe9ff',16,'itb'),s.hd,seg=22,scale=(1,1,.9)));s.bl=light('SPOT',(0,-.36,.02),0,'#cfdcff',.08,spot=2.2);s.bl.parent=s.hd;s.bl.rotation_euler=(0,0,0);s.bulb.hide_render=True;s.a=[]
        for q in(-1,1):
            u=empty(s.g,(q*.24,0,4.42));uvloft(rings(*smoothz([(.05,.05,.05),(0,.075,.07),(-.9,.042,.042),(-1.55,.036,.036)],20),18,2),m,u);f=empty(u,(0,0,-1.55));uvloft(rings(*smoothz([(.04,.036,.036),(0,.042,.042),(-.9,.032,.032),(-1.60,.026,.026)],20),18,2),m,f);h=empty(f,(0,0,-1.60));F_=[]
            ball(.055,(0,0,-.04),m,h,seg=16,scale=(.6,1.1,1.6))
            for j in range(4):
                f1=empty(h,(0,-.045+.030*j,-.10));tube([(0,0,.02),(0,0,-.20),(0,0,-.25)],np.array([.013,.011,.010]),8,m,f1);f2=empty(f1,(0,0,-.25));tube([(0,0,.01),(0,0,-.18),(0,0,-.33)],np.array([.011,.009,.002]),8,m,f2);F_.append((f1,f2,j))
            s.a.append((q,u,f,h,F_));l=empty(s.g,(q*.10,0,2.40));uvloft(rings(*smoothz([(.08,.05,.05),(0,.075,.07),(-1.15,.045,.045),(-1.20,.043,.043)],16),18,2),m,l);uvloft(rings(*smoothz([(-1.12,.040,.040),(-1.25,.046,.046),(-2.1,.032,.032),(-2.40,.040,.040)],16),18,2),m,l)
    def __call__(s,pos=(0,0,0),yaw=0,t=0,tilt=0,arms=((0,0,0),(0,0,0)),curl=.12,lean=0,nod=0,lit=0):
        """arms per side: (raise forward, out, bend)"""
        s.g.location=pos;s.g.rotation_euler=(lean,0,yaw);s.nk.rotation_euler=(nod,tilt,0);s.hd.rotation_euler=(nod*.5,tilt*.6,0);s.bulb.hide_render=lit<.05;s.bl.data.energy=420*lit
        for (q,u,f,h,F_),(r,o,b) in zip(s.a,arms):
            u.rotation_euler=(-r,-q*o,0);f.rotation_euler=(-b,0,0);h.rotation_euler=(.1,0,0)
            for f1,f2,j in F_:f1.rotation_euler=(-curl*(1+.1*math.sin(t*1.3+j)),-q*.0,0);f2.rotation_euler=(-curl*1.6,0,0)
        return s
    def hide(s,h):
        for o in s.g.children_recursive:
            if o is not s.bulb or h:o.hide_render=h
