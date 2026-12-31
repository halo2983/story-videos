cd /home/claude/r14; Q=${2:-.62}
for i in $1; do echo $i; done | xargs -P${P:-1} -I{} sh -c "nice -n 12 python3 film.py {} --still $Q --w ${3:-324} --spp ${4:-4} >st/log{} 2>&1 || echo FAIL {}"
python3 - "$1" "$Q" <<'P'
import cv2,sys,numpy as np
L=[]
for i in map(int,sys.argv[1].split()):
    for q in sys.argv[2].split(','):
        im=cv2.imread(f'st/{i:02d}_{q}.jpg');im=np.zeros((576,324,3),np.uint8) if im is None else cv2.resize(im,(324,576));cv2.putText(im,f'{i}',(6,28),0,.9,(255,255,255),2);L.append(im)
while len(L)%6:L.append(np.zeros((576,324,3),np.uint8))
cv2.imwrite('sheet.jpg',cv2.vconcat([cv2.hconcat(L[k:k+6]) for k in range(0,len(L),6)]))
P
