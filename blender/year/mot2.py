import sys,json,cv2,numpy as np,os
D=sys.argv[1];F=[f/30 for f in json.load(open('timing.json'))['frames']];R=[]
for s in map(int,sys.argv[2:]):
    N=[n for n in range(int(F[-1]*24)) if F[s]-1e-6<=n/24<F[s+1]-1e-6 and os.path.exists(f'{D}/{n:05d}.jpg')];r=[]
    for i in range(10):
        im=cv2.resize(cv2.imread(f'{D}/{N[int((i+.5)/10*len(N))]:05d}.jpg'),(180,320)) if N else np.zeros((320,180,3),np.uint8);r.append(im)
    cv2.putText(r[0],str(s),(5,25),0,.8,(0,0,255),2);R.append(cv2.hconcat(r))
cv2.imwrite('strip.jpg',cv2.vconcat(R),[1,88])
