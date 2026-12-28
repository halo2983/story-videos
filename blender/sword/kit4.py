"""Milo, new look (27 Dec 2026) + the beach town, black fleet, great wave and Her. All original designs."""
from kit2 import *
import block,ep1
SHOTS.clear()
def nov(o):o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False;return o
# ---------------------------------------------------------------- materials
def knit(c,f=46,st=.9,vary=1):
    k=('KNIT',c,f)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new('knit');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];I=b.inputs;I['Roughness'].default_value=.85;I['Sheen Weight'].default_value=.4
    def M(op,a,b_=None,c_=None):
        n=N.new('ShaderNodeMath');n.operation=op
        for i,x in enumerate((a,b_,c_)):
            if x is None:continue
            if isinstance(x,(int,float)):n.inputs[i].default_value=x
            else:L.new(x,n.inputs[i])
        return n.outputs[0]
    tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],s.inputs[0]);x=M('ADD',s.outputs[0],s.outputs[1]);p=.026
    c1=M('DIVIDE',M('PINGPONG',x,p),p);h=M('SINE',M('MULTIPLY',M('ADD',s.outputs[2],M('MULTIPLY',c1,.022)),2*pi*f));ht=M('ADD',M('MULTIPLY',h,.32),M('MULTIPLY',M('SINE',M('MULTIPLY',c1,pi)),.9))
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=st;bp.inputs['Distance'].default_value=.016;L.new(ht,bp.inputs['Height']);L.new(bp.outputs[0],I['Normal'])
    mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-.2;mr.inputs['From Max'].default_value=1.1;mr.inputs['To Min'].default_value=.42;mr.inputs['To Max'].default_value=1.08;L.new(ht,mr.inputs[0]);hs=N.new('ShaderNodeHueSaturation');hs.inputs['Color'].default_value=(*lin(c),1);L.new(mr.outputs[0],hs.inputs['Value']);L.new(hs.outputs[0],I['Base Color']);m.cycles.emission_sampling='NONE';MATS[k]=m;return m
def round_person(k,name,**c):
    ob=block.box;op=block.P
    block.box=lambda s,l,m,par=None,bev=.03,rot=None,seg=3,**kw:ob(s,l,m,par,bev=min(bev*k,min(s)*.46),rot=rot,seg=5,**kw)
    if c.get('knit'):block.P=lambda col,**kw:knit(col) if col in c['knit'] else op(col,**kw)
    try:p=Person(name,**{a:b for a,b in c.items() if a!='knit'})
    finally:block.box=ob;block.P=op
    return p
# ---------------------------------------------------------------- MILO
def lock(P_,r,m,par,flat=.55,n=16,up=(0,-1,0)):
    P_=crom(P_,n);u=np.linspace(0,1,n);return tube(P_,r*(np.sin(pi*np.clip(u*.80+.20,0,1))**.75+.02),10,m,m and (mt_(m)),flat=flat,up=up) if 0 else meshobj(tube_v(P_,r*(np.sin(pi*np.clip(u*.78+.22,0,1))**.7+.015),12,flat,up),gridfaces(n,12),m,par)
def milohair(p,wind=0):
    """wild, windblown spikes; short pointed bangs; one white streak"""
    g=p.hc;w,d,h=p.W/2,p.D/2,p.H/2;m=mat('#1b1a26',.42,coat=.15,bump=.35,bs=14);m2=mat('#282638',.42,coat=.15,bump=.35,bs=14);wh=mat('#f6f8ff',.4);r=random.Random(11)
    ball(1,(0,.035,h*.55),m,g,scale=(w*1.12,d*1.08,h*.80),seg=32);box((p.W*1.07,p.D*.60,p.H*.74),(0,d*.47,h*.18),m,g,bev=.07,seg=4)
    def L(P_,rr,mm=None):lock([V(a) for a in P_],rr,mm or(m if r.random()<.62 else m2),g,flat=.62,n=14)
    for i in range(10):                                                    # bangs: pointed, uneven, blown to one side
        x=-w*1.0+i*w*.222;z=[.44,.30,.52,.34,.18,.46,.30,.50,.36,.52][i];L([(x+.05,-d*.55,h*1.36),(x+.015,-d*1.08,h*1.18),(x+.02,-d*1.24,h*.86),(x+.060,-d*1.17,h*z)],.050,wh if i==6 else None)
    for k,(y,z0,n,lng) in enumerate([(-d*.70,1.10,7,.20),(-d*.25,1.22,8,.25),(d*.25,1.22,8,.26),(d*.75,1.05,8,.23)]):   # crown spikes
        for i in range(n):
            u=(i+.5*(k%2))/(n-1)*2-1;x=u*w*.88;l=lng*(1-.35*abs(u))*(.85+.4*r.random());zz=h*z0-abs(u)**2*.07;dx=.55*u+.42+r.uniform(-.12,.12);dy=[-.35,-.05,.25,.7][k]+r.uniform(-.1,.1);D_=V((dx,dy,1.0-.35*abs(u))).normalized()
            q=V((x,y,zz));L([q-V((dx*.02,0,.08)),q+D_*l*.40,q+D_*l*.80+V((.02,0,.0)),q+D_*l*1.12+V((.075,.02,-.045))],.056,wh if (k==1 and i==5) else None)
    for q in(-1,1):
        for j in range(4):y=-d*.72+j*d*.48;L([(q*w*.90,y,h*1.10),(q*w*1.17,y+.01,h*.72),(q*w*1.20,y+.03,h*.22),(q*w*(1.10+.10*(q>0)),y+.05,-h*(.18+.16*(j%2)))],.044)
    for i in range(7):x=-w*.9+i*w*.3;L([(x,d*.8,h*1.1),(x+.02,d*1.25,h*.75),(x+.05,d*1.38,h*.1),(x+.11,d*1.30,-h*(.45+.25*(i%2)))],.055)
