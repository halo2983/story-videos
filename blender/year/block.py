"""Blocky toy-style people: square heads, block limbs, printed faces. Original characters."""
from rig import *
def studio(w=720,h=1280,samples=4):
    R.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=samples;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=1;c.transmission_bounces=1;c.transparent_max_bounces=6;c.use_adaptive_sampling=False;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=2.5
    R.use_persistent_data=True;R.resolution_x=w;R.resolution_y=h;sc.view_settings.view_transform='Standard';sc.view_settings.look='Medium Contrast' if False else 'None'
def glow(c,e=1.0,key='g'):
    k=('GLOW',str(c),e)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new('glow');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'].inputs;b['Base Color'].default_value=(0,0,0,1);b['Roughness'].default_value=1;b['Specular IOR Level'].default_value=0;b['Emission Color'].default_value=(*lin(c),1);b['Emission Strength'].default_value=e;MATS[k]=m;m.cycles.emission_sampling='NONE';return m
def ghost(m,a):
    m=m.copy();m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=a;return m
def P(c,**k):return mat(c,**{**dict(r=.42),**k})
# ------------------------------------------------------------ flat face parts (x,z on the front of the head)
class Flat:
    def __init__(s,n,m,par,y,strip=False):
        s.n=n;s.y=y;f=[(i,i+1,n+i+1,n+i) for i in range(n-1)] if strip else [tuple(range(n))]
        s.o=meshobj(np.zeros((2*n if strip else n,3)),f,m,par,smooth=False,name='face');s.o.visible_shadow=False;s.strip=strip
    def poly(s,p):
        p=np.asarray(p,float);setv(s.o,np.stack([p[:,0],np.full(len(p),s.y),p[:,1]],1));s.o.hide_render=False
    def line(s,p,w):
        p=np.asarray(p,float);t=np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-9;nn=np.stack([-t[:,1],t[:,0]],1);u=np.linspace(0,1,s.n);ww=(w*np.clip(1-abs(2*u-1)**7,0.02,1)**.5)[:,None];q=np.vstack([p+nn*ww,p-nn*ww]);s.poly(q)
    def off(s):s.o.hide_render=True
def ell(cx,cz,a,b,n=28,cut=None):
    t=np.linspace(0,2*pi,n,endpoint=False);x=np.sign(np.cos(t))*abs(np.cos(t))**.9*a;z=np.sign(np.sin(t))*abs(np.sin(t))**.9*b
    if cut is not None:z=np.minimum(z,cut)
    return np.stack([cx+x,cz+z],1)
E0=dict(eyes='dot',eo=1.0,ez=1.0,bh=0,ba=0,ms=.5,mo=0,mw=1.0,tr=0,bl=0)
FACE=dict(
 calm=dict(ms=.35),smile=dict(ms=1.0,mw=1.05),grin=dict(ms=1,mo=.55,mw=1.15),laugh=dict(eyes='happy',ms=1,mo=1,mw=1.2,bh=.4),joy=dict(eyes='happy',ms=1.1,mw=1.15,bh=.3),
 sad=dict(ms=-.9,ba=-1,bh=.2,mw=.85),cry=dict(ms=-1.1,ba=-1.1,bh=.3,tr=1,mw=.9),wail=dict(ms=-.6,mo=1,ba=-1.2,bh=.4,tr=1,mw=1.0),angry=dict(ms=-.9,ba=1.2,bh=-.35),yell=dict(ms=-.3,mo=1.15,ba=1.25,bh=-.2,mw=1.15),
 shock=dict(ms=0,mo=.7,mw=.55,bh=1,ez=1.16),worry=dict(ms=-.55,ba=-.9,bh=.5,mw=.75),flat=dict(ms=0,mw=.8,bh=-.1),tired=dict(eyes='tired',ms=-.1,mw=.75,ba=-.5),tiredsmile=dict(eyes='tired',ms=.75,mw=.85,ba=-.6),
 sleep=dict(eyes='shut',ms=.25,mw=.6),peace=dict(eyes='shut',ms=.8,mw=.8),off=dict(eyes='off',ms=0,mw=.7,ba=-.3),tearsmile=dict(ms=.9,ba=-.9,bh=.3,tr=.8,mw=.95),tearjoy=dict(eyes='happy',ms=1,mo=.4,ba=-.7,bh=.4,tr=.8,mw=1.1),
 smug=dict(eyes='tired',ms=.9,ba=.2,bh=.3),strain=dict(eyes='squeeze',ms=-.2,mw=1.0,ba=.6),peek=dict(eyes='peek',ms=.0,mw=.6))
