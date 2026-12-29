"""Episode 4 kit: the moon on a string (with a face on her far side), Baron Snip, giant scissors, rooftops, town square. All original designs."""
from kit4 import *
import ep1
SHOTS.clear()
SIL=('#fff6cc','#ffe9a0','#fffbe6')
def milo5(wrap=1,**k):
    a=milo4(pwc=SIL,**k)
    if wrap:
        for i in range(3):torus(.128,.012,(0,0,-.185-.024*i),STR(),a.arms[1][3],rot=(.10*(i-1),.12*(i-1),0),n=28,k=7)
    return a
def STR():return mat('#fff8e0',.5,em=.75)
def hand(p,i=1):return p.arms[i][3].matrix_world@V((0,-.02,-.27))
# ---------------------------------------------------------------- the string
class String:
    def __init__(s,n=48,m=None,r=.011,k=.0019):s.n,s.r,s.k=n,r,k;s.o=nov(meshobj(np.zeros((n*7,3)),gridfaces(n,7),m or STR()))
    def pts(s,P_):
        P_=np.asarray(P_,float);cam=np.array(sc.camera.location);d=np.linalg.norm(P_-cam,axis=1);setv(s.o,tube_v(P_,np.maximum(s.r,s.k*d),7,up=(0,-1,.01)));s.P=P_
    def __call__(s,A,B,sag=.0,t=0,wob=.0):
        u=np.linspace(0,1,s.n)[:,None];A,B=np.array(A,float),np.array(B,float);P_=A+(B-A)*u**1.0;L=np.linalg.norm(B-A);P_[:,2]-=(sag*L*4*u*(1-u))[:,0];P_[:,0]+=(wob*np.sin(u*9-t*4)*np.sin(u*pi))[:,0];s.pts(P_)
# ---------------------------------------------------------------- the moon
def moonmat(em=.42):
    m=bpy.data.materials.new('moon');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;I['Roughness'].default_value=.9;I['Specular IOR Level'].default_value=.1
    tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.35;n.inputs['Detail'].default_value=5;n.inputs['Roughness'].default_value=.55;L.new(tc.outputs['Object'],n.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.40;e[0].color=(*lin('#a9a4c8'),1);e[1].position=.56;e[1].color=(*lin('#fff6da'),1);x=e.new(.47);x.color=(*lin('#d6cfdc'),1)
    n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=9;n2.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],n2.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.05;L.new(n2.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],I['Normal'])
    # the face side (-y) is smooth and clean
    q=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],q.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-.55;mr.inputs['From Max'].default_value=-.15;mr.inputs['To Min'].default_value=1;mr.inputs['To Max'].default_value=0;L.new(q.outputs[1],mr.inputs[0]);mx=N.new('ShaderNodeMixRGB');L.new(mr.outputs[0],mx.inputs[0]);L.new(cr.outputs[0],mx.inputs[1]);mx.inputs[2].default_value=(*lin('#fff3d2'),1)
    L.new(mx.outputs[0],I['Base Color']);L.new(mx.outputs[0],I['Emission Color']);I['Emission Strength'].default_value=em;m.cycles.emission_sampling='NONE';return m,I['Emission Strength']