def milo4(s=.80,head=1.10,pin=1,stick=0,pwc=('#7ffff0','#40ffe6','#d8fffa'),**k):
    c={**dict(skin='#e6a878',hair='#17161f',top='#f0ae1c',cuff='#b9730c',pants='#24406c',shoe='#c8402e',s=s,head=head,style=None,short=False,freck=1,mz=-.112,ez=-.012,leg=.60,tor=.58,wid=1.02,brow='#17161f',bw=.0085,knit=('#f0ae1c','#b9730c','#24406c')),**k};p=round_person(2.3,'milo',**c)
    kc=knit('#b9730c');box((p.tw*.62,p.td*1.16,.15),(0,0,p.tor+.015),kc,p.bod,bev=.06,seg=4);box((p.tw*1.05,p.td*1.10,.10),(0,0,.035),kc,p.bod,bev=.045,seg=4)
    w=knit('#fff6e2')
    for y,rz in((-p.td/2-.002,0),(p.td/2+.002,0)):
        for i in range(4):box((.098,.018,.098),(-.198+.132*i,y,.315),w,p.bod,bev=.012,rot=(0,pi/4,0))
        for z in(.215,.415):box((p.tw*.90,.012,.020),(0,y,z),w,p.bod,bev=.004)
    milohair(p)
    if pin:x=clothespin(p.hc,(-p.W*.40,-p.D/2-.085,p.H*.42),.72);x.rotation_euler=(0,-.95,.10)
    f=p.D;ball(.026*head,(0,-f/2-.006,-.055*head),mat('#dd9a68',.5),p.hc,seg=18,scale=(1.05,.7,.9))
    # power eyes
    ey=glow(pwc[0],3.2);hz=mat(pwc[1],1,em=1.6,alpha=.34);p.pw=0;E=[]
    for q in(-1,1):
        a=nov(ball(1,(0,0,0),ey,p.hc,seg=20));b=nov(ball(1,(0,0,0),hz,p.hc,seg=20));st=[];gs=empty(p.hc)
        for an,L_ in((.12,.12),(pi/2+.12,.09),(pi/4,.045),(-pi/4,.045)):v=[(-L_,0,0),(0,0,.0075),(L_,0,0),(0,0,-.0075)];o=nov(meshobj([(x*math.cos(an)-z*math.sin(an),0,x*math.sin(an)+z*math.cos(an)) for x,_,z in v],[(0,1,2,3)],glow(pwc[2],2.4),gs,smooth=False));st.append(o)
        E.append((q,a,b,gs,st))
    def ex(p_,P_,t):
        k_=head;u=p.pw
        for q,a,b,gs,st in E:
            x=q*p.face.x+P_['gx']*.018*k_;z=p.face.z*k_+P_['gy']*.014*k_;y=-p.D/2-.006
            for o in[a,b]+st:o.hide_render=u<.02
            a.location=(x,y,z);a.scale=(.025*k_,.004,.036*k_*max(.05,P_.get('eo',1))*(.3+.7*u));b.location=(x,y-.004,z);b.scale=(.036*k_*u+.001,.004,.048*k_*u+.001);gs.location=(x,y-.035,z);v=u*(.85+.25*math.sin(t*23+q));gs.scale=(v+.001,)*3
    p.extra=ex
    if stick:p.stick=stickof(p.arms[1][3])
    return p
def stickof(par,L=1.15):
    m=mat('#9a7650',.85,bump=.8,bs=30);g=empty(par,(0,-.06,-.29));g.rotation_euler=(pi/2+.25,0,0)
    tube(crom([(0,0,-L*.35),(.012,0,-L*.1),(-.012,.01,L*.25),(.01,0,L*.62)],14),np.linspace(.030,.018,14),9,m,g);tube(crom([(0,0,L*.30),(.05,0,L*.40),(.10,.01,L*.44)],6),np.linspace(.015,.007,6),7,m,g);return g
FACE['cool']={**E0,**dict(eyes='tired',ms=.35,mw=.70,ba=.15)};FACE['dead4']={**E0,**dict(eyes='tired',ms=-.05,mw=.62)};FACE['open']={**E0,**dict(ms=.15,mw=.62,ba=.45,bh=-.2)}

