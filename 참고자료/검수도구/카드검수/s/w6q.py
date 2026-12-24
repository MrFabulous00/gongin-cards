import json,sys
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open('/home/user/공인중개사/부동산공시법및세법/해설데이터.json'))}
for k in sys.argv[1:]:
    d=D[k]; print('####',k,'정답',d['official_answer'],'|',d['ask'],'| 바뀜',d.get('current_change'))
    lc=d.get('law_check')
    if lc and lc.get('flag'): print('[law]',lc['note'])
    if d.get('source_issue'): print('[src]',d['source_issue'])
    for c in d['choices']: print(c['label'],c['ox'],c['why'])