FACE={k:{**E0,**v} for k,v in FACE.items()}
class Face:
    def __init__(s,g,W,D,H,c):
        s.y=-D/2;s.k=k=c.get('fk',1.0);ink=mat(c.get('ink','#1d1412'),.5);wh=mat('#ffffff',.4,em=.35);y=s.y;s.H=H;s.c=c
        s.E=[];s.x=c.get('ex',.092)*k;s.z=c.get('ez',.005)
        for q in(-1,1):
            s.E.append((q,Flat(28,ink,g,y-.0020),Flat(16,wh,g,y-.0030),Flat(14,ink,g,y-.0032,True),Flat(12,mat(c.get('brow',c['hair']),.6),g,y-.0026,True),Flat(10,mat('#58b4ff',.15,em=.35),g,y-.0040,True),Flat(12,ink,g,y-.0032,True)))
        s.m1=Flat(18,ink,g,y-.0024,True);s.m2=Flat(36,mat('#5a1420',.5),g,y-.0022);s.m3=Flat(24,mat('#f0626e',.5),g,y-.0028);s.m4=Flat(18,wh,g,y-.0027,True)
        if c.get('blush',1):
            for q in(-1,1):f=Flat(24,mat('#ff6f6a',.6,alpha=.28),g,y-.0012);f.poly(ell(q*.150*k,-.052*k,.034*k,.022*k,24))
        if c.get('freck'):
            for q in(-1,1):
                for i,(a,b) in enumerate([(-.018,.004),(.004,-.008),(.022,.006)]):f=Flat(10,mat('#b8683e',.6),g,y-.0014);f.poly(ell(q*(.142*k+a),-.040*k+b,.0055,.0055,10))
        if c.get('lash'):s.L=[Flat(6,ink,g,y-.0034,True) for _ in range(4)]
        s.dr=[ball(.013,(0,0,-9),mat('#6cc0ff',.1,em=.3),g,seg=12,scale=(1,.8,1.25)) for _ in range(6)]
    def __call__(s,p,t,bl,seed):
        k=s.k;gx,gy=p['gx']*.018*k,p['gy']*.014*k;st=p['eyes']
        for q,e,h,arc,br,te,lid in s.E:
            x,z=q*s.x+gx,s.z*k+gy;a,b=.0235*k*p['ez'],.0385*k*p['ez']*p['eo']
            for f in(e,h,arc,lid):f.off()
            u=np.linspace(-1,1,14)
            if st in('dot','tired','peek') and bl>.6 or (st=='peek' and q<0):arc.line(np.stack([x+u*.030*k,z-.006*k-(1-u*u)*.010*k],1),.0052*k)
            elif st in('dot','tired','peek'):
                cut=None if st=='dot' else(.008*k if st=='tired' else .004*k);e.poly(ell(x,z,a,b,28,cut));hz=.014*k if st=='dot' else -.006*k;h.poly(ell(x+.0075*k,z+hz,.0082*k,.0098*k*(1 if st=='dot' else .8),16))
                if st!='dot':v=np.linspace(-1,1,12);lid.line(np.stack([x+v*.034*k,z+cut+.002*k-q*v*.003*k],1),.0046*k)
            elif st=='happy':arc.line(np.stack([x+u*.032*k,z-.010*k+(1-u*u)*.026*k],1),.0062*k)
            elif st=='shut':arc.line(np.stack([x+u*.032*k,z+.004*k-(1-u*u)*.016*k],1),.0056*k)
            elif st=='squeeze':arc.line(np.stack([x+q*.026*k*(1-2*abs(u)),z+u*.020*k],1),.0056*k)
            elif st=='off':arc.line(np.stack([x+u*.028*k,z+0*u],1),.0052*k)
            v=np.linspace(-1,1,12);bz=z+.066*k+p['bh']*.016*k-p.get('gy',0)*.0;br.line(np.stack([q*(s.x+.002)+gx*.6+v*.033*k,bz+(q*v)*-.0*k+v*q*p['ba']*.015*k+(1-v*v)*.006*k],1),s.c.get('bw',.0062)*k)
            if p['tr']>.02:
                L=.062*k*min(1,p['tr']);z0=z-.034*k;w=np.linspace(0,1,10);te.line(np.stack([np.full(10,x+q*.006*k)+np.sin(w*5+t*7)*.0014,z0-w*L],1),.0068*k*(.9+.1*math.sin(t*9)))
            else:te.off()
            if s.c.get('lash'):
                for i in(0,1):
                    f=s.L[(0 if q<0 else 2)+i]
                    if st in('dot','tired') and bl<.6:zz=z+(b*.62 if st=='dot' else .008*k)-i*.012*k;xx=x+q*(a*.72+(0 if st=='dot' else .006*k));f.line(np.array([[xx+q*j*.0036*k,zz+j*(.0022-.0010*i)*k] for j in range(6)]),.0036*k)
                    else:f.off()
        for i,d in enumerate(s.dr):
            u=(t*.95+i/3+.17*(i>2))%1.0
            if p['tr']>.6:d.hide_render=False;q=-1 if i<3 else 1;d.location=(q*(s.x+.008)+gx,s.y-.012-u*.03,s.z-.10*k-u*u*.42);d.scale=((k,.8*k,1.3*k))
            else:d.hide_render=True
        w=.046*k*p['mw'];mz=s.c.get('mz',-.088)*k+gy*.5;mx=gx*.7;o=p['mo'];ms=p['ms'];u=np.linspace(-1,1,18)
        if o<.10:
            s.m2.off();s.m3.off();s.m4.off();s.m1.line(np.stack([mx+u*w,mz+(u*u-.5)*ms*.024*k],1),.0056*k)
        else:
            top=mz+(u*u-.3)*ms*.014*k+o*.012*k;kk=np.clip(1-abs(u)**2.6,0,1)**.5;bot=top-(.012+.056*o*kk)*k*np.maximum(kk,.0);s.m2.poly(np.vstack([np.stack([mx+u*w,top],1),np.stack([mx+u[::-1]*w,bot[::-1]],1)]));s.m1.off()
            if o>.35:
                v=np.linspace(-1,1,12)*.62;bb=np.interp(v,u,bot)+.003*k;s.m3.poly(np.vstack([np.stack([mx+v*w,bb+(.020*o)*k*np.clip(1-(v/.62)**2,0,1)],1),np.stack([mx+v[::-1]*w,bb[::-1]],1)]))
            else:s.m3.off()
            if ms>.4 and o>.4:s.m4.line(np.stack([mx+u*w*.86,np.interp(u*.86,u,top)-.0065*k],1),.0058*k)
            else:s.m4.off()
