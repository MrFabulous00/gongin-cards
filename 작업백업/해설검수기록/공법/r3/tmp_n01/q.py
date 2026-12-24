import json,sys
R='/home/user/공인중개사/부동산공법/'
D={f"{d['round']}-{d['q']}":d for d in json.load(open(R+'해설데이터.json'))}
for a in sys.argv[1:]:
    d=D[a]; print('=====',a,d.get('topic'),'정답',d.get('official_answer'),'현행변경' if d.get('current_change') else '')
    for k in ('keypoint','ask','concept','steps','tip'): print(f'[{k}]',d.get(k))
    for i,c in enumerate(d.get('choices',[])): print(f" ({i}) {c.get('label')} {c.get('ox')} | {c.get('why')}")
    print('[lc]',d.get('law_check'),'| src',d.get('source_issue'))
