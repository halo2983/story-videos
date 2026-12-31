"""HD places: grass made of blades, a lake that mirrors everything, mountains, pines, golden light"""
from hd import *
import hd
HQ.setdefault('grass',1.0)
from scipy.ndimage import gaussian_filter,zoom
def fbm(n,o=6,seed=0,ridge=0,b0=3):
    g=np.random.default_rng(seed);z=np.zeros((n,n));a=1;s=0
    for i in range(o):
        k=b0*2**i+3;q=zoom(g.random((k,k)),n/k,order=3,mode='nearest')[:n,:n];q=np.pad(q,((0,n-q.shape[0]),(0,n-q.shape[1])),'edge')
        if ridge:q=1-abs(2*q-1)
        z+=q*a;s+=a;a*=.5
    return z/s
def leafmat(c1,c2,key,tr=.35):
    """colour changes from blade to blade, light shines through"""
    k=('LEAF',key,c1,c2)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new('leaf');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];I=b.inputs;h=N.new('ShaderNodeHairInfo');r=N.new('ShaderNodeValToRGB');L.new(h.outputs['Random'],r.inputs[0]);e=r.color_ramp.elements;e[0].color=(*lin(c1),1);e[1].color=(*lin(c2),1);mx=N.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;g=N.new('ShaderNodeValToRGB');L.new(h.outputs['Intercept'],g.inputs[0]);g.color_ramp.elements[0].color=(.22,.22,.22,1);g.color_ramp.elements[1].color=(1.15,1.15,1.15,1);g.color_ramp.elements[1].position=.8;L.new(r.outputs[0],mx.inputs[1]);L.new(g.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],I['Base Color']);I['Roughness'].default_value=.5;I['Specular IOR Level'].default_value=.3
    t=N.new('ShaderNodeBsdfTranslucent');L.new(mx.outputs[0],t.inputs[0]);s=N.new('ShaderNodeMixShader');s.inputs[0].default_value=tr;out=N['Material Output'];L.new(b.outputs[0],s.inputs[1]);L.new(t.outputs[0],s.inputs[2]);L.new(s.outputs[0],out.inputs[0]);MATS[k]=m;return m
class Grass:
    """n blades on f(x,y) height; call(t) makes waves of wind run over them"""
    def __init__(s,n,x0,x1,y0,y1,h=(.18,.42),c=('#5a7a2a','#c8b44a'),hf=None,seed=0,r=.0045,near=None,skip=None,wind=1.0,key='g',bend=.3):
        g=np.random.default_rng(seed);n=int(n*HQ['grass']);r*=HQ['grass']**-.4;x=g.uniform(x0,x1,n)
        if near is None:y=g.uniform(y0,y1,n)
        else:u=g.random(n);y=y0+(y1-y0)*u**near;x=x*(.25+.75*np.clip((y-y0+2)/(y1-y0)*2.2,0,1))
        if skip is not None:q=~skip(x,y);x,y=x[q],y[q];n=len(x)
        z=hf(x,y) if hf else 0*x;H=g.uniform(*h,n)*(1+.35*np.sin(x*.9+seed)*np.cos(y*.7));a=g.uniform(0,2*np.pi,n);b=g.uniform(.1,1,n)*H*bend;K=4;u=np.linspace(0,1,K);s.u=u;s.base=np.stack([x[:,None]+np.cos(a)[:,None]*b[:,None]*u**2,y[:,None]+np.sin(a)[:,None]*b[:,None]*u**2,z[:,None]+H[:,None]*u*(1-.12*u)],2);s.H=H[:,None]*u[None]**1.8;s.x,s.y=x[:,None],y[:,None];s.ph=g.uniform(0,6.28,(n,1));s.w=wind;s.o=curves(s.base,r*np.array([1,.9,.62,.10]),leafmat(*c,key),None,'grass')
    def __call__(s,t,push=None,w=None):
        w=s.w if w is None else w;f=(.30+.45*np.sin(s.x*.55+s.y*.35-t*2.6)+.22*np.sin(s.x*1.7-s.y*.9-t*4.3)+.10*np.sin(t*6+s.ph))*w;P_=s.base.copy();P_[...,0]+=s.H*f;P_[...,1]+=s.H*f*.25;P_[...,2]-=s.H*f*f*.22
        if push:                                             # (x,y,strength,radius): blown away from a point
            for px,py,k,R0 in push:dx,dy=s.x-px,s.y-py;d=np.sqrt(dx*dx+dy*dy)+.01;q=np.clip(k*np.exp(-(d/R0)**2),-1.6,1.6);P_[...,0]+=s.H*q*dx/d*1.1;P_[...,1]+=s.H*q*dy/d*1.1;P_[...,2]-=s.H*np.abs(q)*.62
        setc(s.o,P_)