# ------------------------------------------------------------ hair: chunky pieces melted together
def rb(L,m,par=None):
    o=[]
    for s_,l,r in L:o.append(box(s_,l,m,None,bev=min(s_)*.42,rot=r,seg=3))
    return o
def hair(g,st,col,W,D,H):
    m=mat(col,.42);w,d,h=W/2,D/2,H/2;A=[];Z=(0,0,0)
    cap=lambda k=.13,dz=0:((W*1.10,D*1.10,k),(0,.004,h+.012+dz),Z);back=lambda b=.30:((W*1.09,.085,b),(0,d+.010,h-b/2+.05),Z)
    side=lambda b=.20,y=.05,dd=.24:[((.060,dd,b),(q*(w+.012),y,h-b/2+.04),Z) for q in(-1,1)]
    if st=='kid':
        A=[cap(.15),back(.33)]+side(.20,.07,.26)
        for i,(x,rz,l) in enumerate([(-.185,.34,.15),(-.10,.22,.17),(-.005,.10,.15),(.09,-.16,.17),(.18,-.34,.15)]):A.append(((.115,.085,l),(x,-d-.018,h-.022-.012*(i%2)),(.12,rz,0)))
        A+=[((.13,.15,.25),(-.02,-.02,h+.15),(.35,-.30,0)),((.12,.14,.22),(.10,.05,h+.13),(0,.55,0)),((.12,.14,.20),(-.13,.05,h+.11),(0,-.65,0)),((.12,.13,.20),(.01,.13,h+.12),(-.5,.1,0))]
    elif st=='pony':
        A=[cap(.13),back(.36)]+side(.24,.05,.28)
        for x,rz,l,ww in[(-.13,.42,.15,.24),(.10,-.30,.16,.26)]:A.append(((ww,.075,l*.72),(x,-d-.014,h-.004),(.05,rz*.6,0)))
        A+=[((.075,.075,.24),(-w-.004,-d+.03,h-.12),(0,.06,0)),((.075,.075,.24),(w+.004,-d+.03,h-.12),(0,-.06,0)),((.20,.17,.19),(0,d+.09,h+.02),(.4,0,0)),((.18,.16,.30),(.0,d+.155,h-.17),(.15,0,.0)),((.13,.12,.16),(.0,d+.16,h-.36),(-.1,0,0))]
    elif st=='side':
        A=[cap(.12),back(.26)]+side(.15,.07,.24)+[((W*.78,.095,.12),(.05,-d-.012,h+.015),(0,-.12,0)),((.17,.10,.13),(-w*.72,-d-.004,h-.005),(0,.5,0)),((W*.7,D*.7,.08),(.03,0,h+.085),(0,-.06,0))]
    elif st=='bun':
        A=[cap(.12),back(.26)]+side(.19,.05,.28)+[((W*.56,.08,.10),(-.11,-d-.010,h+.005),(0,.30,0)),((W*.56,.08,.10),(.11,-d-.010,h+.005),(0,-.30,0))];o=rb(A,m);o.append(ball(.125,(0,.03,h+.165),m,seg=20));return finish(o,m,g)
    elif st=='curly':
        o=[ball(.105+.018*((i*7)%3),(math.cos(a)*w*.86*(1 if e<1 else .5),math.sin(a)*d*.86*(1 if e<1 else .5),h+(.015 if e<1 else .085)),m,seg=16) for e in(0,1) for i,a in enumerate(np.linspace(0,2*pi,10 if e<1 else 6)[:-1])]+[ball(.085,(q*w*1.02,y,h-.13),m,seg=14) for q in(-1,1) for y in(-.02,.12)]+[ball(.10,(x,d*1.0,z),m,seg=14) for x in(-.13,0,.13) for z in(h-.10,h-.22)];return finish(o,m,g)
    elif st=='long':
        A=[cap(.13),((W*1.12,.10,.52),(0,d+.018,h-.20),Z)]+[((.075,.26,.46),(q*(w+.020),.045,h-.18),Z) for q in(-1,1)]+[((W*1.0,.08,.115),(0,-d-.012,h+.004),(0,0,0))]
    elif st=='spike':
        A=[cap(.11),back(.24)]+side(.13,.07,.24)+[((.10,.11,.20),(x,y,h+.10),(-.35+y*3,x*2.4,0)) for x in(-.17,-.06,.06,.17) for y in(-.12,.02,.13)]
    elif st=='pigs':
        A=[cap(.12),back(.28)]+side(.17,.05,.27)+[((W*.95,.08,.10),(0,-d-.012,h+.005),Z)];o=rb(A,m)+[ball(.095,(q*(w+.085),.02,h-.02-.10*j),m,seg=16) for q in(-1,1) for j in(0,1)];return finish(o,m,g)
    elif st=='bald':
        A=side(.14,.06,.24)+[((W*1.07,.07,.15),(0,d+.006,h-.12),Z)]
        for a in A:pass
        A=[(s_,(l[0],l[1],l[2]-.10),r) for s_,l,r in A]
    return finish(rb(A,m),m,g)
