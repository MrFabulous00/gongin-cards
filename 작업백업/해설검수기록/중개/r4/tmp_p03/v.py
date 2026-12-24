import json,sys
D=json.load(open('/tmp/claude-0/s/364942225450/scratchpad/jc/base3.json'))
L=D if isinstance(D,list) else list(D.values())
if not isinstance(L[0],dict): L=[y for x in L for y in x]
def idof(q): return q['id'].replace('중개-','')
for q in L:
    if idof(q) in sys.argv[1:]:
        print('########',json.dumps({k:v for k,v in q.items() if k in('keypoint','ask','concept','steps','choices','tip','law_check','source_issue')},ensure_ascii=False,indent=0))
if len(sys.argv)==1: print(L[0].keys(),idof(L[0]))
