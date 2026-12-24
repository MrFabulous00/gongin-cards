import pickle,re,sys
P=pickle.load(open('/tmp/claude-0/s/364942225450/scratchpad/mc/pan.pkl','rb'))
L=int(sys.argv[1])
for q in sys.argv[2:]:
    hit=[p for p in P if re.search(r'(?<!\d)'+q+r'(?!\d)',p[0])] or [p for p in P if re.search(r'(?<!\d)'+q+r'(?!\d)',p[1][:600])]
    print('\n########',q,len(hit))
    for h in hit[:1]: print(h[0]); print(re.sub(r'\n+','\n',h[1].split('---')[-1])[:L])
