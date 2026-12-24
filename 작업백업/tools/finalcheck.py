import json,sys,os,re
SUBJ=sys.argv[1]
D=json.load(open(os.path.join(SUBJ,'해설데이터.json')))
OA=json.load(open(os.path.join(SUBJ,'official_answers.json')))
T=json.load(open(os.path.join(SUBJ,'topics.json'))); TIDS={t[0] for u in T['units'] for t in u['topics']}
CIRC='①②③④⑤'; errs=[];warns=[]
ids=[d['id'] for d in D]
if len(ids)!=520 or len(set(ids))!=520: errs.append(f'문항수 {len(ids)}/{len(set(ids))}')
def oa(d):
    v=OA.get(str(d['round'])) if isinstance(OA,dict) else None
    return v
for d in D:
    i=d['id']
    for k in ['keypoint','ask','concept','choices','tip','law_check','official_answer','topic','image']:
        if k not in d: errs.append(f'{i} {k} 없음')
    if d['topic'] not in TIDS: errs.append(f'{i} topic')
    img='/home/user/공인중개사/문항이미지/'+os.path.basename(d['image']) if d.get('image') else ''
    if not os.path.exists(d['image']) and not os.path.exists(img): errs.append(f'{i} 이미지 없음 {d["image"]}')
    ans=d['official_answer'].split(','); qt=d['question_type']; ch=d['choices']
    for c in ch:
        if c['ox'].upper() not in 'OX' or not c['why']: errs.append(f'{i} 선택지 {c["label"]}')
    if qt in ('옳은 것','틀린 것') and len(ans)==1:
        want='O' if qt=='옳은 것' else 'X'
        for k,cc in enumerate(CIRC):
            m=[x for x in ch if x['label']==cc]
            if not m: errs.append(f'{i} {cc} 없음'); continue
            ox=m[0]['ox'].upper()
            if str(k+1) in ans and ox!=want: errs.append(f'{i} 정답지문 {cc} ox={ox}')
            if str(k+1) not in ans and ox==want and not d.get('current_change'): warns.append(f'{i} 오답지문 {cc} ox={ox}')
    txt=json.dumps(d,ensure_ascii=False)
    for m in re.finditer(r'정답(?:은|이)?\s*([①-⑤])',txt):
        if d['official_answer']!='1,2,3,4,5' and str(CIRC.index(m.group(1))+1) not in ans and '현행' not in txt[max(0,m.start()-80):m.end()+20]:
            warns.append(f'{i} 본문 "정답 {m.group(1)}" vs 공식 {d["official_answer"]}: ...{txt[max(0,m.start()-50):m.end()+10]}')
    if re.search(r'\d{2,4}[다나가두마][0-9]{2,6}',txt): warns.append(f'{i} 사건번호 의심')
# official answers file cross-check
try:
    for d in D:
        r=str(d['round']); q=str(d['q'])
        v=OA['rounds'][r]['answers'][q]
        if v is not None and str(v)!=d['official_answer']: errs.append(f'{d["id"]} 공식정답 불일치 {v}')
except Exception as e: warns.append(f'OA 구조 확인 필요 {e}')
print(SUBJ,'오류',len(errs),'경고',len(warns))
for e in errs[:40]: print('ERR',e)
for w in warns[:40]: print('WARN',w)
