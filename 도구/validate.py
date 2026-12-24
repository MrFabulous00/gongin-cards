"""에이전트 결과 검사: python3 validate.py <work폴더> <과목폴더> <첫번호>"""
import json,sys,os,glob
W,S,first=sys.argv[1],sys.argv[2],int(sys.argv[3])
T=json.load(open(os.path.join(S,'topics.json'))); tids={t[0] for u in T['units'] for t in u['topics']}
O=json.load(open(os.path.join(S,'official_answers.json')))['rounds']
allD=[];errs=[]
for r in range(25,38):
    f=os.path.join(W,f'out_{r}.json')
    if not os.path.exists(f): errs.append(f'{r}: 결과 없음'); continue
    D=json.load(open(f)); inp={it['q']:it for it in json.load(open(os.path.join(W,f'{r}.json')))}
    qs=[d.get('q') or int(d['id'].split('-')[-1]) for d in D]
    if sorted(qs)!=list(range(first,first+40)): errs.append(f'{r}: 문항 번호 불완전 {len(D)}')
    for d in D:
        q=d.get('q') or int(d['id'].split('-')[-1])
        d['round']=r; d['q']=q; d['image']=inp[q]['image']
        if d.get('topic') not in tids: errs.append(f'{r}-{q}: topic {d.get("topic")}')
        if d.get('official_answer')!=O[str(r)]['answers'][str(q)]: errs.append(f'{r}-{q}: 정답 불일치 {d.get("official_answer")}')
        for k in ('keypoint','explanation'):
            if not (d.get(k) or '').strip(): errs.append(f'{r}-{q}: {k} 비어 있음')
        if not isinstance(d.get('law_check'),dict): errs.append(f'{r}-{q}: law_check 형식')
        if not os.path.exists(d['image']): errs.append(f'{r}-{q}: 이미지 없음')
        allD.append(d)
print('문항',len(allD),'오류',len(errs)); [print(' ',e) for e in errs[:40]]
json.dump(allD,open(os.path.join(W,'merged.json'),'w'),ensure_ascii=False,indent=1)
