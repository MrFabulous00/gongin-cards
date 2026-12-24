"""판례 대조표: 해설의 '(판례)' 문장마다 비슷한 판결요지 단락을 붙인다. pantab.py <출력폴더> <묶음수>"""
import json,re,pickle,sys,collections
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
B='/tmp/claude-0/s/364942225450/scratchpad/mc/'; out=sys.argv[1]; NP=int(sys.argv[2])
P=pickle.load(open(B+'pan.pkl','rb')); para=[]
for nm,h,f in P:
    b=h.split('## 판시사항',1)[-1]; b=re.sub(r'#+ *판결요지','\n\n',b)
    y=h.split('판결요지',1)
    src=y[1] if len(y)>1 else b
    for t in re.split(r'\n\s*\n',src):
        t=re.sub(r'\s+',' ',t).strip()
        if len(t)>40: para.append((nm.replace('대법원_',''),t))
print('단락',len(para))
D=json.load(open('/home/user/공인중개사/민법/해설데이터.json')); S=json.load(open('/home/user/공인중개사/민법/단원요약.json'))
tk=lambda d:tuple(map(int,d['topic'].split('-'))); D.sort(key=lambda d:(tk(d),-d['round'],d['q']))
sp=lambda t:[s.strip() for s in re.split(r'(?<=[.])\s+|\n',t) if s.strip()]
Q=[]
R=re.compile(r'므로|때문|니까|라서|이유|어서|아서|여서|보아|없으니|있으니|셈이')
def pick(i,tp,f,lab,t,kp):
    L=sp(t)
    for j,s in enumerate(L):
        if not re.search('판례|대법원|전원합의체',s): continue
        nx=L[j+1] if j+1<len(L) and re.search('때문이다|이유다|까닭',L[j+1]) else ''
        if R.search(s) or nx:
            pv=L[j-1] if j else ''
            Q.append((i,tp,f,lab,(('〔앞 문장: '+pv+'〕 ') if pv else '')+s+' '+nx,pv+' '+s+' '+nx+' '+kp))
for d in D:
    i=f"{d['round']}-{d['q']:02}"
    for k in('keypoint','concept','tip'): pick(i,d['topic'],k,'',d.get(k) or '',d['keypoint'])
    for n,c in enumerate(d['choices']): pick(i,d['topic'],f'choices.{n}.why',f"{c['label']} {c['ox']}",c['why'],'')
print('문장',len(Q))
cl=lambda t:re.sub(r'\([^)]*판례[^)]*\)|판례는?|[甲乙丙丁]|바른 문장|지문|「|」|\W',' ',t)
SYN=[('땅주인','토지 소유자'),('땅','토지'),('집주인','임대인'),('세입자','임차인'),('빚','채무'),('갚','변제'),('없애','소멸'),('사들인','매수한'),('산 사람','매수인'),('판 사람','매도인'),('돌려주','반환'),('돌려받','반환'),('고칠','변경'),('월세','차임'),('비워','인도'),('넘겨','인도 이전'),('팔','매도 매매'),('진짜 주인','소유자'),('저당 잡','저당권 설정'),('밀린','연체'),('물어내','손해배상'),('속여','기망'),('속인','기망'),('따로','별도'),('한꺼번에','동시'),('맞바꾸','동시이행')]
def syn(t):
    for a,b in SYN: t=t.replace(a,a+' '+b+' ')
    return t
V=TfidfVectorizer(analyzer='char_wb',ngram_range=(2,4),min_df=3,max_df=0.3,sublinear_tf=True,norm='l2',max_features=400000,dtype=np.float32)
X=V.fit_transform([cl(t) for _,t in para]); Y=V.transform([syn(cl(q[5])) for q in Q]); XT=X.T.tocsr(); ln=np.array([len(t) for _,t in para]); w=(np.clip(ln,80,900)/300.0)**0.25
top=[]
for a in range(0,len(Q),100):
    M=(Y[a:a+100]@XT).toarray()*w
    for r in M:
        o=np.argpartition(-r,8)[:8]; o=o[np.argsort(-r[o])]; seen=[];
        for z in o:
            if para[z][0] not in [para[w][0] for w in seen]: seen.append(z)
        top.append([(z,r[z]) for z in seen[:3]])
g=collections.OrderedDict()
for q,t in zip(Q,top): g.setdefault(q[0],[]).append((q,t))
blk=[]; n=0
for i,L in g.items():
    o=[f"\n######## {i} (주제 {L[0][0][1]})"]; used={}
    for q,t in L:
        n+=1; o.append(f"[p{n}] {i} {q[2]} {q[3]} ▶ {q[4]}")
        for z,sc in t:
            nm,tx=para[z]
            if z in used: o.append(f"    · {nm} (위 p{used[z]}에 있음)"); continue
            used[z]=n
            ks=[g3 for g3 in set(re.findall(r'[가-힣]{2,}',cl(q[4])))]; best=0;bi=0
            for st in range(0,max(1,len(tx)-620),60):
                w=tx[st:st+640]; v=sum(k[:2] in w for k in ks)
                if v>best: best=v;bi=st
            o.append(f"    · {nm} ({sc:.2f}) {'…' if bi else ''}{tx[bi:bi+640]}{'…' if bi+640<len(tx) else ''}")
    blk.append('\n'.join(o))
tot=sum(map(len,blk)); acc=0; parts=[[] for _ in range(NP)]
for b in blk: parts[min(NP-1,int((acc+len(b)/2)/tot*NP))].append(b); acc+=len(b)
for k,p in enumerate(parts,1):
    t='\n'.join(p); open(f'{out}/b{k:02}.txt','w').write(t); ids=re.findall(r'\[p(\d+)\]',t)
    print(f'b{k:02}',len(t),'자',len(p),'문항',f'p{ids[0]}~p{ids[-1]}',p[0].split()[1],p[-1].split()[1])
