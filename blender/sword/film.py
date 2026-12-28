import sys,os,time
from shots import *
import argparse,cv2
def person_mask(p,wd,hh):
    cam=sc.camera;Mi=cam.matrix_world.inverted();k=hh/2*cam.data.lens/16;im=np.zeros((hh,wd),np.uint8);dg=bpy.context.evaluated_depsgraph_get()
    for o in list(p.root.children_recursive):
        if o.type!='MESH' or o.hide_render or o.name.startswith('nomask') or not o.visible_shadow:continue
        me=o.data;n=len(me.vertices);c=np.empty(n*3,np.float32);me.vertices.foreach_get('co',c);M=np.array(Mi@o.matrix_world);v=c.reshape(-1,3)@M[:3,:3].T+M[:3,3];z=-v[:,2]
        if (z<.05).any():continue
        q=np.stack([wd/2+v[:,0]/z*k,hh/2-v[:,1]/z*k],1)
        if q[:,0].max()<0 or q[:,0].min()>wd or q[:,1].max()<0 or q[:,1].min()>hh:continue
        q=np.clip(np.round(q),-4000,6000).astype(np.int32);me.calc_loop_triangles();T=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',T);tr=q[T.reshape(-1,3)]
        for a_ in tr:cv2.fillConvexPoly(im,a_,255)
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
ap=argparse.ArgumentParser();ap.add_argument('n',type=int);ap.add_argument('--still',type=str);ap.add_argument('--w',type=int,default=648);ap.add_argument('--spp',type=int,default=4);ap.add_argument('--out',default='fr');ap.add_argument('--step',type=int,default=1);a=ap.parse_args()
G.i=a.n;studio(a.w,a.w*16//9,a.spp);sc.cycles.denoising_prefilter='FAST';sc.cycles.denoising_quality='BALANCED' if a.w>500 else 'FAST';sc.cycles.use_light_tree=False;sc.cycles.seed=7;sc.cycles.transparent_max_bounces=24;sc.cycles.diffuse_bounces=1;sc.cycles.max_bounces=2;R.image_settings.file_format='JPEG';R.image_settings.quality=96
f=SHOTS[a.n]();d=dur();f(0,0)
N=[n for n in range(int(F[-1]*FPS)) if F[a.n]-1e-6<=n/FPS<F[a.n+1]-1e-6]
if a.still:
    for q in a.still.split(','):t=float(q)*d;FX.clear();f(t,t/d);R.filepath=f'/home/claude/r5/st/{a.n:02d}_{q}.jpg';meta(R.filepath);bpy.ops.render.render(write_still=True)
else:
    os.makedirs(a.out,exist_ok=True)
    for n in N[::a.step]:
        p=f'/home/claude/r5/{a.out}/{n:05d}.jpg'
        if os.path.exists(p):continue
        t=n/FPS-F[a.n];FX.clear();f(t,t/d);meta(p);R.filepath=p[:-4]+'_.jpg';bpy.ops.render.render(write_still=True);os.rename(p[:-4]+'_.jpg',p)
    print('done',a.n,len(N))
