import json,re,glob,subprocess,sys
B='/tmp/claude-0/s/364942225450/scratchpad/gb/별표/'
o=json.load(open(B+'목록.json')); sq=lambda x:re.sub(r'\s','',x)
have=set()
for f in sorted(glob.glob(B+'원본/*.pdf')):
    t=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
    h=sq(t[:600]); m=re.search(r'■(.*?)\[별표(\d+)(?:의(\d+))?\]',h); 
    if not m: print('머리 없음',f,h[:80]); continue
    n=f"별표{m[2]}"+(f"의{m[3]}" if m[3] else ''); law=m[1]
    c=[x for x in o if x[0].endswith('_'+n) and law.startswith(x[0].split('시행')[0]) and (('시행령' in law)==('시행령' in x[0]))]
    if len(c)!=1: print('짝 없음',law,n,c); continue
    have.add(c[0][0]); open(B+c[0][0]+'.txt','w').write(t); print(c[0][0],len(t),h[:0])
print('빠진 것',[x[0] for x in o if x[0] not in have])
