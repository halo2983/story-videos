import cv2,sys,subprocess
ids=sys.argv[2:];subprocess.run(['python3','pv.py','pv']+ids)
L=[cv2.imread(f'pv_{i}.jpg') for i in ids];R=[]
for i,x in zip(ids,L):
    if x is None:continue
    cv2.putText(x,'#'+i,(4,40),0,.8,(0,255,255),2);R.append(cv2.resize(x,None,fx=.8,fy=.8))
cv2.imwrite(sys.argv[1],cv2.vconcat(R))
