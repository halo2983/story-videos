import sys,os,time
from shots import *
import argparse,cv2
def person_mask(p,wd,hh):
    cam=sc.camera;Mi=cam.matrix_world.inverted();k=hh/2*cam.data.lens/16;im=np.zeros((hh,wd),np.uint8);dg=bpy.context.evaluated_depsgraph_get()
    for o in list(p.root.children_recursive)+getattr(p,'also',[]):
        if o.type!='MESH' or o.hide_render or o.name.startswith('nomask') or not o.visible_shadow:continue
        me=o.data;n=len(me.vertices);c=np.empty(n*3,np.float32);me.vertices.foreach_get('co',c);M=np.array(Mi@o.matrix_world);v=c.reshape(-1,3)@M[:3,:3].T+M[:3,3];z=-v[:,2]
        if (z<.05).any():continue
        q=np.stack([wd/2+v[:,0]/z*k,hh/2-v[:,1]/z*k],1)
        if q[:,0].max()<0 or q[:,0].min()>wd or q[:,1].max()<0 or q[:,1].min()>hh:continue
        q=np.clip(np.round(q),-4000,6000).astype(np.int32);me.calc_loop_triangles();T=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',T);tr=q[T.reshape(-1,3)]
        for a_ in tr:cv2.fillConvexPoly(im,a_,255)
    for o,P_,*_ in getattr(p,'hs',[]):                       # strands of hair count as Milo too
        c=o.data;n=len(c.points);v=np.empty(n*3,np.float32);(c.attributes['position'].data if 'position' in c.attributes else c.position_data).foreach_get('vector',v);M=np.array(Mi@o.matrix_world);v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3];K_=P_.shape[1];z=np.maximum(-v[:,2],.05);q=np.stack([wd/2+v[:,0]/z*k,hh/2-v[:,1]/z*k],1).reshape(-1,K_,2)[::4];q=np.clip(np.round(q),-4000,6000).astype(np.int32);cv2.polylines(im,list(q),False,255,max(1,int(round(.012*k/float(np.median(z))))))
    return im
def proj(P_):
    cam=sc.camera;v=cam.matrix_world.inverted()@V(P_);z=-v.z;k=cam.data.lens/16/2;return [round(.5+v.x/max(z,.01)*k*16/9,4),round(.5-v.y/max(z,.01)*k,4),round(z,2)]
def meta(pth):
    d={k:v for k,v in FX.items() if k not in('aura','pts')};d['pts']={k:proj(v) for k,v in FX.get('pts',{}).items()}
    if FX.get('aura'):
        m=None
        for p,u in FX['aura']:
            if u>.01:x=person_mask(p,324,576);m=x if m is None else np.maximum(m,x);d['au']=float(u)
        if m is not None:cv2.imwrite(pth[:-4]+'.png',m)
    json.dump(d,open(pth[:-4]+'.json','w'))