def finish(o,m,g):f=fuse(o,m,.0125,2,parent=g,name='hair');return f
# ------------------------------------------------------------ people
BASE=dict(x=0,y=0,z=0,yaw=0,hx=0,hz=0,lean=0,side=0,twist=0,hp=0,hy=0,hr=0,sq=1,Lp=.05,Lo=.06,Le=.10,Lt=0,Rp=.05,Ro=.06,Re=.10,Rt=0,Ll=0,Rl=0,Lk=0,Rk=0,Ls=0,gx=0,gy=0,run=0,ph=0,talk=0,**{k:v for k,v in E0.items() if k not in()})
ARM=('Lp','Lo','Le','Lt','Rp','Ro','Re','Rt')
def both(p,o,e,t=0):return dict(Lp=p,Lo=o,Le=e,Lt=t,Rp=p,Ro=o,Re=e,Rt=t)
POSE=dict(rest={},up=both(2.7,.35,.25),hug=both(1.35,-.22,.55),hugopen=both(1.35,.75,.25),carry=both(1.05,-.05,.75),hold=both(.75,-.16,1.15),hips=both(-.25,.75,1.2,.0),fists=both(-.25,.40,.55),cheeks=both(1.75,.02,1.15),shrug=both(.5,.75,1.0),
 straps=both(.55,.05,1.9),psleep=both(.10,.04,.25),limp=both(.0,.10,.05),point=dict(Rp=1.5,Ro=.05,Re=.05),wave=dict(Rp=2.9,Ro=.45,Re=.4),pyell=both(.45,.55,.75))