class Moon:
    """unit sphere scaled to r. turn=0 shows the back of her head, turn=pi shows her face (towards -y)"""
    def __init__(s,r=6,em=.42,halo=1,face=1,seg=128,hc='#ffe9b0',bow=1):
        s.r=r;s.g=empty();s.h=empty(s.g);s.m,s.em=moonmat(em);R_=random.Random(8);C=[]
        while len(C)<46:
            v=V((R_.gauss(0,1),R_.gauss(0,1),R_.gauss(0,1))).normalized();q=R_.choice([.07,.09,.12,.16,.22]) 
            if v.y<-.35 and not(abs(v.x)>.80 or v.z>.78 or v.z<-.80):continue
            if any((v-c).length<(q+w_)*.95 for c,w_ in C):
                if R_.random()<.97:continue
            C.append((v,q))
        o=ball(1,(0,0,0),s.m,s.h,seg=seg);P_=np.array([v.co[:] for v in o.data.vertices]);h=np.zeros(len(P_))
        for v,q in C:d=np.linalg.norm(P_-np.array(v),axis=1)/q;h+=q*(.16*np.exp(-((d-1)/.20)**2)-.20*np.clip(1-d*d,0,1)**.6)
        setv(o,P_*(1+h)[:,None]);nov(o);s.o=o;s.halo=None
        if halo:s.halo=softdisc(hc,.95*halo,.75,None,2.2)
        if bow:
            rd=mat('#ff4a3e',.5,em=.35);k=empty(s.h,(0,0,-1.0));torus(.055,.016,(0,0,-.035),rd,k,rot=(pi/2,0,0),n=20,k=8)
            for q in(-1,1):o=ball(1,(q*.085,-.02,-.03),rd,k,scale=(.075,.03,.045),seg=16);nov(o)
        s.F=[];s.face=face
        if face:s._face()
    def _face(s):
        G=lambda c,e=1.0:glow(c,e);s.nr,s.na=7,40
        def lay(m,off):o=nov(meshobj(np.zeros((s.nr*s.na+1,3)),[(0,1+i,1+(i+1)%s.na) for i in range(s.na)]+[(1+j*s.na+i,1+(j+1)*s.na+i,1+(j+1)*s.na+(i+1)%s.na,1+j*s.na+(i+1)%s.na) for j in range(s.nr-1) for i in range(s.na)],m,s.h));return(o,off)
        s.E=[];ink='#1b1840'
        for q in(-1,1):s.E.append((q,[(lay(G('#d9c7a8',.9),.004),.262,.292,0,0),(lay(G('#fffdf4',1.05),.007),.232,.262,0,0),(lay(G(ink,1.0),.010),.176,.196,1,0),(lay(G('#3f62ff',1.0),.013),.156,.176,1,0),(lay(G('#8fc4ff',1.15),.016),.108,.122,1,-.036),(lay(G('#0b0a24',1.0),.019),.090,.104,1,0),(lay(G('#ffffff',1.6),.022),.044,.048,1,.075),(lay(G('#ffffff',1.6),.022),.020,.022,1,-.070)]))
        s.L=[(q,nov(meshobj(np.zeros((22*8,3)),gridfaces(22,8),mat(ink,.6),s.h))) for q in(-1,1)];s.B=[(q,nov(meshobj(np.zeros((22*8,3)),gridfaces(22,8),mat('#8d7fae',.7,em=.2),s.h))) for q in(-1,1)]
        s.M=nov(meshobj(np.zeros((26*8,3)),gridfaces(26,8),mat(ink,.6),s.h));s.O=lay(G('#3a1838',1.0),.008);s.O2=lay(G('#f07a86',1.0),.011)
        s.bl=[lay(mat('#ff9a8a',.8,em=.35,alpha=.45),.005) for _ in(0,1)];s.no=nov(ball(.070,(0,-1.01,-.135),mat('#ffe2b4',.8,em=.42),s.h,seg=24,scale=(1.05,.7,.85)))
        s.look()
    def P3(s,x,z,off):
        x,z=np.asarray(x,float),np.asarray(z,float);y=-np.sqrt(np.clip(1-x*x-z*z,.02,1));P_=np.stack([x,y,z],-1);return P_*(1+off)
    def _lay(s,L_,cx,cz,a,b,zt=9,zb=-9):
        o,off=L_;t=np.linspace(0,2*pi,s.na,endpoint=False);X=[cx];Z=[cz]
        for j in range(1,s.nr+1):X+=list(cx+a*j/s.nr*np.cos(t));Z+=list(cz+b*j/s.nr*np.sin(t))
        setv(o,s.P3(X,np.clip(Z,zb,zt),off))
    def look(s,op=1.0,gx=0,gz=0,ms=.4,mo=0,ba=0,bh=0,happy=0,mw=1):
        """op eyes open 0..1, gx gz gaze, ms smile, mo mouth open, ba worry (+) or anger (-)"""
        ez=.13;ex=.335
        for q,L_ in s.E:
            zt=ez+.292*(2*op-1);cl=op<.06
            for (o,a,b,ir,dz) in L_:
                o[0].hide_render=cl
                hx=(-.055 if dz==.075 else .060 if dz==-.070 else 0);z=ez+(dz if dz in(.075,-.070) else (dz if ir else 0));s._lay(o,q*ex+(gx*.060 if ir else 0)+hx,z+(gz*.060 if ir else 0),a,b,zt=(zt if a<.25 else max(zt+.018,ez-.27)),zb=-9)
        for q,o in s.L:
            u=np.linspace(-1,1,22);zt=ez+.292*(2*op-1);k=min(1,max(0,(zt-ez)/.262));hw=.232*math.sqrt(max(0,1-k*k))+.03 if op>.06 else .235
            z=(zt+.0*u) if op>.06 else(ez-.09-(1-u*u)*.10*(1-2*happy));z=z-(op>.06)*(u*u)*.03;o.hide_render=op>.95;setv(o,tube_v(s.P3(q*ex+u*hw,z+0*u,.020),.017*np.clip(1-abs(u)**6,.05,1),8,up=(0,-1,0)))
        for q,o in s.B:u=np.linspace(-1,1,22);setv(o,tube_v(s.P3(q*ex+u*.15,ez+.36+bh*.05+(-u*q)*ba*.075+(1-u*u)*.035,.014),.020*np.clip(1-abs(u)**5,.05,1),8,up=(0,-1,0)))
        u=np.linspace(-1,1,26);s.M.hide_render=mo>.08 or mw<.05;setv(s.M,tube_v(s.P3(u*.15,-.335+(u*u-.5)*ms*.09,.012),.015*np.clip(1-abs(u)**6,.05,1),8,up=(0,-1,0)))
        for L_,k in((s.O,1),(s.O2,.55)):L_[0].hide_render=mo<=.08 or mw<.05;s._lay(L_,0,-.355-(.055*mo if k<1 else 0),.105*k,(.03+.10*mo)*k*(1 if k==1 else .7))
        for L_,q in zip(s.bl,(-1,1)):s._lay(L_,q*.56,-.10,.090,.058)
    def __call__(s,pos,turn=0,r=None,tilt=0,roll=0,dim=1):
        r=s.r if r is None else r;s.g.location=pos;s.g.scale=(r,)*3;s.h.rotation_euler=(MX.Rotation(roll,3,'Y')@MX.Rotation(tilt,3,'X')@MX.Rotation(turn+pi,3,'Z')).to_euler()
        if s.halo:
            c=sc.camera.location;d=(V(pos)-c).normalized();s.halo.location=V(pos)+d*r*.6;s.halo.scale=(r*2.3*dim+.001,1,r*2.3*dim+.001);s.halo.rotation_euler=(math.atan2(d.z,math.hypot(d.x,d.y)),0,math.atan2(-d.x,d.y))
        bpy.context.view_layer.update()
    def knot(s):return s.h.matrix_world@V((0,0,-1.07))
