import json,sys
N={'h':'부동산학개론','m':'민법','j':'공인중개사법령및실무','g':'부동산공법','s':'부동산공시법및세법'}
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(f'/home/user/공인중개사/{N[sys.argv[1]]}/해설데이터.json'))}
for k in sys.argv[2:]:
    d=D[k]; print('####',k,'정답',d['official_answer'],'주제',d['topic'])
    for f in('keypoint','ask','concept','steps','tip','law_check','source_issue','current_change'): print(f'[{f}]',d.get(f))
    for c in d['choices']: print(c['label'],c['ox'],c['why'])
