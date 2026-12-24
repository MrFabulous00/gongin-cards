"""묶음 만들기: bundle.py <출력폴더> <모드 unit|round>"""
import json,sys,os,collections
from PIL import Image
S='/tmp/claude-0/s/364942225450/scratchpad/gb/'; R='/home/user/공인중개사/'
out=sys.argv[1]; mode=sys.argv[2]; os.makedirs(out,exist_ok=True)
D=json.load(open(R+'부동산공법/해설데이터.json')); OLD={d['id']:d for d in json.load(open(sys.argv[3]))} if len(sys.argv)>3 else None; SUM=json.load(open(R+'부동산공법/단원요약.json'))
tk=lambda d:tuple(map(int,d['topic'].split('-')))
if mode=='unit':
    D.sort(key=lambda d:(tk(d),-d['round'],d['q'])); keyf=lambda d:d['topic']; NP=12
else:
    D.sort(key=lambda d:(d['round'],d['q'])); keyf=lambda d:d['round']; NP=13
L=lambda d:len(json.dumps(d,ensure_ascii=False))
if mode=='round': parts=[[d for d in D if d['round']==r] for r in range(25,38)]
else:
    g=collections.OrderedDict()
    for d in D: g.setdefault(keyf(d),[]).append(d)
    tot=sum(map(L,D)); parts=[[] for _ in range(NP)]; acc=0
    for k,v in g.items():
        s=sum(map(L,v)); i=min(NP-1,int((acc+s/2)/tot*NP)); parts[i]+=v; acc+=s
def dump(d):
    P=OLD[d['id']] if OLD else d
    mk=lambda a,b:'' if a==b else '★고침 '
    o=[f"\n######## {d['round']}-{d['q']:02}  (주제 {d['topic']})  공식정답 {d['official_answer']}  유형 {d['question_type']}" + ('  [현행 답 달라짐]' if d.get('current_change') else '')]
    for k in ('keypoint','ask','concept'): 
        if d.get(k): o.append(f'{mk(d[k],P[k])}[{k}] {d[k]}')
    for i,s in enumerate(d['steps']): o.append(f'[steps.{i}] {s}')
    for i,c in enumerate(d['choices']): o.append(f"{mk(c['why'],P['choices'][i]['why'])}[choices.{i}.why] ({c['label']} {c['ox']}) {c['why']}")
    if d.get('tip'): o.append(f"{mk(d['tip'],P['tip'])}[tip] {d['tip']}")
    lc=d['law_check']
    if lc.get('flag') or lc.get('note'): o.append(f"{mk(lc,P['law_check'])}[law_check.basis] (flag={lc.get('flag')}{'' if lc.get('flag') else ' → 책에 안 찍힘'}) {lc.get('basis')}\n[law_check.note] {lc.get('note')}")
    if d.get('law_status'): o.append(f"[law_status] {d['law_status']}")
    if d.get('source_issue'): o.append(f"[source_issue] (부록 C에 인쇄) {d['source_issue']}")
    return '\n'.join(o)
for i,p in enumerate(parts,1):
    n=f'{i:02}'; t=[dump(d) for d in p]
    if mode=='unit':
        us={}
        for d in p: us.setdefault(d['topic'].split('-')[0],set()).add(d['topic'])
        for ui,s in enumerate(SUM):
            if s['unit'] not in us: continue
            t.append(f"\n\n@@@@@@@@ 단원요약 {s['unit']} (id는 'S{s['unit']}')")
            first=min(int(d['topic'].split('-')[1]) for d in D if d['topic'].split('-')[0]==s['unit'])
            if any(x.endswith(f'-{first}') for x in us[s['unit']]):
                t.append('[overview] '+s['overview']); t+= [f"[keywords.{j}.meaning] {k['term']}: {k['meaning']}" for j,k in enumerate(s['keywords'])]
                t+= [f"[traps.{j}] {x}" for j,x in enumerate(s.get('traps',[]))]
            for j,x in enumerate(s['topics']):
                if x['id'] in us[s['unit']]:
                    kk=[k for k in x if isinstance(x[k],list)][0]
                    t+= [f"[topics.{j}.{kk}.{m}] ({x['id']}) {y}" for m,y in enumerate(x[kk])]
    open(f'{out}/{n}.txt','w').write('\n'.join(t))
    # 시험지 그림 묶음
    cols=[]; cur=[];h=0
    for d in p:
        im=Image.open(d['image']).convert('RGB'); im=im.resize((700,round(im.height*700/im.width))) if im.width>700 else im
        if h+im.height>1500 and cur: cols.append(cur);cur=[];h=0
        cur.append((d,im));h+=im.height+30
    cols.append(cur); 
    from PIL import ImageDraw
    c=0
    for a in range(0,len(cols),2):
        cc=cols[a:a+2]; H=max(sum(x.height+30 for _,x in q) for q in cc); o=Image.new('RGB',(1420,H),'white'); dr=ImageDraw.Draw(o)
        for b,q in enumerate(cc):
            y=0
            for d,x in q: dr.rectangle((b*720,y,b*720+700,y+24),fill='navy'); dr.text((b*720+8,y+5),f"{d['round']}-{d['q']:02}",fill='white'); o.paste(x,(b*720,y+28)); y+=x.height+30
        c+=1; o.save(f'{out}/{n}_시험지{c:02}.png')
    print(n,len(p),'문항',len(open(f'{out}/{n}.txt').read()),'자, 그림',c,sorted({d['topic'] for d in p}) if mode=='unit' else p[0]['round'])
