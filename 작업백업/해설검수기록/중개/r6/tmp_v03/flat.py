import json,re
R='/home/user/공인중개사/공인중개사법령및실무/'
def w(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from w(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from w(v,p+f'.{i}')
    elif isinstance(o,str) and o: yield p,o
out=open('/tmp/claude-0/s/364942225450/scratchpad/jc/r6/tmp_v03/flat.txt','w')
for d in json.load(open(R+'해설데이터.json')):
    i=f"{d['round']}-{d['q']:02}"
    ox={str(k):c.get('ox') for k,c in enumerate(d.get('choices',[]))}
    for p,t in w(d,''):
        if p in('id','topic','official_answer','question_type') or p.endswith('.ox') or p.endswith('.label'): continue
        m=re.match(r'choices\.(\d)\.why',p); q=f'c{m[1]}({ox[m[1]]})' if m else p
        out.write(f"{i} {q}{'*' if p.startswith('law_check') and not d['law_check'].get('flag') else ''} | {t.replace(chr(10),' ')}\n")
for s in json.load(open(R+'단원요약.json')):
    for p,t in w(s,''): out.write(f"S{s['unit']} {p} | {t.replace(chr(10),' ')}\n")