# ---------------------------------------------------------------- places
def sky5(mood):
    if mood=='night':world('#0c1550','#3f63c8',.80,stars=4.0,mid=.5);light('SUN',(0,0,0),2.2,'#c4d4ff',.04,look=(.45,.8,-.75));light('SUN',(0,0,0),1.0,'#ffd0a0',.4,look=(-.6,.7,-.4))
    elif mood=='dark':world('#04061a','#141d52',.70,stars=0,mid=.5);light('SUN',(0,0,0),1.5,'#8ea6ff',.06,look=(.5,.75,-.7))
    elif mood=='silver':world('#0a1148','#3c5cc0',.75,stars=3,mid=.55);light('SUN',(0,0,0),2.4,'#fff0c8',.05,look=(.30,.75,-.8));light('SUN',(0,0,0),1.3,'#a8c0ff',.4,look=(-.7,.6,-.3))
    elif mood=='gold':dusk(k=1.05,fill=1.0,front=1.0,stars=0,sun=(-.55,.80,-.55),c=('#3f6fe0','#f39ab0','#ffd48a'),cl=('#fff0d0','#ffc0c8'),warm='#ffd09a')
    elif mood=='day':world('#1674e0','#d4f1ff',1.0,mid=.42);light('SUN',(0,0,0),4.3,'#fff0d2',.03,look=(.50,.85,-.80));light('SUN',(0,0,0),1.0,'#d8ecff',.5,look=(-.7,.5,-.4))
def clouds5(L=((-16,74,22,4.2),(15,80,30,5.4),(34,72,18,3.4),(-36,78,30,4.8),(-4,70,13,2.3)),c='#ffffff',em=.55):
    for i,(x,y,z,s) in enumerate(L):cloud(x,y,z,s,c,seed=i,em=em)
