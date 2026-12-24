"""merge_auto.py rN [빼기.json] : 안 겹치는 고침은 자동으로 합치고(같은 고침은 하나로), 겹치는 칸만 보여 준다. 고른 것은 rN/결정.json({"칸키":[src..]| {"old","new"}})"""
import json,glob,sys,os,collections
r=sys.argv[1]
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open('/home/user/공인중개사/부동산공법/해설데이터.json'))}; D.update({'S'+str(s['unit']):s for s in json.load(open('/home/user/공인중개사/부동산공법/단원요약.json'))})
G=collections.OrderedDict()
for p in sorted(glob.glob(r+'/*_고침.json')):
    for i,f in enumerate(json.load(open(p))): f['src']=os.path.basename(p)[:-8]+f'#{i}'; G.setdefault((f['id'],f['field']),[]).append(f)
def cell(i,fl):
    o=D[i]
    for k in fl.split('.'): o=o[int(k)] if isinstance(o,list) else o[k]
    return o
dec=json.load(open(r+'/결정.json')) if os.path.exists(r+'/결정.json') else {}
out=[]; conf=[]
for (i,fl),v in sorted(G.items()):
    t=cell(i,fl); u=[]
    for f in v:
        if not any(f['old']==g['old'] and f['new']==g['new'] for g in u): u.append(f)
    k=f'{i} {fl}'
    if k in dec:
        x=dec[k]
        if isinstance(x,list): u=[f for f in u if f['src'] in x]
        else: u=[dict(id=i,field=fl,old=x.get('old') or t,new=x['new'],kind=x.get('kind',v[0]['kind']),reason=x.get('reason',v[0]['reason']),evidence=v[0].get('evidence',''),src='결정')]
        out+=u; continue
    sp=[(t.find(f['old']),t.find(f['old'])+len(f['old'])) for f in u]
    if any(a<d and c<b for n,(a,b) in enumerate(sp) for (c,d) in sp[n+1:]): conf.append((i,fl,t,u))
    else: out+=u
json.dump(out,open(r+'/합침.json','w'),ensure_ascii=False,indent=1)
print('자동 합침',len(out),'겹치는 칸',len(conf))
for i,fl,t,u in conf:
    print(f'\n## {i} {fl} | 지금: {t}')
    for f in u: print(f" [{f['src']} {f['kind']}] 「{f['old']}」→「{f['new']}」")
