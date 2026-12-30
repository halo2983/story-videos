from block import *
rnd=random.Random(5)
def world(top,hor,st=1,stars=0,mid=.35):
    W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;N=W.node_tree.nodes;L=W.node_tree.links;b=N['Background'];b.inputs[1].default_value=st;W.cycles.sampling_method='NONE'
    tc=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],s.inputs[0]);cr=N.new('ShaderNodeValToRGB');L.new(s.outputs['Z'],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=0;e[0].color=(*lin(hor),1);e[1].position=mid;e[1].color=(*lin(top),1);out=cr.outputs[0]
    if stars:
        v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=55;L.new(tc.outputs['Generated'],v.inputs['Vector']);m=N.new('ShaderNodeMapRange');m.inputs['From Min'].default_value=.0;m.inputs['From Max'].default_value=.06;m.inputs['To Min'].default_value=stars;m.inputs['To Max'].default_value=0;L.new(v.outputs['Distance'],m.inputs['Value'])
        lp=N.new('ShaderNodeLightPath');mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(m.outputs[0],mu.inputs[0]);L.new(lp.outputs['Is Camera Ray'],mu.inputs[1]);ad=N.new('ShaderNodeMixRGB');ad.blend_type='ADD';ad.inputs[0].default_value=1;L.new(out,ad.inputs[1]);L.new(mu.outputs[0],ad.inputs[2]);out=ad.outputs[0]
    L.new(out,b.inputs[0]);return W
def light(kind,loc,e,c='#ffffff',size=1,look=None,spot=None):
    l=bpy.data.lights.new('l',kind);l.energy=e;l.color=lin(c);o=link(bpy.data.objects.new('l',l));o.location=loc
    if kind=='AREA':l.size=size
    elif kind=='SUN':l.angle=size
    else:l.shadow_soft_size=size
    if spot:l.spot_size=spot;l.spot_blend=.6
    if look is not None:o.rotation_euler=(V(look)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def camera(lens=40,fstop=0):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=32;o=link(bpy.data.objects.new('c',c));sc.camera=o
    if fstop:c.dof.use_dof=True;c.dof.aperture_fstop=fstop
    return o
def aim(o,p,q,roll=0,focus=None):
    p,q=V(p),V(q);d=q-p;o.location=p;o.rotation_euler=(d.to_track_quat('-Z','Y').to_matrix()@MX.Rotation(roll,3,'Z')).to_euler()
    if o.data.dof.use_dof:o.data.dof.focus_distance=focus if focus else d.length
def join(objs,name='j',parent=None):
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
def dup(o,loc,rot=0,s=1):
    q=bpy.data.objects.new('dup',o.data);link(q);q.location=loc;q.rotation_euler=(0,0,rot);q.scale=(s,s,s) if not isinstance(s,tuple) else s;return q
def hidden(o):o.hide_render=True;return o
D=lambda c,r=.8:mat(c,r)
def house(i,lit=0):
    """front faces -y; width 4, two floors and a gable, each a bit different"""
    wl,tr,rf,dr=[('#ffb648','#fff6e2','#c4502e','#2f8f8a'),('#ff7d6b','#fff6e2','#5b4a86','#ffd23f'),('#58c4c0','#ffffff','#d9663a','#e8485a'),('#b58cf0','#fff6e2','#3f5fa8','#ffb030'),('#8fd05a','#ffffff','#a8483a','#3a6ad0'),('#ff9cc0','#ffffff','#4a7a8a','#7a4ad0')][i%6]
    h=[4.3,3.9,4.7,4.1,4.4,3.8][i%6];w=3.9;d=3.6;O=[];W=D(wl);T=D(tr,.6);R_=D(rf,.7);st=D('#a8a4b0',.9);win=glow('#ffd46a',1.25) if lit else mat('#8fd0f4',.12,coat=.6)
    O.append(box((w,d,h),(0,d/2,h/2),W,bev=.05));O.append(box((w+.10,d+.10,.40),(0,d/2,.20),st,bev=.05));H=h+1.75
    O.append(meshobj([(-w/2,0,h-.02),(w/2,0,h-.02),(0,0,H-.12),(-w/2,d,h-.02),(w/2,d,h-.02),(0,d,H-.12)],[(0,1,2),(4,3,5)],W,smooth=False));sl=math.atan2(H-h,w/2);L=math.hypot(H-h,w/2)+.42
    for q in(-1,1):
        O.append(box((L,d+.7,.17),(q*(L/2*math.cos(sl)),d/2,H-L/2*math.sin(sl)),R_,rot=(0,q*sl,0),bev=.05))
        for k in range(5):u=(k+.75)/5*L;O.append(box((.07,d+.74,.06),(q*u*math.cos(sl),d/2,H-u*math.sin(sl)+.10),R_,rot=(0,q*sl,0),bev=.02))
        O.append(box((L,.10,.20),(q*(L/2*math.cos(sl)),-.38,H-L/2*math.sin(sl)-.04),T,rot=(0,q*sl,0),bev=.02))
    O.append(box((.24,.26,1.0),(w*.27,d*.6,H-.25),D('#b8583a'),bev=.03));O.append(box((.62,.62,1.25),(w*.27,d*.6,H-.25),D('#b8583a'),bev=.04));O.append(box((.76,.76,.14),(w*.27,d*.6,H+.40),st,bev=.03))
    def wn(x,z,a,b,sh=1):
        O.append(box((a+.22,.10,b+.22),(x,-.02,z),T,bev=.03));O.append(box((a,.05,b),(x,-.065,z),win,bev=.01));O.append(box((.07,.05,b),(x,-.09,z),T,bev=.01));O.append(box((a,.05,.07),(x,-.084,z),T,bev=.01))
        if sh:
            for q in(-1,1):O.append(box((.24,.06,b+.16),(x+q*(a/2+.26),-.03,z),D(dr,.7),bev=.02))
        O.append(box((a+.34,.22,.16),(x,-.13,z-b/2-.16),D('#8a5a3a'),bev=.03))
        for k in range(5):O.append(box((.13,.13,.13),(x-a/2+a*k/4,-.16,z-b/2-.04),D(['#ff5a6a','#ffd23f','#ffffff'][(k+i)%3],.6),bev=.04,rot=(0,0,.5*k)))
    wn(-w*.25,h*.76,.74,.92);wn(w*.25,h*.76,.74,.92);wn(0,h+.62,.56,.56,0);wn(w*.24,h*.29,.92,1.0)
    x=-w*.24;O.append(box((1.18,.12,2.12),(x,-.02,1.06),T,bev=.04));O.append(box((.94,.10,1.94),(x,-.07,.99),D(dr,.5),bev=.04))
    for z in(.62,1.38):O.append(box((.62,.05,.52),(x,-.13,z),D(dr,.5),bev=.02))
    O.append(ball(.055,(x+.34,-.16,.98),mat('#ffd25a',.3,metal=1),seg=12));O.append(box((1.5,.9,.16),(x,-.40,.08),st,bev=.04));O.append(box((1.6,.95,.12),(x,-.44,2.42),R_,bev=.04,rot=(.12,0,0)))
    for q in(-1,1):O.append(box((.10,.10,2.35),(x+q*.68,-.80,1.18),T,bev=.02))
    return join(O,'house')
_H={}
def hs(i,lit=0):
    if (i,lit) not in _H:_H[(i,lit)]=hidden(house(i,lit))
    return _H[(i,lit)]
def tree(k=0):
    if ('t',k) not in _H:
        O=[cyl(.17,.12,1.3,(0,0,0),D('#8a5a38'),seg=12)];c=['#4fae3e','#6cc24a','#3f9a5a'][k%3]
        if k%3<2:O+=[box((1.5,1.5,1.15),(0,0,1.75),D(c),bev=.34,seg=4),box((1.05,1.05,.8),(.12,0,2.45),D(c),bev=.28,seg=4),box((.7,.7,.6),(-.62,-.2,1.9),D(c),bev=.2,seg=4)]
        else:O+=[box((1.7-.45*j,1.7-.45*j,.62),(0,0,1.15+.55*j),D(c),bev=.16,seg=3,rot=(0,0,.4*j)) for j in range(4)]
        _H[('t',k)]=hidden(join(O,'tree'))
    return _H[('t',k)]
def lampost(lit=0):
    if ('l',lit) not in _H:
        m=D('#2c3448',.45);O=[box((.34,.34,.24),(0,0,.12),m,bev=.04),cyl(.06,.05,3.1,(0,0,.2),m,seg=12),box((.40,.40,.08),(0,0,3.3),m,bev=.02),box((.32,.32,.44),(0,0,3.56),glow('#ffe2a0',2.2) if lit else mat('#fff2c8',.3),bev=.03),box((.46,.46,.12),(0,0,3.84),m,bev=.04),box((.16,.16,.14),(0,0,3.95),m,bev=.03)];_H[('l',lit)]=hidden(join(O,'lamp'))
    return _H[('l',lit)]
def cloud(x,y,z,s=1,c='#ffffff',seed=0,em=.55):
    r=random.Random(seed);m=mat(c,1,em=em);L=[ball(1,(i*.95-1.9+r.uniform(-.1,.1),0,.1+.5*math.sin((i+.5)/5*pi)),m,seg=20,scale=(1.05,.7,.55+.45*math.sin((i+.5)/5*pi))) for i in range(5)];o=join(L,'cloud');o.location=(x,y,z);o.scale=(s,s,s*.8);o.visible_shadow=False;return o
def hills(night=0,snow=1):
    a='#7f9fd8' if not night else '#26376e';b='#ffffff' if not night else '#8fa4e0';g='#7cd05a' if not night else '#1f4a4a'
    for i,(x,h,w) in enumerate([(-34,17,15),(-17,23,18),(2,19,16),(20,25,19),(38,18,16)]):
        y=78+(i%2)*6;n=7;ring=lambda r,z,p=0:[(x+math.cos(2*pi*k/n+p+i)*r,y+math.sin(2*pi*k/n+p+i)*r*.6,z+((k*37+i*11)%5-2)*.022*h*(z>0)) for k in range(n)]
        v=ring(w,-1)+ring(w*.42,h*.62)+[(x,y,h)];f=[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)];meshobj(v,f,mat(a,1),smooth=False);v2=ring(w*.42,h*.62);meshobj(v2+[(x,y,h)],[(k,(k+1)%n,n) for k in range(n)],mat(b,1,em=.12),smooth=False)
    for x,y,s in[(-16,52,16),(12,56,20),(34,50,15)]:ball(s,(x,y,-s*.66),D(g),scale=(1.4,1,.92),seg=40)
def street(night=0,lit=0,houses=1,n=7,road=1,ln=1,seed=0):
    """road runs away from the camera along +y; houses both sides"""
    gr=D('#7cd05a' if not night else '#2f6a4e');meshobj([(-90,-30,-.02),(90,-30,-.02),(90,80,-.02),(-90,80,-.02)],[(0,1,2,3)],gr)
    rd=D('#5a6076' if not night else '#3c4466',.85);wh=D('#ffffff',.7);pv=D('#e4dccb' if not night else '#7a80a8',.9);kb=D('#f8f2e4' if not night else '#9aa0c8',.9)
    if road:
        meshobj([(-2.3,-30,0),(2.3,-30,0),(2.3,70,0),(-2.3,70,0)],[(0,1,2,3)],rd)
        L=[box((.17,1.3,.02),(0,-8+i*2.7,.008),wh,bev=0) for i in range(24)]+[box((.10,100,.02),(q*2.05,20,.008),wh,bev=0) for q in(-1,1)];join(L)
        for q in(-1,1):
            box((1.9,100,.16),(q*3.40,20,.06),pv,bev=.03);box((.20,100,.22),(q*2.38,20,.07),kb,bev=.03);join([box((1.9,.03,.01),(q*3.40,-8+i*1.3,.142),D('#c8bfae' if not night else '#666c94'),bev=0) for i in range(34)])
    if houses:
        for q in(-1,1):
            for i in range(n):dup(hs((i*2+(q>0)*3+seed)%6,lit),(q*5.9,-1+i*4.5,0),-q*pi/2*-1 if 0 else(pi/2 if q<0 else -pi/2),1)
            fm=D('#ffffff',.6);F=[]
            for i in range(60):
                y=-3+i*.55
                if (i%9) in(3,4):continue
                F.append(box((.05,.26,.72),(q*4.62,y,.42),fm,bev=.02))
            F+=[box((.04,33,.09),(q*4.65,13,z),fm,bev=0) for z in(.30,.58)];join(F)
    for q in(-1,1):
        for i in range(8):
            if ln:dup(lampost(lit),(q*2.72,.8+i*4.9,.1))
            dup(tree((i+(q>0))%3),(q*3.95 if houses else q*(5+i%3),3.3+i*4.9,0),i*1.3,.72+.08*(i%3))
def day(sun=4.1,sky=1.0,look=(-.50,.95,-.95),clouds=1,mount=1):
    world('#1f86f0','#bfe6ff',sky,mid=.42);light('SUN',(0,0,0),sun,'#fff1d6',.03,look=look)
    if mount:hills(0)
    if clouds:
        for i,(x,y,z,s) in enumerate([(-14,60,26,3.6),(12,64,31,4.6),(26,58,22,3.0),(-28,66,34,4.2),(1,70,41,4.4),(-6,50,18,1.9)]):cloud(x,y,z,s,seed=i)
def dawn():
    world('#6a7ff0','#ffc49a',.85,mid=.40);light('SUN',(0,0,0),3.0,'#ffc890',.03,look=(-.9,.6,-.62));hills(0)
    for i,(x,y,z,s) in enumerate([(-14,60,26,3.6),(12,64,31,4.6),(26,58,22,3.0),(1,70,41,4.4)]):cloud(x,y,z,s,'#ffe4dc',seed=i,em=.45)
def night(moon=1,k=1.0):
    world('#101c56','#4a62b8',.55*k,stars=3.5,mid=.5);light('SUN',(0,0,0),1.1*k,'#a8c0ff',.04,look=(.6,.7,-1));hills(1)
    if moon:o=ball(3.2,(10,70,34),glow('#fff4d0',1.3),seg=32);o.visible_diffuse=False
# ------------------------------------------------------------ rooms
def room(wall='#8fc8f0',floor='#d89858',trim='#ffffff',w=4.2,back=2.6,h=4.2,lower=None,left=1,right=1,planks=1):
    m=D(wall,.9);B=[]
    meshobj([(-w,back,0),(w,back,0),(w,back,h),(-w,back,h)],[(0,1,2,3)],m,smooth=False)
    if left:meshobj([(-w,-6,0),(-w,back,0),(-w,back,h),(-w,-6,h)],[(0,1,2,3)],m,smooth=False)
    if right:meshobj([(w,-6,0),(w,-6,h),(w,back,h),(w,back,0)],[(0,1,2,3)],m,smooth=False)
    meshobj([(-w,-8,0),(w,-8,0),(w,back,0),(-w,back,0)],[(0,1,2,3)],D(floor,.55),smooth=False);t=D(trim,.6)
    if planks:join([box((.018,20,.004),(-w+i*.42,0,.002),D('#a86a38'),bev=0) for i in range(int(2*w/.42)+1)])
    if lower:box((2*w,.04,1.25),(0,back-.02,.62),D(lower,.8),bev=.01);box((2*w,.09,.09),(0,back-.04,1.27),t,bev=.02)
    box((2*w,.08,.22),(0,back-.04,.11),t,bev=.02)
def window(x,z,a=1.3,b=1.5,back=2.6,kind='day',cur='#ff7a5a'):
    t=D('#ffffff',.5);box((a+.26,.12,b+.26),(x,back-.05,z),t,bev=.04)
    if kind=='night':
        box((a,.04,b),(x,back-.12,z),glow('#23408f',1.0),bev=0);ball(.17,(x+a*.22,back-.15,z+b*.22),glow('#fff4d0',1.15),scale=(1,.15,1),seg=20)
        for i in range(9):ball(.014+.006*(i%2),(x-a*.44+((i*37)%100)/100*a*.86,back-.145,z-b*.4+((i*61)%100)/100*b*.84),glow('#ffffff',1.2),seg=8)
    else:box((a,.04,b),(x,back-.12,z),glow({'day':'#9ad8ff','dawn':'#ffb888'}[kind],1.05),bev=0)
    box((.07,.05,b),(x,back-.15,z),t,bev=.01);box((a,.05,.07),(x,back-.144,z),t,bev=.01);box((a+.44,.26,.09),(x,back-.14,z-b/2-.15),t,bev=.03)
    if cur:
        c=D(cur,.85)
        for q in(-1,1):
            for j in range(4):box((.115,.14,b+.55),(x+q*(a/2+.06+j*.095),back-.20-.03*(j%2),z-.03),c,bev=.05)
        box((a+1.15,.06,.06),(x,back-.22,z+b/2+.27),D('#8a5a38'),bev=.02)
def frame(x,z,a=.7,b=.9,back=2.6,c='#ffd23f',pic='#6ac0f0'):box((a,.06,b),(x,back-.03,z),D(c,.5),bev=.03);box((a-.14,.03,b-.14),(x,back-.07,z),D(pic),bev=.01);ball(.10,(x+.08,back-.085,z+.10),D('#ffe066'),scale=(1,.1,1),seg=16);box((a-.16,.02,.18),(x,back-.088,z-b*.28),D('#5ab85a'),bev=0)
def bed(x=0,y=0,rot=0,c='#3f7ae0',c2='#ffffff'):
    """head at +y"""
    g=empty(None,(x,y,0));g.rotation_euler=(0,0,rot);wd=D('#b8703a',.6);box((1.75,.16,1.35),(0,1.42,.68),wd,g,bev=.06);box((1.75,.14,.62),(0,-1.42,.32),wd,g,bev=.05);box((1.62,2.8,.30),(0,0,.28),wd,g,bev=.04);box((1.56,2.70,.26),(0,0,.52),D('#ffffff'),g,bev=.09,seg=4);box((1.05,.52,.20),(0,1.05,.70),D('#fff4dc'),g,bev=.09,seg=4);return g
def quilt(g,L=1.72,z=.70,c='#3f7ae0',hump=.0):
    q=box((1.72,L,.20),(0,-1.36+L/2,z),D(c,.85),g,bev=.09,seg=4);box((1.74,.30,.215),(0,-1.36+L-.15,z+.004),D('#fff4dc',.85),g,bev=.09,seg=4)
    for i in range(4):
        for j in range(3):s=.15;box((s,s,.02),(-.60+i*.40,-1.08+j*.42,z+.098),D('#ffd23f',.8),g,bev=.0,rot=(0,0,pi/4))
    return q
def door(x,back=2.6,c='#ffffff',op=0,out='#ffe0a0',par=None,h=2.75,w=1.35):
    t=D('#ffffff',.5);box((w+.34,.14,h+.18),(x,back-.03,h/2+.09),t,bev=.03);dk=box((w,.05,h),(x,back-.09,h/2),glow(out,1.0) if out else D('#222233'),bev=0);g=empty(None,(x-w/2,back-.12,0));box((w,.09,h),(w/2,0,h/2),D(c,.5),g,bev=.03)
    for z in(.72,1.95):box((w*.68,.04,.86),(w/2,-.055,z),D(c,.45),g,bev=.03)
    ball(.07,(w*.86,-.11,1.18),mat('#ffd25a',.3,metal=1),g,seg=14);g.rotation_euler=(0,0,-op);return g,dk
def rug(x,y,a=1.5,b=1.0,c='#ff8a5a',c2='#ffe0a0'):
    for k,(r,cc) in enumerate([(1,c),(.78,c2),(.52,c)]):o=cyl(1,1,.012,(x,y,.004+k*.007),D(cc,.95),seg=48,bev=.002);o.scale=(a*r,b*r,1)
def fridge(x,y,rot=0,c='#7ad8d0'):
    g=empty(None,(x,y,0));g.rotation_euler=(0,0,rot);m=mat(c,.3,coat=.5);cr=mat('#eef2f6',.2,metal=.6);box((1.35,1.1,2.75),(0,0,1.42),m,g,bev=.10,seg=4);box((1.30,.10,.86),(0,-.57,2.33),m,g,bev=.05);box((1.30,.10,1.74),(0,-.57,.98),m,g,bev=.05);box((.07,.10,.42),(-.48,-.66,2.20),cr,g,bev=.03);box((.07,.10,.74),(-.48,-.66,1.38),cr,g,bev=.03);return g