class Lake:
    def __init__(s,z=0,c='#0c3440',w=400,y0=-60,y1=500,rough=.03,wave=.16,scale=1.0,key='lake',hole=None):
        m=bpy.data.materials.new('lake');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;I['Base Color'].default_value=(*lin(c),1);I['Roughness'].default_value=rough;I['IOR'].default_value=1.5;I['Specular IOR Level'].default_value=.9;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.0,.45,1);L.new(tc.outputs['Object'],mp.inputs[0]);s.W=[]
        h=None
        for sc_,a in((1.3*scale,.7),(5.0*scale,.22)):
            n=N.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['Scale'].default_value=sc_;n.inputs['Detail'].default_value=2;L.new(mp.outputs[0],n.inputs['Vector']);s.W.append(n.inputs['W']);q=N.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=a;L.new(n.outputs['Fac'],q.inputs[0])
            if h is None:h=q.outputs[0]
            else:ad=N.new('ShaderNodeMath');ad.operation='ADD';L.new(h,ad.inputs[0]);L.new(q.outputs[0],ad.inputs[1]);h=ad.outputs[0]
        # rings that run out from a point
        geo=N.new('ShaderNodeNewGeometry');vm=N.new('ShaderNodeVectorMath');vm.operation='DISTANCE';L.new(geo.outputs['Position'],vm.inputs[0]);s.cen=vm.inputs[1];sn=N.new('ShaderNodeMath');sn.operation='MULTIPLY_ADD';s.fq=sn.inputs[1];s.fq.default_value=7;s.phs=sn.inputs[2];L.new(vm.outputs['Value'],sn.inputs[0]);si=N.new('ShaderNodeMath');si.operation='SINE';L.new(sn.outputs[0],si.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';s.r0,s.r1=mr.inputs['From Min'],mr.inputs['From Max'];mr.inputs['To Min'].default_value=1;mr.inputs['To Max'].default_value=0;L.new(vm.outputs['Value'],mr.inputs[0]);ml=N.new('ShaderNodeMath');ml.operation='MULTIPLY';L.new(si.outputs[0],ml.inputs[0]);L.new(mr.outputs[0],ml.inputs[1]);am=N.new('ShaderNodeMath');am.operation='MULTIPLY_ADD';s.amp=am.inputs[1];s.amp.default_value=0;L.new(ml.outputs[0],am.inputs[0]);L.new(h,am.inputs[2]);h=am.outputs[0]
        b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=wave;b.inputs['Distance'].default_value=.30;L.new(h,b.inputs['Height']);L.new(b.outputs[0],I['Normal']);s.st=b.inputs['Strength'];s.o=meshobj([(-w,y0,z),(w,y0,z),(w,y1,z),(-w,y1,z)],[(0,1,2,3)],m,smooth=False)
    def __call__(s,t,ring=None,wave=None):
        s.W[0].default_value=t*.35;s.W[1].default_value=t*.8
        if wave is not None:s.st.default_value=wave
        if ring:p,r,a=ring[:3];s.cen.default_value=p;s.r0.default_value=max(.01,r*.55);s.r1.default_value=max(.02,r);s.phs.default_value=-t*ring[3] if len(ring)>3 else -t*16;s.amp.default_value=a;s.fq.default_value=ring[4] if len(ring)>4 else 7
        else:s.amp.default_value=0
def rockmat8(snow=.55,c1='#5a5468',c2='#8a7a80',forest='#2c4636',key=''):
    k=('RM8',snow,c1,c2,forest)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new('mount');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;I['Roughness'].default_value=.95;I['Specular IOR Level'].default_value=.1;g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],s.inputs[0]);tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=38;n.inputs['Detail'].default_value=8;L.new(tc.outputs['Generated'],n.inputs['Vector']);r=N.new('ShaderNodeMixRGB');L.new(n.outputs['Fac'],r.inputs[0]);r.inputs[1].default_value=(*lin(c1),1);r.inputs[2].default_value=(*lin(c2),1)
    def mr(src,a,b):
        q=N.new('ShaderNodeMapRange');q.inputs['From Min'].default_value=a;q.inputs['From Max'].default_value=b;L.new(src,q.inputs[0]);return q.outputs[0]
    def M(op,a,b):
        q=N.new('ShaderNodeMath');q.operation=op
        for i,x in enumerate((a,b)):
            if isinstance(x,(int,float)):q.inputs[i].default_value=x
            else:L.new(x,q.inputs[i])
        return q.outputs[0]
    hn=M('ADD',sp.outputs[2],M('MULTIPLY',M('SUBTRACT',n.outputs['Fac'],.5),.30));fo=M('MULTIPLY',mr(hn,.52,.30),mr(s.outputs[2],.45,.62));a=N.new('ShaderNodeMixRGB');L.new(fo,a.inputs[0]);L.new(r.outputs[0],a.inputs[1]);a.inputs[2].default_value=(*lin(forest),1);sn=M('MULTIPLY',mr(hn,1-snow-.05,1-snow+.08),mr(s.outputs[2],.42,.58));b=N.new('ShaderNodeMixRGB');L.new(sn,b.inputs[0]);L.new(a.outputs[0],b.inputs[1]);b.inputs[2].default_value=(.86,.88,.96,1);L.new(b.outputs[0],I['Base Color']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=1.2;L.new(n.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],I['Normal']);m.cycles.emission_sampling='NONE';MATS[k]=m;return m
