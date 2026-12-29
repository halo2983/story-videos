import sys;sys.argv=['film.py','0','--w','216']
src=open('film.py').read();src=src[:src.index("N=[]")]
exec(src)
t=.37*d;h=SHUT/FPS/2
for x in(t-h,t,t+h):f(x,x/d);print(x,[round(q,3) for q in sc.camera.rotation_euler],[round(q,3) for q in sc.camera.location])
pose(t);ac=sc.camera.animation_data
for x in(.0,.5,1.0):sc.frame_set(1,subframe=x);print(x,[round(q,3) for q in sc.camera.rotation_euler])
