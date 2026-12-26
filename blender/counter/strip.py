import sys,json,cv2,numpy as np
F=[f/30 for f in json.load(open('timing.json'))['frames']];v=cv2.VideoCapture(sys.argv[1]);R=[]
for s in sys.argv[2:]:
    s=int(s);r=[]
    for i in range(12):
        v.set(cv2.CAP_PROP_POS_FRAMES,int((F[s]+(F[s+1]-F[s])*(i+.5)/12)*24));k,im=v.read();im=cv2.resize(im,(160,284)) if k else np.zeros((284,160,3),np.uint8);r.append(im)
    r[0]=cv2.putText(r[0].copy(),str(s),(5,25),0,.8,(0,255,255),2);R.append(cv2.hconcat(r))
cv2.imwrite('strip.jpg',cv2.vconcat(R),[1,88])
