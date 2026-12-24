import re,collections
ids=open('ids.txt').read().split()
L=collections.defaultdict(list)
for l in open('all.txt'):
    i,r=l.split(' ',1); f=r.split('|')[0]
    if re.search(r'^(image|topic|question_type|current_change)$|\.label$',f): continue
    if f=='source_issue' and not r.split('|',1)[1].strip(): continue
    if f in('law_check.flag',) and 'True' in r: r='flag True\n'
    L[i].append(r.replace('official_answer','답').replace('choices.','c').replace('.why','w'))
out=open('rel.txt','w')
for i in ids: out.write(f'#### {i}\n'+''.join(L[i]))
