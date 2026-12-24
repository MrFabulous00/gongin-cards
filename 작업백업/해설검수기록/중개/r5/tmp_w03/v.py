import json,sys
R='/home/user/공인중개사/공인중개사법령및실무/'; D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
for q in sys.argv[1:]:
    d=D[q]; print('=====',q,'정답',d['official_answer'],'|',d['ask']); print('KP',d['keypoint']); print('C',d['concept'])
    if d['steps']: print('S',d['steps'])
    for c in d['choices']: print(c['label'],c['ox'],c['why'])
    print('T',d['tip']); print('L',d['law_check']['flag'],d['law_check']['note'][:300], '|SI',d['source_issue'])
