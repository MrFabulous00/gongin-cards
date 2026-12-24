import json,sys
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open('/home/user/공인중개사/부동산공법/해설데이터.json'))}
for i in sys.argv[1:]:
    d=D[i]; print('#####',i,d['official_answer'],'|',d['keypoint'],'|',d['ask']); print('C:',d['concept'])
    for s in d['steps']: print('S:',s)
    for c in d['choices']: print(c['label'],c['ox'],c['why'])
    print('T:',d['tip']); l=d['law_check']; print('L:',l['flag'],l['basis'],'||',l['note'],'||',d['source_issue'])
