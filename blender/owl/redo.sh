cd /home/claude/r11
while [ ! -f part.done ]; do sleep 3; done
python3 - <<'P'
import os
R=list(range(1597,1655))+list(range(651,691))+list(range(1206,1233))+list(range(953,969))+list(range(560,591))
for n in R:
    for e in('exr','json','png'):
        p=f'fr/{n:05d}.{e}'
        if os.path.exists(p):os.remove(p)
print(len(R))
P
bash part.sh 35 13 26 20 11
echo finished > redo.done
