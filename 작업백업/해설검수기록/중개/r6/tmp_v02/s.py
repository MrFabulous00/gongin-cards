import re,sys
# s.py regex [-x excluderegex-on-id] [-X exclude-regex-on-sentence] [-f field exclude]
a=sys.argv[1:]; r=re.compile(a[0]); x=None; X=None
for i,t in enumerate(a):
    if t=='-x': x=re.compile(a[i+1])
    if t=='-X': X=re.compile(a[i+1])
n=0
for l in open('all.txt'):
    h,t=l.rstrip('\n').split('| ',1) if '| ' in l else (l,'')
    i,f=h.split(' ',1)
    if f.startswith(('image','topic|','question_type','source_issue')) and f!='source_issue': continue
    if x and x.search(i): continue
    for s in re.split(r'(?<=[다요]\.)\s+| // |(?<=\.)\s+(?=[가-힣「])',t):
        if r.search(s) and not (X and X.search(s)):
            print(f"{i} {f.replace('choices.','c').replace('.why','')}| {s}"); n+=1
print('##',n)