_T5={}
def tiles():
    if 't' not in _T5:
        M=[mat(c,.75,bump=.35,bs=9) for c in('#d95f38','#c84e2c','#e8774a')];O=[];r=random.Random(3)
        for j in range(9):
            for i in range(26):O.append(box((.43,.66,.10),(-5.6+.45*i+(.22 if j%2 else 0),-.30-.52*j,.05+.012*r.random()),M[r.randrange(3)],bev=.045,rot=(-.09,0,r.uniform(-.02,.02)),seg=2))
        _T5['t']=hidden(join(O,'tiles'))
    return _T5['t']
def roofset(mood='night',town=1,lit=1,rows=7,chim=1):
    """a big tiled roof; the ridge runs along x at z=0; the town lies below"""
    a=.62;th=[]
    for q,rz in((1,0),(-1,pi)):o=dup(tiles(),(0,0,-.10));o.rotation_euler=(MX.Rotation(rz,3,'Z')@MX.Rotation(a,3,'X')).to_euler()
    m=mat('#b8431f',.7,bump=.35,bs=9);[ball(1,(-5.6+.52*i,0,-.10),m,scale=(.30,.22,.15),seg=16) for i in range(23)]
    if chim:b=D('#a85a44',.9);box((.62,.62,1.5),(2.0,.55,-.05),b,bev=.04);box((.78,.78,.16),(2.0,.55,.72),D('#d8cfc4'),bev=.03);cyl(.17,.14,.34,(2.0,.55,.80),D('#c84e2c'))
    H=[]
    if town:
        meshobj([(-150,-40,-8),(150,-40,-8),(150,150,-8),(-150,150,-8)],[(0,1,2,3)],mat('#3b6a5a' if mood in('night','silver','dark') else '#7cc85a',1,var=.2));r=random.Random(4)
        for j in range(rows):
            for i in range(11):
                x=(i-5)*5.3+r.uniform(-.5,.5)+(2.4 if j%2 else 0);y=7.5+j*6.4+r.uniform(-.6,.6);k=(i*2+j*3)%6;p=dup(hs(k,lit),(x,y,-8+r.uniform(-.3,.5)),r.uniform(-.12,.12),1.0);H.append((p,k))
    return H
def pave(c='#d8c8ac'):
    m=bpy.data.materials.new('pave');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;I['Roughness'].default_value=.9;tc=N.new('ShaderNodeTexCoord');b=N.new('ShaderNodeTexBrick');L.new(tc.outputs['Object'],b.inputs['Vector']);b.inputs['Scale'].default_value=1.0;b.inputs['Brick Width'].default_value=.9;b.inputs['Row Height'].default_value=.55;b.inputs['Mortar Size'].default_value=.022;b.inputs['Color1'].default_value=(*lin(c),1);b.inputs['Color2'].default_value=(*[x*.78 for x in lin(c)],1);b.inputs['Mortar'].default_value=(*[x*.42 for x in lin(c)],1);L.new(b.outputs[0],I['Base Color']);return m
def plaza(mood='gold',lit=0,houses=1,bunting=1,lamps=1,hill=1,w=1,y=8.5,trees=1):
    sky5(mood);H=[];dk=mood in('dark','silver','night');meshobj([(-60,-40,0),(60,-40,0),(60,90,0),(-60,90,0)],[(0,1,2,3)],pave('#d8c8ac' if not dk else '#8f93b8'))
    if houses:
        for i in range(7):k=(i*2+1)%6;H.append((dup(hs(k,lit),((i-3)*4.4,y+(1.3 if i==3 else .25*((i*5)%3)),0),0,1.0),k))
        for q in(-1,1):
            for j in range(3):k=(j*2+(q>0)*3)%6;H.append((dup(hs(k,lit),(q*(7.2+.9*j*0),y-3.2-4.5*j,0),pi/2 if q<0 else -pi/2,1.0),k))
        for i in range(8):k=(i*3)%6;H.append((dup(hs(k,lit),((i-3.5)*5.0,y+7,0),0,1.55),k))
    if hill and mood in('day','gold'):hills(0)
    elif hill:hills(1)
    if lamps:
        for x,yy in((-3.6,4.8),(3.6,4.8),(-4.4,.5),(4.4,.5)):dup(lampost(lit),(x,yy,0))
    if trees:
        for i,(x,yy) in enumerate([(-5.0,6.2),(5.0,6.2),(-5.2,2.4),(5.2,2.4)]):dup(tree(i%2),(x,yy,0),i,.95)
    if bunting:
        cs=['#ff4d6a','#ffd23f','#3ac0f0','#7ad04a','#ff8a3a'];tk=D('#ffffff')
        for (x0,z0,x1,z1,yy) in((-6,4.6,6,4.6,6.4),(-6,5.6,6,5.2,3.2)):
            P_=[(x0+(x1-x0)*u,yy,z0+(z1-z0)*u-1.0*4*u*(1-u)*.8) for u in np.linspace(0,1,27)];tube(P_,.014,6,tk);L=[meshobj([(p[0]-.16,yy,p[2]),(p[0]+.16,yy,p[2]),(p[0],yy,p[2]-.36)],[(0,2,1)],D(cs[i%5]),smooth=False) for i,p in enumerate(P_[1:-1])]
    return H
