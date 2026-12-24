import json,re,sys
R='/home/user/공인중개사/공인중개사법령및실무/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
if len(sys.argv)==1:
    d=D['30-18'];print(list(d.keys()));print(json.dumps(d,ensure_ascii=False)[:2500])
    n='①②③④⑤'
    for l in open('/tmp/claude-0/s/364942225450/scratchpad/jc/r5/w02.txt'):
        m=re.match(r'\[(w\d+)\] (\S+) (\S+) \| (.*정답 ([①-⑤]).*)',l)
        if m:
            d=D[m[2]]; a=d.get('official_answer'); print(m[1],m[2],a,m[5],m[4][:70],[ (c.get('label') or c.get('no') or '')+str(c.get('ox')) for c in d['choices']])
else:
    for k in sys.argv[1:]:
        d=D[k];print('=====',k,d.get('official_answer'));print('ASK',d.get('ask'));print('KP',d.get('keypoint'));print('CON',d.get('concept'))
        for s in d.get('steps') or []:print(' step',s)
        for c in d['choices']:print('  ',c.get('label') or c.get('no'),c.get('ox'),c.get('why'))
        print('TIP',d.get('tip'))
        print('LC',d.get('law_check'))
