import json,glob,sys
f=sorted(glob.glob('/root/.claude/projects/-home-claude-story-videos/*/tool-results/toolu_*.txt'))
for p in f:
    try:d=json.load(open(p))
    except Exception:continue
    if not isinstance(d,dict):continue
    for m in d.get('media') or []:
        W=[];tag=0
        for w in m.get('words') or []:
            x=w['text']
            if x.startswith('['):tag=1
            if not tag:W.append((x,round(w['start'],2),round(w['end'],2)))
            if x.endswith(']'):tag=0
        print(m['generation_id'],m.get('duration_secs'),m.get('voice',{}).get('name'),' '.join(f'{a}:{b}-{c}' for a,b,c in W))
