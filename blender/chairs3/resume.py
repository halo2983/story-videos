# usage: resume.py DIR  -> removes the 2 newest frames of scenes that are not finished (they may be half written)
import os,sys,json,glob
d=sys.argv[1]; F=[f/30*24 for f in json.load(open(d+'/timing.json'))['frames']]
def shot(i): return max(s for s in range(len(F)) if F[s]<=i+.5)
fr=sorted(glob.glob(d+'/fr/[0-9]*.exr'),key=os.path.getmtime)[-2:]
for f in fr:
    i=int(os.path.basename(f)[:5])
    if not (os.path.exists(d+'/fin_%d'%shot(i)) and os.path.exists(d+'/fin_%d'%shot(i-1 if i else 0))): os.remove(f); print('redo',f)
