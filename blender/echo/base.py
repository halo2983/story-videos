from town import *
import json,soundfile as sf
exec(open('cast.py').read())
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];WD=T['words'];FPS=24
_a,_sr=sf.read('voice.wav');_h=_sr//FPS;ENV=np.array([np.sqrt((_a[i:i+_h]**2).mean()) for i in range(0,len(_a),_h)]);ENV=np.minimum(1.1,(ENV/np.percentile(ENV[ENV>.01],80)))
class _G:i=0
G=_G()
def dur():return F[G.i+1]-F[G.i] if G.i<len(F)-1 else 2.0
def w(s,e=1,c=0):
    q=[x for x in WD if F[G.i]-.02<=x[1]<F[G.i+1] and x[0].lower().startswith(s)];return q[c][e]-F[G.i]
def speak(p,who):
    ws=[x for x in WD if x[4]==who]
    def f(t):
        t+=F[G.i];x=next((x for x in ws if x[1]-.02<=t<=x[2]+.02),None)
        if not x:return (0,)
        n=x[0].lower().strip('.,!?');u=min(.999,max(0,(t-x[1])/(x[2]-x[1]+1e-6)));ch=n[int(u*len(n))] if n else 'a';e=ENV[min(len(ENV)-1,int(t*FPS))];return ({'a':1,'e':.7,'i':.6,'o':.9,'u':.6,'w':.35,'m':0,'b':0,'p':0,'f':.15,'v':.15,'l':.5,'t':.3,'s':.25,'n':.3}.get(ch,.45)*(.3+.9*e),)
    p.vis=f;return p
class Act:
    def __init__(s,p,**b):s.p=p;s.k=BKeys({**BASE,'eyes':'dot',**b});s.f=None;s.bat=None
    def K(s,t,*n,**kw):
        d={}
        for q in n:
            if q in POSE:d.update({**{k:BASE[k] for k in ARM},**POSE[q]})
            else:d.update(FACE[q])
        d.update(kw);s.k.at(t,**d);return s
    def B(s,v,k=1.0,dz=.30,at=None,**kw):s.bat=(Battery(k),v if callable(v) else (lambda t,v=v:v),dz,at,kw);return s
    def go(s,f=None):s.f=f;s.o=s.k.run(dur()+.4);return s
    def __call__(s,t):
        i=max(0,min(len(s.o)-1,int(round(t*FPS))));q=dict(s.o[i])
        if s.f:q.update(s.f(t,q) or {})
        s.p.apply(q,t);s.q=q;return q
def ss(x):x=min(1,max(0,x));return x*x*(3-2*x)
def lerp(a,b,u):return tuple(p+(q-p)*u for p,q in zip(a,b))
def cnt(a,b,t0,t1,ease=1):return lambda t:a+(b-a)*(ss((t-t0)/(t1-t0)) if ease else min(1,max(0,(t-t0)/(t1-t0))))
def keepin(cam,p,k,m=.035):
    """slide a battery so that all of it stays inside the picture"""
    M=cam.matrix_world;q=M.inverted()@V(p);d=-q.z;hh=d*16/cam.data.lens;hw=hh*9/16;a=.37*k;b=.18*k;q.x=min(max(q.x,-hw*(1-2*m)+a),hw*(1-2*m)-a-.03*k) if hw>a else 0;q.y=min(q.y,hh*.90-b);return M@q
def show(cam,acts,shots,extra=None):
    """shots: camera keys (p0,q0,p1,q1) eased over the shot, or a function"""
    def f(t,u):
        for a in acts:a(t)
        bpy.context.view_layer.update()
        if extra:extra(t,u)
        r=shots(t,u) if callable(shots) else (lerp(shots[0],shots[2],ss(u)*.6+u*.4),lerp(shots[1],shots[3],ss(u)*.6+u*.4));aim(cam,*r);bpy.context.view_layer.update()
        for a in acts:
            if a.bat:
                b,v,dz,at,kw=a.bat;k={x:(y(t) if callable(y) else y) for x,y in kw.items()};fr=k.pop('free',0);p=V(at(t)) if at else a.p.top()+V((0,0,dz*b.k));p=p if fr else keepin(cam,p,b.k);b(p,v(t),cam.location,t,**k)
        return
    return f
def hearts(n=9,c='#ff4d6a',s_=.085,seed=1):
    r=random.Random(seed);H=[(heart_mesh(c,s_*(.7+.6*r.random())),r.uniform(-1,1),r.random(),r.uniform(.6,1.2)) for _ in range(n)]
    def f(t,pos,cam,on=True,sp=.6,rise=1.1,rate=.8):
        for g,x,p,v in H:
            u=(t*rate*v+p)%1.0;h=not on or t*rate*v+p<1 and p>.5 and t<.15
            for o in g.children:o.hide_render=h
            if h:continue
            g.location=V(pos)+V(((.45*(1 if x>0 else -1)+.55*x)*sp+.05*math.sin(u*9+x*5),-.10*abs(x),u*rise));d=cam.location-g.location;z=min(1,u*6)*(1-max(0,u-.7)/.3)+.001;g.scale=(z,z,z);g.rotation_euler=(-math.atan2(d.z,math.hypot(d.x,d.y)),.2*math.sin(u*6+x*9),math.atan2(d.x,-d.y))
    return f
def plate(s,loc,size,c,m='#fff8e6',w=1.4,h=.5,par=None,tilt=0,hand=0):
    g=empty(par,loc);g.rotation_euler=(0,tilt,0);box((w,.03,h),(0,0,0),D(m,.7),g,bev=.01);L=s.split('\n')
    for i,x in enumerate(L):text(x,size,(0,-.022,(len(L)-1)/2*size*1.12-i*size*1.12),D(c,.6),g,ext=.001)
    return g
def lamp_l(p,e=40,c='#ffc070',r=.15):return light('POINT',p,e,c,r)
def inday(k=1.0):
    world('#cfe4ff','#ffffff',.55*k);light('AREA',(-1.8,-3.6,3.6),190*k,'#fff2dc',2.2,look=(0,.6,1));light('AREA',(2.8,-2.2,2.6),70*k,'#dce8ff',2.0,look=(0,.8,.9))
def innight(k=1.0,lamp=(1.9,1.9,1.35),le=48,moon=(-2.2,-2.4,3.0),me=150):
    world('#3a4cb0','#7a86d8',.62*k);light('AREA',moon,me*k,'#aebcff',1.6,look=(.3,.6,.7));light('AREA',(2.6,-2.6,2.0),34*k,'#c0a8ff',2.0,look=(0,.6,.7))
    if lamp:lamp_l(lamp,le,'#ffb35a',.12)
SHOTS={}
def shot(n):
    def d(f):SHOTS[n]=f;return f
    return d
