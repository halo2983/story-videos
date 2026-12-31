import sys,json,glob,cv2,numpy as np,look
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']]
for s in map(int,sys.argv[2:]):
    L=[]
    for p in sorted(glob.glob(sys.argv[1]+'/*.exr')):
        n=int(p[-9:-4]);
        if F[s]-1e-6<=n/24<F[s+1]-1e-6:
            im=look.full(p,(180,320),**json.load(open(p[:-4]+'.json')).get('look',{})).copy();cv2.putText(im,'%.2f'%(n/24-F[s]),(4,16),0,.5,(255,255,255),1);L.append(im)
    if not L:continue
    while len(L)%14:L.append(np.zeros((320,180,3),np.uint8))
    cv2.imwrite(f'pv_{s}.jpg',cv2.vconcat([cv2.hconcat(L[k:k+14]) for k in range(0,len(L),14)]))
