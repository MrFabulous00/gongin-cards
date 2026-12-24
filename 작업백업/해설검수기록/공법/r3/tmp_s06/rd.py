import sys
L=open('/tmp/claude-0/s/364942225450/scratchpad/gb/r3/s06.txt').read().split('\n')
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,b+1): print(i,L[i-1])
