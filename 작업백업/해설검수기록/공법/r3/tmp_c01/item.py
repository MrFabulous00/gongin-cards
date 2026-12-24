import json,sys
R='/home/user/공인중개사/부동산공법/';D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
for k in sys.argv[1:]:
    d=D[k];print('=====',k)
    for f in ['answer','keypoint','ask','concept','steps','choices','tip','law_check','source_issue','current_change']:
        if d.get(f): print(f,':',json.dumps(d[f],ensure_ascii=False,indent=0) if not isinstance(d[f],str) else d[f])
