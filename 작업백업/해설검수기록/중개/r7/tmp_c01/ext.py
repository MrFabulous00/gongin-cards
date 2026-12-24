import json,re,glob
a=json.load(open('r6/합침.json'));b=json.load(open('r5/합침.json'))
B={}
for f in sorted(glob.glob('r7/m0?.txt')):
    for blk in open(f).read().split('\n\n######## '):
        blk=blk.replace('######## ','',1) if blk.startswith('########') else blk
        h=blk.split('\n')[0]; k=h.split()[1] if h.startswith('단원요약') else h.split()[0]
        B[k]=blk
A=sorted({x['id'] for x in a}); C=sorted({x['id'] for x in b}-set(A))
for n,ids in(('A',A),('B',C)):
    out=[]
    for i in ids:
        ch=[('6:' if x in a else '5:')+x['field'] for x in a+b if x['id']==i]
        out.append(f"######## {B[i]}\n<<바뀐 칸 {ch}>>")
    open(f'r7/tmp_c01/{n}.txt','w').write('\n\n'.join(out))
