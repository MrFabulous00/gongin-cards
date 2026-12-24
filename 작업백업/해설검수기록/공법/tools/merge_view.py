"""merge_view.py rN : 모든 *_고침.json을 칸별로 묶어 보여 준다. 한 칸에 하나뿐인 것은 single, 여럿이면 multi"""
import json,glob,sys,os,collections
r=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else 'multi'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open('/home/user/공인중개사/부동산공법/해설데이터.json'))}; D.update({'S'+str(s['unit']):s for s in json.load(open('/home/user/공인중개사/부동산공법/단원요약.json'))})
G=collections.OrderedDict(); n=0
for p in sorted(glob.glob(r+'/*_고침.json')):
    for i,f in enumerate(json.load(open(p))): f['src']=os.path.basename(p)[:-8]+f'#{i}'; G.setdefault((f['id'],f['field']),[]).append(f); n+=1
print('모두',n,'칸',len(G),'여럿',sum(len(v)>1 for v in G.values()))
for (i,fl),v in sorted(G.items()):
    if (len(v)>1)!=(mode=='multi'): continue
    o=D[i]
    for k in fl.split('.'): o=o[int(k)] if isinstance(o,list) else o[k]
    if mode=='multi': print(f'\n#### {i} {fl}\n지금: {o}')
    else: print(f'\n#### {i} {fl}')
    for f in v: print(f"  [{f['src']} {f['kind']}] - {f['old']}\n      + {f['new']}\n      ({f['reason'][:170]})")
