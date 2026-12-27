import sys,os,time
from shots import *
import argparse
ap=argparse.ArgumentParser();ap.add_argument('n',type=int);ap.add_argument('--still',type=str);ap.add_argument('--w',type=int,default=648);ap.add_argument('--spp',type=int,default=4);ap.add_argument('--out',default='fr');ap.add_argument('--step',type=int,default=1);a=ap.parse_args()
G.i=a.n;studio(a.w,a.w*16//9,a.spp);sc.cycles.denoising_prefilter='FAST';sc.cycles.denoising_quality='BALANCED' if a.w>500 else 'FAST';sc.cycles.use_light_tree=False;sc.cycles.seed=7;sc.cycles.transparent_max_bounces=24;sc.cycles.diffuse_bounces=1;sc.cycles.max_bounces=2;R.image_settings.file_format='JPEG';R.image_settings.quality=96
f=SHOTS[a.n]();d=dur();f(0,0)
N=[n for n in range(int(F[-1]*FPS)) if F[a.n]-1e-6<=n/FPS<F[a.n+1]-1e-6]
if a.still:
    for q in a.still.split(','):t=float(q)*d;f(t,t/d);R.filepath=f'/home/claude/re/st/{a.n:02d}_{q}.jpg';bpy.ops.render.render(write_still=True)
else:
    os.makedirs(a.out,exist_ok=True)
    for n in N[::a.step]:
        p=f'/home/claude/re/{a.out}/{n:05d}.jpg'
        if os.path.exists(p):continue
        t=n/FPS-F[a.n];f(t,t/d);R.filepath=p[:-4]+'_.jpg';bpy.ops.render.render(write_still=True);os.rename(p[:-4]+'_.jpg',p)
    print('done',a.n,len(N))
