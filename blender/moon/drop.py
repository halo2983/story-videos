import json,sys,os
F=[f/30 for f in json.load(open('timing.json'))['frames']];k=0
for s in map(int,sys.argv[1:]):
    for n in range(int(F[-1]*24)):
        if F[s]-1e-6<=n/24<F[s+1]-1e-6 and os.path.exists(f'fr/{n:05d}.jpg'):os.remove(f'fr/{n:05d}.jpg');k+=1
print('dropped',k)
