import sys
t=open('/tmp/claude-0/s/364942225450/scratchpad/gb/r4/tmp_v03/all.txt').read()
print(len(t)); n=int(sys.argv[1]); print(t[n:n+int(sys.argv[2])])
