"""Episode 9: a clock tower over a town on New Year's Eve, the Old Year (a giant made of a clock and nine years of calendar pages), his clock hands, a party horn, fireworks"""
from kit10 import *
from kit10 import _ex
SHOTS.clear()
CZ='/home/claude/kit/Cinzel.ttf'
# ---------------------------------------------------------------- calendar pages
def atlas(p='/home/claude/r11/pages.png'):
    if os.path.exists(p):return p
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(1024,1280),'#efe4c8');d=ImageDraw.Draw(im);r=random.Random(4);MO=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC']
    for i in range(16):
        x,y=(i%4)*256,(i//4)*320;c=['#f4ead0','#efe2c0','#f7efdc','#eadbb8'][r.randrange(4)];d.rectangle((x,y,x+255,y+319),fill=c);d.rectangle((x,y,x+255,y+74),fill=['#b8262a','#a81e2a','#c43a2a','#8f1a28'][i%4]);f=ImageFont.truetype(CZ,54);f.set_variation_by_axes([900]);d.text((x+128,y+38),MO[(i*5)%12],font=f,fill='#fff2d8',anchor='mm');f=ImageFont.truetype(CZ,150);f.set_variation_by_axes([900]);d.text((x+128,y+190),str([31,7,24,3,12,29,18,9,21,14,5,30,11,26,2,31][i]),font=f,fill='#2a2020',anchor='mm')
        for k in range(4):d.line((x+18,y+286+k*7,x+238,y+286+k*7),fill='#c8b890',width=1)
    im.save(p);return p
import os
def pagemat(em=.05,key=''):
    k=('PAGE',em,key)
    if k in MATS:return MATS[k]
    m=pbr('page%.2f'%em+key,'#f0e6cc',.75);m=m.copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(atlas(),check_existing=True);uv=N.new('ShaderNodeUVMap');L.new(uv.outputs[0],t.inputs[0]);L.new(t.outputs[0],I['Base Color']);L.new(t.outputs[0],I['Emission Color']);I['Emission Strength'].default_value=em;I['Specular IOR Level'].default_value=.25;m.cycles.emission_sampling='NONE';MATS[k]=m;return m
def pagemesh(n,m,name='pages',par=None,seed=0):
    """n sheets of 2 x 4 points, ready to be moved with setv"""
    F_=(np.array([(0,1,3,2),(2,3,5,4),(4,5,7,6)])[None]+np.arange(n)[:,None,None]*8).reshape(-1,4);me=bpy.data.meshes.new(name);me.vertices.add(n*8);me.loops.add(len(F_)*4);me.polygons.add(len(F_));me.loops.foreach_set('vertex_index',F_.ravel().astype(np.int32));me.polygons.foreach_set('loop_start',np.arange(0,len(F_)*4,4,dtype=np.int32));me.polygons.foreach_set('loop_total',np.full(len(F_),4,np.int32));me.polygons.foreach_set('use_smooth',[True]*len(F_));me.update();me.materials.append(m)
    g=np.random.default_rng(seed);c=g.integers(0,16,n);uv=np.stack([np.tile([0,1.],4),np.repeat([1,2/3,1/3,0],2)],1);U=np.stack([((c%4)[:,None]+uv[None,:,0]*.98+.01)/4,(3-(c//4)[:,None]+uv[None,:,1]*.98+.01)/4],2).reshape(-1,2);ul=me.uv_layers.new(name='UVMap');ul.data.foreach_set('uv',U[F_.ravel()].astype(np.float32).ravel());o=link(bpy.data.objects.new(name,me),par);return o
class Loose:
    """sheets of paper that tumble through the air. box_ = where; vel = wind"""
    def __init__(s,n=160,box_=((-8,8),(-20,4),(-2,14)),seed=1,k=.55,em=.10,m=None):
        g=np.random.default_rng(seed);s.n=n;s.b=np.array(box_,float);s.p=g.random((n,3));s.k=k*g.uniform(.7,1.25,n);s.a=g.uniform(0,6.28,(n,3));s.w=g.normal(size=(n,3))*2.2;s.sp=g.uniform(.7,1.3,n);s.ph=g.uniform(0,6.28,n);s.o=pagemesh(n,m or pagemat(em),'nomask_loose',None,seed);s.o.visible_shadow=False
    def pts(s,P_,t,k=1.0,near=1.6):
        a=s.a+s.w*t;cx,sx,cy,sy,cz,sz=np.cos(a[:,0]),np.sin(a[:,0]),np.cos(a[:,1]),np.sin(a[:,1]),np.cos(a[:,2]),np.sin(a[:,2]);X=np.stack([cy*cz,cy*sz,-sy],1);Y=np.stack([sx*sy*cz-cx*sz,sx*sy*sz+cx*cz,sx*cy],1);Z=np.cross(X,Y);cm=np.array(sc.camera.location) if sc.camera else np.zeros(3);dc=np.linalg.norm(P_-cm,axis=1);z=s.k*k*np.clip((dc-near)/near,0,1);h=np.repeat([-.62,-.2,.2,.62],2);w_=np.tile([-.5,.5],4);b=np.repeat([.0,.16,.16,.0],2)*(1+.8*np.sin(t*5+s.ph))[:,None];setv(s.o,(P_[:,None]+z[:,None,None]*(X[:,None]*w_[None,:,None]+Y[:,None]*h[None,:,None]+Z[:,None]*b[...,None])).reshape(-1,3))
    def __call__(s,t,vel=(0,0,-.6),d=None,k=1.0,to=None):
        """to = (point, 0..1): all sheets are sucked towards a point"""
        vel=np.array(vel,float);d=vel*t if d is None else np.array(d,float);lo,hi=s.b[:,0],s.b[:,1];P_=lo+((s.p*(hi-lo)+d[None]*s.sp[:,None]+.35*np.sin(t*1.3+s.a))%(hi-lo));kk=k
        if to:q=to[1];c=np.array(to[0]);e=np.clip(q*1.7-s.p[:,0]*.7,0,1)[:,None]**1.8;r=P_-c;a=(e[:,0]*4.0);r=np.stack([r[:,0]*np.cos(a)-r[:,1]*np.sin(a),r[:,0]*np.sin(a)+r[:,1]*np.cos(a),r[:,2]],1);P_=c+r*(1-e);kk=k*(1-.93*e[:,0])
        s.pts(P_,t,kk)
    def burst(s,e,c,v=16,up=6,g=3.0,dir_=(0,0,0),R0=1.0,k=1.0,flip=0):
        g_=np.random.default_rng(3);u=g_.normal(size=(s.n,3));u[:,1]=np.where(flip,np.abs(u[:,1]),u[:,1]);u/=np.linalg.norm(u,axis=1)[:,None];x=max(0,e);q=(1-math.exp(-2.4*x))/2.4;P_=np.array(c,float)+u*(R0+v*s.sp[:,None]*q*(.35+.65*s.p[:,:1]))+np.array((0,0,1.0))*(up*q-g*.5*x*x)[None] if 0 else np.array(c,float)+u*(R0+v*s.sp*q*(.35+.65*s.p[:,0]))[:,None]+np.array(dir_,float)*q+np.array((0,0,up*q-g*.5*x*x))+.3*np.sin(t_(s)*2+s.a);s.pts(P_,x,k*(e>0))
def t_(s):return getattr(s,'tt',0)
# ---------------------------------------------------------------- metals
def brass(c='#d8a040',c2='#6a3f14',r=.22,sc_=1.4,em=0,key=''):
    k=('BRS',c,c2,r,sc_,em,key)
    if k in MATS:return MATS[k]
    m=pbr('brass'+c+key+str(r),c,r,Metallic=1.0,Emission_Color=c,Emission_Strength=em).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc_;n.inputs['Detail'].default_value=8;n.inputs['Roughness'].default_value=.65;L.new(tc.outputs['Object'],n.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.36;e[0].color=(*lin(c2),1);e[1].position=.56;e[1].color=(*lin(c),1);L.new(cr.outputs[0],I['Base Color']);mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.35;mr.inputs['From Max'].default_value=.65;mr.inputs['To Min'].default_value=r+.25;mr.inputs['To Max'].default_value=r;L.new(n.outputs['Fac'],mr.inputs[0]);L.new(mr.outputs[0],I['Roughness']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.18;b.inputs['Distance'].default_value=.03/sc_;L.new(n.outputs['Fac'],b.inputs['Height']);L.new(b.outputs[0],I['Normal']);m.cycles.emission_sampling='NONE';MATS[k]=m;return m
def wallstone(c='#a2969c'):
    k=('WST',c)
    if k in MATS:return MATS[k]
    m=pbr('wst'+c,c,.7).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;g=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],sp.inputs[0]);cb=N.new('ShaderNodeCombineXYZ');M=NM(N,L);L.new(M('ADD',sp.outputs[0],sp.outputs[1]),cb.inputs[0]);L.new(sp.outputs[2],cb.inputs[1]);b=N.new('ShaderNodeTexBrick');b.inputs['Scale'].default_value=.62;b.inputs['Mortar Size'].default_value=.010;b.inputs['Color1'].default_value=(*lin(c),1);b.inputs['Color2'].default_value=(*[x*.62 for x in lin(c)],1);b.inputs['Mortar'].default_value=(.03,.03,.04,1);L.new(cb.outputs[0],b.inputs['Vector']);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.3;n.inputs['Detail'].default_value=7;L.new(g.outputs['Position'],n.inputs['Vector']);h=N.new('ShaderNodeHueSaturation');L.new(b.outputs['Color'],h.inputs['Color']);L.new(M('ADD',M('MULTIPLY',n.outputs['Fac'],1.1),.42),h.inputs['Value']);L.new(h.outputs[0],I['Base Color']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.7;bp.inputs['Distance'].default_value=.03;bp.invert=True;L.new(b.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],I['Normal']);MATS[k]=m;return m
def coppergreen(sc_=1.0):
    k=('CPG',sc_)
    if k in MATS:return MATS[k]
    m=pbr('cpg','#3f8f7c',.5,Metallic=.35).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2*sc_;n.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],n.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.32;e[0].color=(*lin('#7a4020'),1);e[1].position=.50;e[1].color=(*lin('#4aa08c'),1);L.new(cr.outputs[0],I['Base Color']);sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sp.inputs[0]);M=NM(N,L);h=M('POWER',M('FRACT',M('MULTIPLY',sp.outputs[2],9.0*sc_)),2.0);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.8;b.inputs['Distance'].default_value=.02/sc_;L.new(h,b.inputs['Height']);L.new(b.outputs[0],I['Normal']);MATS[k]=m;return m
def BS():return brass()
def DS():return brass('#2f4488','#0e1430',.18,1.2,0,'st')
def enamel(em=.30):return pbr('enam%.2f'%em,'#f6ecd4',.20,Coat_Weight=.6,Emission_Color='#ffe2a8',Emission_Strength=em)
def oldenamel():
    k=('OEN',)
    if k in MATS:return MATS[k]
    m=pbr('oen','#e8d8b0',.28,Coat_Weight=.5,Emission_Color='#ffce80',Emission_Strength=.05).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=3.2;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.7;L.new(tc.outputs['Object'],n.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.33;e[0].color=(*lin('#a8804a'),1);e[1].position=.56;e[1].color=(*lin('#ecdfbe'),1);v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=2.6;mp=N.new('ShaderNodeVectorMath');mp.operation='ADD';sc2=N.new('ShaderNodeVectorMath');sc2.operation='SCALE';sc2.inputs['Scale'].default_value=.25;L.new(n.outputs['Color'],sc2.inputs[0]);L.new(tc.outputs['Object'],mp.inputs[0]);L.new(sc2.outputs[0],mp.inputs[1]);L.new(mp.outputs[0],v.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs['From Max'].default_value=.012;r.inputs['To Min'].default_value=.35;L.new(v.outputs['Distance'],r.inputs[0]);mx=N.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(cr.outputs[0],mx.inputs[1]);L.new(r.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],I['Base Color']);MATS[k]=m;return m
def rev(P_,m,par,seg=72,ax='y',name='rev'):
    """profile (radius, height) turned round y or z"""
    t=np.linspace(0,2*np.pi,seg,endpoint=False);R_=[]
    for r,h in P_:c,s_=np.cos(t)*r,np.sin(t)*r;R_.append(np.stack([c,np.full(seg,h),s_],1) if ax=='y' else np.stack([c,s_,np.full(seg,h)],1))
    f=gridfaces(len(P_),seg,cap=False);return meshobj(np.concatenate(R_),f if ax=='z' else [q[::-1] for q in f],m,par,name=name)
def gear(r,n,th,m,par,loc=(0,0,0),hole=.55,sp=5):
    """a clock wheel facing -y"""
    g=empty(par,loc);t=np.linspace(0,2*np.pi,n*8,endpoint=False);ph=(np.arange(n*8)%8);ro=np.where(np.isin(ph,(1,2,3,4)),r,r*.86);ri=np.full(n*8,r*.66);k=n*8;V_=np.concatenate([np.stack([np.cos(t)*q,np.full(k,y),np.sin(t)*q],1) for q,y in((ro,-th/2),(ro,th/2),(ri,th/2),(ri,-th/2))]);f=[]
    for a,b in((0,1),(1,2),(2,3),(3,0)):f+=[(a*k+j,b*k+j,b*k+(j+1)%k,a*k+(j+1)%k) for j in range(k)]
    meshobj(V_,f,m,g,smooth=False,name='gear')
    for i in range(sp):box((r*.10,th*.7,r*1.36),(0,0,0),m,g,bev=.01,rot=(0,pi*i/sp,0)) if i<(sp+1)//2 or sp%2 else None
    cyl(r*.20,r*.20,th*1.5,(0,th*.75,0),m,g,seg=24,rot=(pi/2,0,0));return g
ROM=['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']
def dial(par,r=1.0,y=0,m=None,num=1,skip=(),em=.30,ink=None):
    """clock face in the xz plane, looks towards -y"""
    ink=ink or pbr('ink9','#141a34',.35);o=rev([(.0001,y-.030*r),(r*.5,y-.026*r),(r*.95,y-.008*r),(r,y)],m or enamel(em),par);O=[o]
    for i in range(60):
        a=2*pi*i/60;l=.05 if i%5 else .085
        if (i/5 in skip) and i%5==0:continue
        O.append(box(((.012 if i%5 else .026)*r,.006*r,l*r),(math.sin(a)*r*.90,y-.018*r,math.cos(a)*r*.90),ink,par,bev=0,rot=(0,a,0)))
    if num:
        for i,x in enumerate(ROM):
            if i in skip:continue
            a=2*pi*i/12;b=a if not 90<i*30<270 else a+pi;O.append(text(x,.17*r,(math.sin(a)*r*.735,y-.026*r,math.cos(a)*r*.735),ink,par,rot=(pi/2,b,0),ext=.004*r,font=CZ))
    return O
class ClockHand:
    """a clock hand as long as a street: ring near the tip, a leaf for a point, gold edge. grip at local z=0, points along +z, flat side looks along y"""
    def __init__(s,L=17.0,k=1.0,gl=.0):
        s.g=empty();s.L=L;m=DS();gd=brass('#ffc860','#c07a20',.16,1.0,.10+gl,'edge');O=[]
        def bar(z0,z1,w0,w1,th=.20):
            n=26;z=np.linspace(z0,z1,n);w=np.interp(z,[z0,z1],[w0,w1]);R_=np.stack([np.stack([np.array([-1,-.55,0,.55,1,.55,0,-.55])*a*k,np.array([0,-.8,-1,-.8,0,.8,1,.8])*th*k,np.full(8,q)],1) for q,a in zip(z,w)]);O.append(meshobj(R_.reshape(-1,3),gridfaces(n,8),m,s.g,smooth=False,name='blade'))
            for q in(-1,1):O.append(tube(np.stack([q*w*k,0*z,z],1),.055*k,6,gd,s.g))
        bar(1.4,L*.63,.50,.30);R0=L*.075;zc=L*.63+R0*.92;O.append(torus(R0,.26*k,(0,0,zc),m,s.g,rot=(pi/2,0,0),n=56,k=10,scale=(1,1,1)));O.append(torus(R0+.24*k,.06*k,(0,0,zc),gd,s.g,rot=(pi/2,0,0),n=56,k=8));O.append(torus(R0-.24*k,.06*k,(0,0,zc),gd,s.g,rot=(pi/2,0,0),n=56,k=8))
        z0=zc+R0*.9;u=np.linspace(0,1,34);w=(.32+1.10*np.sin(np.pi*u**.62)**1.1)*(1-u**5)*k*L/17;w[-1]=.01;z=z0+(L-z0)*u;R_=np.stack([np.stack([np.array([-1,-.5,0,.5,1,.5,0,-.5])*a,np.array([0,-.75,-1,-.75,0,.75,1,.75])*.22*k*(1-q**4*.9),np.full(8,h)],1) for h,a,q in zip(z,w,u)]);O.append(meshobj(R_.reshape(-1,3),gridfaces(34,8),m,s.g,smooth=False,name='leaf'))
        for q in(-1,1):O.append(tube(np.stack([q*w,0*z,z],1),.06*k,6,gd,s.g))
        O.append(cyl(.42*k,.42*k,3.2,(0,0,-1.7),brass('#8a5a2a','#3a2010',.4,1,0,'grip'),s.g,seg=20));O.append(ball(.72*k,(0,0,1.4),gd,s.g,seg=26,scale=(1.5,.6,.8)));O.append(ball(.75*k,(0,0,-2.1),gd,s.g,seg=26));s.O=O
    def __call__(s,pos,d,flat=(0,1,0)):
        Z=V(d).normalized();Y=V(flat);Y=(Y-Z*Y.dot(Z)).normalized();X=Y.cross(Z);s.g.location=pos;s.g.rotation_euler=MX((X,Y,Z)).transposed().to_euler();s.M=MX.Translation(V(pos))@MX((X,Y,Z)).transposed().to_4x4()
    def P(s,z,x=0,y=0):return s.M@V((x,y,z))
    def hide(s,h=1):
        for o in s.O:o.hide_render=bool(h)
# ---------------------------------------------------------------- the Old Year
class Year:
    """20 m of clock and calendar. Looks towards -y. His feet are far below: root z about -6 when he stands at the tower"""
    HS=5.0
    def __init__(s,pages=1.0,body=1,hands=1):
        s.seed=31;s.hs=[];s.root=empty();s.b=empty(s.root);g=np.random.default_rng(7);bs=BS();gd=brass('#ffc45a','#a8641c',.14,1.0,0,'g');ds=DS();s.pg=None;s.arm=[]
        KB=[(-27,9.6,7.4,1.0),(-14,8.2,6.4,.8),(-2,6.8,5.3,.4),(5,5.5,4.4,.1),(9.4,5.2,3.9,-.2),(11.4,5.2,3.4,-.6),(12.7,3.9,2.7,-1.1),(13.4,2.2,1.9,-1.4),(13.6,.5,.5,-1.5)]
        if body:
            z,a,b,cy=smoothz(KB,60);cl=cloth8('#1a2350','cotton',6);R_=rings(z,a,b,96,2.2,cy=cy);uvloft(R_,cl,s.b,name='coat');n=int(3000*pages*(1 if HQ['hair']>.9 else .55));zz=-27+39.6*g.random(n*2)**.85;zz=np.sort(zz);th=g.uniform(0,2*np.pi,n*2);from scipy.interpolate import PchipInterpolator as Pc;K=np.array(KB);fa,fb,fc=[Pc(K[:,0],K[:,j]) for j in(1,2,3)];e=2/2.2;f_=lambda t,z:np.stack([np.sign(np.cos(t))*abs(np.cos(t))**e*fa(z),np.sign(np.sin(t))*abs(np.sin(t))**e*fb(z)+fc(z),z],1);P_=f_(th,zz);ok=~((np.abs(P_[:,0])<2.75)&(P_[:,1]<-1)&(zz>5.2));ii_=np.sort(g.permutation(np.where(ok)[0])[:n]);th,zz,P_=th[ii_],zz[ii_],P_[ii_];n=len(zz);U_=f_(th+.02,zz)-f_(th-.02,zz);U_/=np.linalg.norm(U_,axis=1)[:,None];D_=f_(th,zz-.2)-f_(th,zz+.2);D_/=np.linalg.norm(D_,axis=1)[:,None];N_=np.cross(U_,D_);ce=np.stack([0*zz,fc(zz),zz],1);N_*=np.sign((N_*(P_-ce)).sum(1))[:,None]
            r=g.normal(size=n)*.16;U2=U_*np.cos(r)[:,None]+D_*np.sin(r)[:,None];D2=D_*np.cos(r)[:,None]-U_*np.sin(r)[:,None];s.pd=(P_,U2,D2,N_,g.uniform(.85,1.25,n)*1.15,g.uniform(0,6.28,n),g.uniform(.05,.45,n));s.pg=pagemesh(n,pagemat(.07),'coatpages',s.b,3);s.pn=n
            # chest: a brass frame, wheels, and two little doors
            y0=-4.15;box((5.2,.7,6.7),(0,y0+.35,8.45),pbr('chblack','#0c0a10',.6),s.b,bev=.3,seg=5);[box(q,l,bs,s.b,bev=.12,seg=4) for q,l in(((5.9,.8,.42),(0,y0,11.75)),((5.9,.8,.42),(0,y0,5.15)),((.42,.8,6.9),(-2.8,y0,8.45)),((.42,.8,6.9),(2.8,y0,8.45)))];[ball(.30,(x,y0-.45,z_),gd,s.b,seg=20) for x in(-2.8,2.8) for z_ in(5.15,8.45,11.75)]
            s.gr=[(gear(r_,n_,.28,m_,s.b,(x,y0-.12-.22*l_,z_)),q) for r_,n_,m_,x,l_,z_,q in((1.18,18,gd,-1.35,0,10.45,1),(.86,13,bs,.62,1,10.75,-18/13),(.70,11,gd,1.92,0,10.15,18/11),(.62,10,bs,-2.05,1,8.55,-18/10),(.62,10,bs,2.10,1,8.45,-18/10),(.50,8,gd,-2.2,0,7.35,18/8),(.50,8,gd,2.2,0,7.25,18/8),(.55,9,bs,2.0,1,6.05,-2),(.55,9,bs,-2.0,1,6.15,-2))]
            s.inn=box((2.5,.3,3.5),(0,y0-.10,7.35),glow('#ffd27a',2.4,'inner'),s.b,bev=0);w=woodmat();s.drs=[]
            for q in(-1,1):
                d=empty(s.b,(q*1.30,y0-.52,7.35));box((1.28,.22,3.5),(-q*.64,0,0),plankmat('#8a4a26','#4a2410',w=.32,axis=0,gl=1),d,bev=.05);[box((.90,.10,1.25),(-q*.64,-.12,zz_),brass('#c88a34','#5a3410',.3,1,0,'dp'),d,bev=.05) for zz_ in(-.82,.82)];ball(.13,(-q*1.08,-.2,0),gd,d,seg=16);s.drs.append((q,d))
            [box(a_,b_,bs,s.b,bev=.08) for a_,b_ in(((3.1,.55,.26),(0,y0-.35,9.28)),((3.1,.55,.26),(0,y0-.35,5.50)),((.26,.55,3.8),(-1.48,y0-.35,7.4)),((.26,.55,3.8),(1.48,y0-.35,7.4)))];meshobj([(-1.7,y0-.62,9.35),(1.7,y0-.62,9.35),(0,y0-.62,10.15),(-1.7,y0-.1,9.35),(1.7,y0-.1,9.35),(0,y0-.1,10.15)],[(0,1,2),(0,2,5,3),(1,4,5,2)],coppergreen(.4),s.b,smooth=False)
            for q in(-1,1):                                  # shoulder plates
                P0=(q*4.45,-.5,11.9);sh=empty(s.b,P0);sh.rotation_euler=(0,q*.42,0);rev([(.001,1.05),(.9,.95),(1.6,.55),(1.95,.0),(2.05,-.12),(1.95,-.22)],bs,sh,48,'z');gear(2.12,22,.20,gd,sh,(0,0,-.10)).rotation_euler=(pi/2,0,0);ball(.34,(0,0,1.12),gd,sh,seg=20)
        s.nk=empty(s.b,(0,-1.9,12.7));[torus(1.25-.05*i,.24,(0,.1,-.6+.42*i),bs if i%2 else ds,s.nk,n=48,k=12) for i in range(4)]
        s.hd=empty(s.nk);H=s.H=empty(s.hd,(0,-.7,2.9));H.scale=(s.HS,)*3;s.hc=H
        rev([(.0001,.34),(.50,.33),(.64,.24),(.66,.0),(.66,-.26),(.70,-.29),(.735,-.34),(.735,-.40),(.70,-.445),(.655,-.45),(.63,-.41),(.615,-.365)],brass('#c88f3a','#4a2a10',.24,2.2,0,'h'),H,96);torus(.70,.020,(0,-.445,0),gd,H,rot=(pi/2,0,0),n=80,k=10);[ball(.028,(math.cos(a)*.715,-.43,math.sin(a)*.715),gd,H,seg=12) for a in np.linspace(0,2*pi,25)[:-1]]
        s.dl=dial(H,.62,-.365,num=1,skip=(6,),em=.06,m=oldenamel())
        s.eye=[];dk=pbr('sock9','#241408',.6);lm=brass('#b87a30','#4a2a10',.34,3,0,'lid')
        for q in(-1,1):
            E=empty(H,(q*.215,-.385,.105));torus(.128,.022,(0,-.004,0),gd,E,rot=(pi/2,0,0),n=48,k=12);ball(.122,(0,.045,0),dk,E,seg=26,scale=(1,.5,1));ew=pbr('yball','#fff4dc',.05,Coat_Weight=1,Emission_Color='#ffe2a8',Emission_Strength=.5);w_=nov(ball(.102,(0,-.005,0),ew,E,seg=34));gl=nov(ball(.1025,(0,-.005,0),glow('#ff5a12',9.0,'yr'),E,seg=34));ir=nov(ball(.062,(0,-.062,0),pbr('yiris','#c8741a',.08,Coat_Weight=1,Emission_Color='#ff9a2a',Emission_Strength=.45),E,seg=28,scale=(1,.75,1)));pu=nov(ball(.040,(0,-.088,0),pbr('eyep','#0a0812',.05,Coat_Weight=1),E,seg=26,scale=(1,.62,1)));hl=nov(ball(.015,(-.024,-.124,.032),glow('#ffffff',6),E,seg=12));dom=np.array([[(math.cos(b_)*math.cos(a)*.114,math.cos(b_)*math.sin(a)*.114,math.sin(b_)*.114) for a in np.linspace(0,2*pi,40,endpoint=False)] for b_ in np.linspace(-.02,pi/2-.04,14)]);up=empty(E,(0,-.004,0));uvloft(dom,lm,up,name='lid');dn=empty(E,(0,-.004,0));dn.rotation_euler=(pi,0,0);d2=empty(dn);uvloft(dom,lm,d2,name='lid')
            br=empty(H,(q*.215,-.475,.285));tube(crom([(-q*.15,0,-.02),(-q*.05,-.02,.022),(q*.08,-.01,.030),(q*.20,.02,-.015)],20),np.interp(np.linspace(0,1,20),[0,.25,.6,1],[.020,.046,.040,.006]),12,ds,br,flat=.55);s.eye.append((q,E,w_,gl,ir,pu,hl,up,d2,br))
        s.th=[]                                              # his own little hands turn round the nose
        for L_,w0,j in((.40,.016,0),(.27,.022,1)):
            h=empty(H,(0,-.418-.010*j,0));tube([(0,0,-.07),(0,0,.0),(0,0,L_*.72)],[w0*.8,w0,w0*.8],8,ds,h,flat=.4);tube([(0,0,L_*.66),(0,0,L_*.80),(0,0,L_)],[w0*.7,w0*2.3,.001],8,ds,h,flat=.35);s.th.append(h)
        ball(.062,(0,-.455,0),gd,H,seg=26,scale=(1,.95,1))
        s.maw=ball(1,(0,-.375,-.30),pbr('ymaw','#0a0403',.7,Emission_Color='#ff5a1a',Emission_Strength=.015),H,seg=30);s.jaw=empty(H,(0,-.10,-.20));cp=smoothz([(-.355,.10,.050),(-.350,.135,.075),(-.30,.185,.095),(-.225,.215,.100),(-.205,.212,.098),(-.200,.19,.08)],18);o=uvloft(rings(cp[0],cp[1],cp[2],48,3.0,cy=-.275),brass('#c88f3a','#4a2a10',.24,2.2,0,'h'),s.jaw);text('VI',.095,(0,-.380,-.275),pbr('ink9','#141a34',.35),s.jaw,ext=.004,font=CZ);[box((.040,.030,.050),((i-2.5)*.052,-.335,-.185),pbr('tooth9','#fff2d8',.25,Coat_Weight=.5),s.jaw,bev=.008) for i in range(6)];[box((.042,.030,.050),((i-2.5)*.054,-.405,-.200),pbr('tooth9','#fff2d8',.25,Coat_Weight=.5),H,bev=.008) for i in range(6)]
        s.pen=empty(s.jaw,(0,-.28,-.35));cyl(.010,.010,.30,(0,0,-.30),gd,s.pen,seg=10);rev([(.0001,-.030),(.08,-.026),(.115,-.008),(.118,.008),(.10,.022),(.0001,.026)],gd,s.pen,40).location=(0,0,-.36)
        s.ms=[]
        for q in(-1,1):
            e_=empty(H,(q*.015,-.445,-.115));tube(crom([(0,0,0),(q*.10,-.055,-.045),(q*.24,-.055,-.050),(q*.37,-.03,.005),(q*.445,-.005,.095),(q*.42,.0,.165),(q*.365,-.005,.150),(q*.372,-.01,.115)],46),np.interp(np.linspace(0,1,46),[0,.18,.42,.7,.9,1],[.040,.074,.062,.034,.020,.010]),14,ds,e_,flat=.72);s.ms.append((q,e_))
            tube(crom([(q*.70,-.10,-.40),(q*.86,-.12,-.30),(q*.90,-.12,-.08),(q*.80,-.12,.03),(q*.735,-.12,-.05),(q*.79,-.12,-.13)],34),np.linspace(.075,.026,34),12,bs,H)
            c_=empty(H,(q*.62,-.02,.52));c_.rotation_euler=(0,q*.75,0);rev([(.001,.17),(.07,.165),(.125,.12),(.150,.05),(.158,.0),(.170,-.012),(.158,-.018),(.12,.0)],gd,c_,40,'z');ball(.030,(0,0,.185),gd,c_,seg=14)
        cg=coppergreen(1.6);k=8;t=np.linspace(0,2*np.pi,k,endpoint=False)+pi/8;prof=[(.50,.50),(.66,.505),(.70,.52),(.70,.60),(.62,.62),(.55,.66),(.40,.86),(.27,1.12),(.16,1.42),(.075,1.70),(.03,1.86),(.005,1.88)];R_=np.array([np.stack([np.cos(t)*r_,np.sin(t)*r_*.82,np.full(k,z_)],1) for r_,z_ in prof]);meshobj(R_[:5].reshape(-1,3),gridfaces(5,k),bs,H,smooth=False);meshobj(R_[4:].reshape(-1,3),gridfaces(len(prof)-4,k),cg,H,smooth=False)
        for a in t:tube([(math.cos(a)*r_*1.01,math.sin(a)*r_*.83,z_) for r_,z_ in prof[5:-1]],.014,8,gd,H);ball(.040,(math.cos(a)*.69,math.sin(a)*.57,.635),gd,H,seg=14)
        cyl(.012,.006,.34,(0,0,1.86),gd,H,seg=10);ball(.050,(0,0,1.92),gd,H,seg=18);[tube([(0,0,2.18),(math.sin(a)*.055,0,2.18+math.cos(a)*.055),(math.sin(a)*.12,0,2.18+math.cos(a)*.12)],[.022,.016,.001],6,gd,H) for a in np.arange(0,6.2,pi/4)];box((.17,.06,.20),(0,-.385,.80),bs,H,bev=.02,rot=(-.52,0,0));box((.11,.07,.14),(0,-.395,.80),glow('#ffc05a',4,'dorm'),H,bev=.01,rot=(-.52,0,0))
        for i,q in enumerate((-1,1)):
            o=meshobj(np.zeros((30*20,3)),gridfaces(30,20),cloth8('#1a2350','cotton',6),None);o2=meshobj(np.zeros((14*22,3)),gridfaces(14,22),bs,None);g_=empty();h=Hand(g_,q,brass('#d8a040','#5a3410',.26,14,0,'hand'),1.0,(0,0,-.03));h.g.scale=(23.0,)*3;K=int(300*(1 if HQ['hair']>.9 else .6));rg=np.random.default_rng(50+i);pg=pagemesh(K,pagemat(.07),'armpages',None,9+i);s.arm.append((q,o,o2,g_,h,pg,np.sort(rg.uniform(.02,.74,K)),rg.uniform(0,6.28,K),rg.uniform(.8,1.2,K),rg.uniform(0,6.28,K)))
        s.mn=ClockHand(17.0) if hands else None;s.hr=ClockHand(11.5,1.15) if hands>1 else None;s.mood(1)
    def mood(s,rage,pu=1.0):
        for q,E,w,gl,ir,p,hl,up,dn,br in s.eye:gl.hide_render=not rage;ir.hide_render=bool(rage);w.hide_render=bool(rage);hl.hide_render=bool(rage);p.scale=(.42,.62,1.25) if rage else(pu,.62,pu);ir.scale=(1,.6,1) if rage else(1.2,.82,1.2)
        s.rage=rage
    def __call__(s,pos=(0,-17,-6),yaw=pi,t=0,lean=.10,hx=0,hy=0,hr=0,jaw=0,lid=.12,slid=0,ba=.4,bh=0,look=(0,0),L=None,R_=None,wind=0,tw=0,tm=None,doors=0,side=0,sway=1.0,pen=1.0,fl=1.0,gone=0):
        """L, R_ (his hands as seen from the front of the picture when yaw=pi): (wrist, fingers, palm, curl) or dict(w=wrist,b=blade direction,f=finger hint,cu=1,s=ClockHand,flat=)"""
        br_=.012*math.sin(t*1.7)*sway;s.root.location=pos;s.root.rotation_euler=(0,0,yaw);s.b.rotation_euler=(lean+br_,side+.010*math.sin(t*1.1)*sway,tw);s.nk.rotation_euler=(-lean*.75+hx-br_,hr-side*.7,hy);s.jaw.location=(0,-.10,-.20-.115*jaw);s.jaw.rotation_euler=(jaw*.10,0,0);s.maw.scale=(.165,.075,.030+.075*jaw);s.maw.location=(0,-.372,-.262-.055*jaw);s.pen.rotation_euler=(-.10,.42*math.sin(t*3.7)*pen,0)
        for q,e_ in s.ms:e_.rotation_euler=(0,-q*(.05*math.sin(t*2)+.16*jaw),0);e_.location.z=-.115+.02*jaw
        tm=(11.6+t*.004) if tm is None else tm;s.th[0].rotation_euler=(0,2*pi*(tm%1),0);s.th[1].rotation_euler=(0,2*pi*(tm%12)/12,0)
        for q,E,w,gl,ir,p,hl,up,dn,b in s.eye:
            gx,gz=[a*(.4 if s.rage else 1) for a in(look[0]*.034,look[1]*.032)];p.location=(gx*1.2,-.098+.014*(abs(look[0])+abs(look[1])),gz*1.2);ir.location=(gx,-.062+.010*abs(look[0]),gz);hl.location=(gx-.024,-.128,gz+.032);up.rotation_euler=(-1.15*(1-lid)+.50*lid,0,0);dn.rotation_euler=(1.35*(1-slid)-.35*slid,0,0);b.rotation_euler=(0,-q*ba*.62,0);b.location=(q*(.215-.015*ba),-.475,.285+.07*bh-.03*max(0,ba))
        if s.pg:
            P_,U_,D_,N_,k,ph,li=s.pd;h=np.array([0,.33,.66,1.0]);f=li[:,None]*h[None]**1.6*(1+.8*wind)+(.05+.30*wind)*np.sin(t*(4+7*wind)+ph[:,None]-h[None]*2.2)*h[None]+.06;kk=k*np.clip(1.6-gone*2.6+.6*np.sin(ph),0,1) if gone else k;C_=P_[:,None]+D_[:,None]*(h[None]*1.28*kk[:,None]*(1-.25*wind*h[None]))[...,None]+N_[:,None]*(f*kk[:,None])[...,None];C_=C_+(0 if not wind else np.array((0,0,1.0))*(wind*.45*h[None]**2*kk[:,None])[...,None]);W_=U_[:,None]*(kk*.5)[:,None,None];setv(s.pg,np.stack([C_-W_,C_+W_],2).reshape(-1,3))
            for g_,q in s.gr:g_.rotation_euler=(0,q*t*1.1*fl,0)
            for q,d in s.drs:d.rotation_euler=(0,0,q*1.95*doors)
        bpy.context.view_layer.update();BM=s.b.matrix_world;sw_=math.cos(yaw)<0;TT=[L,R_][::-1] if sw_ else [L,R_]
        for i,T_ in enumerate(TT):
            q,o,o2,g_,h,pg,uu,aa,pk,ph=s.arm[i]
            if T_ is None:T_=(BM@V((q*6.6,-3.4,2.2)),(0,0,-1),(-q,0,0),.35)
            bl=None
            if isinstance(T_,dict):
                bl=T_;B_=V(T_['b']).normalized();f=V(T_['f']);f=(f-B_*f.dot(B_)).normalized();Y=-B_;Z=-f;X=Y.cross(Z);rot=MX((X,Y,Z)).transposed().to_euler();pl=-q*X;W_=V(T_['w']);cu=T_.get('cu',.95);fd=f
            else:W_,f,pl,cu=T_;W_=V(W_);fd=V(f).normalized();rot=hrot(f,pl,q)
            S_=BM@V((q*4.4,-.5,11.3));d=W_-S_;L_=d.length;l1=max(6.4,L_/2*1.02);a=L_/2;hh_=math.sqrt(max(0,l1*l1-a*a));pole=BM.to_3x3()@V((q*1.0,.55,-.55));dn_=d.normalized();pole=(pole-dn_*pole.dot(dn_)).normalized();E_=S_+dn_*a+pole*hh_;wr=W_-fd*1.0;P_=bez([S_,S_+(E_-S_)*1.18,E_+(E_-(S_+wr)/2)*.33,W_-fd*3.2],30);P_=np.concatenate([P_,bez([P_[-1],W_-fd*2.0,W_+fd*.35],11)[1:]]);A,Bb=frames(P_,(0,-1,.01));c=np.linspace(0,2*np.pi,20,endpoint=False);u=np.linspace(0,1,40);r_=np.interp(u,[0,.3,.6,.80],[1.95,1.55,1.35,1.30]);j=slice(0,30);setv(o,(P_[j][:,None]+A[j][:,None]*(r_[j][:,None]*np.cos(c))[...,None]+Bb[j][:,None]*(r_[j][:,None]*np.sin(c))[...,None]).reshape(-1,3));c2=np.linspace(0,2*np.pi,22,endpoint=False);j=slice(26,40);r2=np.array([1.62,1.72,1.72,1.50,1.18,1.14,1.24,1.12,1.10,1.20,1.08,1.05,1.14,.98]);setv(o2,(P_[j][:,None]+A[j][:,None]*(r2[:,None]*np.cos(c2))[...,None]+Bb[j][:,None]*(r2[:,None]*np.sin(c2))[...,None]).reshape(-1,3));g_.location=W_;g_.rotation_euler=rot;fcurl(h,cu)
            if bl and bl.get('s'):bl['s'](W_+fd*2.25+V(pl)*.95-B_*0.0,B_,bl.get('flat',tuple(f)))
            ii=uu*39;jj=ii.astype(int);w_=(ii-jj)[:,None];C_=P_[jj]*(1-w_)+P_[jj+1]*w_;T0=P_[np.minimum(jj+1,39)]-P_[jj];T0/=np.linalg.norm(T0,axis=1)[:,None];sd=A[jj]*np.cos(aa)[:,None]+Bb[jj]*np.sin(aa)[:,None];U_=np.cross(sd,T0);rt=C_+sd*(np.interp(uu,u,r_)*1.0)[:,None];hv=np.array([0,.33,.66,1.0]);f_=(.06+(.10+.55*wind)*hv[None]**1.6+(.05+.25*wind)*np.sin(t*(4+7*wind)+ph[:,None]-hv[None]*2)*hv[None]);kk=pk*(np.clip(1.6-gone*2.6+.6*np.sin(ph),0,1) if gone else 1);C2=rt[:,None]+(T0[:,None]*.75+np.array((0,0,-.55)))*(hv[None]*1.15*kk[:,None])[...,None]+sd[:,None]*(f_*kk[:,None])[...,None];W2=U_[:,None]*(kk*.48)[:,None,None];setv(pg,np.stack([C2-W2,C2+W2],2).reshape(-1,3));setattr(s,'AP%d'%((1-i) if sw_ else i),P_)
        s.t_=t;return s
    def P(s,x,on='H'):bpy.context.view_layer.update();return dict(H=s.H,b=s.b,nk=s.nk,jaw=s.jaw)[on].matrix_world@V(x)
    def parts(s):
        O=list(s.root.children_recursive)
        for a in s.arm:O+=[a[1],a[2],a[5]]+list(a[3].children_recursive)
        return O
# ---------------------------------------------------------------- the party horn
def foil(em=.05,st=.10,key=''):
    k=('FOIL',em,st,key)
    if k in MATS:return MATS[k]
    m=pbr('foil%.2f%.3f'%(em,st)+key,'#e8242e',.22,Coat_Weight=.8,Metallic=.25).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;uv=N.new('ShaderNodeUVMap');sp=N.new('ShaderNodeSeparateXYZ');L.new(uv.outputs[0],sp.inputs[0]);M=NM(N,L);v=M('LESS_THAN',M('FRACT',M('DIVIDE',M('ADD',sp.outputs[1],M('MULTIPLY',sp.outputs[0],.5)),st)),.5);mx=N.new('ShaderNodeMixRGB');L.new(v,mx.inputs[0]);mx.inputs[1].default_value=(*lin('#d8121e'),1);mx.inputs[2].default_value=(*lin('#ffcf4a'),1);L.new(mx.outputs[0],I['Base Color']);L.new(mx.outputs[0],I['Emission Color']);I['Emission Strength'].default_value=em;MATS[k]=m;return m
class Horn:
    """call(u): 0 = rolled up, 1 = straight. It sits in the mouth of a person. big = the same paper, as long as a street"""
    def __init__(s,p=None,n=90,w=.115,L0=.95,em=.10):
        s.p=p;s.n=n;s.L0=L0;s.S=Scarf(n,w,.018,L0,fr=0);s.S.o.data.materials[0]=foil(em,.16);s.g=empty();pl=pbr('hplast','#ffffff',.2,Coat_Weight=.6);cyl(.017,.030,.13,(0,0,0),pl,s.g,seg=20,bev=.004);cyl(.026,.026,.022,(0,0,.115),pbr('hpl2','#2a6ae0',.2,Coat_Weight=.6),s.g,seg=20,bev=.004);s.fe=[nov(meshobj(np.zeros((8,3)),[(0,1,3,2),(2,3,5,4),(4,5,7,6)],pbr('hfr%d'%i,['#ffd84a','#ff5a8a','#4ad8ff'][i%3],.4,Emission_Color=['#ffd84a','#ff5a8a','#4ad8ff'][i%3],Emission_Strength=.2),None)) for i in range(5)]
    def mouth(s):
        bpy.context.view_layer.update();p=s.p;M=p.hc.matrix_world;k=p.c.get('head',1.08);o=M@V((0,-p.D/2-.004,-.100*k));f=(M.to_3x3()@V((0,-1,-.04))).normalized();up=(M.to_3x3()@V((0,0,1))).normalized();return o,f,up
    def __call__(s,u=0,wob=0,t=0,at=None,k=1.0,droop=0):
        o,f,up=at or s.mouth();f,up,o=V(f).normalized(),V(up),V(o);up=(up-f*up.dot(f)).normalized();sd=f.cross(up);s.g.location=o;s.g.rotation_euler=f.to_track_quat('Z','Y').to_euler();s.g.scale=(k,)*3;a0=o+f*.13*k;Lt=s.L0*k;ls=Lt*u;v=np.linspace(0,Lt,s.n);P_=np.zeros((s.n,3));rem=max(0,Lt-ls);r0=(.030+.062*math.sqrt(max(0,1-u)))*k
        i=v<=ls;x=v[i];wv=.05*k*wob*np.sin(x/k*9-t*40)*(x/Lt);P_[i]=np.array(a0)+np.outer(x,f)+np.outer(wv-droop*x*x,up);b=np.array(a0+f*ls)+np.array(up)*(.05*k*wob*math.sin(ls/k*9-t*40)*u-droop*ls*ls)
        if (~i).any():w_=v[~i]-ls;q=w_/max(rem,1e-6);turn=(1.2+2.2*(1-u))*2*pi*q;rr=r0*(1-.72*q);P_[~i]=b-np.array(up)*r0+np.outer(np.sin(turn)*rr,f)+np.outer(np.cos(turn)*rr,up)
        s.S(P_,tuple(sd));e=P_[-1] if u<.9 else P_[-1]
        for j,o_ in enumerate(s.fe):
            a=(j-2)*.42;d=np.array(f)*math.cos(a)+np.array(sd)*math.sin(a);q_=np.linspace(0,1,4)*.17*k;c=np.array(e)+np.outer(q_,d)+np.outer(.03*k*np.sin(q_/k*20-t*30+j),up);h=.014*k;setv(o_,np.stack([c-np.array(sd)*h,c+np.array(sd)*h],1).reshape(-1,3));o_.hide_render=u<.15
    def tip(s):return s.S.P[-1]
    def hide(s,h=1):
        for o in [s.S.o]+s.fe+list(s.g.children_recursive):o.hide_render=bool(h)
HB=dict(Rp=1.72,Re=1.62,Ro=-.42,Rf=.78)                        # his right hand holds the horn at his mouth
# ---------------------------------------------------------------- places
def skyeve(k=1.0,mood='eve'):
    if mood=='eve':dusk(k=.66*k,fill=0,front=0,stars=1.0,sun=(0,1,-1),c=('#080c30','#2c2a72','#c0705a'),cl=('#7a5a94','#1c1f58'),warm='#000000');light('SUN',(0,0,0),2.4,'#a4bcff',.05,look=(.50,.45,-.62));light('SUN',(0,0,0),1.0,'#c08aff',.5,look=(-.6,-.5,-.6));grade(hd=125,hs=16,hmax=.62,haze=(.22,.17,.38),bloom=.15,ev=.95,sat=1.05)
    elif mood=='storm':dusk(k=.60*k,fill=0,front=0,stars=.3,sun=(0,1,-1),c=('#0a0a26','#3a2458','#d0603a'),cl=('#8a4a5a','#241a44'),warm='#000000');light('SUN',(0,0,0),2.0,'#b4b8ff',.06,look=(.50,.45,-.62));light('SUN',(0,0,0),1.3,'#ff9a5a',.4,look=(-.6,-.5,-.4));grade(hd=105,hs=16,hmax=.66,haze=(.30,.17,.24),bloom=.15,ev=.95,sat=1.06)
    else:dusk(k=1.35*k,fill=0,front=0,stars=.12,sun=(0,1,-1),c=('#4a7ad4','#ffb4a4','#ffe2a0'),cl=('#fff0dc','#e8a8c0'),warm='#000000');light('SUN',(0,0,0),5.4,'#ffc88a',.03,look=(.35,.80,-.34));light('SUN',(0,0,0),1.6,'#a8c0ff',.5,look=(-.4,-.8,-.6));grade(hd=170,hs=24,hmax=.55,haze=(1.0,.70,.58),bloom=.11,ev=.46,sat=1.10)
def cobble():
    k=('COB',)
    if k in MATS:return MATS[k]
    m=pbr('cob','#6a6478',.5,Specular_IOR_Level=.6);N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;g=N.new('ShaderNodeNewGeometry');v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=2.6;v.inputs['Randomness'].default_value=.55;L.new(g.outputs['Position'],v.inputs['Vector']);c=N.new('ShaderNodeTexVoronoi');c.inputs['Scale'].default_value=2.6;c.inputs['Randomness'].default_value=.55;L.new(g.outputs['Position'],c.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs['From Max'].default_value=.13;L.new(v.outputs['Distance'],r.inputs[0]);cr=N.new('ShaderNodeValToRGB');sp=N.new('ShaderNodeSeparateColor');L.new(c.outputs['Color'],sp.inputs[0]);L.new(sp.outputs[0],cr.inputs[0]);cr.color_ramp.elements[0].color=(*lin('#4a4658'),1);cr.color_ramp.elements[1].color=(*lin('#8f869a'),1);mx=N.new('ShaderNodeMixRGB');L.new(r.outputs[0],mx.inputs[0]);mx.inputs[1].default_value=(.012,.011,.018,1);L.new(cr.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],I['Base Color']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.8;b.inputs['Distance'].default_value=.05;L.new(r.outputs[0],b.inputs['Height']);L.new(b.outputs[0],I['Normal']);MATS[k]=m;return m
def lantern(x,y,z,e=26,s=1.0,li=1):
    k=('LNT',);
    if k not in MATS:
        dk=pbr('iron9','#1c1a20',.35,Metallic=.7);O=[cyl(.05,.05,.5,(0,0,0),dk,None,seg=10),cyl(.16,.20,.05,(0,0,.5),dk,None,seg=6),cyl(.15,.19,.34,(0,0,.55),glow('#ffb850',6.5,'lnt'),None,seg=6,bev=.005),cyl(.24,.03,.18,(0,0,.88),dk,None,seg=6),ball(.035,(0,0,1.08),dk,None,seg=10)];MATS[k]=join(O,'lantern');MATS[k].hide_render=True
    o=dup(MATS[k],(x,y,z),0,s);o.visible_shadow=False;return (o,light('POINT',(x,y,z+.72*s),e,'#ffae50',.15)) if li else (o,None)
def lowtown9(z=-32,n=170,seed=4,x0=0,y0=-10,R0=15,R1=120,gm=None,skip=None,lit=1):
    meshobj([(-260,-330,z),(260,-330,z),(260,230,z),(-260,230,z)],[(0,1,2,3)],gm or mat('#1c2038',1,var=.3,bs=3),None,smooth=False);r=random.Random(seed);P_=[]
    for i in range(4000):
        if len(P_)>=n:break
        a=r.uniform(0,6.283);d=R0+(R1-R0)*r.random()**.72;x,y=x0+math.cos(a)*d,y0+math.sin(a)*d
        if any((x-p)**2+(y-q)**2<52 for p,q in P_) or (skip and skip(x,y)):continue
        P_.append((x,y))
    for i,(x,y) in enumerate(P_):dup(cottage(1+i%5,lit,0),(x,y,z),r.choice((0,pi/2,pi,-pi/2))+r.uniform(-.25,.25),r.uniform(1.05,1.45))
    gb=nov(ball(.30,(0,0,-999),glow('#ffb850',9,'spk'),None,seg=8));[nov(dup(gb,(x+r.uniform(-4.5,4.5),y+r.uniform(-4.5,4.5),z+3.0),0,r.uniform(.6,1.1))) for x,y in P_[::1]] if lit else None;return P_
def flags(a,b,n=14,sag=.8,cols=('#e8303a','#ffd23a','#3a8ae8','#ffffff','#3ab878'),s=.42,bulb=0):
    u=np.linspace(0,1,40)[:,None];P_=np.array(a)*(1-u)+np.array(b)*u;P_[:,2]-=(sag*4*u*(1-u))[:,0];tube(P_,.018,6,pbr('wire','#0c0a10',.6),None);O=[]
    for i in range(n):
        x=(i+.5)/n;p=np.array([np.interp(x,u[:,0],P_[:,j]) for j in range(3)]);d=np.array(b,float)-np.array(a);d/=np.linalg.norm(d)
        if bulb:O.append(nov(ball(.075,tuple(p-np.array((0,0,.09))),glow(['#ffd070','#ff8a5a','#8ae0ff','#b8ff8a'][i%4],8,'bulb'),None,seg=8)))
        else:O.append(meshobj([tuple(p-d*s*.42),tuple(p+d*s*.42),tuple(p+np.array((0,0,-s)))],[(0,1,2)],pbr('flg'+cols[i%5],cols[i%5],.7,Emission_Color=cols[i%5],Emission_Strength=.12),None,smooth=False))
    return O
def topfloor(rail=1,hut=1,shaft=1,fl=1,e=26,nolan=()):
    """the round platform on top of the tower, floor at z=0"""
    S=type('S',(),{})();st=stonemat('#9a8f98',0);rev([(.001,0),(5.9,0),(6.0,-.05),(6.0,-.45),(5.6,-.55),(5.5,-1.1),(4.9,-1.5)],st,None,64,'z');rev([(4.4,.012),(4.6,.018),(4.7,.012)],BS(),None,64,'z');rev([(1.5,.012),(1.62,.018),(1.7,.012)],BS(),None,48,'z');[box((.09,1.0,.012),(math.sin(a)*3.05,math.cos(a)*3.05,.010),BS(),None,bev=0,rot=(0,0,-a)) for a in np.linspace(0,2*pi,13)[:-1]]
    if shaft:box((8.2,8.2,31),(0,0,-17),wallstone(),None,bev=.2)
    S.rl=[]
    if rail:
        ps=pbr('balu','#b8aeb4',.6)
        for i in range(56):
            a=2*pi*i/56
            if i%7==0:S.rl.append(box((.42,.42,1.0),(math.cos(a)*5.45,math.sin(a)*5.45,.5),ps,None,bev=.05,rot=(0,0,a)))
            else:S.rl.append(cyl(.085,.085,.74,(math.cos(a)*5.45,math.sin(a)*5.45,.02),ps,None,seg=12))
        S.rl.append(torus(5.45,.13,(0,0,.80),ps,None,n=80,k=10))
        S.ln=[lantern(math.cos(a)*5.45,math.sin(a)*5.45,1.0,e,1.0,li=(j%2==0)) for j,a in enumerate(np.linspace(0,2*pi,9)[:-1]) if j not in nolan]
    if hut:
        w=plankmat('#8a5a34','#4a2c18',w=.24,axis=2);S.h=empty(None,(3.0,2.9,0));S.h.rotation_euler=(0,0,.62);box((1.7,1.3,2.3),(0,.65,1.15),wallstone(),S.h,bev=.05);R_=[(-1.05,-.15,2.25),(1.05,-.15,2.25),(1.05,1.45,2.25),(-1.05,1.45,2.25),(0,.65,3.3)];meshobj(R_,[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)],coppergreen(.5),S.h,smooth=False);box((1.12,.08,2.0),(0,-.01,1.0),glow('#ffb860',1.2,'hutin'),S.h,bev=0);S.dr=empty(S.h,(-.54,-.06,0));box((1.08,.08,1.96),(.54,0,.99),w,S.dr,bev=.02);ball(.05,(.95,-.08,1.0),GD(),S.dr,seg=12)
    if fl:S.fl=[flags((math.cos(a)*5.45,math.sin(a)*5.45,2.05),(math.cos(b)*5.45,math.sin(b)*5.45,2.05),9,.35) for a,b in((.3,.3+pi/4),(pi-.3-pi/4,pi-.3))] if 0 else []
    return S
def top(mood='eve',town=1,mn=1,**k):
    S=topfloor(**k);skyeve(1.0,mood)
    if town:lowtown9(n=170 if town==1 else 90)
    if mn:mountains(y=-330,w=560,h=88,seed=3,snow=.95,dip=.2);mountains(y=215,w=480,h=80,seed=5,snow=.95)
    return S
def bigtower(x=0,y=0,z=0,h=30,tm=(0,0),em=1.1,top_=1):
    """the clock tower seen from the town, front towards -y"""
    g=empty(None,(x,y,z));st=wallstone();bs=BS();box((9,9,h),(0,0,h/2),st,g,bev=.2);[box((9.7,9.7,.6),(0,0,zz),st,g,bev=.15) for zz in(.3,h*.35,h-.3)];[box((1.0,1.0,h),(qx*4.4,qy*4.4,h/2),st,g,bev=.12) for qx in(-1,1) for qy in(-1,1)];d=empty(g,(0,-4.62,h-6.0));dial(d,3.5,0,em=em);torus(3.6,.28,(0,0,0),bs,d,rot=(pi/2,0,0),n=72,k=12);hd_=[]
    for L_,w_,a in((3.0,.10,tm[0]),(2.0,.15,tm[1])):q=empty(d,(0,-.18,0));box((w_*2,.06,L_),(0,0,L_/2-.3),pbr('ink9','#141a34',.35),q,bev=.02);q.rotation_euler=(0,a,0);hd_.append(q)
    for i in range(3):box((1.0,.2,2.4),((i-1)*2.6,-4.55,h*.35+3.5),glow('#ffb860',2.0,'twin'),g,bev=.05)
    dr=box((2.0,.2,3.2),(0,-4.56,1.6),glow('#ffb860',1.4,'tdoor'),g,bev=.05)
    if top_:f=empty(g,(0,0,h));rev([(.001,.3),(6.4,.3),(6.6,.1),(6.4,-.6),(4.6,-1.4)],st,f,64,'z');torus(6.0,.16,(0,0,1.25),pbr('balu','#b8aeb4',.6),f,n=64,k=8);[cyl(.12,.12,.95,(math.cos(a)*6.0,math.sin(a)*6.0,.3),pbr('balu','#b8aeb4',.6),f,seg=8) for a in np.linspace(0,2*pi,41)[:-1]];[nov(ball(.30,(math.cos(a)*6.0,math.sin(a)*6.0,1.8),glow('#ffb850',8,'spk'),f,seg=12)) for a in np.linspace(0,2*pi,9)[:-1]]
    return g,d,hd_
def plaza9(mood='eve',ty=34,tower=1,h=30,tm=(-.18,-.05),lamps=((-1,-3),(1,4),(-1,12)),wd=8.6,bnt=1,n=4,y0=-8):
    """the square in front of the tower"""
    S=type('S',(),{})();skyeve(1.0,mood);meshobj([(-60,-40,0),(60,-40,0),(60,120,0),(-60,120,0)],[(0,1,2,3)],cobble(),None,smooth=False);S.tw=bigtower(0,ty,0,h,tm) if tower else None
    for q in(-1,1):
        y=y0
        for j in range(n):m,w_=bldg(j*3+(q>0)*2+1);dup(m,(q*wd,y+w_/2,0),q*-pi/2);y+=w_+.15
    r=random.Random(3)
    for i in range(26):x=r.uniform(-52,52);y=r.uniform(ty-6,ty+60);x+=(12 if x>0 else -12) if abs(x)<13 else 0;dup(cottage(1+i%5,1,0),(x,y,0),r.uniform(-.4,.4),1.5)
    for q,y in lamps:dup(lamp9(0),(q*(wd-1.9),y,0),q*-pi/2);light('POINT',(q*(wd-2.8),y,4.0),130,'#ffb45a',.18)
    if bnt:
        for i,y in enumerate((-1.5,3.5,8.5,14)):flags((-wd+.2,y,6.4+.3*(i%2)),(wd-.2,y+1.0,6.5),20 if not i%2 else 16,1.3,s=.62,bulb=i%2)
    mountains(y=190,w=480,h=95,seed=5,snow=.95);return S
class Firework:
    """one shell: call(e) seconds after it opened"""
    def __init__(s,pos,R0=16,c='#ffcf5a',n=90,seed=1,e=9,kind=0):
        g=np.random.default_rng(seed);u=g.normal(size=(n,3));u/=np.linalg.norm(u,axis=1)[:,None];s.u=u*(1 if kind==0 else g.uniform(.45,1,n)[:,None]);s.p=np.array(pos,float);s.R=R0;s.n=n;s.k=7;s.g=g.uniform(.85,1.15,n);s.o=nov(curves(np.zeros((n,s.k,3)),R0*.0075*np.linspace(.25,1.25,s.k),glow(c,e,'fw%s%d'%(c,seed)),None,'firework'));s.l=light('POINT',pos,0,c,3);s.e=R0*R0*90
    def __call__(s,e):
        s.o.hide_render=e<=0 or e>1.9;s.l.data.energy=s.e*max(0,1-e/1.2)**2*(e>0)
        if e<=0:return
        T=np.clip(e-np.linspace(.34,0,s.k)*min(1,.3+e*.6),0,None);r=s.R*(1-np.exp(-2.6*T))[None]*s.g[:,None];z=-1.6*T**2*(s.R/16);P_=s.p+s.u[:,None]*r[...,None];P_[...,2]+=z[None];fade=np.clip((1.9-e)/.8,0,1);setc(s.o,P_);a=s.o.data.attributes['radius'];a.data.foreach_set('value',np.tile(s.R*.0075*np.linspace(.2,1.25,s.k)*fade,s.n).astype(np.float32))
class Rocket:
    def __init__(s,a,b,c='#ffe0a0'):s.a,s.b=np.array(a,float),np.array(b,float);s.o=nov(meshobj(np.zeros((12*6,3)),gridfaces(12,6),glow(c,9,'rkt')))
    def __call__(s,u):
        s.o.hide_render=not 0<u<1
        if 0<u<1:v=np.linspace(max(0,u-.25),u,12)[:,None];v=1-(1-v)**1.7;P_=s.a*(1-v)+s.b*v;setv(s.o,tube_v(P_,np.linspace(.01,.16,12),6))
class Baby:
    """the new year: an alarm clock as small as a bun"""
    def __init__(s,k=1.0,par=None):
        s.g=empty(par);s.g.scale=(k,)*3;s.h=empty(s.g,(0,0,.16));H=s.h;bs=brass('#ffd070','#e8a040',.16,3,0,'by');rev([(.0001,.075),(.10,.07),(.128,.04),(.132,-.03),(.138,-.055),(.128,-.066),(.116,-.058)],pbr('byb','#ff8aa0',.25,Coat_Weight=.8),H,64);rev([(.0001,-.062),(.08,-.061),(.117,-.057)],enamel(.35),H,48);torus(.127,.010,(0,-.058,0),bs,H,rot=(pi/2,0,0),n=48,k=10)
        for i in range(12):a=pi*i/6;box((.006,.003,.016),(math.sin(a)*.100,-.0625,math.cos(a)*.100),pbr('ink9','#141a34',.35),H,bev=0,rot=(0,a,0))
        s.e=[]
        for q in(-1,1):e=empty(H,(q*.042,-.068,.012));nov(ball(.021,(0,0,0),pbr('eyep','#0a0812',.05,Coat_Weight=1),e,seg=20,scale=(1,.35,1.25)));nov(ball(.0075,(-.006,-.008,.011),glow('#ffffff',5),e,seg=10));s.e.append(e);ball(.016,(q*.070,-.062,-.028),pbr('byc','#ff8a8a',.6),H,seg=12,scale=(1,.2,.7))
        for q in(-1,1):e=empty(H,(q*.075,0,.128));e.rotation_euler=(0,q*.55,0);rev([(.001,.034),(.02,.032),(.038,.018),(.044,.0),(.036,.002)],bs,e,28,'z');ball(.008,(0,0,.038),bs,e,seg=10);ball(.026,(q*.052,-.01,-.148),bs,H,seg=16,scale=(1,1.3,.7))
        s.mo=ball(.014,(0,-.066,-.030),pbr('bym','#8a2030',.5),H,seg=14,scale=(1,.3,.8));s.ar=[]
        for q in(-1,1):e=empty(H,(q*.128,-.01,-.02));cyl(.012,.014,.055,(0,0,-.055),bs,e,seg=10);ball(.019,(0,0,-.062),bs,e,seg=12);s.ar.append((q,e))
        s.ham=empty(H,(0,0,.13));cyl(.005,.005,.05,(0,0,0),bs,s.ham,seg=8);ball(.014,(0,0,.055),bs,s.ham,seg=12)
    def __call__(s,pos,yaw=0,t=0,op=1,wave=0,ring=0,tilt=0,mo=0,roll=0):
        s.g.location=pos;s.g.rotation_euler=(tilt,roll+.10*math.sin(t*5),yaw);s.h.location=(0,0,.16+.010*abs(math.sin(t*5)));s.ham.rotation_euler=(0,.7*math.sin(t*60)*ring,0);s.mo.scale=(1+.3*mo,1,.35+1.3*mo)
        for e in s.e:e.scale=(1,1,max(.06,op))
        for q,e in s.ar:e.rotation_euler=(-.2,-q*(.5+wave*(1.7+.35*math.sin(t*16+q))),0)
def paper(txt,w,h,par=None,sz=.1,c='#2a2030',bg='#fff6e2',gr=None,font='/home/claude/kit/fredoka.ttf'):
    """a sheet with words; gr = a big red mark"""
    g=empty(par);box((w,.012,h),(0,0,0),pbr('sheet'+bg,bg,.7,Emission_Color=bg,Emission_Strength=.05),g,bev=.003);L_=txt.split('\n')
    for i,x in enumerate(L_):text(x,sz,(0,-.010,(len(L_)-1)/2*sz*1.25-i*sz*1.25),pbr('pen'+c,c,.6),g,ext=.001,font=font)
    if gr:o=text(gr[0],gr[1],(gr[2],-.014,gr[3]),pbr('redpen','#e0141e',.5),g,ext=.002);o.rotation_euler=(pi/2,-.16,0)
    return g

def table9(x=0,y=0,w=1.9,d=.9,h=.72,c='#8a5230',cl=None):
    m=plankmat(c,'#4a2814',w=.18,axis=1,gl=1);box((w,d,.07),(x,y,h),m,None,bev=.02);[box((.09,.09,h),(x+a*(w/2-.12),y+b*(d/2-.12),h/2),m,None,bev=.02) for a in(-1,1) for b in(-1,1)]
    if cl:box((w*1.02,d*1.02,.02),(x,y,h+.045),cloth8(cl,'cotton'),None,bev=.008);box((w*1.02,.012,.24),(x,y-d*.51,h-.07),cloth8(cl,'cotton'),None,bev=.004)
def wall9(c='#4f7f8c',y=1.4,w=8,wains='#8a5a38',fl='#9a6238',k=1.0,warm=1):
    """an indoor wall behind the actors"""
    world('#5a4a48','#6a4a38',.55*k);grade(hd=0,bloom=.13,ev=1.15,sat=1.05,warm=1.1);box((w,.1,4.6),(0,y,2.2),plaster(c),None,bev=0);box((w,.06,.95),(0,y-.07,.47),plankmat(wains,'#4a2a16',w=.28,axis=0),None,bev=.01);box((w,.10,.08),(0,y-.10,.98),plankmat(wains,'#4a2a16',w=5,axis=2),None,bev=.02);box((w,9,.08),(0,y-4.4,-.04),plankmat(fl,'#54301a',w=.24,axis=0,gl=1),None,bev=0)
def hatcone(par,z=0,c='#e8303a',c2='#ffd23a',k=1.0,x=0,r=0):
    g=empty(par,(x,0,z));g.rotation_euler=(0,r,0);g.scale=(k,)*3;t=np.linspace(0,2*np.pi,40,endpoint=False);R_=np.array([np.stack([np.cos(t)*q,np.sin(t)*q,np.full(40,h)],1) for q,h in((.150,0),(.153,.004),(.10,.12),(.05,.24),(.006,.345))]);o=uvloft(R_,foil9(c,c2),g,cap=False);ball(.034,(0,0,.355),pbr('pom'+c2,c2,.9,Sheen_Weight=.5),g,seg=16);[ball(.017,(math.cos(a)*.152,math.sin(a)*.152,.006),pbr('pom'+c2,c2,.9,Sheen_Weight=.5),g,seg=8) for a in np.linspace(0,2*pi,17)[:-1]];return g
def foil9(c,c2):
    k=('F9',c,c2)
    if k in MATS:return MATS[k]
    m=foil(.04,.09,c+c2).copy();n=next(q for q in m.node_tree.nodes if q.type=='MIX_RGB');n.inputs[1].default_value=(*lin(c),1);n.inputs[2].default_value=(*lin(c2),1);MATS[k]=m;return m
def candles(par,txt='10',z=0,k=1.0):
    """number candles with flames; returns tick(t,on)"""
    g=empty(par,(0,0,z));g.scale=(k,)*3;L=[]
    for i,ch in enumerate(txt):
        x=(i-(len(txt)-1)/2)*.17;text(ch,.26,(x,0,.13),pbr('cndl%d'%i,['#ff5a8a','#3aa0ff'][i%2],.35,Coat_Weight=.5,Emission_Color=['#ff5a8a','#3aa0ff'][i%2],Emission_Strength=.15),g,ext=.028);cyl(.005,.005,.05,(x,0,.235),pbr('wick','#1a1210',.9),g,seg=6);f=nov(ball(.022,(x,0,.315),glow('#ffc04a',9,'cfl'),g,seg=12,scale=(.8,.8,1.7)));L.append(f)
    l=light('POINT',(0,0,0),8,'#ffb050',.05);l.parent=g;l.location=(0,-.05,.36)
    def f_(t,on=1):
        for i,o in enumerate(L):o.scale=(1,1,1+.25*math.sin(t*19+i*2));o.rotation_euler=(0,.15*math.sin(t*13+i),0);o.hide_render=not on
        l.data.energy=(8+1.5*math.sin(t*17))*on
    return f_
def pillows(x,y,n=26,seed=2,R0=2.0):
    r=random.Random(seed);C=['#e85a5a','#f2c04a','#5a9ae8','#f4ece0','#7ac07a','#b07ae0'];O=[]
    for i in range(n):
        a=r.uniform(0,6.28);d=R0*r.random()**.6;h=.18+1.15*max(0,1-d/R0)*r.random();o=ball(.52,(x+math.cos(a)*d,y+math.sin(a)*d*.8,h),cloth8(C[i%6],'cotton'),None,seg=28,scale=(1.15,.80,.36));o.rotation_euler=(r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(0,3));O.append(o)
    return O
def spire(x,y,z=0,h=9,w=1.5,cut=6.0,i=0):
    """a slim tower that can be cut at height cut. returns the top part"""
    st=wallstone(['#b8a08c','#a88a90','#9aa0ac'][i%3]);cg=coppergreen(.5) if i%2 else pbr('roofr','#8a3a34',.6);box((w,w,cut),(x,y,z+cut/2),st,None,bev=.06);cyl(w*.46,w*.46,.04,(x,y,z+cut-.02),pbr('cutf','#e8d8c0',.8),None,seg=4,rot=(0,0,pi/4));g=empty(None,(x,y,z+cut));box((w,w,h-cut-2.6),(0,0,(h-cut-2.6)/2),st,g,bev=.06);t=np.linspace(0,2*np.pi,4,endpoint=False)+pi/4;q=h-cut-2.6;meshobj(np.array([np.stack([np.cos(t)*r_,np.sin(t)*r_,np.full(4,z_)],1) for r_,z_ in((w*.92,q-.05),(w*.80,q+.15),(.03,q+3.4))]).reshape(-1,3),gridfaces(3,4),cg,g,smooth=False);[box((w*.34,.06,.75),(0,-w/2-.01,.7),glow('#ffb860',2.4,'twin'),g,bev=.02)];box((w*.34,.06,.9),(x,y-w/2-.01,z+cut-1.5),glow('#ffb860',2.4,'twin'),None,bev=.02);ball(.14,(0,0,q+3.45),brass('#ffc45a','#a8641c',.14,1.0,0,'g'),g,seg=12);return g
