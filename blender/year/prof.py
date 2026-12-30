import sys,time;n=sys.argv[1];sys.argv=['film.py',n]
src=open('film.py').read();src=src[:src.index("N=[]")]
exec(src)
t=.5*d
def go(l):
    a_=time.time();pose(t);b_=time.time();R.filepath='/tmp/p.exr';bpy.ops.render.render(write_still=True);print('PROF',n,l,'pose',round(b_-a_,1),'render',round(time.time()-b_,1),flush=True);unpose()
go('base');
for m in bpy.data.materials:
    if m.name.startswith('rain8'):m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=1
go('rain solid')
C_.samples=4;go('4spp');C_.samples=6
C_.use_denoising=False;go('nodenoise');C_.use_denoising=True
C_.max_bounces=3;C_.glossy_bounces=1;C_.diffuse_bounces=1;go('fewer bounces')