class BKeys(Keys):
    F=dict(head=(3.6,.60),torso=(3.0,.66),hand=(3.7,.58),face=(7.5,.9),root=(3.0,.85),eye=(12,1.0))
    def group(s,n):
        if n in('hp','hy','hr'):return 'head'
        if n in('lean','side','twist','hz','hx','sq'):return 'torso'
        if n in ARM or n in('Ll','Rl','Lk','Rk','Ls'):return 'hand'
        if n in('gx','gy'):return 'eye'
        if n in('x','y','z','yaw'):return 'root'
        return 'face'
class Person:
    def __init__(self,name='p',**c):
        s=self;d=dict(skin='#f0b48a',hair='#3a2418',top='#f08a24',pants='#2c4270',shoe='#f4f2ee',cuff=None,s=1.0,head=1.0,style='kid',short=True,leg=.56,tor=.60,wid=1.0,skirt=0);d.update(c);s.c=c=d;s.name=name;s.seed=sum(map(ord,name))
        s.root=empty(name=name);s.root.scale=(c['s'],)*3;w=c['wid'];sk=s.sk=P(c['skin'],r=.5);tp=s.tp=P(c['top'],r=.6);pn=P(c['pants'],r=.65);sh=P(c['shoe']);s.leg=c['leg'];s.tor=c['tor'];s.w=w
        s.pel=empty(s.root,(0,0,s.leg));s.bod=empty(s.pel);T=s.tor;s.tw,s.td=.60*w,.31*(1+(w-1)*1.2)
        box((s.tw,s.td,T),(0,0,T/2),tp,s.bod,bev=.035,seg=3)
        cf=P(c['cuff'] or c['top'],r=.6);box((s.tw*1.035,s.td*1.06,.055),(0,0,.030),cf,s.bod,bev=.02)
        box((.22,.20,.10),(0,0,T+.02),sk,s.bod,bev=.02)
        s.arms=[];s.legs=[]
        for q in(-1,1):
            a=empty(s.bod,(q*(s.tw/2+.118),0,T-.105));aw=.225;u=empty(a);long=not c['short']
            box((aw,aw,.36),(0,0,-.085),tp,u,bev=.034);e=empty(u,(0,0,-.225))
            if long:box((aw*.985,aw*.985,.26),(0,0,-.075),tp,e,bev=.03);box((aw*1.05,aw*1.05,.05),(0,0,-.185),cf,e,bev=.02);box((aw*.93,aw*.93,.16),(0,0,-.245),sk,e,bev=.04)
            else:box((aw*1.05,aw*1.05,.05),(0,0,-.245),cf,u,bev=.02);box((aw*.93,aw*.93,.36),(0,0,-.145),sk,e,bev=.04)
            s.arms.append((q,a,u,e))
            l=empty(s.pel,(q*s.tw*.255,0,0));lw=s.tw*.485;L=s.leg;lg=P(c.get('sock','#f0b48a') if c['skirt'] else c['pants'],r=.65);box((lw,.30,L*.62),(0,0,-L*.22),lg,l,bev=.03);k=empty(l,(0,0,-L*.47));box((lw*.985,.29,L*.44),(0,0,-L*.16),lg,k,bev=.03);box((lw*1.03,.345,.115),(0,-.020,-L*.53+.0575),sh,k,bev=.035);s.legs.append((q,l,k))
        if c['skirt']:
            v=[];h=c['skirt']
            for z,a,b in((.03,s.tw*.52,s.td*.56),(-h,s.tw*.66,s.td*.86)):
                for i in range(32):t=2*pi*i/32;x=math.cos(t);y=math.sin(t);v.append((np.sign(x)*abs(x)**.35*a,np.sign(y)*abs(y)**.35*b,z))
            meshobj(v,gridfaces(2,32),pn,s.pel)
        k=c['head'];s.W,s.D,s.H=.50*k,.44*k,.445*k;s.hd=empty(s.bod,(0,0,T+.035));s.hc=empty(s.hd,(0,0,s.H/2));box((s.W,s.D,s.H),(0,0,0),sk,s.hc,bev=.072*k,seg=5)
        s.hair=hair(s.hc,c['style'],c['hair'],s.W,s.D,s.H) if c['style'] else None;s.face=Face(s.hc,s.W,s.D,s.H,{**c,'fk':c.get('fk',1.0)*k});s.K=BKeys(BASE);s.vis=None;s.bat=None;s.extra=None
    def shirt(s,fn):fn(s.bod,-s.td/2,s.tor);return s
    def hide(s,h=True):
        for o in [s.root]+list(s.root.children_recursive):o.hide_render=h
        s.hidden=h
    def top(s):return s.hc.matrix_world@V((0,0,s.H/2))
    def apply(s,p,t):
        br=math.sin(t*2.6+s.seed)*.5;run=p['run'];ph=p['ph']*2*pi;hz=p['hz'];lean=p['lean'];tw=p['twist'];A={k:p[k] for k in ARM};LL=[p['Ll'],p['Rl']];LK=[p['Lk'],p['Rk']]
        if run>0:
            for i,q in enumerate((0,pi)):sw=math.sin(ph+q);LL[i]+=run*.75*sw;LK[i]+=run*(.95*max(0,-math.cos(ph+q))*.9+.10);
            for n,q in(('L',pi),('R',0)):A[n+'p']+=run*p.get('swing',1)*.75*math.sin(ph+q);A[n+'e']+=run*p.get('swing',1)*.45
            hz+=run*(.045*abs(math.cos(ph))-.02);tw+=run*.13*math.sin(ph);lean+=run*.10
        s.root.location=(p['x'],p['y'],p['z']);s.root.rotation_euler=(p.get('pitch',0),p.get('roll',0),p['yaw'])
        s.pel.location=(p['hx'],0,s.leg+hz);s.bod.rotation_euler=(lean,p['side'],tw);sq=p['sq'];s.bod.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq*(1+br*.006))
        for (q,a,u,e),n in zip(s.arms,'LR'):
            M=MX.Rotation(-A[n+'o']*q,3,'Y')@MX.Rotation(0,3,'X');M=MX.Rotation(q*A[n+'o'],3,'Y') if A[n+'p']<.9 else MX.Rotation(0,3,'X')
            # swing forward first, then open sideways about the body's up axis (so hugs close properly)
            f=min(1,max(0,(A[n+'p']-.3)/.9));r1=MX.Rotation(-q*A[n+'o']*(1-f),3,'Y');r2=MX.Rotation(q*A[n+'o']*f,3,'Z');a.rotation_euler=(r2@r1@MX.Rotation(-A[n+'p'],3,'X')).to_euler()
            u.rotation_euler=(0,0,A[n+'t']*q);e.rotation_euler=(-A[n+'e'],0,0)
        for i,(q,l,k) in enumerate(s.legs):l.rotation_euler=(MX.Rotation(q*p['Ls'],3,'Z')@MX.Rotation(-LL[i],3,'X')).to_euler();k.rotation_euler=(LK[i],0,0)
        s.hd.rotation_euler=(p['hp']+lean*-.3,p['hr'],p['hy']);e=dict(p)
        if p['talk']>0 and s.vis:
            o=s.vis(t)[0];e['mo']=max(.0,o)*1.0 if o>.08 else 0
            if e['ms']<0:e['ms']*=.5
        bt=(t*.36+s.seed*.137)%1.0;bl=max(0,1-abs((bt-.5)/.035)) if p.get('blink',1) else 0;s.face(e,t,bl,s.seed)
        if s.extra:s.extra(s,p,t)
    def cape(s):pass
