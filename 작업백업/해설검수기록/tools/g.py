import json,re,sys
D=json.load(open('/home/user/공인중개사/부동산학개론/해설데이터.json'))
pat=re.compile(sys.argv[1]); only=set(sys.argv[2].split(',')) if len(sys.argv)>2 else None
for d in D:
    i=f"{d['round']}-{d['q']:02}"
    if only and i not in only: continue
    F=[(k,d.get(k) or '') for k in('keypoint','ask','concept','tip')]+[(f'steps.{n}',s if isinstance(s,str) else json.dumps(s,ensure_ascii=False)) for n,s in enumerate(d['steps'] or [])]+[(f'choices.{n}.why',c['why']) for n,c in enumerate(d['choices'])]
    for k,v in F:
        for s in re.split(r'(?<=다\.)\s|\n',v):
            if pat.search(s): print(i,k,'|',s.strip())