# ---------------------------------------------------------------- the beach
YL=2.0                                                   # the line in the sand; the sea starts right behind it
def nz_bump(m,scale,strength,dist=.05,stretch=(1,1,1),W=0,detail=3):
    N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;L.new(tc.outputs['Object'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;L.new(mp.outputs[0],n.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=strength;bp.inputs['Distance'].default_value=dist;L.new(n.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return n,mp
class Sea:
    """a sheet of water with a dead straight front edge and a little glass wall"""
    def __init__(s,y0=YL+.12,w=70,d=150,z=.30,near='#2fd0c0',far='#0f5fa8',foam='#ffffff',wall=1,amp=1.0,em=.10):
        s.y0,s.z,s.amp=y0,z,amp;s.nx,s.ny=150,130;s.X=np.sign(np.linspace(-1,1,s.nx))*abs(np.linspace(-1,1,s.nx))**1.8*w;s.Y=(np.linspace(0,1,s.ny)**2.6)*d
        m=bpy.data.materials.new('sea');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];I=b.inputs;I['Roughness'].default_value=.10;I['Specular IOR Level'].default_value=.45
        tc=N.new('ShaderNodeTexCoord');q=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],q.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs['From Max'].default_value=34;L.new(q.outputs[1],mr.inputs[0]);cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].color=(*lin(near),1);e[1].color=(*lin(far),1);x=e.new(.30);x.color=(*[(a*.55+b_*.45) for a,b_ in zip(lin(near),lin(far))],1);L.new(mr.outputs[0],cr.inputs[0])
        s.fn=v=N.new('ShaderNodeTexVoronoi');v.voronoi_dimensions='4D';v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=2.1;wn=N.new('ShaderNodeTexNoise');wn.inputs['Scale'].default_value=1.7;L.new(tc.outputs['Object'],wn.inputs['Vector']);mxv=N.new('ShaderNodeMixRGB');mxv.inputs[0].default_value=.16;L.new(tc.outputs['Object'],mxv.inputs[1]);L.new(wn.outputs['Color'],mxv.inputs[2]);L.new(mxv.outputs[0],v.inputs['Vector'])
        f=N.new('ShaderNodeMapRange');f.inputs['From Min'].default_value=.008;f.inputs['From Max'].default_value=.055;f.inputs['To Min'].default_value=1;f.inputs['To Max'].default_value=0;L.new(v.outputs['Distance'],f.inputs[0]);fd=N.new('ShaderNodeMapRange');fd.inputs['From Min'].default_value=.0;fd.inputs['From Max'].default_value=9;fd.inputs['To Min'].default_value=.55;fd.inputs['To Max'].default_value=.0;L.new(q.outputs[1],fd.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(f.outputs[0],mu.inputs[0]);L.new(fd.outputs[0],mu.inputs[1]);mx=N.new('ShaderNodeMixRGB');L.new(mu.outputs[0],mx.inputs[0]);L.new(cr.outputs[0],mx.inputs[1]);mx.inputs[2].default_value=(*lin(foam),1);L.new(mx.outputs[0],I['Base Color']);L.new(mx.outputs[0],I['Emission Color']);I['Emission Strength'].default_value=em;m.cycles.emission_sampling='NONE'
        s.bn,_=nz_bump(m,1.5,.55,.16,(1,1.9,1));v0=np.zeros((s.nx*s.ny,3));s.o=meshobj(v0,gridfaces(s.ny,s.nx,closed=False,cap=False),m);s.o.location=(0,y0,0)
        s.wall=wall
        if wall:
            wm=mat(near,.06,em=.22,alpha=.86,coat=.6);s.wl=meshobj(np.zeros((2*s.nx,3)),gridfaces(2,s.nx,closed=False,cap=False),wm);s.wl.location=(0,y0,0);s.fo=meshobj(np.zeros((s.nx*8,3)),gridfaces(s.nx,8),mat('#ffffff',.9,em=.35));s.fo.location=(0,y0,0)
    def h(s,X,Y,t):a=s.amp;return s.z+a*(.05*np.sin(X*1.3+t*1.7)+.05*np.sin(Y*1.1-t*2.0+X*.4)*np.minimum(1,.3+Y/3)+.16*np.sin(Y*.34-t*1.2+.12*X)*np.minimum(1,Y/9)+.10*np.sin(X*.41+Y*.22+t*.9)*np.minimum(1,Y/9))
    def __call__(s,t,dy=0,z=None,flow=1):
        if z is not None:s.z=z
        X,Y=np.meshgrid(s.X,s.Y);Z=s.h(X,Y,t);setv(s.o,np.stack([X,Y,Z],-1).reshape(-1,3));s.o.location.y=s.y0+dy;s.fn.inputs['W'].default_value=t*.55*flow;s.bn.inputs['W'].default_value=t*.8*flow
        if s.wall:
            z0=Z[0];setv(s.wl,np.vstack([np.stack([s.X,0*s.X,0*s.X-.1],1),np.stack([s.X,0*s.X,z0],1)]));P_=np.stack([s.X,0*s.X-.02,z0+.01],1);r_=.045+.02*np.sin(s.X*7+t*3);setv(s.fo,tube_v(P_,r_,8,up=(0,0,1)))
            for o in(s.wl,s.fo):o.location.y=s.y0+dy
def sandmat(c='#ecd09a'):
    m=mat(c,.95,bump=.55,bs=7,var=.07);return m
class Line:
    """the drawn line: a groove with two little ridges, can glow; n points on a path"""
    def __init__(s,P_=None,glowc='#5cfff0',w=.075):
        P_=[(x,YL+.030*math.sin(x*1.7)+.022*math.sin(x*4.1+1),0) for x in np.linspace(-26,26,220)] if P_ is None else P_;P_=np.array(P_,float);s.P=P_;s.n=len(P_);A=np.gradient(P_,axis=0);A/=np.linalg.norm(A,axis=1)[:,None]+1e-9;S_=np.stack([-A[:,1],A[:,0],0*A[:,0]],1);s.S=S_;r=np.random.default_rng(3);s.w=w
        s.dk=meshobj(np.zeros((2*s.n,3)),gridfaces(2,s.n,closed=False,cap=False),mat('#8a6a3c',.95),smooth=False);s.gl=nov(meshobj(np.zeros((2*s.n,3)),gridfaces(2,s.n,closed=False,cap=False),glow(glowc,2.6),smooth=False));s.rg=[(q,r.uniform(.7,1.3,s.n),meshobj(np.zeros((s.n*8,3)),gridfaces(s.n,8),sandmat())) for q in(-1,1)];s.set(1)
    def set(s,u=1,g=0):
        """u = how much of it is drawn (0..1), g = glow"""
        k=np.clip(np.arange(s.n)/(s.n-1),0,max(u,1e-4));i=k*(s.n-1);P_=np.stack([np.interp(i,np.arange(s.n),s.P[:,j]) for j in range(3)],1);h=np.array([0,0,1])
        setv(s.dk,np.vstack([P_+s.S*s.w+h*.004,P_-s.S*s.w+h*.004]));setv(s.gl,np.vstack([P_+s.S*s.w*.62+h*.012,P_-s.S*s.w*.62+h*.012]));s.gl.hide_render=g<.05
        for q,r_,o in s.rg:setv(o,tube_v(P_+s.S*(q*s.w*1.25),.030*r_*(k<max(u,1e-4)*.9999+.0),8,up=(0,0,1)))
def lighthouse(x=-8.5,y=5.5,s=1.0,lit=0):
    g=empty(None,(x,y,0));g.scale=(s,)*3;rk=mat('#8d8698',.95,bump=.9,bs=3);r=random.Random(2)
    for i in range(9):a=i*.7;ball(1,(math.cos(a)*1.7,math.sin(a)*1.4,.2),rk,g,scale=(r.uniform(.8,1.3),r.uniform(.8,1.2),r.uniform(.5,1.0)),seg=10)
    for i in range(6):cyl(1.10-.09*i,1.01-.09*i,1.25,(0,0,.6+i*1.25),D('#ffffff' if i%2 else '#e8433c',.6),g,bev=.01)
    cyl(.95,.95,.16,(0,0,8.1),D('#2c3448'),g);cyl(.46,.46,.9,(0,0,8.2),glow('#fff2b0',1.6),g);cyl(.72,.08,.8,(0,0,9.1),D('#e8433c',.5),g);torus(.9,.03,(0,0,8.6),D('#2c3448'),g)
    for i in range(3):box((.30,.1,.5),(0,-1.02+.09*(i*2),1.9+i*2.3),D('#2c3448'),g,bev=.03)
    return g
_G4={}
def townrow(y=-8,n=6,flip=1,x0=0,gap=4.35,seed=0,k=1.0):
    """a row of houses on the edge of the beach, fronts towards the sea"""
    for i in range(n):q=dup(hs((i*2+seed)%6),(x0+(i-(n-1)/2)*gap,y-.35*((i*5)%3),0),pi if flip else 0,k)
def palm(x,y,s=1.0,seed=0):
    r=random.Random(seed);g=empty(None,(x,y,0));g.scale=(s,)*3;b=r.uniform(-.5,.5);top=V((b,.1,3.2));tube(crom([(0,0,-.1),(b*.2,0,1.2),(b*.6,.05,2.3),tuple(top)],14),np.linspace(.17,.10,14),10,mat('#a87848',.9,bump=.8,bs=8),g);m=mat('#3fa84a',.7,bump=.4,bs=9);m2=mat('#58c456',.7,bump=.4,bs=9)
    for i in range(9):
        a=i*.698+r.random()*.3;d=V((math.cos(a),math.sin(a),0));P_=crom([top,top+d*.55+V((0,0,.28)),top+d*1.15+V((0,0,.08)),top+d*1.62+V((0,0,-.52))],12);meshobj(tube_v(P_,.20*np.sin(pi*np.clip(np.linspace(0,1,12)*.94+.05,0,1))**.7,8,.16,(0,0,1)),gridfaces(12,8),m if i%2 else m2,g)
    for i in range(3):ball(.11,(b+.14*math.cos(i*2.1),.1+.14*math.sin(i*2.1),3.08),D('#7a4a28'),g,seg=12)
def beach(mood='day',back=0,gs=3.0,town=1,light_h=1,line=1,sea=1,clouds=1,palms=1,amp=1.0,sand=1):
    o={}
    if mood=='day':
        world('#1674e0','#d4f1ff',1.0,mid=.42);light('SUN',(0,0,0),4.4,'#fff0d2',.03,look=(.50,.85*(-1 if back else 1),-.72));light('SUN',(0,0,0),1.1,'#d8ecff',.5,look=(-.7,.5*(-1 if back else 1),-.4))
        if clouds:
            for i,(x,y,z,s) in enumerate([(-16,74,22,4.2),(15,80,28,5.4),(34,72,18,3.4),(-36,78,30,4.8),(2,86,38,5.0),(-5,70,13,2.3),(-20,-60,24,4.6),(8,-66,30,5.5),(30,-60,20,3.6)]):cloud(x,y,z,s,seed=i)
    elif mood=='green':
        o['w']=world('#03302f','#3fe0b8',.80,mid=.55);light('SUN',(0,0,0),gs,'#7dffd8',.06,look=(.25,-.95,-.75));light('SUN',(0,0,0),1.9 if not back else 1.2,'#ffe2b0',.3,look=(.45,.95*(-1 if back else 1),-.55))
    elif mood=='dusk':
        r=dusk(sun=(-.35,-.95,-.30),c=('#1c1a58','#b0508e','#ffb070'),stars=1.8);o['sky']=r
    elif mood=='night':
        world('#0c1a4c','#2f58a8',.75,stars=4.0,mid=.5);light('SUN',(0,0,0),1.7,'#a8c8ff',.04,look=(.5,.7,-.9));light('SUN',(0,0,0),.6,'#ffd0a0',.4,look=(-.5,.8,-.5))
    if sand:meshobj([(-90,-60,0),(90,-60,0),(90,YL+.6,0),(-90,YL+.6,0)],[(0,1,2,3)],sandmat());meshobj([(-90,YL-.5,-.30),(90,YL-.5,-.30),(90,190,-.30),(-90,190,-.30)],[(0,1,2,3)],mat('#7a6a50',.45,bump=.8,bs=1.4,var=.12))
    if line:o['line']=Line()
    if sea:o['sea']=Sea(amp=amp,**(dict(near='#24b8a4',far='#0a4a60') if mood=='green' else dict(near='#4a5ac8',far='#241f66',foam='#ffd8c8') if mood=='dusk' else dict(near='#2f8ad0',far='#0c2460',em=.16) if mood=='night' else {}))
    if town:townrow();[palm(x,y,s_,i) for i,(x,y,s_) in enumerate([(-6.5,-4.2,1.15),(6.8,-4.6,1.3),(-11.5,-3.6,1.0),(12,-4.0,1.1)])] if palms else 0
    if light_h:o['lh']=lighthouse()
    return o
def gull(frozen=0):
    w_=D('#ffffff',.6);g=empty();ball(1,(0,0,0),w_,g,scale=(.10,.24,.10),seg=20);ball(.085,(0,-.24,.06),w_,g,seg=18);cyl(.030,.004,.13,(0,-.30,.05),D('#ffb020'),g,rot=(pi/2,0,0),seg=10,bev=.002);box((.13,.16,.02),(0,.27,0),w_,g,bev=.008);W_=[]
    for q in(-1,1):
        ball(.017,(q*.052,-.295,.085),D('#111118',.3),g,seg=10);ball(.007,(q*.058,-.310,.092),glow('#ffffff',1),g,seg=8);e=empty(g,(q*.07,-.02,.05));v=[(0,-.09,0),(q*.30,-.13,.03),(q*.62,-.02,.0),(q*.30,.07,.02),(0,.11,0)];n=5;o=meshobj([(x,y,z+.012) for x,y,z in v]+[(x,y,z-.012) for x,y,z in v],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],w_,e,smooth=False);t_=meshobj([(q*.44,-.09,.030),(q*.625,-.02,.018),(q*.44,.03,.030)],[(0,1,2)],D('#3a4456'),e,smooth=False);W_.append((q,e))
    def f(t,k=1):
        for q,e in W_:e.rotation_euler=(0,-q*(.25+.55*math.sin(t*11)) if k else -q*.42,0)
    f(0);return g,f
# ---------------------------------------------------------------- the black fleet
def shipmesh():
    if 'ship' in _G4:return _G4['ship']
    bl=mat('#1c1a22',.55,bump=.5,bs=2.2);gd=mat('#e8b038',.3,metal=.7,em=.08);sl=mat('#2a2632',.85,bump=.35,bs=2);rd=D('#8a1622',.6);n=18;O=[]
    st=np.linspace(0,1,n);yy=-3.2+6.4*st;ww=1.05*np.sin(pi*np.clip(st*.80+.17,0,1))**.7;zt=1.05+1.0*(st-.35)**2*1.6+.6*(st>.78);v=[]
    for i in range(n):
        for a in np.linspace(-1,1,9):v.append((ww[i]*np.sign(a)*abs(a)**.6,yy[i],zt[i]*abs(a)**2.2-.35*(1-abs(a))))
    O.append(meshobj(v,gridfaces(n,9,closed=False,cap=False)+[tuple(range(9)),tuple((n-1)*9+j for j in range(9))[::-1]],bl));v2=[(q*ww[i],yy[i],zt[i]-.18) for i in range(n) for q in(-1,1)];O.append(meshobj(v2,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],D('#4a3a34')))
    for q in(-1,1):
        O.append(tube([(q*ww[i]*1.01,yy[i],zt[i]) for i in range(n)],.055,8,gd))
        for i in range(5):O.append(box((.10,.26,.22),(q*(ww[4+i*2]*.93),yy[4+i*2],.62),rd,bev=.02));O.append(cyl(.06,.06,.30,(q*(ww[4+i*2]*.95),yy[4+i*2],.62),D('#0e0e14'),rot=(0,q*pi/2,0),seg=10))
    O.append(tube([(0,-3.0,1.35),(0,-4.4,2.0)],.06,8,bl));O.append(ball(.20,(0,-3.35,1.20),gd,seg=14))
    for y,h in((-1.7,4.2),(.3,5.2),(2.1,3.8)):
        O.append(cyl(.09,.05,h,(0,y,.6),bl,seg=10))
        for j,(z0,z1,a,b) in enumerate([(1.35,.60*h,1.45,1.15),(.62*h+.05,.96*h,1.08,.65)]):
            m_=8;V_=[(np.interp(u,(0,1),(-1,1))*(a+(b-a)*w_),y-.12-.55*math.sin(pi*min(1,w_*.9+.05))*(1-(2*u-1)**2*.5),.6+z0+(z1-z0)*w_) for w_ in np.linspace(0,1,m_) for u in np.linspace(0,1,m_)];O.append(meshobj(V_,gridfaces(m_,m_,closed=False,cap=False),sl));O.append(tube([(-b-.1,y-.05,.6+z1),(b+.1,y-.05,.6+z1)],.04,6,bl))
            if j==0 and y<1:zc=.6+(z0+z1)/2;O.append(torus(.36,.05,(0,y-.72,zc),gd,rot=(pi/2,0,0),n=20,k=6));O.append(box((.27,.05,.27),(0,y-.74,zc),gd,bev=.01,rot=(0,pi/4,0)))
        O.append(box((.5,.02,.22),(.27,y,.6+h),rd,bev=0))
    o=hidden(join(O,'ship'));_G4['ship']=o;return o