# ------------------------------------------------------------ the battery over a head
def colr(v):return '#38d058' if v>50 else('#ffc21a' if v>15 else '#ff3b30')
class Battery:
    def __init__(s,k=1.0):
        s.k=k;s.g=empty();s.g.scale=(k,k,k);wh=glow('#ffffff',1.0);dk=glow('#20232e',1.0);s.parts=[]
        def B(sz,l,m,b):o=box(sz,l,m,s.g,bev=b,seg=5);o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False;s.parts.append(o);return o
        W,H=.60,.27;s.W,s.Hh=W,H
        B((W+.050,.03,H+.050),(0,.030,0),wh,.09);B((.075,.03,.150),(W/2+.045,.030,0),wh,.03);B((W,.03,H),(0,.018,0),dk,.075);B((.050,.03,.11),(W/2+.040,.018,0),glow('#c8ccd8',1.0),.02)
        s.f={}
        for c in('#38d058','#ffc21a','#ff3b30'):o=B((1,.03,H-.055),(0,.004,0),glow(c,1.0),.05);s.f[c]=o
        s.t=text('100%',.215,(0,-.026,.002),wh,s.g,ext=.001);s.o=text('100%',.215,(0,-.016,.002),glow('#14161e',1.0),s.g,ext=.001);s.o.data.offset=.016
        for q in(s.t,s.o):q.visible_shadow=False;q.visible_diffuse=False;s.parts.append(q)
        s.v=None
        for o in s.parts:o.hide_render=True
    def __call__(s,pos,v,cam,t=0,charge=0,low=True,sc_=1.0,show=True,off=0):
        s.g.hide_render=not show
        for o in s.parts:o.hide_render=not show
        if not show:return
        v=max(0,min(100,v));iv=int(round(v));c=colr(iv);body='%d%%'%iv
        if body!=s.v:s.t.data.body=body;s.o.data.body=body;s.v=body
        fw=max(.05,(s.W-.055)*max(.09,v/100));bl=iv<=5 and low and math.sin(t*11)<-.35
        for k,o in s.f.items():
            o.hide_render=k!=c or bl or iv==0
            if k==c:
                me=o.data;q=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',q);q=q.reshape(-1,3)
                if not hasattr(s,'_r'):s._r={}
                if k not in s._r:s._r[k]=q.copy()
                r=s._r[k];b=.5-abs(r[:,0]);x=np.sign(r[:,0])*np.maximum(fw/2-b,0);q=r.copy();q[:,0]=x;setv(o,q);o.location=(-(s.W-.055)/2+fw/2,.004,0)
        d=cam-V(pos);yaw=math.atan2(d.x,-d.y);pit=math.atan2(d.z,math.hypot(d.x,d.y));s.g.location=V(pos)+V((0,0,.012*math.sin(t*2.4+pos[0]*3)));z=s.k*sc_*(1+.05*charge*math.sin(t*22));s.g.scale=(z,z,z);s.g.rotation_euler=(-pit,.0,yaw)
