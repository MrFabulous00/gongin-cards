"""check_fix.py 고침.json [--apply] : old가 그 칸에 정확히 한 번 있는지 확인. --apply 는 주 담당자만."""
import json,sys
R='/home/user/공인중개사/부동산공법/'; D=json.load(open(R+'해설데이터.json')); S=json.load(open(R+'단원요약.json'))
ix={f"{d['round']}-{d['q']:02}":d for d in D}; ix.update({'S'+str(s['unit']):s for s in S})
bad=0; n=0
for p in [a for a in sys.argv[1:] if a!='--apply']:
    for f in json.load(open(p)):
        n+=1
        try:
            o=ix[f['id']]; ks=f['field'].split('.')
            assert ks[-1] not in ('ox','official_answer','id','round','q','topic','label')
            for k in ks[:-1]: o=o[int(k)] if isinstance(o,list) else o[k]
            k=int(ks[-1]) if isinstance(o,list) else ks[-1]
            assert o[k].count(f['old'])==1,('횟수',o[k].count(f['old']))
            o[k]=o[k].replace(f['old'],f['new'])
        except Exception as e: bad+=1; print('X',p,f['id'],f['field'],repr(e),f['old'][:50])
print('고침',n,'안 맞음',bad)
if '--apply' in sys.argv and not bad:
    json.dump(D,open(R+'해설데이터.json','w'),ensure_ascii=False,indent=1); json.dump(S,open(R+'단원요약.json','w'),ensure_ascii=False,indent=1); print('적용')