def fleet(rows=5,cols=11,y0=26,gap=(7.0,8.5),clear=0,seed=1,s=1.0):
    r=random.Random(seed);sm=shipmesh();L=[]
    for j in range(rows):
        for i in range(cols):x=(i-(cols-1)/2+.5*(j%2))*gap[0]+r.uniform(-.8,.8);L.append((dup(sm,(x,y0+j*gap[1]+r.uniform(-1,1),0),r.uniform(-.12,.12),s*r.uniform(.92,1.1)),r.uniform(0,6.28)))
    def f(t,z=.05,k=1):
        for o,p in L:o.location.z=z+.09*k*math.sin(t*1.3+p);o.rotation_euler.x=.035*k*math.sin(t*1.1+p);o.rotation_euler.y=.05*k*math.sin(t*.9+p*2)
    f.L=L;f(0);return f
# ---------------------------------------------------------------- Admiral Vane
def vane(boots=1,**k):
    c={**dict(skin='#f0c4a4',hair='#e8e6ee',top='#23202e',cuff='#e8b038',pants='#f4f0e6',shoe='#ffc02e',s=1.16,head=.98,style=None,short=False,leg=.68,tor=.68,wid=1.10,brow='#c8c4d4',bw=.011,mz=-.128,ez=.012),**k};p=round_person(1.7,'vane',**c);b=p.bod;y=-p.td/2;gd=mat('#ffc83a',.25,metal=.75,em=.10);co=P2('#23202e',r=.6);rd=P2('#a01c2c',r=.6)
    for z,h in((-.10,.30),):box((p.tw*1.12,p.td*1.18,.42),(0,.02,-.12),co,b,bev=.05)
    box((.17,.03,p.tor*.95),(0,y-.012,p.tor*.47),D('#ffffff'),b,bev=.01);box((p.tw*1.06,p.td*1.12,.10),(0,0,.07),rd,b,bev=.03)
    for q in(-1,1):
        for i in range(4):ball(.026,(q*.135,y-.018,.18+i*.125),gd,b,seg=12)
        cyl(.18,.15,.07,(q*(p.tw/2+.10),0,p.tor-.015),gd,b,bev=.02);[box((.026,.026,.11),(q*(p.tw/2+.10)+.155*math.cos(a),.155*math.sin(a),p.tor-.055),gd,b,bev=.008) for a in np.linspace(0,2*pi,15)[:-1]]
        box((.12,.05,.34),(q*.10,y-.005,p.tor*.70),rd,b,bev=.02,rot=(0,q*.28,0))
        l=p.legs[0 if q<0 else 1][2];box((p.tw*.54,.365,.34),(0,-.01,-p.leg*.53+.20),gd,l,bev=.05,seg=4);box((p.tw*.58,.40,.08),(0,-.01,-p.leg*.53+.36),mat('#ffd860',.25,metal=.7,em=.1),l,bev=.03)
    for i in range(3):ball(.042,(-.24+.085*i,y-.022,.50),[gd,mat('#ff4d5a',.3,metal=.4),gd][i],b,seg=12,scale=(1,.4,1))
    g=p.hc;w,d,h=p.W/2,p.D/2,p.H/2;wg=mat('#f0eef6',.7,bump=.4,bs=18)
    for q in(-1,1):
        for j in range(3):cyl(.055,.055,.24,(q*(w+.028),-.04+.10*j-.0,h*.25-.14*0-.10),wg,g,rot=(pi/2*0,0,0),seg=14)
    box((p.W*1.08,.12,.36),(0,d+.02,-.0),wg,g,bev=.05)
    bk=mat('#1a1822',.7,bump=.3,bs=20);v=[];n=26                                           # bicorne hat, worn sideways
    for i,u in enumerate(np.linspace(-1,1,n)):
        zc=h+.05+.10*abs(u)**1.6*0+.0;H_=.36*(1-abs(u)**2.2)+.05;x=u*w*1.95;r_=.24*(1-abs(u)**2.6)+.02
        for a in np.linspace(0,2*pi,14,endpoint=False):v.append((x,math.sin(a)*r_*1.12,h+.02+.09*u*u+max(0,math.cos(a))*H_+min(0,math.cos(a))*.05))
    meshobj(v,gridfaces(n,14),bk,g);meshobj(tube_v([(u*w*1.95,-(.24*(1-abs(u)**2.6)+.02)*1.16,h+.045+.09*u*u) for u in np.linspace(-1,1,n)],.026,8),gridfaces(n,8),gd,g);cyl(.085,.085,.03,(0,-.285,h+.20),mat('#e23a48',.5),g,rot=(pi/2,0,0));cyl(.045,.045,.045,(0,-.285,h+.20),gd,g,rot=(pi/2,0,0))
    mu=mat('#f0eef6',.7,bump=.4,bs=18)                                                       # curled moustache
    for q in(-1,1):P_=crom([(q*.008,-d-.022,-.072),(q*.07,-d-.040,-.090),(q*.14,-d-.030,-.075),(q*.185,-d-.020,-.030),(q*.165,-d-.018,.006)],14);meshobj(tube_v(P_,np.linspace(.030,.010,14),10),gridfaces(14,10),mu,g)
    ball(.036,(0,-d-.02,-.030),mat('#e8ae90',.5),g,seg=16,scale=(1,.9,1.1));return p