class Plus:
    """little +1s and hearts that pop off while a battery charges"""
    def __init__(s,n=8,txt='+1',c='#38d058',size=.16):
        s.L=[]
        for i in range(n):
            g=empty();a=text(txt,size,(0,-.01,0),glow(c,1.0),g,ext=.001);b=text(txt,size,(0,0,0),glow('#ffffff',1.0),g,ext=.001);b.data.offset=.016
            for o in(a,b):o.visible_shadow=False;o.visible_diffuse=False
            s.L.append((g,a,b))
    def __call__(s,t,pos,cam,rate=6,on=True,sp=.35,rise=.7,scale=1):
        n=len(s.L)
        for i,(g,a,b) in enumerate(s.L):
            u=(t*rate/n+i/n)%1.0;h=not on or t*rate<i;a.hide_render=b.hide_render=h
            if h:continue
            r=math.sin(i*2.4+int(t*rate/n+i/n)*1.7);r=(.62+.38*abs(r))*(1 if i%2 else -1);g.location=V(pos)+V((r*sp,.03,u*rise));d=cam-g.location;z=scale*(min(1,u*7)*(1-max(0,u-.75)*4)+.001);g.scale=(z,z,z);g.rotation_euler=(-math.atan2(d.z,math.hypot(d.x,d.y)),.12*r,math.atan2(d.x,-d.y))
def heart_mesh(c='#ff4d6a',s_=.1,parent=None,em=.9):
    G=["01100110","11111111","11111111","11111111","01111110","00111100","00011000"];o=[];m=glow(c,em)
    for j,r in enumerate(G):
        i=0
        while i<8:
            if r[i]=='1':
                k=i
                while k<8 and r[k]=='1':k+=1
                o.append(((k-i)*s_/4,(i+k)/2*s_/4-s_,-(j-3)*s_/4));i=k
            else:i+=1
    g=empty(parent)
    for w_,x,z in o:b=box((w_,s_/2.5,s_/4*1.02),(x,0,z),m,g,bev=0);b.visible_shadow=False
    return g