# ---------------------------------------------------------------- Baron Snip
def snip(tails=1,**k):
    c={**dict(skin='#f4c8a8',hair='#17151f',top='#d6246e',cuff='#ffffff',pants='#2a2140',shoe='#17151f',s=1.14,head=1.0,style=None,short=False,leg=.80,tor=.70,wid=.98,brow='#17151f',bw=.010,mz=-.140,ez=.012),**k};p=round_person(1.7,'snip',**c);b=p.bod;y=-p.td/2;gd=mat('#ffc83a',.25,metal=.75,em=.10);pk=P2('#d6246e',r=.6);wh=D('#ffffff')
    for q in(-1,1):
        for x in(.13,.21,.28):box((.012,.012,p.tor*.94),(q*x,y-.003,p.tor*.48),D('#ff9cc4'),b,bev=0)
        box((.15,.05,.46),(q*.095,y-.008,p.tor*.60),P2('#8e1248',r=.6),b,bev=.02,rot=(0,q*.24,0));box((p.tw*.46,.12,.62),(q*p.tw*.26,p.td*.52,-.20),pk,b,bev=.04,rot=(.12,0,q*.05))
    box((.16,.03,p.tor*.92),(0,y-.006,p.tor*.47),wh,b,bev=.01);[ball(.020,(0,y-.024,.12+.11*i),gd,b,seg=10) for i in range(3)]
    for q in(-1,1):box((.15,.07,.115),(q*.085,y-.035,p.tor-.045),mat('#ffd23f',.5),b,bev=.03,rot=(0,q*-.35,0))
    ball(.036,(0,y-.055,p.tor-.045),mat('#ffb020',.5),b,seg=12)
    for i,(x,z,cc) in enumerate([(-.21,.50,'#3ac0f0'),(-.23,.32,'#7ad04a'),(.22,.46,'#ffd23f')]):
        cm=D(cc,.6);cyl(.062,.062,.03,(x,y-.005,z),cm,b,rot=(pi/2,0,0),seg=18);cyl(.032,.032,.04,(x,y-.008,z),wh,b,rot=(pi/2,0,0),seg=14);[box((.035,.012,.11),(x+q*.026,y-.012,z-.085),cm,b,bev=.002,rot=(0,q*.2,0)) for q in(-1,1)]
    g=p.hc;w,d,h=p.W/2,p.D/2,p.H/2;hm=mat('#17151f',.25,coat=.6)
    box((p.W*1.06,.12,.30),(0,d+.0,.02),hm,g,bev=.05);[box((.06,p.D*.62,.20),(q*(w+.006),.05,h*.42),hm,g,bev=.025) for q in(-1,1)]
    H_=empty(g,(0,.01,h-.01));H_.rotation_euler=(-.05,.10,0);p.hat=H_;cyl(.40,.40,.045,(0,0,0),pk,H_);cyl(.235,.285,.62,(0,0,.03),pk,H_);cyl(.247,.252,.12,(0,0,.06),mat('#ffd23f',.5),H_)
    p.rt=[];R_=[('#3ac0f0',-.9),('#ffd23f',-.3),('#7ad04a',.35),('#ff8a3a',.9)]
    if tails:
        for cc,a in R_:p.rt.append((a,meshobj(np.zeros((14*8,3)),gridfaces(14,8),D(cc,.6),H_)))
    def ex(p_,q_,t):
        for a,o in p.rt:u=np.linspace(0,1,14);x=.26*math.sin(a)+u*.16*a+.03*np.sin(u*6-t*7+a*3);y_=.26+u*.26+.04*np.sin(u*5-t*6+a);z=.12-u*.62+.10*u*(1-u);setv(o,tube_v(np.stack([x,y_,z],1),.045*np.clip(1.15-u*.3,0,1),8,.12,(0,-1,0)))
    p.extra=ex;mu=mat('#17151f',.3,coat=.5)
    for q in(-1,1):P_=crom([(q*.006,-d-.022,-.078),(q*.08,-d-.045,-.095),(q*.17,-d-.045,-.070),(q*.25,-d-.035,-.005),(q*.27,-d-.030,.055)],16);meshobj(tube_v(P_,np.linspace(.026,.005,16),10),gridfaces(16,10),mu,g)
    ball(.040,(0,-d-.03,-.032),mat('#eeb08c',.5),g,seg=16,scale=(.9,1.25,1.0));torus(.066,.010,(.092,-d-.022,.014),gd,g,rot=(pi/2,0,0),n=28,k=8);tube(crom([(.155,-d-.02,0),(.20,-d-.01,-.09),(.19,-d+.02,-.22)],10),.005,6,gd,g);return p
