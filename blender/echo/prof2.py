import sys,time,cProfile
sys.argv=['film.py','32','--w','640','--spp','4','--out','tst','--step','20']
src=open('film.py').read()
i=src.index("N=[] if a.n>=");exec(compile(src[:i],'film','exec'))
import bpy
for per in (0,1):
    R.use_persistent_data=bool(per)
    for k,t in enumerate((1.0,1.04,1.08)):
        t0=time.time();pose(t);t1=time.time();shoot('/home/claude/r10/st/pr.exr');t2=time.time();unpose();print('PER',per,'pose',round(t1-t0,1),'render',round(t2-t1,1),flush=True)
