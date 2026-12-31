import sys,json,glob,cv2,numpy as np,look
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];D=sys.argv[1];k=int(sys.argv[2]);S=list(map(int,sys.argv[3:]));al=sorted(glob.glob(D+'/*.exr'))
for j in range(0,len(S),k):
    R=[]
    for s in S[j:j+k]:
        P=[p for p in al if F[s]-1e-6<=int(p[-9:-4])/24<F[s+1]-1e-6];P=[P[i] for i in np.unique(np.linspace(0,len(P)-1,12).astype(int))];L=[]
        for p in P:
            im=look.full(p,(166,295),**json.load(open(p[:-4]+'.json')).get('look',{})).copy();cv2.putText(im,('%d ' %s if p==P[0] else '')+'%.2f'%(int(p[-9:-4])/24-F[s]),(3,14),0,.45,(255,255,255),1);L.append(im)
        while len(L)<12:L.append(np.zeros((295,166,3),np.uint8))
        R.append(cv2.hconcat(L))
    cv2.imwrite(f'q{j//k}.jpg',cv2.vconcat(R))
