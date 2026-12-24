import pickle,sys,re
P=pickle.load(open('/tmp/claude-0/s/364942225450/scratchpad/mc/pan.pkl','rb'))
for k in sys.argv[2:]:
    h=[x for x in P if k in x[0]]
    if not h: print('\n## 없음',k); continue
    for x in h[:2]: print('\n##',x[0]); print(re.sub(r'\n+','\n',x[1].split('---')[-1])[:int(sys.argv[1])].strip())
