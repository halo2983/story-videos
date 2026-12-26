from char import *
rnd=random.Random(5)
def world(top,hor,st=1,stars=0,low=None):
    W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;N=W.node_tree.nodes;L=W.node_tree.links;b=N['Background'];b.inputs[1].default_value=st
    tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],s.inputs[0]);cr=N.new('ShaderNodeValToRGB');L.new(s.outputs['Z'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=0;e[0].color=(*lin(hor),1);e[1].position=.55;e[1].color=(*lin(top),1);x=e.new(.16);h,t=lin(hor),lin(top);x.color=(*[(p*.55+q*.45) for p,q in zip(h,t)],1);out=cr.outputs[0]
    if stars:
        v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=60;L.new(tc.outputs['Generated'],v.inputs['Vector']);m=N.new('ShaderNodeMapRange');m.inputs['From Min'].default_value=.0;m.inputs['From Max'].default_value=.055;m.inputs['To Min'].default_value=stars;m.inputs['To Max'].default_value=0;L.new(v.outputs['Distance'],m.inputs['Value'])
        lp=N.new('ShaderNodeLightPath');mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(m.outputs[0],mu.inputs[0]);L.new(lp.outputs['Is Camera Ray'],mu.inputs[1])
        ad=N.new('ShaderNodeMixRGB');ad.blend_type='ADD';ad.inputs[0].default_value=1;L.new(out,ad.inputs[1]);L.new(mu.outputs[0],ad.inputs[2]);out=ad.outputs[0]
    L.new(out,b.inputs[0]);return W
def light(kind,loc,e,c='#ffffff',size=1,rot=None,look=None,spot=None):
    l=bpy.data.lights.new('l',kind);l.energy=e;l.color=lin(c);o=link(bpy.data.objects.new('l',l));o.location=loc
    if kind=='AREA':l.size=size
    elif kind=='SUN':l.angle=size
    else:l.shadow_soft_size=size
    if spot:l.spot_size=spot;l.spot_blend=.6
    if look is not None:o.rotation_euler=(V(look)-V(loc)).to_track_quat('-Z','Y').to_euler()
    if rot:o.rotation_euler=rot
    return o
def cobble(c1='#6a6478',c2='#8c8496',sc_=2.6):
    m=bpy.data.materials.new('cob');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1.35,1);L.new(tc.outputs['Object'],mp.inputs[0])
    v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=sc_;v.inputs['Randomness'].default_value=.55;L.new(mp.outputs[0],v.inputs['Vector']);w=N.new('ShaderNodeTexVoronoi');w.inputs['Scale'].default_value=sc_;w.inputs['Randomness'].default_value=.55;L.new(mp.outputs[0],w.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.0;r.color_ramp.elements[1].position=.16;r.color_ramp.interpolation='EASE';L.new(v.outputs[0],r.inputs[0]);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.9;bp.inputs['Distance'].default_value=.05;L.new(r.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    sx=N.new('ShaderNodeSeparateXYZ');L.new(w.outputs['Color'],sx.inputs[0]);mx=N.new('ShaderNodeMixRGB');mx.inputs[1].default_value=(*lin(c1),1);mx.inputs[2].default_value=(*lin(c2),1);L.new(sx.outputs[0],mx.inputs[0]);m2=N.new('ShaderNodeMixRGB');m2.inputs[1].default_value=(*[x*.25 for x in lin(c1)],1);L.new(r.outputs[0],m2.inputs[0]);L.new(mx.outputs[0],m2.inputs[2]);L.new(m2.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55;return m
def plank(c='#8a5a3a',s=(1,8,1),r=.6):
    m=bpy.data.materials.new('wood');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=s;L.new(tc.outputs['Object'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=4;n.inputs['Detail'].default_value=4;n.inputs['Distortion'].default_value=1;L.new(mp.outputs[0],n.inputs['Vector']);cr=N.new('ShaderNodeValToRGB');L.new(n.outputs[0],cr.inputs[0]);k=lin(c);cr.color_ramp.elements[0].position=.32;cr.color_ramp.elements[0].color=(*[x*.55 for x in k],1);cr.color_ramp.elements[1].position=.66;cr.color_ramp.elements[1].color=(*[min(1,x*1.2) for x in k],1);L.new(cr.outputs[0],b.inputs['Base Color']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.25;bp.inputs['Distance'].default_value=.01;L.new(n.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=r;return m
def join(objs,name='j',parent=None):
    """bake several objects into one mesh with several materials"""
    bpy.context.view_layer.update();bm=bmesh.new();ms=[];dg=bpy.context.evaluated_depsgraph_get()
    for o in objs:
        t=bpy.data.meshes.new_from_object(o.evaluated_get(dg));t.transform(o.matrix_world);mp=[]
        for m in t.materials:
            if m not in ms:ms.append(m)
            mp.append(ms.index(m))
        n0=len(bm.faces);bm.from_mesh(t);bm.faces.ensure_lookup_table()
        for f in bm.faces[n0:]:f.material_index=mp[f.material_index] if mp else 0
        bpy.data.meshes.remove(t)
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free()
    for m in ms:me.materials.append(m)
    for o in objs:bpy.data.objects.remove(o)
    return link(bpy.data.objects.new(name,me),parent)
def house(w=2.6,d=2.4,h=2.7,c='#e8b070',rf='#a8483a',seed=0,lit=(1,1,1),door='#4a7a8a',win='#ffc45a',we=5):
    r=random.Random(seed);O=[];wl=mat(c,.85,bump=.25,bs=9,var=.10);bm=mat('#5a3a2c',.7,bump=.3,bs=20);tr=mat('#f0e2c8',.7);st=mat('#77707c',.9,bump=.5,bs=8,var=.15)
    b=box((w,d,h),(0,0,h/2),wl,bev=.05);v=b.data.vertices
    for q in v:
        k=q.co.z/h+.5;q.co.x*=1+.10*k;q.co.y*=1+.06*k
    O.append(b);O.append(box((w*1.04,d*1.04,.34),(0,0,.17),st,bev=.06))
    H=h+w*.62;ov=.22
    # gable
    g=meshobj([(-w*.55,-d*.53,h-.01),(w*.55,-d*.53,h-.01),(0,-d*.53,H-.10),(-w*.55,d*.53,h-.01),(w*.55,d*.53,h-.01),(0,d*.53,H-.10)],[(0,1,2),(4,3,5)],wl,smooth=False);O.append(g)
    sl=math.atan2(H-h,w*.55);L=math.hypot(H-h,w*.55)+ov;rm=[mat(tuple(min(1,x*k) for x in lin(rf)),.6,bump=.2,bs=14) for k in(.75,1,1.25)]
    for s in(-1,1):
        nr=7;nc=int((d+.4)/.30);O.append(box((L,d+.42,.06),(s*(w*.55+ov*math.cos(sl))/2*1.0,0,(H+h-ov*math.sin(sl))/2),bm,rot=(0,s*sl,0),bev=.02))
        for i in range(nr):
            for j in range(nc):
                u=(i+.5)/nr*L;x=s*u*math.cos(sl);z=H-u*math.sin(sl)+.055;y=-(d+.36)/2+(j+.5+(.5 if i%2 else 0)*.9)*(d+.36)/nc
                if y>(d+.40)/2:continue
                O.append(box((L/nr*1.28,(d+.36)/nc*.95,.055),(x,y+r.uniform(-.01,.01),z),rm[r.randrange(3)],rot=(r.uniform(-.03,.03),s*(sl-.10),0),bev=.024,seg=2))
    O.append(cyl(.075,.075,d+.5,(0,(d+.5)/2,H+.05),rm[0],rot=(pi/2,0,0),seg=14))
    # timber
    fy=-d*.5-.045
    for x in(-w*.5,w*.5):O.append(box((.15,.10,h*.98),(x*1.03,fy,h/2),bm,bev=.025,rot=(0,(.045 if x>0 else -.045),0)))
    O.append(box((w*1.08,.10,.15),(0,fy-.03,h*.97),bm,bev=.025));O.append(box((w*1.04,.10,.12),(0,fy,h*.52),bm,bev=.025))
    for s in(-1,1):O.append(box((.10,.08,w*.55),(s*w*.24,fy-.04,h+w*.20),bm,bev=.02,rot=(0,-s*.62,0)))
    # windows
    def window(x,z,ww,hh,on):
        O.append(box((ww+.16,.12,hh+.16),(x,fy-.02,z),tr,bev=.03));O.append(box((ww,.05,hh),(x,fy-.075,z),mat(win if on else '#2a3a5a',.3,em=we if on else 0,coat=.5),bev=.01));O.append(box((.045,.05,hh),(x,fy-.105,z),tr,bev=.01));O.append(box((ww,.05,.045),(x,fy-.105,z),tr,bev=.01))
        O.append(box((ww+.26,.20,.07),(x,fy-.09,z-hh/2-.10),bm,bev=.02))
        for i in range(5):O.append(ball(.055,(x-ww/2+ww*i/4,fy-.15,z-hh/2-.02),mat(['#e8485a','#ffd24a','#f07ab0'][(i+seed)%3],.6),seg=10))
    window(-w*.27,h*.74,.46,.56,lit[0]);window(w*.27,h*.74,.46,.56,lit[1]);window(0,h+w*.24,.34,.38,lit[2]);window(w*.24,h*.27,.52,.56,lit[1])
    dx=-w*.22;O.append(box((.80,.14,1.36),(dx,fy,.70),tr,bev=.05));dm=mat(door,.55,bump=.2,bs=6);O.append(box((.64,.12,1.24),(dx,fy-.05,.66),dm,bev=.04))
    for i in range(3):O.append(box((.17,.03,1.10),(dx-.2+i*.2,fy-.115,.66),dm,bev=.012))
    O.append(ball(.045,(dx+.22,fy-.15,.64),mat('#ffcf5a',.25,metal=1),seg=14));O.append(box((.95,.34,.12),(dx,fy-.15,.06),st,bev=.04))
    O.append(box((.42,.42,1.1),(w*.30,d*.15,H-.15),st,bev=.05));O.append(box((.52,.52,.12),(w*.30,d*.15,H+.42),st,bev=.03))
    return join(O,'house')
def dup(o,loc,rot=0,s=1):
    q=bpy.data.objects.new('dup',o.data);link(q);q.location=loc;q.rotation_euler=(0,0,rot);q.scale=(s,s,s) if not isinstance(s,tuple) else s;return q
def lamp(x,y,e=60,on=True,parent=None):
    m=mat('#22242e',.5,metal=.4);g=empty(parent,(x,y,0));O=[cyl(.13,.09,.16,(0,0,0),m,g),cyl(.045,.035,2.0,(0,0,.1),m,g),torus(.055,.022,(0,0,1.15),m,g),cyl(.05,.12,.10,(0,0,2.06),m,g),cyl(.115,.15,.30,(0,0,2.16),mat('#ffd890',.3,em=14 if on else .2),g,seg=8,bev=.01),cyl(.19,.03,.16,(0,0,2.46),m,g,seg=8),ball(.04,(0,0,2.66),m,g,seg=12)]
    for i in range(4):
        a=pi/4+i*pi/2;O.append(cyl(.012,.012,.32,(math.cos(a)*.135,math.sin(a)*.135,2.15),m,g,seg=8))
    if on:l=light('POINT',(0,0,2.30),e,'#ffb45a',.14);l.parent=g;g['l']=1;O[4].visible_shadow=False;O[4].visible_diffuse=False
    return g
def tree(x,y,s=1,c='#3f7a4a',seed=0):
    r=random.Random(seed);g=empty(None,(x,y,0));g.scale=(s,s,s);O=[tube(bez([(0,0,0),(.05,0,.5),(.0,0,1.2)],8),np.linspace(.16,.08,8),12,mat('#5a3a2a',.8,bump=.5,bs=12),g)]
    b=[]
    for i in range(16):
        a=r.uniform(0,6.3);q=r.uniform(0,.42);b.append(ball(r.uniform(.28,.42),(math.cos(a)*q,math.sin(a)*q,1.35+r.uniform(-.15,.65)),mat(c),g,seg=18))
    f=fuse(b,mat(c,.8,bump=.9,bs=14,var=.2),.06,3);bpy.context.view_layer.update();f.data.transform(g.matrix_world.inverted());f.parent=g;return g
def sign(n='100',loc=(0,0,0)):
    g=empty(None,loc);wd=plank('#9a6a42',(1.2,1,7));w2=plank('#6a4530',(8,8,1));O=[cyl(.07,.06,1.75,(-.55,.05,0),w2,g),cyl(.07,.06,1.75,(.55,.05,0),w2,g)]
    for i in range(4):O.append(box((1.62+.05*(i%2),.075,.245),(.01*(i%2),0,.80+i*.25),wd,g,bev=.025,rot=(0,(.012,-.01,.014,-.012)[i],0)))
    p=mat('#fff4dc',.7);text('POPULATION',.21,(0,-.05,1.47),p,g);g['num']=0;t=text(n,.56,(0,-.05,1.08),p,g);return g,t
def ground(m,s=40,z=0):return meshobj([(-s,-s,z),(s,-s,z),(s,s,z),(-s,s,z)],[(0,1,2,3)],m)
HC=[('#e8a860','#a8443a','#3f7a86'),('#d8787a','#4a5a8a','#e8c05a'),('#7ab0b8','#8a4a6a','#a84a3a'),('#e8d08a','#5a7a5a','#6a4a7a'),('#b890c8','#6a4a4a','#4a8a5a')]
_H={}
def hs(i,lit=(1,1,1),we=5):
    k=(i,lit,we)
    if k not in _H:
        c=HC[i];o=house(2.5+.3*(i%2),2.3,2.5+.35*((i*2)%3),c[0],c[1],i,lit,c[2],we=we);o.hide_render=True;_H[k]=o
    return _H[k]
def town(night=1,far=1,ring=6.2,gap=(-.42,.42),we=5):
    """a square with houses round it; open towards the camera (-y)"""
    ground(cobble('#59546e','#8a8296') if night else cobble('#a89a90','#d0c0ac'));r=random.Random(3);k=0
    for a in np.linspace(-1.95,1.95,8):
        x,y=math.sin(a)*ring,math.cos(a)*ring*.95+1.2
        d=dup(hs(k%5,[(1,1,1),(1,0,1),(0,1,1)][k%3] if night else (0,0,0),we),(x,y,0),-a,1);k+=1
    if far:
        for i in range(16):
            a=-1.7+i*3.4/15+r.uniform(-.05,.05);R=ring*1.75+r.uniform(0,1.8);dup(hs((i*3+1)%5,(1,0,1) if night else (0,0,0),we),(math.sin(a)*R,math.cos(a)*R+1.0,r.uniform(-.2,.3)),-a+r.uniform(-.2,.2),r.uniform(1.0,1.25))
    hill=mat('#25405a' if night else '#6aa85a',.95,bump=.4,bs=2)
    for x,y,s in[(-13,30,11),(6,34,14),(20,28,10)]:ball(s,(x,y,-s*.42),hill,scale=(1.25,1,.72),seg=48)
def moon(loc=(4.5,30,17),s=2.6,e=6):
    b=ball(s,loc,mat('#fff2d0',.9,em=e,bump=.2,bs=2),seg=48);b.visible_diffuse=False;b.visible_glossy=False
    return b
# ------------------------------------------------------------------ cast
def KID(**k):return Person('kid',**{**dict(top='#f2a31b',trim='#e08a12',pants='#35507f',shoe='#d8382f',hair='#5a3420',iris='#5a8a3a',skin='#f0a97f',head=1.13,over=[('#e8941a',.10,.36,.075,.055,.07,.006),('#fff4dc',.62,.86,.004,.003,.004,.012)]),**k})
def GRAN(**k):
    p=Person('gran',**{**dict(style='bun',hair='#eceaf2',brow='#d8d6e0',top='#b0568f',trim='#e8c8dc',pants='#5a4a78',skirt=.26,shoe='#6a3f55',iris='#5a7ab8',skin='#f2b697',hood=False,leg=.36,tor=.38,belly=.25,girth=1.08,cheek=.030,head=1.08),**k})
    m=mat('#c89a3a',.3,metal=.9)
    for q in(-1,1):torus(.074,.0055,(q*.080,-.232,.010),m,p.hd.g,rot=(pi/2,0,0),n=36,k=8)
    tube([(-.012,-.236,.018),(0,-.240,.024),(.012,-.236,.018)],.005,8,m,p.hd.g);return p
def MAYOR(**k):
    p=Person('mayor',**{**dict(style='side',hair='#3a2a26',top='#2c3a6c',trim='#22305a',pants='#2a3352',shoe='#1e1a20',iris='#7a5a3a',skin='#ee9f76',hood=False,leg=.46,tor=.52,arm=.48,belly=.55,girth=1.25,sh=.135,head=1.05,hs=(.196,.190,.225),jaw=.02,cheek=.03,nose=(.055,.21,.02),mz=-.124,over=[('#f4f0e8',.30,.93,.012,.050,.028,.004),('#d8303a',.34,.90,.016,.011,.024,.010)]),**k})
    ms=[lock((q*.004,-.225,-.088),(q*.07,-.235,-.066),(q*.130,-.150,-.044),.024,mat('#3a2a26'),.8) for q in(-1,1)];bpy.context.view_layer.update();f=fuse(ms,mat('#3a2a26',.6,bump=.2),.006,3);f.parent=p.hd.g;p.mus=f
    hm=mat('#1c1a24',.45,sheen=.4);h=empty(p.hd.g,(.0,.01,.165));h.rotation_euler=(-.08,.06,0);cyl(.205,.205,.016,(0,0,0),hm,h);cyl(.142,.158,.21,(0,0,.008),hm,h);cyl(.147,.148,.040,(0,0,.018),mat('#d8303a',.5),h);p.hat=h;return p
def BAKER(brother=0,**k):
    p=Person('bro' if brother else 'baker',**{**dict(style='short' if brother else 'bald',hair='#b85a2a',top='#f4efe4' if not brother else '#7aa8c8',trim='#e8e0d0' if not brother else '#5a88a8',pants='#5a6a7a',shoe='#4a3a30',iris='#3a7a9a',skin='#f0a888',hood=False,leg=.36,tor=.46,arm=.42,belly=.45,girth=1.25,head=1.05,hs=(.21,.195,.205),jaw=.05,cheek=.035,nose=(.060,.22,.01),mz=-.120),**k})
    ms=[lock((q*.004,-.235,-.082),(q*.07,-.235,-.085),(q*.105,-.170,-.125),.026,mat('#b85a2a'),.8) for q in(-1,1)];bpy.context.view_layer.update();f=fuse(ms,mat('#b85a2a',.6,bump=.2),.006,3);f.parent=p.hd.g
    if not brother:
        m=mat('#fffaf0',.85);b=[ball(.10,(math.cos(a)*.09,math.sin(a)*.09,.30),m,p.hd.g,seg=20) for a in np.linspace(0,2*pi,7)[:-1]]+[ball(.12,(0,0,.33),m,p.hd.g,seg=20)];bpy.context.view_layer.update();M0=p.hd.g.matrix_world.inverted();f=fuse(b,m,.014,5);f.data.transform(M0);f.parent=p.hd.g;cyl(.150,.150,.13,(0,0,.145),m,p.hd.g)
    return p
def MUM(**k):return Person('mum',**{**dict(style='bob',hair='#a8432a',top='#3f9a8a',trim='#2f7a6e',pants='#5a4a5a',shoe='#c8a05a',iris='#4a7ab0',skin='#f0a97f',hood=False,leg=.48,tor=.44,arm=.45,head=1.03,lashw=.009),**k})
FOLK=[dict(style='afro',hair='#2a1c18',top='#e8604a',trim='#c84a38',pants='#3a4a6a',skin='#8a5236',shoe='#f0ece4',iris='#5a3a20',leg=.44,tor=.44,hood=False),
 dict(style='bob',hair='#e8c05a',top='#6a5ac0',trim='#5444a8',pants='#e8e0d0',skin='#f4b896',shoe='#a86ad8',iris='#4a9a6a',leg=.46,tor=.42,lashw=.009,hood=False),
 dict(style='short',hair='#1c1a22',top='#4a9a5a',trim='#38804a',pants='#6a5a4a',skin='#d8935f',shoe='#3a3a48',iris='#4a3020',leg=.46,tor=.46),
 dict(style='side',hair='#8a5a30',top='#f0c040',trim='#d8a828',pants='#4a5a4a',skin='#f2b08a',shoe='#7a4a2a',iris='#5a7a9a',leg=.44,tor=.46,belly=.3,girth=1.15,hood=False),
 dict(style='messy',hair='#26242e',top='#d85a9a',trim='#b84480',pants='#3a3a5a',skin='#c07a50',shoe='#4ac0b0',iris='#3a2a20',seed=8,lashw=.009),
 dict(style='bald',hair='#d8d4d0',top='#8a6a4a',trim='#6a5038',pants='#4a4a5a',skin='#eaa27c',shoe='#4a4038',iris='#5a6a7a',leg=.40,tor=.44,hood=False,belly=.2)]
def folk(i,**k):return Person('folk%d'%i,**{**FOLK[i%6],**k})
def BABY(s=.62,**k):
    p=Person('baby',**{**dict(style='curl',hair='#6a3a22',top='#fff0d8',trim='#ffd8a0',pants='#fff0d8',shoe='#fff0d8',iris='#4a7ac0',skin='#f8b896',hood=False,leg=.13,tor=.27,arm=.22,girth=.98,sh=.095,belly=.35,head=1.20,hs=(.212,.195,.198),jaw=.02,cheek=.045,nose=(.024,.15,.0),eye_r=.078,eye_x=.084,eye_z=-.012,mz=-.112,smk=.55,mwk=.80,hand=.80,armr=.95,browr=.008,lashw=.007,neck=.0,neckr=.04),**k});p.root.scale=(s,s,s);return p
def COUNTER(s=9,**k):
    F='#3d4f86'
    p=Person('counter',**{**dict(style='messy',hair='#33457a',seed=5,top=F,trim='#33457a',pants='#33457a',shoe='#2a3868',iris='#ffb020',skin='#4a5f9a',hood=False,leg=.26,tor=.62,arm=.74,belly=.35,girth=1.75,sh=.150,head=1.62,hs=(.250,.205,.205),jaw=-.05,cheek=.03,nose=(.026,.22,.02),eye_r=.092,eye_x=.098,eye_z=.012,mz=-.128,smk=1.7,mwk=1.45,neck=-.02,neckr=.10,hand=1.75,armr=1.45,legr=1.7,stance=.12,shoes=1.7,brow='#26345e',browr=.016,blush=0,lashw=.004,lash='#1c2648'),**k});p.root.scale=(s,s,s)
    p.hd.em.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.75
    g=p.hd.g;hn=mat('#d8c8a0',.6,bump=.4,bs=30)
    for q in(-1,1):
        tube(bez([(q*.13,.02,.16),(q*.22,.03,.24),(q*.25,.0,.36)],12),np.linspace(.030,.008,12),12,hn,g);tube(bez([(q*.215,.02,.255),(q*.29,.02,.27),(q*.32,.0,.32)],8),np.linspace(.016,.006,8),10,hn,g)
    return p
def specs(p,r=.102,x=.100,y=-.275,z=.004):
    m=mat('#e8c060',.25,metal=1);g=empty(p.hd.g)
    for q in(-1,1):torus(r,.0075,(q*x,y,z),m,g,rot=(pi/2,0,0),n=44,k=8)
    tube([(-.008,y-.004,z+.018),(0,y-.008,z+.026),(.008,y-.004,z+.018)],.0065,8,m,g);return g
def pack(p,baby=None,col='#3a7ab8'):
    """backpack on the kid's back; the baby can sit in it"""
    g=empty(p.bk);m=mat(col,.8,bump=.3,bs=120,sheen=.3);d=mat('#2a5a90',.8,bump=.3,bs=120);y=mat('#ffd05a',.6)
    a=box((.23,.13,.27),(0,.065,-.03),m,g,bev=.05,seg=4);b=box((.17,.05,.13),(0,.140,-.08),d,g,bev=.022,seg=3);box((.06,.02,.03),(0,.168,-.055),y,g,bev=.006);torus(.105,.016,(0,.06,.10),d,g,scale=(1.05,.62,1))
    for q in(-1,1):tube(crom([(q*.075,.0,.10),(q*.080,-.09,.135),(q*.082,-.185,.04),(q*.088,-.165,-.09),(q*.105,-.03,-.13)],18),.013,10,d,g,flat=2.0,up=(q,0,0))
    if baby:baby.root.parent=g
    return g
def swaddle(baby):
    """wrap the baby in a blanket: hides legs and arms"""
    m=mat('#ffe0b0',.9,bump=.3,bs=40,sheen=.4);o=[ball(.115,(0,.0,.13),m,scale=(1.05,.92,1.25),seg=30),torus(.085,.030,(0,.0,.26),m)]
    return o
def fridge(loc=(0,0,0),rot=0):
    g=empty(None,loc);g.rotation_euler=(0,0,rot);c=mat('#8fd0c8',.3,coat=.7);wh=mat('#f4faf8',.4);cr=mat('#e8e8ee',.15,metal=1)
    w,d,h=.92,.72,1.62;t=.05
    box((w,t,h),(0,d/2-t/2,h/2+.08),c,g,bev=.02);box((t,d,h),(-w/2+t/2,0,h/2+.08),c,g,bev=.03);box((t,d,h),(w/2-t/2,0,h/2+.08),c,g,bev=.03);box((w,d,t),(0,0,.105),c,g,bev=.02);box((w,d,t*1.4),(0,0,h+.08),c,g,bev=.04)
    box((w-.1,.02,h-.1),(0,d/2-t-.01,h/2+.08),mat('#6fb4c8',.5,em=.18),g,bev=.005)
    D=empty(g,(-w/2,-d/2,0));box((w,.09,h),(w/2,-.045,h/2+.08),c,D,bev=.045,seg=5);box((.045,.06,.42),(w-.10,-.12,h*.60),cr,D,bev=.02);box((w-.12,.03,h-.14),(w/2,.012,h/2+.08),wh,D,bev=.02)
    box((.12,.015,.12),(w*.42,-.095,1.25),mat('#e8485a',.4),D,bev=.02,rot=(0,.2,0));box((.18,.008,.22),(w*.38,-.093,1.05),mat('#fff6d8',.8),D,bev=.003,rot=(0,-.08,0))
    for x in(-.38,.38):cyl(.04,.05,.09,(x,-.25,0),mat('#3a3a44',.5),g)
    g.scale=(-1,1,1);return g,D
def room(c='#e8b878',fl='#a8704a',w=7,back=2.4,win=True,night=1):
    meshobj([(-w,back,0),(w,back,0),(w,back,5),(-w,back,5)],[(0,1,2,3)],mat(c,.9,bump=.15,bs=6,var=.05));f=meshobj([(-w,-8,0),(w,-8,0),(w,back,0),(-w,back,0)],[(0,1,2,3)],plank(fl,(9,.8,1),.45));k=mat('#f8ecd8',.6);box((2*w,.06,.20),(0,back-.03,.10),k,bev=.02)
    st=mat(tuple(min(1,x*1.18) for x in lin(c)),.9)
    for i in range(int(2*w/.55)):meshobj([(-w+i*.55,back-.004,.2),(-w+i*.55+.24,back-.004,.2),(-w+i*.55+.24,back-.004,5),(-w+i*.55,back-.004,5)],[(0,1,2,3)],st)
    if win:
        x=win if not isinstance(win,bool) else 1.5;box((1.15,.10,1.35),(x,back-.03,1.75),k,bev=.03);box((.98,.04,1.18),(x,back-.09,1.75),mat('#28407a' if night else '#a8dcff',.2,em=.9),bev=.01);box((.05,.05,1.18),(x,back-.12,1.75),k,bev=.01);box((.98,.05,.05),(x,back-.12,1.75),k,bev=.01)
        for q in(-1,1):tube(crom([(x+q*.62,back-.14,2.50),(x+q*.56,back-.18,1.9),(x+q*.70,back-.15,1.0)],12),np.linspace(.13,.15,12),14,mat('#d8604a',.9,sheen=.3,bump=.2,bs=60),flat=.55)
def camera(lens=45,fstop=0):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=32;o=link(bpy.data.objects.new('c',c));sc.camera=o
    if fstop:c.dof.use_dof=True;c.dof.aperture_fstop=fstop
    return o
def aim(o,p,q,roll=0,focus=None):
    p,q=V(p),V(q);d=(q-p);o.location=p;o.rotation_euler=(d.to_track_quat('-Z','Y').to_matrix()@MX.Rotation(roll,3,'Z')).to_euler()
    if o.data.dof.use_dof:o.data.dof.focus_distance=focus if focus else d.length
