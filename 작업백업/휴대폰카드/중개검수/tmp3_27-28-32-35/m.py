import sys,re
r=sys.argv[1]
C={'①':'1','②':'2','③':'3','④':'4','⑤':'5'}
off={}
for l in open('../전체선택지.txt',encoding='utf8'):
    m=re.match(r'^%s-(\d\d)(.*)$'%r,l.rstrip('\n'))
    if not m: continue
    h,_,b=m[2].partition(' | ')
    h=h.strip(); t=h.split()[-1]; k=h[:len(h)-len(t)].strip()
    off.setdefault(m[1],[]).append((C.get(k,k),t,b))
mine={}
for l in open(f'a{r}.txt',encoding='utf8'):
    if l.strip():
        k,a,w=l.rstrip('\n').split('|'); q,s=k.split('-'); mine.setdefault(q,[]).append([s,a,w])
rows=[]
for q in sorted(mine):
    o=off.get(q,[]); d={x[0]:x for x in o}; body=[x for x in o if x[0]!='→']
    for i,(s,a,w) in enumerate(mine[q]):
        if s=='정답':
            ox=[x[0] for x in body if x[1]=='O']; xx=[x[0] for x in body if x[1]=='X']
            ar=[x[2] for x in o if x[0]=='→']
            p=re.search(r'정답[^①-⑤]*([①-⑤])',' '.join(ar)) 
            oa=C[p[1]] if p else (ox[0] if len(ox)==1 else xx[0] if len(xx)==1 else '?'+','.join(ox)); why=' '.join(ar) or ' / '.join(x[2] for x in body if x[0]==oa)
        elif s in d: oa,why=d[s][1:]
        elif len(body)==len(mine[q]): oa,why=body[i][1:]
        else: oa,why='?',str(o)[:500]
        v='모름' if a=='모름' else '일치' if a==oa else '다름'
        rows.append((q,s,a,oa,v,w,why))
if __name__=='__main__':
    from collections import Counter
    print(len(mine),'문항',len(rows),'행',Counter(x[4] for x in rows), '문항누락',[q for q in off if q not in mine])
    for q in off:
        if len([x for x in off[q] if x[0]!='→'])!=len(mine[q]) and mine[q][0][0]!='정답': print('개수 다름',q,[x[0] for x in off[q]])
    lim=int(sys.argv[2]) if len(sys.argv)>2 else 130
    for x in rows:
        if x[4]!='일치': print(f'{x[0]}-{x[1]} [{x[4]}] 내답 {x[2]} 공식 {x[3]} | {x[5]} || {x[6][:400 if x[4]=="다름" else lim]}')
