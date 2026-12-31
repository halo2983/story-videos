import json
o=open('mix10.py').read().split('\n')
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];L=json.load(open('lines.json'))
def ix(a):return next(k for k,l in enumerate(o) if l.startswith(a))
def blk(a,b):return '\n'.join(o[ix(a):ix(b)])
w=lambda s,x:[q[1] for q in T['words'] if q[5]==s and q[0].lower().strip('.,?!—-')==x]
s='\n'.join(o[:3])+f"\nF={[round(x,4) for x in F]}\nEND=F[-1];N=int(END*sr);M=N+5*sr\nTLOVE={w(13,'love')[0]:.3f};TBL={w(20,'blinked')[0]-.05:.3f};T0={w(26,'forget')[-1]-.03:.3f}\nL={json.dumps(L)}\n"
s+=blk('def dec','S={')+'\n'+open('mix13_body.py').read().replace('#FUN#',blk('bq=','def taps')).replace('#COMP#',blk('def comp','V=comp')).replace('#ADD#',blk('def add','f=F')).replace('#LAY#',blk('def lay','bar=')).replace('#DRONE#',o[ix('def drone')])+'\n'+'\n'.join(o[ix('# ---- together'):])
s=s.replace('v=V+WV','v=V').replace('MU*(1/(1+1.1*e))[:,None]*.80','MU*(1/(1+1.1*e))[:,None]*.84')
open('mix13.py','w').write(s);compile(s,'mix13','exec');print(len(s))
