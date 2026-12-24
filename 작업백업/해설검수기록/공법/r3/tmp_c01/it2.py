import json,sys
R='/home/user/공인중개사/부동산공법/';D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
for k in sys.argv[1:]:
    d=D[k];print('=====',k,'답',d.get('answer'),d.get('final_answer'),'CC' if d.get('current_change') else '')
    print('K',d['keypoint']);print('A',d['ask']);print(d['concept'])
    for s in d.get('steps') or []: print('ST',s)
    for c in d['choices']: print(c['label'],c['ox'],c['why'])
    print('T',d['tip']); l=d.get('law_check') or {}
    print('L',l.get('flag'),l.get('basis'),'//',l.get('note'))
    if d.get('source_issue'): print('SI',d['source_issue'])
