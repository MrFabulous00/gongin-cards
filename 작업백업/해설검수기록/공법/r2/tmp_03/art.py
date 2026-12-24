import sys,re,subprocess
J='/tmp/claude-0/s/364942225450/scratchpad/gb/'
AB={'국':'국토의계획및이용에관한법률','도개':'도시개발법','정비':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법','거':'부동산거래신고등에관한법률','소':'빈집및소규모주택정비에관한특례법','해':'건축물관리법'}
KD={'법':'법률','영':'시행령','칙':'시행규칙'}
# args: now|YYYY-MM-DD  국 영 16조의3 20조 ...
when,a,k,*arts=sys.argv[1:]
law=AB.get(a,a);kind=KD.get(k,k)
if when=='now':
    t=open(f'{J}법조문/{law}_{kind}.txt').read()
    i=t.find('\n부칙'); 
    for x in arts:
        m=re.search(r'\n#* *제'+x+r' *\(.*?(?=\n#+ |\n부칙)',t,re.S)
        print(m[0].strip()[:6000] if m else '없음 '+x); print('---')
else:
    for x in arts:
        r=subprocess.run(['python3',J+'tools/lawat.py',law,kind,when,f'^#* *제{x} *\\(','60'],capture_output=True,text=True).stdout
        L=r.split('\n'); out=[L[0]]; s=0
        for l in L[1:]:
            if re.match(r'^(\d+[:\-])?\s*#* *제\d+조(의\d+)? *\(',l):
                if s: break
                s=1
            out.append(l)
        print('\n'.join(out)[:6000]); print('---')
