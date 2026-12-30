import json,glob
d=json.load(open(glob.glob('/tmp/claude-tool-results/*/toolu_01NGLqjMqD2BSKVuVtQBV733-*.txt')[0]))
ID=dict(m1='Imv75uRGnbZHSqsvLIv2',m2='qRSvrvx8tK7KmGqrlndW',g1='qe8on3hgCCa8URshcUlq',y1='yvTvuTUZFljyQ8ve2OAv');R={}
for m in d['media']:
    for k,v in ID.items():
        if m['generation_id']==v:
            W=[];tag=0
            for w in m['words']:
                x=w['text']
                if x.startswith('['):tag=1
                if not tag:W.append((x,round(w['start'],3),round(w['end'],3)))
                if x.endswith(']'):tag=0
            R[k]=W
json.dump(R,open('rec.json','w'));json.dump(ID,open('ids.json','w'))
