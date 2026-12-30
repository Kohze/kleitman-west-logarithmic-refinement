"""Geometry generator used by cap.py. Python 3.10+."""
from functools import lru_cache
from math import comb

def below(x,y):
    return all(a<=b for a,b in zip(x,y))

def step(x,i,d):
    return x[:i]+(x[i]+d,)+x[i+1:]

def covers(x,d,top):
    for i in range(len(x)):
        y=step(x,i,d)
        if 0<=y[0] and y[-1]<=top and all(a<=b for a,b in zip(y,y[1:])):
            yield y

def setup(a,b,j,k):
    r=a+b+1+j
    top=k-r
    ends=(top-4,top-2)
    if a==0:
        old=[(top-5,top-1),(top-4,top-3)]
    elif b==0:
        old=[(0,3),(1,1)]
    else:
        old=[(0,)*a+(ends[1],)*b, (0,)*(a-1)+(1,)+(ends[0],)*b]
    ps=[p[:a]+(p[a-1] if a else 0,)+p[a:] for p in old]
    @lru_cache(None)
    def outside(x):
        proj=x[:a]+x[a+1:]
        return any(below(p,proj) for p in old)
    @lru_cache(None)
    def pred(x):
        return frozenset(y for y in covers(x,-1,top) if outside(y))
    @lru_cache(None)
    def stats(x):
        v=x[a+1] if b else top
        return comb(v-x[a]+j,j), 2*sum(x)+j*(x[a]+v)
    def diagrams(limit):
        level={frozenset()}
        for q in range(1,limit+1):
            nxt=set()
            for T in level:
                candidates=set(ps)
                for x in T:
                    candidates.update(covers(x,1,top))
                for x in candidates-T:
                    if pred(x)<=T:
                        nxt.add(T | {x})
            level=nxt
            for T in sorted(level,key=lambda F:sorted(F)):
                yield T
    return top,ps,outside,pred,stats,diagrams
