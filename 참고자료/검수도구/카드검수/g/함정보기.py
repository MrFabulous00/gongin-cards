import sys,re
g={};exec(open(sys.path[0]+'/함정/'+sys.argv[1]+'.py').read(),g)
for a,b in g['L']: print('-',re.sub('</?b>','',b))
