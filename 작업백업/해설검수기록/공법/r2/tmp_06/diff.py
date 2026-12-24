import subprocess,re,difflib,sys
J='/tmp/claude-0/s/364942225450/scratchpad/gb'
W={('국토의계획및이용에관한법률','법률'):'2 14 48 65 66 67 68',('국토의계획및이용에관한법률','시행령'):'31 54 62 64 69 71 85 107',
('도시개발법','법률'):'3 4 11 21 22 23 25 28 36 40',('도시개발법','시행령'):'4 5의2 18 25의2 43 57 65',
('도시및주거환경정비법','법률'):'6 7 8 19 38 40 42 72 93 94 95',('도시및주거환경정비법','시행령'):'6 15 59',
('주택법','법률'):'2 15 16 20 58 62 96',('주택법','시행령'):'2 6 20 27 28',
('건축법','법률'):'3 4의4 4의5 4의6 10 77의15',('건축법','시행령'):'22 10의2',('농지법','법률'):'2 9',('농지법','시행령'):'2'}
def get(l,k,d):
    t=subprocess.run(['python3',J+'/tools/lawat.py',l,k,d],capture_output=True,text=True).stdout.split('\n')
    o={};c=None
    for x in t:
        m=re.match(r'#+ *제(\d+)조(?:의(\d+))? ',x)
        if m: c=m[1]+('의'+m[2] if m[2] else ''); o.setdefault(c,[]); 
        elif x.startswith('#'): c=None
        if c: o[c].append(re.sub(r'<[^>]*>|\[[^\]]*\]|\s','',x))
    return t[0],o
for (l,k),a in W.items():
    h1,A=get(l,k,'2019-10-26');h2,B=get(l,k,'2026-12-22')
    print('=====',h1,'→',h2)
    for n in a.split():
        x,y=A.get(n),B.get(n)
        if not x or not y: print(n,'없음',bool(x),bool(y));continue
        d=[z[:230] for z in difflib.unified_diff(x,y,lineterm='',n=0) if z[0] in '+-' and z[:3] not in('+++','---') and len(z)>1]
        print('##',n,'같음' if not d else '');print('\n'.join(d[:24]))
