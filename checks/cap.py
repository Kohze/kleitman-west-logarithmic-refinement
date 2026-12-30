"""Finite audit of the cap and packing in the line comparison.
Use the geometry generator from pooling.py. No assumption of optimal diagrams.
"""
from pooling import setup, below, step
from collections import Counter,defaultdict
from itertools import combinations
from functools import lru_cache
from math import comb
import json
if not __debug__:raise SystemExit("Enable assertions")
stats=Counter()

def test(a,b):
    top,ps,outside,pred,_,diagrams=setup(a,b,2,40)
    v=a+1
    def proj(x):
        return x[:v]+x[v+1:]
    def retained(keys):
        for s in range(len(keys)):
            for sub in combinations(keys,s):
                if all(not below(x,y) for y in sub for x in keys if x not in sub):
                    yield set(sub)
    @lru_cache(None)
    def legal(T):
        return all(pred(x)<=T for x in T)
    for T in diagrams(7):
        assert legal(T)
        stats["diagrams"]+=1
        for p in ps:
            region={x for x in T if below(p,x)}
            if not region: continue
            stats["regions"]+=1
            basecap=(p[v+1] if b>1 else top)-p[v]+1
            other=[y for y in ps if y!=p and below(proj(y),proj(p))]
            C=min([basecap]+[y[v]-p[v] for y in other])
            assert C>0
            stats["earlier_cap"]+=int(C<basecap)
            stats["empty_blocker"]+=int(C<basecap and all(y not in T for y in other))
            rows=defaultdict(set)
            for x in region:rows[proj(x)].add(x)
            for key,line in rows.items():
                assert {x[v]-p[v] for x in line}==set(range(len(line)))
                if len(line)>C and C<basecap:
                    old=next(y for y in other if y[v]-p[v]==C)
                    excess=[x for x in line if x[v]>=p[v]+C]
                    assert len(excess)==len(line)-C and all(below(old,x) for x in excess)
                    stats["inherited_cells"]+=len(excess)
            for keep in retained(list(rows)):
                U={x for x in region if proj(x) not in keep}
                h=len(U)
                assert legal(T-U)
                e=0
                while proj(step(p,a,e)) in keep:e+=1
                assert e<=len(keep)
                L=max(len(line) for key,line in rows.items() if key not in keep)
                for key,line in rows.items():
                    if key in keep or len(line)!=L:continue
                    cand=[k for k in rows if k not in keep and below(k,key)]
                    mins=[k for k in cand if not any(z!=k and below(z,k) for z in cand)]
                    d=key[v]-p[v+1] if b>1 else 0
                    assert min(d,L//2)+1<=len(keep)+2*h/L
                    assert all(len(rows[k])>=L-d for k in mins)
                    stats["peel_checks"]+=1
                # Sum-of-cross-pairs bound, with several values of j.
                R=sum(sum(x!=y for x,y in zip(X,Y))>=2 for X,Y in combinations(U,2))
                lengths=[len(line) for key,line in rows.items() if key not in keep]
                assert 2*R>=sum((w-1)*(h-w) for w in lengths)
                P=sum(comb(w,2) for w in lengths)
                for j in range(1,5):
                    if (2*j+1)*L<=h: assert 2*j*P<=R
                Cstar=min([C]+[len(rows[k]) for k in keep])
                for n in range(h+1):
                    q,t=divmod(n,Cstar)
                    packed=[Cstar]*q+([t] if t else [])+[1]*(h-n)
                    add=frozenset(step(step(p,a,e+i),v,z) for i,w in enumerate(packed) for z in range(w))
                    G=(T-U)|add
                    assert len(G)==len(T) and legal(G)
                    assert legal(G|{step(p,a,e+len(packed))})
                    stats["packed_exchanges"]+=1
                    stats["positive_retention"]+=int(bool(keep))
                    # An uncapped comparison is sometimes invalid.
                    unguarded=frozenset(step(step(p,a,e),v,z) for z in range(h))
                    if n==h and h<=basecap and not legal((T-U)|unguarded):
                        stats["uncapped_rejections"]+=1
                        stats["inactive_corner_rejections"]+=int(not keep and all(y not in T for y in other))
    stats["settings"]+=1

if __name__=="__main__":
    for a,b in [(1,1),(2,1),(1,2),(0,2)]:
        test(a,b)
    print(json.dumps(stats,sort_keys=True,indent=2))
