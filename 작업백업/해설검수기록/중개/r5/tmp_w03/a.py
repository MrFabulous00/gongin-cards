import json,re
R='/home/user/공인중개사/공인중개사법령및실무/'; D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
for l in open('../w03.txt'):
    m=re.match(r'\[(w\d+)\] (\d\d-\d\d) (\S+) \|.*정답 ?([①②③④⑤])',l)
    if m:
        a=D[m[2]]['official_answer']; ok='①②③④⑤'.index(m[4])+1==a if isinstance(a,int) else a
        t=re.findall('[ㄱㄴㄷㄹㅁ]',l.split('따라서')[1]); o=[c['label'] for c in D[m[2]]['choices'] if c['ox']=='O' and c['label']!='→']
        tt=D[m[2]]['question_type']
        if ok is not True or t!=o: print(l.strip(),a,o,tt)