def sword(par=None):
    g=empty(par);st=mat('#dfe8f4',.12,metal=.95);gd=mat('#ffc83a',.25,metal=.75,em=.1);meshobj([(-.035,0,.12),(0,-.012,.12),(.035,0,.12),(0,.012,.12),(-.03,0,1.05),(0,-.010,1.05),(.03,0,1.05),(0,.010,1.05),(0,0,1.22)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8)],st,g,smooth=False);cyl(.028,.028,.22,(0,0,-.10),D('#3a2430'),g,seg=12);box((.26,.05,.04),(0,0,.12),gd,g,bev=.015);ball(.045,(0,0,-.12),gd,g,seg=14);return g
def marine(i=0,**k):
    p=round_person(1.6,'mar%d'%i,**{**dict(skin=['#f2b58c','#8a5534','#d89060','#f8c8a0'][i%4],hair='#241a1c',top='#2c2838',cuff='#a01c2c',pants='#e8e2d4',shoe='#1c1a22',s=1.0,head=1.0,style=None,short=False),**k});y=-p.td/2;w=D('#ffffff')
    for q in(-1,1):box((.06,.02,p.tor*1.0),(q*.0,y-.006,p.tor*.5),w,p.bod,bev=.005,rot=(0,q*.62,0))
    bk=D('#1a1822',.6);box((p.W*1.12,p.D*1.12,.10),(0,0,p.H/2-.01),bk,p.hc,bev=.03);cyl(.235,.265,.34,(0,0,p.H/2+.02),bk,p.hc);box((.12,.03,.14),(0,-.255,p.H/2+.18),mat('#ffc83a',.3,metal=.6),p.hc,bev=.02);return p
