import json,os
R='/home/user/공인중개사/부동산공시법및세법/'; W='/tmp/claude-0/s/364942225450/scratchpad/gs/yo/'
D=json.load(open(R+'해설데이터.json')); T=json.load(open(R+'topics.json')); U=json.load(open(R+'단원요약.json'))
k=lambda x:([int(i) for i in x['topic'].split('-')],x['round'],x['q'])
for u in T['units']:
    o=[]
    for x in sorted((x for x in D if x['topic'].split('-')[0]==u['id']),key=k):
        o.append(f"\n=== {x['round']}-{x['q']:02} (주제 {x['topic']}, {x['question_type']}, 정답 {x['official_answer']}"+(', 현행 답 달라짐' if x.get('current_change') else '')+f") ===\n핵심: {x['keypoint']}\n물음: {x['ask']}\n개념: {x['concept']}")
        if x['steps']: o.append('풀이: '+' / '.join(map(str,x['steps'])))
        o+=[f"{c['label']} {c['ox']} {c['why']}" for c in x['choices']]; o.append('요령: '+x['tip'])
        l=x['law_check']
        if l.get('basis') or l.get('note'): o.append(f"법령: {l.get('basis','')} / {l.get('note','')}")
        if x['source_issue']: o.append('출제 이슈: '+x['source_issue'])
    open(f"{W}{u['id']}단원_기출해설.txt",'w').write('\n'.join(o)); s=[y for y in U if str(y['unit'])==u['id']][0]
    json.dump(s,open(f"{W}{u['id']}단원_기존요약.json",'w'),ensure_ascii=False,indent=1); print(u['id'],u['name'],len('\n'.join(o)))
open(W+'전체키포인트.txt','w').write('\n'.join(f"{d['topic']} {d['round']}-{d['q']:02} {d['keypoint']}" for d in sorted(D,key=k)))
open(W+'전체선택지.txt','w').write('\n'.join(f"{d['round']}-{d['q']:02}{c['label']} {c['ox']} | {c['why']}" for d in sorted(D,key=lambda d:(d['round'],d['q'])) for c in d['choices']))
