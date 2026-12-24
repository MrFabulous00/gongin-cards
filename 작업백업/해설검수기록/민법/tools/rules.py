"""rules.py <출력폴더> <이전 해설json> <이전 요약json> : 요령 전수 대입용. 단원 묶음별 keypoint·tip·concept·O/X·why + 단원요약"""
import json,sys,os
out,o1,o2=sys.argv[1:4]; os.makedirs(out,exist_ok=True); R='/home/user/공인중개사/민법/'
D=json.load(open(R+'해설데이터.json')); S=json.load(open(R+'단원요약.json')); P={d['id']:d for d in json.load(open(o1))}; Q={str(s['unit']):s for s in json.load(open(o2))}
G={'31':[1,2],'32':[3,4],'33':[5,6],'34':[7,8],'35':[9],'36':[10],'37':[11]}
def flat(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k not in('unit','id','title','term','name'): yield from flat(v,p+'.'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from flat(v,f'{p}.{i}')
    elif isinstance(o,str): yield p[1:],o
def get(o,p):
    try:
        for k in p.split('.'): o=o[int(k)] if isinstance(o,list) else o[k]
        return o
    except Exception: return None
for g,us in G.items():
    L=[]
    for u in us:
        s=[x for x in S if str(x['unit'])==str(u)][0]; L.append(f'\n@@@@@@ 단원요약 S{u}')
        for p,t in flat(s):
            tm=''
            if p.startswith('keywords'): tm=s['keywords'][int(p.split('.')[1])].get('term','')+': '
            L.append(('★고침 ' if get(Q[str(u)],p)!=t else '')+f'[{p}] {tm}{t}')
        ds=sorted([d for d in D if d['topic'].split('-')[0]==str(u)],key=lambda d:(int(d['topic'].split('-')[1]),-d['round'],d['q'])); tp=None
        for d in ds:
            if d['topic']!=tp: tp=d['topic']; L.append(f'\n====== 주제 {tp}')
            a=P[d['id']]; L.append(f"\n## {d['round']}-{d['q']:02} 정답 {d['official_answer']}"+(' [현행 답 달라짐]' if d.get('current_change') else ''))
            for k in('keypoint','concept','tip'): L.append(('★고침 ' if a[k]!=d[k] else '')+f'[{k}] {d[k]}')
            for i,c in enumerate(d['choices']): L.append(('★고침 ' if a['choices'][i]['why']!=c['why'] else '')+f"[choices.{i}.why] ({c['label']} {c['ox']}) {c['why']}")
    x='\n'.join(L); open(f'{out}/{g}.txt','w').write(x); print(g,len(x),x.count('\n'))