class Scissors:
    """length 1 blades from the pivot, golden, handles below; lies in the x-z plane and points up"""
    def __init__(s,k=1,th=.05,par=None):
        s.g=empty(par);s.g.scale=(k,)*3;st=mat('#dfe8f8',.34,metal=.15,em=.16,coat=.5);gd=mat('#ffc63a',.25,metal=.7,em=.12);rd=mat('#ff3f68',.35,coat=.6);s.a=[]
        for q in(-1,1):
            e=empty(s.g);s.a.append((q,e));y0=q*th*.55;V2=[(-.02*q,-.12),(-.105*q,-.02),(-.115*q,.20),(-.085*q,.62),(-.004*q,1.06),(.022*q,1.0),(.026*q,.30),(.05*q,-.02)];n=len(V2);v=[(x,y0-th/2,z) for x,z in V2]+[(x,y0+th/2,z) for x,z in V2];meshobj(v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],st,e,smooth=False)
            tube(crom([(0,y0,-.02),(.05*q,y0,-.16),(.10*q,y0,-.30)],8),np.linspace(.062,.045,8),10,gd,e);o=torus(.150,.042,(.165*q,y0,-.47),rd,e,rot=(pi/2,0,0),n=36,k=10,scale=(1,1.25,1))
        cyl(.055,.055,th*2.8,(0,th*1.4,0),gd,s.g,rot=(pi/2,0,0),seg=20,bev=.01);s(.3)
    def __call__(s,op):
        for q,e in s.a:e.rotation_euler=(0,-q*op,0)
def porter(i=0,**k):
    p=round_person(1.6,'por%d'%i,**{**dict(skin=['#f2b58c','#8a5534','#d89060','#f8c8a0','#6a3e28'][i%5],hair='#241a1c',top='#4a35b8',cuff='#ffd23f',pants='#2a2140',shoe='#17151f',s=.98,head=1.0,style='side',short=False),**k});y=-p.td/2
    for q in(-1,1):[ball(.022,(q*.10,y-.012,.16+.13*j),mat('#ffd23f',.3,metal=.5),p.bod,seg=10) for j in range(4)]
    cyl(.17,.17,.15,(.04,0,p.H/2+.05),D('#ff4d8a',.6),p.hc,rot=(0,.12,0));cyl(.175,.175,.035,(.04,0,p.H/2+.055),D('#ffd23f'),p.hc,rot=(0,.12,0));return p
# ---------------------------------------------------------------- small things
def sock(c,c2,par=None,s=1):
    g=empty(par);g.scale=(s,)*3;m=knit(c);w=D(c2,.9);tube(crom([(0,0,0),(0,0,-.16),(.01,0,-.30),(.06,0,-.38),(.16,0,-.40)],12),[.062,.062,.062,.063,.064,.066,.068,.068,.066,.062,.052,.02],12,m,g,flat=.55);cyl(.070,.070,.075,(0,0,-.055),w,g,seg=16,bev=.01).scale=(1,.6,1)
    ball(.050,(.17,0,-.40),w,g,seg=12,scale=(1,.7,.95));x=clothespin(g,(0,-.01,.02),.55);x.rotation_euler=(0,1.45,0);return g
