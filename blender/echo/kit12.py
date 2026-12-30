"""Episode 10: a striped canyon, the Echo (all ears and mouth, made of the canyon), words made of stone and of light, a pillow, Milo's bedroom"""
from kit11 import *
from kit11 import _ex
SHOTS.clear()
MB='/home/claude/kit/montblack.ttf'
BANDS=[(0,'#8a3a3e'),(.13,'#c8603c'),(.24,'#f0b27a'),(.31,'#a84a48'),(.45,'#e08a4c'),(.55,'#f6d3a0'),(.61,'#b8504a'),(.74,'#7a4468'),(.86,'#d8743f'),(.95,'#f2c08a')]
def strata(sc_=1.0,pos=0,top=None,key='',sat=1.0,fine=1.0,em=0,sheen=0,val=1.0,wob=.42):
    """canyon stripes along z. pos=1 uses world position; top = colour of flat ground"""
    k=('STRATA',sc_,pos,top,key,sat,fine,em,sheen,val,wob)
    if k in MATS:return MATS[k]
    m=pbr('strata'+key+str(sc_)+str(pos)+str(val),'#c8683e',.82,Specular_IOR_Level=.22,Sheen_Weight=sheen,Sheen_Roughness=.4).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;M=NM(N,L)
    g=N.new('ShaderNodeNewGeometry') if pos else N.new('ShaderNodeTexCoord');P=g.outputs['Position' if pos else 'Object'];s=N.new('ShaderNodeSeparateXYZ');L.new(P,s.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.22*sc_;n.inputs['Detail'].default_value=5;L.new(P,n.inputs['Vector']);n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=2.6*sc_*fine;n2.inputs['Detail'].default_value=8;n2.inputs['Roughness'].default_value=.62;L.new(P,n2.inputs['Vector'])
    h=M('ADD',M('MULTIPLY',s.outputs[2],.115*sc_),M('ADD',M('MULTIPLY',n.outputs['Fac'],wob),M('MULTIPLY',n2.outputs['Fac'],.055)));u=M('FRACT',M('ADD',h,5.0));cr=N.new('ShaderNodeValToRGB');L.new(u,cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=0;e[0].color=(*lin(BANDS[0][1]),1);e[1].position=1;e[1].color=(*lin(BANDS[0][1]),1)
    for p_,c_ in BANDS[1:]:x=e.new(p_);x.color=(*lin(c_),1)
    hs=N.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=sat;L.new(cr.outputs[0],hs.inputs['Color']);L.new(M('MULTIPLY',M('ADD',M('MULTIPLY',n2.outputs['Fac'],.9),.55),val),hs.inputs['Value']);out=hs.outputs[0]
    if top:
        nn=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');L.new(nn.outputs['Normal'],sp.inputs[0]);r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.72;r.inputs['From Max'].default_value=.93;L.new(M('ADD',sp.outputs[2],M('MULTIPLY',M('SUBTRACT',n2.outputs['Fac'],.5),.22)),r.inputs[0]);tc=N.new('ShaderNodeValToRGB');L.new(n2.outputs['Fac'],tc.inputs[0]);tc.color_ramp.elements[0].position=.3;tc.color_ramp.elements[0].color=(*[x*.55 for x in lin(top)],1);tc.color_ramp.elements[1].position=.68;tc.color_ramp.elements[1].color=(*lin(top),1);mx=N.new('ShaderNodeMixRGB');L.new(r.outputs[0],mx.inputs[0]);L.new(out,mx.inputs[1]);L.new(tc.outputs[0],mx.inputs[2]);out=mx.outputs[0]
    L.new(out,I['Base Color'])
    if em:L.new(out,I['Emission Color']);I['Emission Strength'].default_value=em
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.75;b.inputs['Distance'].default_value=.22/sc_;L.new(M('ADD',n2.outputs['Fac'],M('MULTIPLY',M('SINE',M('MULTIPLY',h,95.0)),.10)),b.inputs['Height']);L.new(b.outputs[0],I['Normal']);MATS[k]=m;return m
# ---------------------------------------------------------------- skies
def sky12(mood='gold'):
    if mood=='gold':dusk(k=1.28,fill=0,front=0,stars=0,sun=(0,1,-1),c=('#3f86d8','#ffb98e','#ffd490'),cl=('#fff2dc','#f0b8b0'),warm='#000000');light('SUN',(0,0,0),6.2,'#ffc27c',.03,look=(.62,-.40,-.44));light('SUN',(0,0,0),1.7,'#a8c8ff',.5,look=(-.5,.6,-.6));grade(hd=210,hs=26,hmax=.42,haze=(.95,.66,.50),bloom=.10,ev=.42,sat=1.12)
    elif mood=='night':dusk(k=.66,fill=0,front=0,stars=1.1,sun=(0,1,-1),c=('#060a2c','#25307e','#8a5a90'),cl=('#5a5aa0','#141a50'),warm='#000000');light('SUN',(0,0,0),3.0,'#a8c4ff',.05,look=(.50,.42,-.60));light('SUN',(0,0,0),1.1,'#b890ff',.5,look=(-.6,-.5,-.6));grade(hd=130,hs=16,hmax=.60,haze=(.18,.18,.40),bloom=.14,ev=1.0,sat=1.08)
# ---------------------------------------------------------------- the canyon
def canyonz(X,Y,ledge=1,seed=3):
    """plateau at 0 for y>edge, a winding canyon 46 m deep runs away along -y"""
    X,Y=np.asarray(X,float),np.asarray(Y,float);n1=np.sin(X*.23+1.3)*.9+np.sin(X*.61+Y*.13)*.45+np.sin(Y*.29+2)*.7+np.sin(X*.09-Y*.21)*1.1;edge=1.2+.5*np.sin(X*.33)+.25*np.sin(X*1.1)
    if ledge:edge=edge-4.4*np.exp(-(X/2.9)**6)
    cx=9*np.sin(-Y/46)*np.clip(-Y/60,0,1);W=np.interp(-Y,[0,14,60,140,260],[38,24,19,26,30])+2.2*n1;D=np.maximum(Y-edge,np.abs(X-cx)-W);s=np.clip(-(D+0)/np.where(Y>-9,7.0,17.0),0,1);k=6;q=s*k;fr=q-np.floor(q);st=(np.floor(q)+np.clip((fr-.30)/.62,0,1)**1.6)/k;st=np.where(s>=1,1,st);z=-46*st;far=np.clip((-Y-150)/120,0,1);return z+np.where(D>0,.22*np.sin(X*.13)*np.sin(Y*.11)*np.clip(np.hypot(X,Y)/14-.5,0,1),0)+far*0
def canyon(mood='gold',town=0,mesas=1,ledge=1,river=1,grass=1,n=(300,420)):
    S=type('S',(),{})();sky12(mood);nx,ny=n;u=np.linspace(-1,1,nx);x=np.sign(u)*(np.abs(u)*16+np.abs(u)**4*120);v=np.linspace(0,1,ny);y=np.interp(v,[0,.30,.62,.80,1],[-330,-90,-9,4,70]);X,Y=np.meshgrid(x,y);Z=canyonz(X,Y,ledge);g=fbm(max(nx,ny),5,4,0,9)[:ny,:nx]-.5;cl=(Z<-.4)&(Z>-45.6);J=np.where(cl,1,0)*np.clip(np.hypot(X,Y)/9,.15,1);X2=X+g*2.4*J;Y2=Y+g[::-1]*2.0*J;S.g=meshobj(np.stack([X2,Y2,Z+g*.5*J],2).reshape(-1,3),gridfaces(ny,nx,closed=False,cap=False),strata(1.0,1,'#c9a35c' if mood=='gold' else '#7a8a6a','gr'+mood),None,smooth=True)
    if river:o=meshobj([(-60,-330,-45.2),(60,-330,-45.2),(60,-6,-45.2),(-60,-6,-45.2)],[(0,1,2,3)],pbr('river'+mood,'#2f7f8a' if mood=='gold' else '#123a5a',.08,Specular_IOR_Level=1.0,Coat_Weight=1),None,smooth=False)
    if mesas:
        r=random.Random(5)
        for i in range(9):
            a=r.uniform(-.75,.75);d=r.uniform(150,300);X_,Y_=math.sin(a)*d,-math.cos(a)*d;w_=r.uniform(12,30);h=r.uniform(22,56)
            if abs(X_)<34:continue
            z_,q=smoothz([(-2,1.35),(h*.35,1.12),(h*.42,1.0),(h*.93,.90),(h,.86),(h+.5,.5),(h+.6,.02)],22);uvloft(rings(z_,q*w_,q*w_*.7,40,2.6,fold=lambda t,z:.05*np.sin(5*t+i)+.035*np.sin(11*t+i*2+z*.1)),strata(.6,1,'#c9a35c' if mood=='gold' else '#7a8a6a','gr'+mood),None).location=(X_,Y_,0)
    if grass:
        C=('#9a8a3a','#e0c06a') if mood=='gold' else('#4a6a5a','#9ab08a');S.gr=Grass(9000,-9,9,-3.0,13,(.10,.34),C,seed=3,r=.0060,skip=lambda x,y:(canyonz(x,y,ledge)<-.05)|((np.sin(x*1.7+1)*np.cos(y*1.3)+.3*np.sin(x*4+y*3))<.10),wind=.8,key='dry'+mood)
        r=random.Random(9)
        for i in range(26):
            x_,y_=r.uniform(-9,9),r.uniform(-2.5,12);k=r.uniform(.05,.22)
            if canyonz(x_,y_,ledge)<-.05 or(abs(x_)<1.1 and y_<4.5):continue
            o=ball(k,(x_,y_,k*.35),strata(3.0,1,None,'gr'+mood),None,seg=14,scale=(1.2,.9,.8));o.rotation_euler=(0,0,r.uniform(0,3))
    if town:
        r=random.Random(3)
        for i in range(town):
            y_=r.uniform(15,58);x_=r.uniform(-34,34);x_+=(0 if abs(x_)>5 else 6*(1 if x_>0 else -1));dup(cottage(1+i%5,1,0),(x_,y_,-.05),r.uniform(-.4,.4),r.uniform(1.0,1.3))
    return S
# ---------------------------------------------------------------- words
def lettermat(size,em):
    k=('LTR',size,em)
    if k in MATS:return MATS[k]
    m=pbr('ltr%.2f%.2f'%(size,em),'#f8dcae',.75,Specular_IOR_Level=.3).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;M=NM(N,L);tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Normal'],s.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=4.5/size;n.inputs['Detail'].default_value=8;n.inputs['Roughness'].default_value=.65;L.new(tc.outputs['Object'],n.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.80;r.inputs['From Max'].default_value=.97;L.new(M('ABSOLUTE',s.outputs[2]),r.inputs[0]);a=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],a.inputs[0]);e=a.color_ramp.elements;e[0].position=.34;e[0].color=(*lin('#d89a62'),1);e[1].position=.60;e[1].color=(*lin('#fff0cc'),1);b_=N.new('ShaderNodeValToRGB');L.new(n.outputs['Fac'],b_.inputs[0]);e=b_.color_ramp.elements;e[0].position=.35;e[0].color=(*lin('#5a1c28'),1);e[1].position=.65;e[1].color=(*lin('#c04a34'),1);mx=N.new('ShaderNodeMixRGB');L.new(r.outputs[0],mx.inputs[0]);L.new(b_.outputs[0],mx.inputs[1]);L.new(a.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],I['Base Color']);L.new(mx.outputs[0],I['Emission Color']);I['Emission Strength'].default_value=em;b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.8;b.inputs['Distance'].default_value=.05*size;L.new(n.outputs['Fac'],b.inputs['Height']);L.new(b.outputs[0],I['Normal']);MATS[k]=m;return m
class Word:
    """letters that can fly one by one. kind: stone (the echo's), gold (stolen from people)"""
    def __init__(s,txt,size=1.0,kind='stone',ext=None,em=None,font=MB,tail=0):
        s.L=[];s.t=txt;s.size=size;c=[ch for ch in txt];em=(.10 if kind=='stone' else 1.5) if em is None else em
        m=lettermat(size,em) if kind=='stone' else pbr('bluew','#1246d8',.3,Coat_Weight=.5,Emission_Color='#1a4aff',Emission_Strength=.12) if kind=='blue' else pbr('goldw%.2f'%em,'#ffc23a',.35,Coat_Weight=.4,Emission_Color='#ffa818',Emission_Strength=em*.42)
        W=[];x=0
        from PIL import ImageFont;f=ImageFont.truetype(MB,200)
        for ch in c:w_=f.getlength(ch)/200*(1.02 if kind=='stone' else 1.06);W.append((x+w_/2,w_));x+=w_+.03
        s.x=[(a-x/2)*size*.98 for a,_ in W];s.w=x*size
        for ch in c:
            g=empty()
            if ch!=' ':o=text(ch,size,(0,0,0),m,g,ext=size*((.13 if kind=='stone' else .07) if ext is None else ext),font=font);o.data.bevel_depth=size*(.022 if kind=='stone' else .010);o.data.bevel_resolution=2;o.data.resolution_u=6
            s.L.append(g)
        s.o=[o for g in s.L for o in g.children]
    def set(s,i,pos,rot=(0,0,0),k=1.0):g=s.L[i];g.location=pos;g.rotation_euler=rot;g.scale=(max(.0001,k),)*3
    def line(s,cen,k=1.0,yaw=0,f=None,t=0):
        """the word in one row round cen; f(i) -> (dx,dy,dz,rx,ry,rz,scale)"""
        cx,sx=math.cos(yaw),math.sin(yaw)
        for i in range(len(s.L)):
            d=(f(i) if f else(0,)*6+(1,));x=s.x[i]*k+d[0];s.set(i,(cen[0]+cx*x-sx*d[1],cen[1]+sx*x+cx*d[1],cen[2]+d[2]),(d[3],d[4],yaw+d[5]),k*d[6])
    def hide(s,h=1):
        for o in s.o:o.hide_render=bool(h)
# ---------------------------------------------------------------- the Echo
def cuddle(sc_=1.0,val=1.0):return strata(sc_,0,None,'echo',1.05,.8,0,.45,val)
def mawmat():
    m=pbr('emaw','#5a1228',.45,Coat_Weight=.4).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;M=NM(N,L);tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],s.inputs[0]);r=N.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs['From Min'].default_value=-.45;r.inputs['From Max'].default_value=.20;L.new(s.outputs[1],r.inputs[0]);cr=N.new('ShaderNodeValToRGB');L.new(r.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;e[0].color=(*lin('#3a0818'),1);e[1].color=(*lin('#ff8a30'),1);x=e.new(.55);x.color=(*lin('#a02030'),1);L.new(cr.outputs[0],I['Emission Color']);L.new(M('MULTIPLY',M('POWER',r.outputs[0],2.0),.13),I['Emission Strength']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.6;b.inputs['Distance'].default_value=.06;L.new(M('SINE',M('MULTIPLY',s.outputs[1],24.0)),b.inputs['Height']);L.new(b.outputs[0],I['Normal']);return m
def earmat():
    m=pbr('einner','#e8829a',.55,Sheen_Weight=.4,Emission_Color='#ff6a7a',Emission_Strength=.10).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;M=NM(N,L);tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],s.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=3;n.inputs['Detail'].default_value=6;L.new(tc.outputs['Object'],n.inputs['Vector'])
    ax=M('ABSOLUTE',s.outputs[0]);ang=M('DIVIDE',ax,M('ADD',M('ABSOLUTE',s.outputs[2]),.25));rib=M('POWER',M('ABSOLUTE',M('SINE',M('ADD',M('MULTIPLY',ang,17.0),M('MULTIPLY',n.outputs['Fac'],1.6)))),5.0);u=M('ADD',M('ADD',M('MULTIPLY',s.outputs[2],.34),M('MULTIPLY',ax,.75)),M('MULTIPLY',M('SUBTRACT',n.outputs['Fac'],.5),.25));cr=N.new('ShaderNodeValToRGB');L.new(u,cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.05;e[0].color=(*lin('#7a2348'),1);e[1].position=.85;e[1].color=(*lin('#ffb8a0'),1);x=e.new(.42);x.color=(*lin('#d8607a'),1);mx=N.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';L.new(M('MULTIPLY',rib,.42),mx.inputs[0]);L.new(cr.outputs[0],mx.inputs[1]);mx.inputs[2].default_value=(*lin('#c04060'),1);L.new(mx.outputs[0],I['Base Color']);L.new(mx.outputs[0],I['Emission Color']);return m
class Echo:
    """head about 11 m wide with ears as high as houses. pos = middle of the head. Looks towards -y"""
    K=5.4
    def __init__(s,arms=1,body=1,bushes=1):
        s.root=empty();s.h=empty(s.root);s.h.scale=(s.K,)*3;H=s.h;sk=s.sk=strata(6.6,0,None,'echo',1.0,.5,0,.35,1.05,.20);dk=pbr('lipe','#6a2c3a',.45,Coat_Weight=.35);n=s.n=112;s.a=np.linspace(0,2*np.pi,n,endpoint=False);s.RW,s.RH,s.RD=1.0,.80,.74;s.Mz=-.27
        # silhouette seen from the mouth
        S_=[]
        for a in s.a:
            c,q=math.cos(a),math.sin(a);lo,hi=0,3
            for _ in range(40):
                r=(lo+hi)/2
                if s.sil(c*r,s.Mz+q*r)<1:lo=r
                else:hi=r
            S_.append((c*lo,s.Mz+q*lo))
        s.S=np.array(S_);s.q1=np.linspace(0,1,26);s.q2=np.linspace(0,1,13)[1:];s.head=meshobj(np.zeros((38*n,3)),gridfaces(38,n,cap=False)+[tuple((38-1)*n+j for j in range(n))],sk,H,name='ehead')
        s.maw=meshobj(np.zeros((12*n,3)),gridfaces(12,n,cap=False)+[tuple(11*n+j for j in range(n))],mawmat(),H,name='maw');s.lip=meshobj(np.zeros((n*10,3)),[(i*10+j,i*10+(j+1)%10,((i+1)%n)*10+(j+1)%10,((i+1)%n)*10+j) for i in range(n) for j in range(10)],dk,H,name='lip');s.thr=nov(ball(.24,(0,.10,s.Mz),glow('#ffb040',2.2,'throat'),H,seg=20,scale=(1,.4,1)));s.ton=ball(1,(0,0,0),pbr('etong','#d8627a',.35,Coat_Weight=.6,Subsurface_Weight=.1),H,seg=28);s.te=[box((.115,.07,.13),(0,0,0),pbr('eteeth','#fff0d0',.3,Coat_Weight=.5),H,bev=.035,seg=4) for _ in range(6)]
        s.nose=ball(.085,(0,-.735,.005),pbr('enose','#4a2234',.3,Coat_Weight=.7),H,seg=24,scale=(1.35,.7,.8));s.eye=[]
        for q in(-1,1):
            E=empty(H,(q*.43,-.50,.24));E.rotation_euler=(-.10,0,q*.30);ball(.262,(0,.045,0),dk,E,seg=30,scale=(1.03,.85,1.03));w_=nov(ball(.235,(0,0,0),pbr('eeb','#fff0c8',.05,Coat_Weight=1,Emission_Color='#ffdf9a',Emission_Strength=.40),E,seg=40));ir=nov(ball(.176,(0,-.105,0),pbr('eir','#f09a20',.06,Coat_Weight=1,Emission_Color='#ffa020',Emission_Strength=.9),E,seg=36,scale=(1,.80,1)));pu=nov(ball(.125,(0,-.168,0),pbr('eyep','#0a0812',.04,Coat_Weight=1),E,seg=30,scale=(1,.66,1)));hl=[nov(ball(r_,p_,glow('#ffffff',5),E,seg=14,scale=(1,.35,1))) for r_,p_ in((.034,(-.060,-.246,.070)),(.016,(.055,-.248,-.045)))]
            dom=np.array([[(math.cos(b_)*math.cos(a)*.296,math.cos(b_)*math.sin(a)*.296,math.sin(b_)*.296) for a in np.linspace(0,2*pi,44,endpoint=False)] for b_ in np.linspace(-.02,pi/2-.03,15)]);up=empty(E);uvloft(dom,sk,up,name='lid');dn=empty(E);dn.rotation_euler=(pi,0,0);d2=empty(dn);uvloft(dom,sk,d2,name='lid')
            br=empty(H,(q*.43,-.70,.55));tube(crom([(-q*.21,.0,-.02),(-q*.07,-.045,.03),(q*.10,-.03,.035),(q*.27,.05,-.03)],20),np.interp(np.linspace(0,1,20),[0,.3,.65,1],[.022,.062,.055,.008]),12,pbr('ebrow','#5a2a3a',.8),br,flat=.6);s.eye.append((q,E,w_,ir,pu,hl,up,d2,br))
        s.tr=[nov(ball(.05,(0,0,-9),pbr('etear','#9adcff',.03,Coat_Weight=1,Emission_Color='#8ad0ff',Emission_Strength=.35),H,seg=20,scale=(.8,.8,1.25))) for _ in range(2)]
        s.ear=[];mi=s.inner=earmat()
        for q in(-1,1):e=empty(H);o=meshobj(np.zeros((26*17,3)),gridfaces(26,17,closed=False,cap=False),sk,e,name='ear');i=meshobj(np.zeros((26*17,3)),gridfaces(26,17,closed=False,cap=False),mi,e,name='earin');rim=meshobj(np.zeros((60*8,3)),gridfaces(60,8,cap=False),dk,e,name='earrim');s.ear.append((q,e,o,i,rim))
        if bushes:
            r=random.Random(4);s.bu=[]
            for i in range(9):
                x=r.uniform(-.40,.40);y=r.uniform(-.30,.20);zt=s.RH*(max(0,1-abs(x/s.RW)**2.5-abs(y/s.RD)**2.5))**(1/2.5);k=r.uniform(.045,.095);o=ball(k,(x,y,zt+k*.25),pbr('ebush','#4a6a34',.9),H,seg=14,scale=(1.2,1.1,.85));f=furball(o,'#4a6a2a','#a8b85a',1500,k*.75,r=.0035,seed=i,par=H,flow=(0,0,1),droop=.25);f.location=o.location;s.bu.append(o)
        s.b=empty(s.root)
        if body:
            z,a,b,cy=smoothz([(-46,17,13,4),(-30,13,10,3.5),(-17,10.5,8,3),(-9,8.8,6.8,2.6),(-6.4,7.9,5.7,2.7),(-5.2,6.7,4.0,5.2),(-3.2,4.6,3.0,5.6),(-1.6,2.0,1.8,5.6)],46);uvloft(rings(z,a,b,80,2.3,cy=cy,fold=lambda t,z:.018*np.sin(7*t+z*.3)+.012*np.sin(13*t-z*.5)),cuddle(.9,1.15),s.b,name='ebody')
        s.arm=[]
        if arms:
            for i,q in enumerate((-1,1)):o=meshobj(np.zeros((34*24,3)),gridfaces(34,24),cuddle(.9,1.15),None,name='earm');g_=empty();h=Hand(g_,q,strata(26,0,None,'echo',1.05,.6,0,.45,1.15),1.0,(0,0,-.03));h.g.scale=(24.0,)*3;s.arm.append((q,o,g_,h))
    def sil(s,x,z):return abs(x/s.RW)**2.5+abs(z/s.RH)**2.5
    def front(s,x,z):return -s.RD*np.clip(1-np.abs(x/s.RW)**2.5-np.abs(z/s.RH)**2.5,0,1)**(1/2.5)
    MO=dict(shut=(.40,.010,.010,.05),smile=(.44,.012,.012,.16),shout=(.60,.24,.60,.02),big=(.72,.27,.74,.0),o=(.17,.13,.20,0),small=(.14,.030,.045,.0),sad=(.30,.012,.012,-.14),grin=(.52,.03,.20,.20),talk=(.34,.05,.20,.10),wob=(.26,.02,.03,-.08))
    def mouth(s,m0,m1=None,u=0):
        a=np.array(s.MO[m0] if isinstance(m0,str) else m0,float)
        if m1 is not None:b=np.array(s.MO[m1] if isinstance(m1,str) else m1,float);a=a+(b-a)*u
        return a
    def __call__(s,pos=(0,-19,5),yaw=pi,t=0,hp=0,hy=0,hr=0,m=(.4,.01,.01,.05),lid=.08,slid=0,look=(0,0),pu=1.0,ba=0,bh=0,rage=0,ears=((0,0,0),(0,0,0)),L=None,R_=None,lean=0,tear=0,glow_=0,inem=.10,by=0,thr=1):
        """m = (half width, up, down, smile). ears (as seen from his own left = picture left when yaw=pi is swapped here): (spread, fold forward, curl). L/R_: (wrist, fingers, palm, curl), picture sides"""
        br=.02*math.sin(t*1.6);s.root.location=pos;s.root.rotation_euler=(0,0,yaw);s.h.location=(0,0,.10*math.sin(t*1.6));s.h.rotation_euler=(hp+br*.5,hr,hy);s.b.rotation_euler=(lean,0,hy*.35);s.b.location=(0,by,0);n=s.n;w,up,dn,sm=[float(x) for x in m];jk=1+1.25*max(0,dn-.03);Mz=s.Mz;C,Q=np.cos(s.a),np.sin(s.a)
        lx=w*np.sign(C)*np.abs(C)**.9;lz0=np.where(Q>=0,up,dn)*np.abs(Q)**.85*np.sign(Q)+sm*(lx/max(w,.05))**2*w*.9
        def F(x,z):zz=np.where(z<Mz,Mz+(z-Mz)/jk,z);y=s.front(x,zz);return y-.07*np.exp(-((x/.42)**2+((zz-Mz-.03)/.24)**2))
        lz=Mz+lz0;sx=s.S[:,0];sz=np.where(s.S[:,1]<Mz,Mz+(s.S[:,1]-Mz)*jk,s.S[:,1]);P_=[]
        for q in s.q1:e=math.sin(q*pi/2);x=lx+(sx-lx)*e;z=lz+(sz-lz)*e;P_.append(np.stack([x,F(x,z),z],1))
        P_[-1][:,1]=0
        for q in s.q2:c_=math.cos(q*pi/2)**.75 if q<1 else .02;P_.append(np.stack([sx*c_,np.full(n,s.RD*1.12*math.sin(q*pi/2)),(sz-0)*c_],1))
        setv(s.head,np.concatenate(P_));lip=P_[0];T_=np.roll(lip,-1,0)-np.roll(lip,1,0);T_/=np.linalg.norm(T_,axis=1)[:,None]+1e-9;o_=np.stack([0*lx,0*lx-1,0*lx],1);sd=np.cross(T_,o_);sd/=np.linalg.norm(sd,axis=1)[:,None]+1e-9;c2=np.linspace(0,2*np.pi,10,endpoint=False);rr=.030+.010*min(1,dn*2);setv(s.lip,(lip[:,None]+sd[:,None]*(np.cos(c2)*rr)[None,:,None]+o_[:,None]*(np.sin(c2)*rr*.9)[None,:,None]).reshape(-1,3))
        op=min(1,dn/.25);cx,cz=0,Mz+(up-dn)/2;W_=[]
        for i,q in enumerate(np.linspace(0,1,12)):k=(1-.40*q/.8) if q<.8 else .60*(1-q)/.2+.02;d_=(.80*op+.04)*min(1,q/.8);W_.append(np.stack([lx*k,lip[:,1]*(1-min(1,q/.8))+lip[:,1].mean()*min(1,q/.8)+.02+d_,cz+(lz-cz)*k],1))
        setv(s.maw,np.concatenate(W_));s.thr.hide_render=True;s.thr.location=(0,.06,cz+.04);s.thr.scale=(w*1.0,.4,(up+dn)*.72);s.ton.hide_render=op<.35;s.ton.location=(0,-.40,Mz-dn+.10*op);s.ton.scale=(w*.62,.26,.085+.05*op)
        for i,o in enumerate(s.te):
            top_=i<4;x=((i-1.5)*.155 if top_ else(i-4.5)*.34)*min(1,w/.5);j=np.argmin(np.abs(lx-x)+(0 if top_ else 0)+np.where((Q>0)==top_,0,9));o.hide_render=op<.45;o.location=(x,lip[j,1]+.045,lz[j]+(-.050 if top_ else .045));o.rotation_euler=(0,0,0)
        fy=lambda x,z:float(F(np.array([x]),np.array([z]))[0])
        for q,E,w_,ir,p,hl,u_,d_,b_ in s.eye:
            gx,gz=look[0]*.060,look[1]*.055;ir.location=(gx,-.105+.02*abs(look[0]),gz);p.location=(gx*1.25,-.196+.028*abs(look[0]),gz*1.25);p.scale=((.34,.66,1.15) if rage else(pu,.66,pu));hl[0].location=(gx-.060,-.262+.02*abs(look[0]),gz+.070);[setattr(x,'hide_render',lid>.62) for x in hl];hl[1].location=(gx+.055,-.264+.02*abs(look[0]),gz-.045);u_.rotation_euler=(-1.20*(1-lid)+.52*lid,-q*ba*.20,0);d_.rotation_euler=(1.35*(1-slid)-.45*slid,0,0);b_.rotation_euler=(0,-q*ba*.55,0);b_.location=(q*(.43-.02*ba),-.695,.545+.10*bh-.05*max(0,ba))
        s.inner.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=inem
        E_=ears[::-1] if math.cos(yaw)<0 else ears
        for (q,e,o,i,rim),(sp,ff,cu) in zip(s.ear,E_):
            u=np.linspace(0,1,26);v=np.linspace(-1,1,17);LL=1.95;wd=.60*np.sin(np.pi*np.clip(u*.90+.10,0,1)**.78)**.80*(1-.10*u)+.02;th=np.cumsum(np.concatenate([[0],np.full(25,1/25.)*(cu*2.6*u[1:]**1.0)]))+0.0;dz=np.cos(th)*LL/25;dy=-np.sin(th)*LL/25;cz=np.concatenate([[0],np.cumsum(dz[1:])]);cy=np.concatenate([[0],np.cumsum(dy[1:])]);nz_=np.sin(th);ny_=np.cos(th)  # normal (backwards)
            dish=.26*(1-.35*u)[:,None]*(v[None]**2)*wd[:,None]/.5;X=v[None]*wd[:,None];Y=cy[:,None]-dish*ny_[:,None];Z=cz[:,None]-dish*nz_[:,None]*0+0*X;Z=Z-dish*nz_[:,None];setv(i,np.stack([X*.96,Y-.012,Z],2).reshape(-1,3));bk=.055*(1-v[None]**4)*np.sin(np.pi*np.clip(u,.02,.98))[:,None]**.4+.012;setv(o,np.stack([X,Y+bk*ny_[:,None],Z+bk*nz_[:,None]],2).reshape(-1,3));B=np.concatenate([np.stack([X[:,0],Y[:,0],Z[:,0]],1),np.stack([X[::-1,-1],Y[::-1,-1],Z[::-1,-1]],1)]);B=sampled(B,60);setv(rim,tube_v(B,np.interp(np.linspace(0,1,60),[0,.1,.5,.9,1],[.05,.036,.030,.036,.05]),8))
            e.location=(q*.56,.10,.50);e.rotation_euler=(ff,q*(.34+sp),-q*.28)
        for j,o in enumerate(s.tr):
            q=(-1,1)[j];k=min(1,max(0,tear-.0));o.hide_render=tear<=0;zz=.02-.42*max(0,tear-.35)/.65 if tear>.35 else .02;x_=q*(.45+.05*max(0,tear-.35));o.location=(x_,fy(x_,zz)-.03,zz);kk=min(1,tear/.35);o.scale=(.8*kk,.8*kk,1.25*kk)
        bpy.context.view_layer.update();BM=s.root.matrix_world;TT=[L,R_][::-1] if math.cos(yaw)<0 else [L,R_]
        for (q,o,g_,h),T_ in zip(s.arm,TT):
            o.hide_render=T_ is None
            for x in g_.children_recursive:x.hide_render=T_ is None
            if T_ is None:continue
            W0,f,pl,cu=T_;W0=V(W0);fd=V(f).normalized();S_=BM@V((q*6.0,2.2,-5.6));d=W0-S_;ln=d.length;l1=max(6.6,ln/2*1.03);hh_=math.sqrt(max(0,l1*l1-ln*ln/4));pole=BM.to_3x3()@V((q*1.0,.35,-.5));dn_=d.normalized();pole=(pole-dn_*pole.dot(dn_)).normalized();E0_=S_+dn_*ln/2+pole*hh_*.9;P_=bez([S_,S_+(E0_-S_)*1.2,E0_+(E0_-(S_+W0)/2)*.3,W0-fd*3.0],24);P_=np.concatenate([P_,bez([P_[-1],W0-fd*1.8,W0+fd*.5],11)[1:]]);A,Bb=frames(P_,(0,-1,.01));u=np.linspace(0,1,34);r_=np.interp(u,[0,.3,.7,.9,1],[2.3,1.75,1.45,1.25,1.0]);c=np.linspace(0,2*np.pi,24,endpoint=False);setv(o,(P_[:,None]+A[:,None]*(r_[:,None]*np.cos(c))[...,None]+Bb[:,None]*(r_[:,None]*np.sin(c))[...,None]).reshape(-1,3));g_.location=W0;g_.rotation_euler=hrot(f,pl,q);fcurl(h,cu)
        return s
    def P(s,x):bpy.context.view_layer.update();return s.h.matrix_world@V(x)
    def mp(s):return s.P((0,-.72,s.Mz-.10))
# ---------------------------------------------------------------- pillow, bed, room
class Pillow:
    def __init__(s,k=1.0,c='#f4f2fb'):
        s.g=empty();n=30;u=np.linspace(-1,1,n);X,Y=np.meshgrid(u,u);h=((1-np.abs(X)**3.2)*(1-np.abs(Y)**3.2))**.55;w=1-.10*(1-np.abs(Y)**2)*0;px=X*(.36-.030*(1-Y**2)*np.abs(X)**3);py=Y*(.25-.030*(1-X**2)*np.abs(Y)**3);wr=.010*np.sin(X*9+Y*4)*h;m=pbr('pillw',c,.8,Sheen_Weight=.35);st=pbr('pills','#5a86e0',.8,Sheen_Weight=.35);s.O=[]
        for q in(-1,1):o=meshobj(np.stack([px,q*(h*.105+wr),py],2).reshape(-1,3),gridfaces(n,n,closed=False,cap=False),m,s.g,name='pil');o.data.materials.append(st);o.data.polygons.foreach_set('material_index',[1 if (p%(n-1))%7==3 else 0 for p in range((n-1)*(n-1))]);s.O.append(o)
        s.g.scale=(k,)*3
    def __call__(s,pos,d=(0,0,1),flat=(0,1,0),k=None):
        """d = long side, flat = the way its face looks"""
        X=V(d).normalized();Y=V(flat);Y=(Y-X*Y.dot(X)).normalized();Z=X.cross(Y);s.g.location=pos;s.g.rotation_euler=MX((X,Y,Z)).transposed().to_euler()
        if k:s.g.scale=(k,)*3
def bedroom(mood='night',lampon=1,win=1,warm=1):
    """bed in the middle, head end at the back wall, a big round window above it. S.lamp(k)"""
    S=type('S',(),{})();sky12(mood);grade(hd=0,bloom=.13,ev=1.12,sat=1.05,warm=.8);wl=plaster('#4a6a9a');dk=plankmat('#7a4c2e','#3e2414',w=.30,axis=2);B=1.55;wz,wr=2.62,.80
    n=64;a=np.linspace(0,2*np.pi,n,endpoint=False);sq=np.stack([np.cos(a),np.sin(a)],1);out=sq/np.max(np.abs(sq),axis=1)[:,None]*np.array((3.2,2.7));v=np.concatenate([np.stack([sq[:,0]*wr,np.full(n,B),wz+sq[:,1]*wr],1),np.stack([out[:,0],np.full(n,B),wz+np.clip(out[:,1],-2.7,2.7)*1.0],1),np.stack([sq[:,0]*wr,np.full(n,B+.25),wz+sq[:,1]*wr],1)]);meshobj(v,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[(j,2*n+j,2*n+(j+1)%n,(j+1)%n) for j in range(n)],wl,None,smooth=False);torus(wr+.03,.065,(0,B-.03,wz),dk,None,rot=(pi/2,0,0),n=64,k=12);box((.05,.05,wr*2),(0,B+.05,wz),dk,None,bev=.01);box((wr*2,.05,.05),(0,B+.05,wz),dk,None,bev=.01)
    box((6.4,.06,.9),(0,B-.05,.45),plankmat('#7a5030','#46281a',w=.28,axis=0),None,bev=.01);box((6.4,.10,.07),(0,B-.08,.92),dk,None,bev=.02);box((6.4,8,.08),(0,B-4,-.04),plankmat('#8a5834','#4a2a18',w=.24,axis=0,gl=1),None,bev=0)
    fr=plankmat('#9a6238','#54301a',w=.4,axis=2,gl=1);box((1.62,.12,1.10),(0,B-.14,.62),fr,None,bev=.05,seg=4);box((1.50,2.2,.34),(0,.42,.30),fr,None,bev=.05);box((1.36,2.1,.24),(0,.42,.52),cloth8('#f0ece4','cotton'),None,bev=.09,seg=5);[ball(.07,(q*.78,B-.14,1.20),fr,None,seg=16) for q in(-1,1)]
    nx,ny=60,70;u=np.linspace(-1,1,nx);w_=np.linspace(0,1,ny);X,Y=np.meshgrid(u,w_);q=fbm(ny,5,7,0,5)[:,:nx]-.5;S.qx=X;S.qy=Y;S.qn=q;S.qu=uvloft(np.zeros((4,8,3))+np.random.rand(4,8,3)*.001,cloth8('#3f62b8','cotton'),None) if 0 else meshobj(np.zeros((nx*ny,3)),gridfaces(ny,nx,closed=False,cap=False),quiltmat(),None);S.qu.data.uv_layers.new(name='UVMap')
    def quilt(t=0,hip=(0,.98),kn=.18,flat=0):
        """blanket over the legs; hip = where he sits"""
        z=.66+.10*np.exp(-(X/.40)**4)*np.clip(1.15-Y*1.1,0,1)*(1-flat)+kn*np.exp(-((np.abs(X)-.17)/.13)**2)*np.exp(-((Y-.42)/.20)**2)*(1-flat)+q*.05+.010*np.sin(t*1.3+Y*5);x=X*.74;ov=np.clip((np.abs(X)-.90)/.10,0,1);z=np.where(np.abs(X)>.90,.64-ov*.40+q*.03,z);x=np.sign(X)*np.minimum(np.abs(X)*.80,.735)+np.sign(X)*ov*.02;y=hip[1]-.02-1.62*Y;z=np.where(Y>.97,.42,z);setv(S.qu,np.stack([x,y,z],2).reshape(-1,3))
    S.quilt=quilt;quilt();box((.52,.46,.60),(1.12,1.18,.30),fr,None,bev=.03);cyl(.07,.09,.06,(1.12,1.14,.60),pbr('lmpb','#c88a4a',.4),None,seg=20);cyl(.018,.018,.22,(1.12,1.14,.66),GD(),None,seg=10);S.sh=nov(cyl(.19,.12,.22,(1.12,1.14,.84),pbr('shade','#ffdca0',.8,Emission_Color='#ffb850',Emission_Strength=2.4).copy(),None,seg=28,bev=.01));S.l=light('POINT',(1.10,1.02,1.02),30,'#ffb45a',.12);S.l2=light('AREA',(1.7,-1.6,2.2),46,'#ffc888',1.2,look=(0,.7,1.1));S.mn=light('AREA',(-1.9,-1.9,2.7),24,'#8ab0ff',1.4,look=(0,.8,1.0));S.wl=light('AREA',(0,B+.5,3.0),40,'#a8c4ff',1.2,look=(0,-.6,.6))
    def lamp(k):S.l.data.energy=30*k;S.l2.data.energy=46*k;S.sh.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.4*k+.02;S.mn.data.energy=24+30*(1-k)
    S.lamp=lamp;S.B=B;S.wz=wz;S.wr=wr;lamp(lampon);return S
def quiltmat():
    k=('QLT',)
    if k in MATS:return MATS[k]
    m=pbr('quilt','#3f62b8',.85,Sheen_Weight=.35).copy();N=m.node_tree.nodes;L=m.node_tree.links;I=N['Principled BSDF'].inputs;M=NM(N,L);g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],s.inputs[0]);p=.235;a=M('FLOOR',M('DIVIDE',M('ADD',s.outputs[0],5.0),p));b=M('FLOOR',M('DIVIDE',M('ADD',s.outputs[1],5.0),p));c=N.new('ShaderNodeCombineXYZ');L.new(a,c.inputs[0]);L.new(b,c.inputs[1]);w=N.new('ShaderNodeTexWhiteNoise');w.noise_dimensions='2D';L.new(c.outputs[0],w.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');cr.color_ramp.interpolation='CONSTANT';L.new(w.outputs['Value'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].color=(*lin('#3f62b8'),1);e[1].position=.80;e[1].color=(*lin('#f0e4cc'),1)
    for p_,c_ in((.22,'#d8574a'),(.42,'#f0b84a'),(.60,'#4a9a8a')):x=e.new(p_);x.color=(*lin(c_),1)
    L.new(cr.outputs[0],I['Base Color']);fx_=M('ABSOLUTE',M('SUBTRACT',M('FRACT',M('DIVIDE',M('ADD',s.outputs[0],5.0),p)),.5));fy=M('ABSOLUTE',M('SUBTRACT',M('FRACT',M('DIVIDE',M('ADD',s.outputs[1],5.0),p)),.5));h=M('SUBTRACT',1.0,M('POWER',M('MULTIPLY',M('MAXIMUM',fx_,fy),2.0),6.0));bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=.03;L.new(h,bp.inputs['Height']);L.new(bp.outputs[0],I['Normal']);MATS[k]=m;return m
class Goat:
    """a small white goat that does not care"""
    def __init__(s,k=1.0,par=None):
        g=s.g=empty(par);g.scale=(k,)*3;w=pbr('goatw','#f0e8da',.9);dk=pbr('goatd','#4a3a34',.6);hn=pbr('horn','#b89a6a',.5);F=('#d8ccb8','#fffaf0');o=ball(.20,(0,0,.46),w,g,seg=30,scale=(.85,1.45,.95));f=furball(o,*F,9000,.07,seed=1,par=g,flow=(0,.4,-1));f.location=o.location
        for x in(-1,1):
            for y in(-1,1):cyl(.040,.030,.34,(x*.10,y*.18,.03),w,g,seg=12);cyl(.034,.038,.05,(x*.10,y*.18,.0),dk,g,seg=12)
        h=s.h=empty(g,(0,-.27,.66));n=ball(.085,(0,.05,-.08),w,h,seg=20,scale=(.9,1,1.8));o=ball(.105,(0,-.06,.02),w,h,seg=26,scale=(.82,1.35,.95));f=furball(o,*F,3000,.028,seed=2,par=h,flow=(0,1,.2));f.location=o.location;s.j=empty(h,(0,-.10,-.045));ball(.060,(0,-.05,0),w,s.j,seg=18,scale=(.9,1.35,.55));tube([(0,-.08,-.02),(0,-.085,-.09),(0,-.07,-.16)],[.028,.022,.003],8,w,s.j);ball(.026,(0,-.195,.035),pbr('gnose','#d88a8a',.5),h,seg=14,scale=(1.3,.6,.7))
        for q in(-1,1):tube(crom([(q*.035,-.01,.10),(q*.05,.03,.19),(q*.075,.11,.25)],12),np.linspace(.024,.004,12),10,hn,h);e=ball(.045,(q*.115,.02,.045),w,h,seg=14,scale=(1.7,.5,.65));e.rotation_euler=(0,q*.35,0);ball(.021,(q*.072,-.115,.055),pbr('geye','#e8c040',.1,Coat_Weight=1),h,seg=14);box((.020,.008,.008),(q*.084,-.131,.055),pbr('gpup','#0a0808',.2),h,bev=.002)
        t=ball(.05,(0,.30,.58),w,g,seg=14,scale=(.7,1,1.2))
    def __call__(s,pos,yaw=0,t=0,chew=1,hy=0,hz=0):s.g.location=V(pos)+V((0,0,hz));s.g.rotation_euler=(0,0,yaw);s.h.rotation_euler=(.05*math.sin(t*2),0,hy);s.j.location=(.016*math.sin(t*13)*chew,-.10,-.045-.010*abs(math.cos(t*13))*chew)
def curve3(a,b,c,d,u):return V(tuple(bez([a,b,c,d],2+0)[0])) if u<=0 else V(tuple(((1-u)**3*np.array(a,float)+3*u*(1-u)**2*np.array(b,float)+3*u*u*(1-u)*np.array(c,float)+u**3*np.array(d,float))))
