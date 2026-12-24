import json,sys
R='/home/user/공인중개사/부동산공법/'; D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}; D.update({'S'+str(s['unit']):s for s in json.load(open(R+'단원요약.json'))})
for i,f in enumerate(json.load(open(sys.argv[1]))):
    o=D[f['id']]
    for k in f['field'].split('.'): o=o[int(k)] if isinstance(o,list) else o[k]
    p=o.find(f['old']); print(f"\n[{i}] {f['id']} {f['field']} ({f['kind']})\n  앞뒤: …{o[max(0,p-90):p]}【 】{o[p+len(f['old']):p+len(f['old'])+90]}…\n  - {f['old']}\n  + {f['new']}\n  이유: {f['reason'][:260]} / {f.get('evidence','')[:200]}")