import json
ap=argparse.ArgumentParser();ap.add_argument('n',type=int);ap.add_argument('--still',type=str);ap.add_argument('--w',type=int,default=640);ap.add_argument('--spp',type=int,default=4);ap.add_argument('--out',default='fr');ap.add_argument('--step',type=int,default=1);ap.add_argument('--mb',type=int,default=1);ap.add_argument('--mask',type=int,default=0);a=ap.parse_args()
import hd
if a.w<400:hd.HQ.update(hair=.35,fuzz=.15,grass=.3)
G.i=a.n;studio(a.w,a.w*16//9,a.spp);C_=sc.cycles;C_.denoising_prefilter='FAST';C_.denoising_quality='BALANCED' if a.w>500 else 'FAST';C_.denoising_input_passes='RGB_ALBEDO_NORMAL';C_.use_light_tree=False;C_.seed=7;C_.transparent_max_bounces=16;C_.max_bounces=4;C_.diffuse_bounces=2;C_.glossy_bounces=2;C_.transmission_bounces=2;C_.sample_clamp_indirect=3;C_.sample_clamp_direct=0;C_.blur_glossy=.5;sc.cycles_curves.shape='RIBBONS';bpy.context.view_layer.use_pass_z=True
try:R.image_settings.media_type='MULTI_LAYER_IMAGE'
except Exception:pass
R.image_settings.file_format='OPEN_EXR_MULTILAYER';R.image_settings.color_depth='16';R.image_settings.exr_codec='DWAA'
f=SHOTS[a.n]();d=dur();f(0,0)
for o in bpy.data.objects:
    if o.type=='LIGHT' and o.data.type!='SUN':o.visible_glossy=False
SHUT=.52
def near_(e,r):
    """the same turn, written the way that lies closest to r"""
    best=None
    for c in((e[0],e[1],e[2]),(e[0]+pi,pi-e[1],e[2]+pi)):
        c=[r[i]+(c[i]-r[i]+pi)%(2*pi)-pi for i in range(3)];k=sum(abs(c[i]-r[i]) for i in range(3))
        if best is None or k<best[0]:best=(k,c)
    from mathutils import Euler;return Euler(best[1],'XYZ')
def snap_():return {o:(o.location.copy(),o.rotation_euler.copy(),o.scale.copy()) for o in bpy.data.objects if not o.hide_render or o.type in('EMPTY','CAMERA')}
def pose(t):
    """film shutter: where everything is just before and just after the moment"""
    FX.clear()
    if not a.mb:f(t,t/d);return
    h=SHUT/FPS/2;t0,t1=max(0,t-h),t+h;f(t0,t0/d);A=snap_();f(t1,min(1,t1/d));B=snap_();FX.clear();f(t,t/d);N_=[]
    for o,(l,r,s) in A.items():
        q=B.get(o)
        if q is None or(max(abs(x) for x in(q[0]-l))<1e-5 and max(abs(q[1][i]-r[i]) for i in range(3))<1e-5 and max(abs(x) for x in(q[2]-s))<1e-5):continue
        q=(q[0],near_(q[1],r),q[2])
        for i in range(3):                                   # keep every turn short
            while q[1][i]-r[i]>pi:q[1][i]-=2*pi
            while q[1][i]-r[i]<-pi:q[1][i]+=2*pi
        jump=(q[0]-l).length>6*max(.2,1)and o.type!='CAMERA' and not getattr(hd,'FAST',0)
        if jump:continue
        for fr,(x,y,z) in((1,(l,r,s)),(2,q)):o.location=x;o.rotation_euler=y;o.scale=z;o.keyframe_insert('location',frame=fr);o.keyframe_insert('rotation_euler',frame=fr);o.keyframe_insert('scale',frame=fr)
        N_.append(o)
    pose.k=N_;R.use_motion_blur=bool(N_);R.motion_blur_shutter=1.0;R.motion_blur_position='CENTER' if hasattr(R,'motion_blur_position') else 0
    sc.frame_set(1,subframe=.5)
def unpose():
    for o in getattr(pose,'k',[]):
        ac=o.animation_data and o.animation_data.action;o.animation_data_clear()
        if ac:bpy.data.actions.remove(ac)
    pose.k=[]
try:bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
except Exception:pass
def shoot(p):
    q=p[:-4]+'_.exr';R.filepath=q;bpy.ops.render.render(write_still=True);os.rename(q,p)
N=[] if a.n>=len(F)-1 else [n for n in range(int(F[-1]*FPS)) if F[a.n]-1e-6<=n/FPS<F[a.n+1]-1e-6]
if a.still:
    import look
    for q in a.still.split(','):
        t=float(q)*d;pose(t);p=f'/home/claude/r11/st/{a.n:02d}_{q}.exr';meta(p);tt=time.time();shoot(p);print('SHOT',a.n,q,round(time.time()-tt,1),'s blur objects',len(getattr(pose,'k',[])),flush=True);unpose();cv2.imwrite(p[:-4]+'.jpg',look.full(p,**{**getattr(hd,'LOOK',{}),**FX.get('look',{})}))
else:
    os.makedirs(a.out,exist_ok=True)
    for n in N[::a.step]:
        p=f'/home/claude/r11/{a.out}/{n:05d}.exr'
        if a.mask:FX.clear();f(n/FPS-F[a.n],(n/FPS-F[a.n])/d);FX['look']={**getattr(hd,'LOOK',{}),**FX.get('look',{})};meta(p);continue
        if os.path.exists(p):continue
        if a.n==32 and n/FPS-F[32]>.40 and os.path.exists(q_:=p.replace(f'{n:05d}',f'{n-1:05d}')):import shutil;[shutil.copy(q_[:-3]+e,p[:-3]+e) for e in('exr','json')];continue
        t=n/FPS-F[a.n];pose(t);FX['look']={**getattr(hd,'LOOK',{}),**FX.get('look',{})};meta(p);shoot(p);unpose()
    print('done',a.n,len(N))
