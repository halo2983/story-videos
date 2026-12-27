import sys
ts=sys.argv[1];sys.argv=['c','fr','x.mp4','1080']
from comp import *
R=[]
for e in ts.split(','):
    k,d=e.split('+');t=F[int(k)]+float(d);im=grade(cv2.imread(f'fr/{int(t*24):05d}.jpg'));im=shk(im,t);cap(im,t);R.append(cv2.resize(im,(450,800)))
cv2.imwrite('cc.jpg',cv2.vconcat([cv2.hconcat(R[i:i+3]) for i in range(0,len(R),3)]))
