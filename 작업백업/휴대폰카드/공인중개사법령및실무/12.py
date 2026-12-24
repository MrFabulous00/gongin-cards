# 12단원은 카드가 많아 12가.py(12-1·12-3)와 12나.py(12-2·12-4)에 나누어 썼다. 여기서는 합치기만 한다.
import os,카드도움
C={}; SUM={}
for _f in ('12가','12나'):
    _g={}; exec(open(os.path.dirname(os.path.abspath(카드도움.__file__))+f'/공인중개사법령및실무/{_f}.py').read(),_g)
    assert not set(C)&set(_g['C']); C.update(_g['C']); SUM.update(_g['SUM'])
