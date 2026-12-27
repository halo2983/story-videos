# stills.sh "shots" : 3 small stills each, then a sheet
cd /home/claude/re; for i in $1; do echo $i; done | xargs -P2 -I{} sh -c 'python3 film.py {} --still .12,.5,.9 --w 270 >st/log{} 2>&1 || (echo FAIL {}; grep -A0 Error st/log{} | tail -2; grep "line" st/log{} | tail -2)'
python3 - $1 <<'P'
import cv2,sys,numpy as np
R=[];r=[]
for s in sys.argv[1:]:
    for q in('0.12','0.5','0.9'):
        q=q[1:];im=cv2.imread(f'st/{int(s):02d}_{q}.jpg');im=np.zeros((480,270,3),np.uint8) if im is None else im
        if q=='.12':cv2.putText(im,s,(6,30),0,1,(0,0,255),2)
        r.append(im)
    if len(r)==6:R.append(cv2.hconcat(r));r=[]
if r:R.append(cv2.hconcat(r+[np.zeros((480,270,3),np.uint8)]*(6-len(r))))
cv2.imwrite('sheet.jpg',cv2.vconcat(R))
P
