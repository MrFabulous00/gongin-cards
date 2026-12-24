import json
R='/home/user/공인중개사/공인중개사법령및실무/'
S={str(s['unit']):s for s in json.load(open(R+'단원요약.json'))}
for u,ks in (('1',['topics.1']),('2',['keywords']),('3',['topics.1','topics.2']),('6',['topics.1','topics.2']),('11',['keywords','topics.0','topics.2','topics.3']),('12',['keywords','topics.1','traps'])):
    for k in ks:
        o=S[u]
        for p in k.split('.'): o=o[int(p)] if isinstance(o,list) else o[p]
        print('\n### S'+u,k); print(json.dumps(o,ensure_ascii=False,indent=0))