# ---------------------------------------------------------------- the great wave
class Wave:
    """a standing wall of water that curls over; glows where it is thin"""
    def __init__(s,y=26,w=95,h=34,curl=1.0,base='#04343c',mid='#0f8f8a',top='#8affdc',em=.55,nx=110,nz=64,foam=1,eye=1):
        s.y,s.w,s.hh,s.curl,s.nx,s.nz=y,w,h,curl,nx,nz;m=bpy.data.materials.new('wave');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];I=b.inputs;I['Roughness'].default_value=.12
        f=gridfaces(nz,nx,closed=False,cap=False);s.o=meshobj(np.zeros((nx*nz,3)),f,m);me=s.o.data;uv=me.uv_layers.new(name='UV');U,V_=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,nz));Q_=np.stack([U.ravel(),V_.ravel()],1);li=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',li);uv.data.foreach_set('uv',Q_[li].astype(np.float32).ravel())
        u=N.new('ShaderNodeUVMap');q=N.new('ShaderNodeSeparateXYZ');L.new(u.outputs[0],q.inputs[0]);cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].color=(*lin(base),1);e[1].color=(*lin(top),1);x=e.new(.52);x.color=(*lin(mid),1);s.cr=cr
        s.mp=mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(w*.55,2.6,1);L.new(u.outputs[0],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=5;n.inputs['Roughness'].default_value=.6;L.new(mp.outputs[0],n.inputs['Vector']);s.n=n
        ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.42;ad.inputs[2].default_value=-.21;L.new(n.outputs['Fac'],ad.inputs[0]);a2=N.new('ShaderNodeMath');L.new(q.outputs[1],a2.inputs[0]);L.new(ad.outputs[0],a2.inputs[1]);L.new(a2.outputs[0],cr.inputs[0])
        fr=N.new('ShaderNodeMapRange');fr.inputs['From Min'].default_value=.60;fr.inputs['From Max'].default_value=.70;L.new(n.outputs['Fac'],fr.inputs[0]);ff=N.new('ShaderNodeMapRange');ff.inputs['From Min'].default_value=.35;ff.inputs['From Max'].default_value=1.0;ff.inputs['To Max'].default_value=.9;L.new(q.outputs[1],ff.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(fr.outputs[0],mu.inputs[0]);L.new(ff.outputs[0],mu.inputs[1]);mx=N.new('ShaderNodeMixRGB');L.new(mu.outputs[0],mx.inputs[0]);L.new(cr.outputs[0],mx.inputs[1]);mx.inputs[2].default_value=(.85,1,.96,1);L.new(mx.outputs[0],I['Base Color']);L.new(mx.outputs[0],I['Emission Color']);I['Emission Strength'].default_value=em;s.em=I['Emission Strength'];m.cycles.emission_sampling='NONE'
        bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=h*.022;L.new(n.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],I['Normal'])
        r=random.Random(5);fm=mat('#ffffff',1,em=.55);s.F=[]
        if foam:
            base_=hidden(ball(1,(0,0,0),fm,seg=12))
            for i in range(230):s.F.append((dup(base_,(0,0,0),0,1),r.uniform(0,1),r.gauss(0,.5),r.uniform(.4,1.25),r.uniform(0,6.28),i%5==0))
    def pt(s,u,v,h,t,c):
        """u,v arrays 0..1 -> xyz"""
        x=(u-.5)*s.w;hh=h*(1+.10*np.sin(x*.16+t*.5)+.05*np.sin(x*.41-t*.8));a=np.clip((v-.62)/.38,0,1);y=s.y-.30*h*np.sin(v*pi*.62)*0+ (1-v)**2.2*-.42*h*0;y=s.y+.10*h*np.sin(v*2.6)-(1-v)**3*.35*h;z=hh*(1-(1-np.clip(v/.80,0,1))**1.35)
        y=y-c*h*.42*a**1.25;z=z-c*h*.17*a**2.4+0*x;return x,y+.012*h*np.sin(x*.7+v*7+t),z
    def __call__(s,t,h=None,curl=None,flow=1.0):
        h=s.hh if h is None else h;c=s.curl if curl is None else curl;U,V_=np.meshgrid(np.linspace(0,1,s.nx),np.linspace(0,1,s.nz));x,y,z=s.pt(U,V_,h,t,c);setv(s.o,np.stack([x,y,z],-1).reshape(-1,3));s.mp.inputs['Location'].default_value=(0,-t*.55*flow,0)
        for o,u,g,k,p,sp in s.F:
            x,y,z=s.pt(u,1.0,h,t,c);q=h*.022*k;fall=((t*.45*flow+p)%1) if sp else 0;o.location=(x,y+g*h*.03-0,z+q*.3+.5*q*math.sin(t*2+p)-fall*fall*h*.55);z_=q*(1-.75*fall)*(.35 if sp else 1);o.scale=(z_*1.35,z_*1.2,z_)
    def spot(s,u,v,h=None,curl=None,t=0,out=.3):x,y,z=s.pt(np.array(u),np.array(v),s.hh if h is None else h,t,s.curl if curl is None else curl);return V((float(x),float(y)-out,float(z)))
def softdisc(c,e=1.0,a=1.0,par=None,pw=1.6):
    """a round glow that fades out softly; faces -y; scale it to size"""
    m=bpy.data.materials.new('soft');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;I['Base Color'].default_value=(0,0,0,1);I['Specular IOR Level'].default_value=0;I['Emission Color'].default_value=(*lin(c),1);I['Emission Strength'].default_value=e
    tc=N.new('ShaderNodeTexCoord');g=N.new('ShaderNodeTexGradient');g.gradient_type='SPHERICAL';L.new(tc.outputs['Object'],g.inputs[0]);p=N.new('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=pw;L.new(g.outputs['Fac'],p.inputs[0]);q=N.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=a;L.new(p.outputs[0],q.inputs[0]);L.new(q.outputs[0],I['Alpha']);m.cycles.emission_sampling='NONE'
    return nov(meshobj([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[(0,1,2,3)],m,par,smooth=False))
class Eye:
    """Her eye, seen through the water; r = half width"""
    def __init__(s,r=5,c1='#ffe9a0',c2='#ff9a2e'):
        s.g=empty();s.r=r;n=40
        def disc(f,m,y):o=nov(meshobj([(0,y,0)]+[(*f(a)[:1],y,f(a)[1]) for a in np.linspace(0,2*pi,n,endpoint=False)],[(0,1+i,1+(i+1)%n) for i in range(n)],m,s.g,smooth=False));return o
        lid=lambda a:(math.cos(a)*r*1.0,math.sin(a)*r*.60*(abs(math.sin(a))**.25))
        s.halo=[softdisc('#8affd8',1.5,.85,s.g,1.3)];s.halo[0].location=(0,.25,0);s.halo[0].scale=(r*2.3,1,r*1.8)
        s.sk=disc(lambda a:(lid(a)[0]*1.10,lid(a)[1]*1.16),mat('#04262c',.6),.05);s.wh=disc(lid,glow('#fff6cf',1.15),.0);s.ir=empty(s.g);s.L=[]
        for k,cc,e in((.56,'#c85a10',1.0),(.52,c2,1.3),(.40,'#ffc244',1.5),(.27,'#ffe27a',1.6)):o=disc(lambda a,k=k:(math.cos(a)*r*k,math.sin(a)*r*k),glow(cc,e),-.02-.05*(1-k));o.parent=s.ir;s.L.append(o)
        s.pu=disc(lambda a:(math.cos(a)*r*.10,math.sin(a)*r*.44),glow('#06080c',.1),-.12);s.pu.parent=s.ir;q=disc(lambda a:(math.cos(a)*r*.10-r*.20,math.sin(a)*r*.10+r*.22),glow('#ffffff',2.0),-.14);q.parent=s.ir;s.all=s.halo+[s.sk,s.wh,s.pu,q]+s.L;s.lidm=lid;s.d=disc
        s.wv=np.array([v.co[:] for v in s.wh.data.vertices]);s.iv=[(o,np.array([v.co[:] for v in o.data.vertices])) for o in s.L+[s.pu,q]];s.sv=np.array([v.co[:] for v in s.sk.data.vertices])
    def __call__(s,pos,op=1,gx=0,gz=0,s_=1,face=None):
        s.g.location=pos;s.g.scale=(s_,)*3;op=max(.004,op)
        if face is not None:d=V(face)-V(pos);s.g.rotation_euler=(-math.atan2(d.z,math.hypot(d.x,d.y)),0,math.atan2(d.x,-d.y))
        v=s.wv.copy();v[:,2]*=op;setv(s.wh,v);r=s.r;sv=s.sv.copy();sv[:,2]*=max(op,.12);setv(s.sk,sv)
        for o,iv in s.iv:
            q=iv.copy();q[:,0]+=gx*r*.3;q[:,2]+=gz*r*.12;u=np.clip(q[:,0]/r,-.999,.999);lim=r*.60*(1-u*u)**.62*op*.97;q[:,2]=np.clip(q[:,2],-lim,lim);setv(o,q)
        s.halo[0].scale=(s.r*2.3,1,s.r*1.8*(.25+.75*op))
# ---------------------------------------------------------------- Her: an enormous, gentle sea creature
def her(s=1.0):
    g=empty();g.scale=(s,)*3;sk=mat('#14636c',.38,coat=.5,bump=.45,bs=3.2,var=.10);be=mat('#bdf2dc',.45,coat=.4,bump=.3,bs=4);dk=mat('#0c4850',.5,bump=.4,bs=4);fr=glow('#7dffe0',1.6);h=empty(g)
    o=[ball(1,(0,0,0),sk,None,scale=(1.55,1.75,1.12),seg=40),ball(1,(0,-1.25,-.22),sk,None,scale=(1.18,1.0,.72),seg=36)];o=fuse(o,sk,.07,6,parent=h);j=empty(h,(0,-.4,-.66));ball(1,(0,-.75,-.02),be,j,scale=(1.05,1.12,.40),seg=36)
    P_=[(x,-1.25-1.0*math.sqrt(max(0,1-(x/1.13)**2))*1.0,-.47+.22*abs(x)**1.8) for x in np.linspace(-1.05,1.05,24)];tube(P_,.030,8,mat('#07282e',.6),h)
    for q in(-1,1):
        ball(.085,(q*.30,-2.13,.10),mat('#07282e',.6),h,seg=14,scale=(.7,.6,1));e=empty(h,(q*1.02,-1.02,.42));e.rotation_euler=(.10,0,q*.10)
        ball(.44,(0,.02,0),dk,e,seg=28);ball(.39,(0,-.09,0),mat('#fff6d8',.15,coat=1,em=.35),e,seg=28);ball(.30,(0,-.205,.0),mat('#ffae38',.2,coat=1,em=.55),e,seg=28,scale=(1,.85,1));ball(.20,(0,-.345,.0),mat('#07060c',.1,coat=1),e,seg=24,scale=(.75,.70,1.05));ball(.055,(-.08,-.475,.11),glow('#ffffff',2),e,seg=12);l=ball(.46,(0,.0,.10),sk,e,seg=28,scale=(1.03,1.05,.93));l.location=(0,.10,.13)
        P2_=crom([(q*1.0,.2,.7),(q*1.75,.75,1.15),(q*2.35,1.35,1.05)],10);meshobj(tube_v(P2_,np.array([.16,.30,.42,.50,.53,.50,.42,.30,.16,.03]),8,.18,(0,0,1)),gridfaces(10,8),mat('#1fa89c',.45,coat=.4,bump=.5,bs=5,em=.08),h)
        for i in range(9):ball(.045+.022*(i%3),(q*(.30+.13*i),-.55+.20*i-.35*(i%2),1.02-.07*i-.03*(i%2)+.05),fr,h,seg=10)
    for i in range(6):y=-.55+i*.55;ball(1,(0,y,1.06-.08*max(0,i-1)),mat('#1fa89c',.45,coat=.4,em=.08),h,scale=(.07,.25,.34-.02*i),seg=16)
    nk=tube(crom([(0,.4,-.2),(0,1.9,-.3),(0,3.2,-1.3),(0,3.9,-3.4)],16),np.linspace(1.12,1.35,16),24,sk,g);return dict(g=g,h=h,j=j)
class Drops:
    """water drops hanging in the air (or flying)"""
    def __init__(s,n=70,box_=((-3,3),(-1,4),(.2,3.4)),r=(.015,.06),seed=3,c='#aef6ff'):
        rr=random.Random(seed);b=hidden(ball(1,(0,0,0),mat(c,.05,em=.45,coat=1),seg=12));s.L=[(dup(b,(0,0,0),0,1),V([rr.uniform(*q) for q in box_]),rr.uniform(*r),rr.uniform(0,6.28)) for _ in range(n)]
    def __call__(s,t,off=(0,0,0),k=.03,on=1):
        for o,p,r,h in s.L:o.hide_render=not on;o.location=p+V(off)+V((0,0,k*math.sin(t*1.5+h)));o.scale=(r,r,r*1.15)
