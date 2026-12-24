import json,sys
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open('/home/user/공인중개사/부동산공법/해설데이터.json'))}
for k in sys.argv[1:]:
    d=D[k]; print('####',k,'정답',d['official_answer'],'주제',d['topic'])
    for f in('keypoint','ask','concept','steps','tip','law_check','source_issue','current_change'): print(f'[{f}]',d.get(f))
    for c in d['choices']: print(c['label'],c['ox'],c['why'])
