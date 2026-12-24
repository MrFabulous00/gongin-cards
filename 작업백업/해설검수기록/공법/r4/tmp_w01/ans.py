import json,re
C='①②③④⑤'
n=0
for d in json.load(open('/home/user/공인중개사/부동산공법/해설데이터.json')):
    for i,c in enumerate(d['choices']):
        m=re.search(r'정답 ([①-⑤])',c['why'])
        if m and '따라서' in c['why']:
            n+=1
            if C.index(m[1])+1!=d.get('official_answer'): print(d['round'],d['q'],d.get('official_answer'),c['why'])
            # 상자형 O/X
            xs=[(x['why'],x.get('ox'),x.get('label')) for x in d['choices'][:i]]
            g=[l for _,o,l in xs if o=='O']; b=[l for _,o,l in xs if o=='X']
            ment=re.findall('[ㄱ-ㅎ]',c['why'].split('정답')[0])
            if ment and set(ment)!={str(x) for x in g} and ':' not in c['why']: print(d['round'],d['q'],g,b,c['why'])
print(n)
