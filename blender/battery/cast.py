def bolt(b,y,T,c='#ffd23f',s=1,z=.36):
    P=[(.02,.15),(-.10,-.02),(-.02,-.02),(-.05,-.16),(.10,.03),(.015,.03),(.07,.15)];n=len(P);v=[(x*s,y-.004,z+q*s) for x,q in P]+[(x*s,y+.01,z+q*s) for x,q in P];meshobj(v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)][::1],mat(c,.45),b,smooth=False)
def kid(pj=0,**k):
    p=Person('kid',**{**dict(skin='#f2b58c',hair='#4a2c1a',top='#ff8420',cuff='#e06a10',pants='#2f4a8a',shoe='#f4f2ee',s=.70,head=1.24,style='kid',freck=1,short=not pj),**(dict(top='#8fd4f0',cuff='#ffffff',pants='#8fd4f0',shoe='#f2b58c') if pj else {}),**k})
    if pj:
        for i,(x,z) in enumerate([(-.17,.42),(.15,.46),(-.02,.26),(-.19,.14),(.18,.17)]):box((.075,.01,.075),(x,-p.td/2-.001,z),D('#ffd23f'),p.bod,bev=0,rot=(0,pi/4,0))
    else:bolt(p.bod,-p.td/2,p.tor)
    return p
def mum(cas=0,**k):
    p=Person('mum',**{**dict(skin='#f2b58c',hair='#4a2c1a',top='#2fb5a0',cuff='#23917f',pants='#2fb5a0',shoe='#ffffff',s=1.0,style='pony',lash=1),**k});b,y=p.bod,-p.td/2
    meshobj([(-.11,y-.004,.60),(.11,y-.004,.60),(0,y-.004,.44)],[(0,2,1)],p.sk,b,smooth=False);w=D('#ffffff')
    if cas:return p
    box((.15,.02,.115),(.165,y-.004,.40),w,b,bev=.01);box((.05,.024,.10),(.165,y-.007,.40),D('#ff4d5a'),b,bev=0);box((.09,.025,.045),(.165,y-.008,.40),D('#ff4d5a'),b,bev=0);box((.16,.02,.14),(-.165,y-.002,.17),D('#23917f'),b,bev=.01);return p
def mayor(**k):
    p=Person('mayor',**{**dict(skin='#e8a274',hair='#e8e4ea',top='#5a3fb0',cuff='#ffd23f',pants='#3a2c70',shoe='#22202c',wid=1.16,style='side',short=False,brow='#d8d4dc',mz=-.112),**k});b,y=p.bod,-p.td/2
    box((.18,.02,.44),(0,y-.002,.38),D('#ffffff'),b,bev=.01);box((.07,.03,.34),(0,y-.008,.38),D('#ff4d5a'),b,bev=.02);g=mat('#ffc82a',.3,metal=.7)
    for q in(-1,1):tube([(q*.24,y-.02,.60),(q*.17,y-.035,.42),(0,y-.05,.27)],.022,10,g,b)
    cyl(.085,.085,.03,(0,y-.06,.22),g,b,rot=(pi/2,0,0));h=D('#2c2450',.4);box((.70,.66,.045),(0,0,p.H/2+.075),h,p.hc,bev=.02);box((.47,.44,.36),(0,0,p.H/2+.27),h,p.hc,bev=.05);box((.485,.455,.08),(0,0,p.H/2+.135),D('#ffd23f'),p.hc,bev=.02)
    for q in(-1,1):box((.135,.05,.055),(q*.062,-p.D/2-.022,-.066),D('#e8e4ea'),p.hc,bev=.025,rot=(0,q*.22,0))
    return p
def glasses(p,c='#2a2230',r=.062):
    m=D(c,.4)
    for q in(-1,1):torus(r,.009,(q*.094,-p.D/2-.016,.004),m,p.hc,rot=(pi/2,0,0),n=28,k=6)
    box((.06,.012,.014),(0,-p.D/2-.016,.012),m,p.hc,bev=0)