SOX=[('#ff5a6a','#ffffff'),('#3aa0f0','#ffd23f'),('#7ad04a','#ffffff'),('#b06af0','#ffe0a0'),('#ff9a3a','#ffffff'),('#ffffff','#ff5a6a')]
def kite(c='#ff4d5a',c2='#ffd23f',s=1):
    g=empty();g.scale=(s,)*3;v=[(0,0,.62),(.42,0,.10),(0,0,-.62),(-.42,0,.10),(0,-.05,.10)]
    for f,cc in(((0,3,4),c),((0,4,1),c2),((4,2,1),c),((3,2,4),c2)):nov(meshobj([v[i] for i in f],[(0,1,2)],mat(cc,.7,em=.2),g,smooth=False))
    tl=meshobj(np.zeros((20*6,3)),gridfaces(20,6),mat(c2,.7,em=.2),g)
    def f(t):u=np.linspace(0,1,20);setv(tl,tube_v(np.stack([.18*np.sin(u*8-t*6)*u,0*u,-.62-1.3*u],1),.030,6,.3,(0,-1,0)));g.rotation_euler=(0,.18*math.sin(t*2.3+s*9),0)
    f(0);return g,f
def dog(c='#d89a58',c2='#fff4e0',s=1.0):
    g=empty();g.scale=(s,)*3;m=mat(c,.8,bump=.4,bs=30,sheen=.3);w=mat(c2,.8,bump=.4,bs=30);ear=mat('#8a5228',.8,bump=.4,bs=30);k=D('#1d1412',.35);box((.36,.70,.34),(0,.02,.42),m,g,bev=.12,seg=5);box((.26,.10,.28),(0,-.32,.42),w,g,bev=.05)
    for q in(-1,1):
        for y in(-.24,.27):box((.14,.15,.32),(q*.11,y,.16),m,g,bev=.05,seg=4);box((.15,.19,.10),(q*.11,y-.03,.05),w,g,bev=.04)
    h=empty(g,(0,-.36,.70));box((.44,.40,.38),(0,0,.04),m,h,bev=.12,seg=5);box((.25,.24,.13),(0,-.26,.0),w,h,bev=.055,seg=4);ball(.045,(0,-.385,.050),k,h,seg=14,scale=(1.2,.8,.9));j=empty(h,(0,-.14,-.06));box((.21,.24,.07),(0,-.10,-.02),w,j,bev=.03);box((.11,.18,.03),(0,-.12,.022),D('#ff7a8a'),j,bev=.012);E=[]
    for q in(-1,1):
        e=ball(.034,(q*.115,-.196,.115),k,h,seg=14,scale=(1,.5,1.25));ball(.011,(q*.115+.010,-.216,.130),glow('#ffffff',1),h,seg=8);r_=empty(h,(q*.215,.0,.19));box((.07,.17,.30),(q*.015,0,-.13),ear,r_,bev=.034,seg=4);E.append((q,r_))
    tl=empty(g,(0,.34,.55));tube(crom([(0,0,0),(0,.13,.10),(0,.16,.26)],8),np.linspace(.055,.03,8),10,m,tl);torus(.150,.026,(0,-.34,.555),D('#ff4d5a'),g,rot=(.35,0,0));return dict(g=g,h=h,j=j,ear=E,tail=tl)
class Bits:
    """tiles, leaves and socks floating up in her pull"""
    def __init__(s,n=40,box_=((-4,4),(0,8),(0,6)),seed=2,sz=(.06,.16),cols=('#d95f38','#e8774a','#7ad04a','#ffd23f','#c9b89a')):
        r=random.Random(seed);s.L=[(box((1,.7,.22),(0,0,0),D(cols[i%len(cols)]),bev=.05,seg=2),V([r.uniform(*q) for q in box_]),r.uniform(*sz),r.uniform(0,6),r.uniform(.5,1.4)) for i in range(n)];s.b=box_
    def __call__(s,t,v=1.0,on=1):
        z0,z1=s.b[2]
        for o,p,k,h,q in s.L:o.hide_render=not on;z=z0+((p.z-z0+v*q*t)%(z1-z0));o.location=(p.x+.1*math.sin(t+h),p.y,z);o.rotation_euler=(h+t*q*1.6,h*2+t*1.1,h);o.scale=(k,)*3
def moonkey(e=3,look=(0,-.8,-.7),c='#fff0c0'):return light('SUN',(0,0,0),e,c,.08,look=look)