def mountains(y=150,w=260,d=110,h=52,seed=1,n=260,snow=.55,x=0,dip=0):
    z=fbm(n,8,seed,1,3)**2.1;z/=z.max();u=np.linspace(0,1,n);env=np.sin(np.pi*np.clip(u,0,1))**.7;X,Y=np.meshgrid(np.linspace(-w/2,w/2,n)+x,np.linspace(0,d,n)+y);z=z*env[:,None]*h*(1.0+.35*fbm(n,2,seed+9))
    if dip:z*=1-dip*np.exp(-((X-x)/ (w*.14))**2)
    o=meshobj(np.stack([X,Y,z-2],2).reshape(-1,3),gridfaces(n,n,closed=False,cap=False),rockmat8(snow));return o
_PN={}
def pinemesh(seed=0,h=6.0,c=('#16352c','#3a6a48')):
    """a pine with thousands of needles twigs"""
    k=(seed,h,c)
    if k in _PN:return _PN[k]
    g=np.random.default_rng(seed);n=int(2600*max(.4,HQ['grass']));u=g.random(n)**.8;z=h*(.10+.88*u);R0=h*.21*(1-u)**.85*(1-.28*((u*9)%1))+.04;a=g.uniform(0,2*np.pi,n);l=R0*g.uniform(.45,1.08,n);dr=np.stack([np.cos(a),np.sin(a)],1);t=np.linspace(0,1,4);P_=np.zeros((n,4,3));P_[...,:2]=dr[:,None,:]*(l[:,None]*t[None])[...,None];P_[...,2]=z[:,None]-l[:,None]*(.34*t+.25*t**2)[None]+.10*l[:,None]*np.sin(t*3.1)[None];o=curves(P_,np.array([.030,.050,.042,.008])*h/6*HQ['grass']**-.35,leafmat(*c,'pine',.12),None,'pine');tr=cyl(h*.022,.01,h*.95,(0,0,0),pbr('bark','#4a3328',.95),None,seg=8,bev=.005);o.hide_render=True;tr.hide_render=True;_PN[k]=(o,tr);return _PN[k]
def pine8(x,y,z=0,s=1.0,seed=0,c=('#16352c','#3a6a48')):
    for src in pinemesh(seed%4,6.0,c):o=bpy.data.objects.new('pine',src.data);COL.objects.link(o);o.location=(x,y,z) if src.name.startswith('pine') else (x,y,z);o.scale=(s,s,s*(1+.15*math.sin(x*3+y)));o.rotation_euler=(0,0,x*7+y)
def grade(**k):hd.LOOK=k;return k
def sunset(k=1.0,sun=(-.35,.85,-.16),e=5.0,c=('#2c4aa8','#d88a9a','#ffc46a'),cl=('#ffe0b8','#b8709a'),fill=.5):
    r=dusk(k=.85*k,fill=0,front=0,stars=0,sun=(0,1,-1),c=c,cl=cl,warm='#000000');light('SUN',(0,0,0),e*1.6,'#ffb070',.02,look=(-sun[0],-sun[1],sun[2]));light('SUN',(0,0,0),fill,'#8aa4ff',.6,look=(.3,.8,-.6));return r