def teacher(**k):
    p=Person('teacher',**{**dict(skin='#8a5534',hair='#2a1c1c',top='#ff5a78',cuff='#ffffff',pants='#7a4ad0',skirt=.34,sock='#fff4dc',shoe='#4a2a50',style='bun',lash=1,short=False),**k});glasses(p,'#ffd23f');box((.10,.03,.08),(-.05,-p.td/2-.005,.57),D('#ffffff'),p.bod,bev=.02,rot=(0,.5,0));box((.10,.03,.08),(.05,-p.td/2-.005,.57),D('#ffffff'),p.bod,bev=.02,rot=(0,-.5,0));return p
def finch(**k):
    p=Person('finch',**{**dict(skin='#f0b89a',hair='#f4f2f6',top='#a8683a',cuff='#7a4a28',pants='#6a6a7a',shoe='#4a3428',style='bald',short=False,mz=-.075,brow='#f4f2f6',bw=.011),**k});m=D('#f4f2f6',.7);o=[box((.40,.09,.17),(0,-p.D/2-.01,-.175),m,bev=.04),box((.28,.09,.14),(0,-p.D/2-.02,-.27),m,bev=.05),box((.17,.08,.10),(0,-p.D/2-.02,-.35),m,bev=.04)]
    for x in o:x.parent=p.hc
    for z in(.44,.30,.16):ball(.022,(0,-p.td/2-.012,z),D('#ffd23f'),p.bod,seg=10)
    return p
FOLK=[dict(skin='#8a5534',hair='#241a1c',top='#ffd23f',pants='#4a5ad0',style='curly',shoe='#ffffff'),dict(skin='#f8c8a0',hair='#ffc04a',top='#ff5a78',pants='#ffffff',style='long',shoe='#ff5a78',lash=1),dict(skin='#d89060',hair='#241a1c',top='#3a9af0',pants='#2a3050',style='spike',shoe='#ff6a3a'),dict(skin='#f2b58c',hair='#e0602a',top='#7ad04a',pants='#6a4a3a',style='side',shoe='#3a2a2a'),dict(skin='#6a3e28',hair='#1c1418',top='#b06af0',pants='#ffd23f',style='pigs',shoe='#ffffff',lash=1),dict(skin='#f8c8a0',hair='#8a5a3a',top='#ffffff',pants='#3a9a8a',style='bun',shoe='#ff8a3a',lash=1)]
def folk(i,**k):return Person('folk%d'%i,**{**FOLK[i%6],**k})
def cat(c='#ff9a3a',c2='#fff0dc',s=1.0):
    g=empty();g.scale=(s,s,s);m=P(c,r=.6);w=P(c2,r=.6);b=box((.34,.62,.30),(0,0,.36),m,g,bev=.08,seg=4);h=empty(g,(0,-.34,.60));box((.42,.36,.36),(0,0,0),m,h,bev=.08,seg=4)
    for q in(-1,1):
        box((.12,.08,.14),(q*.13,.02,.20),m,h,bev=.03,rot=(0,q*.35,0));box((.06,.03,.07),(q*.13,-.025,.195),D('#ff9cb0'),h,bev=.01,rot=(0,q*.35,0))
        for y in(-.21,.21):box((.12,.13,.26),(q*.10,y,.13),m,g,bev=.04)
    box((.20,.05,.13),(0,-.185,-.085),w,h,bev=.03);box((.05,.03,.035),(0,-.215,-.045),D('#ff6a80'),h,bev=.01)
    for i in range(3):box((.36,.09,.02),(0,.05+i*.17,.508),D('#e07420'),g,bev=.0)
    E=[Flat(12,mat('#1d1412',.5),h,-.186,True) for _ in(0,1)];T=[box((.09,.09,.24),(0,.33,.46),m,g,bev=.03,rot=(-.5,0,0)),box((.08,.08,.22),(0,.42,.64),m,g,bev=.03,rot=(-.1,0,0))]
    def eyes(k):   # 0 shut, 1 tired
        u=np.linspace(-1,1,12)
        for q,e in zip((-1,1),E):e.line(np.stack([q*.10+u*.038,.02-(1-u*u)*.018*(1-2*k)],1),.0075)
    eyes(0);return dict(g=g,h=h,eyes=eyes,tail=T)
