import pymupdf,sys
src,dst=sys.argv[1],sys.argv[2]
d=pymupdf.open(src)
d.save(dst,garbage=4,deflate=True)
print(src,'->',dst)
