"""Deterministic extra audit with several blockers, tied high coordinates
and up to three new low coordinates. Only tests geometry and admissibility.
"""
from collections import Counter
from functools import lru_cache
import random,json
if not __debug__:raise SystemExit("Enable assertions")
rng=random.Random(30122026)
stats=Counter()

def test(a,g,b,m):
    v=a+g
    u=v-1
    ell=v+b
    top=120
    def le(x,y):
        return all(s<=t for s,t in zip(x,y))
    def change(x,i,k):
        return x[:i]+(x[i]+k,)+x[i+1:]
    def proj(x):
        return x[:v]+x[v+1:]
    def moves(x,s):
        for i in range(ell):
            if s==1 and x[i]<(top if i+1==ell else x[i+1]):
                yield change(x,i,1)
            if s==-1 and x[i]>(0 if not i else x[i-1]):
                yield change(x,i,-1)
    ps=[]
    for i in range(m):
        hi=top-7-i
        tail=tuple(sorted(rng.randint(hi,top) for _ in range(b-1)))
        ps.append((0,)*(a-1)+(i,)*(g+1)+(hi,)+tail)
    @lru_cache(None)
    def missing(x):
        old=x[:a]+x[v:]
        return any(le(p[:a]+p[v:],old) for p in ps)
    @lru_cache(None)
    def pred(x):
        return frozenset(y for y in moves(x,-1) if missing(y))
    assert all(not pred(p) for p in ps)
    # Grow a global shifted diagram from an arbitrary subset of corners.
    T=set()
    available=set(ps)
    for _ in range(rng.randint(12,48)):
        x=rng.choice(sorted(available))
        available.remove(x)
        T.add(x)
        available.update(y for y in moves(x,1) if pred(y)<=T and y not in T)
    for p in ps:
        region={x for x in T if le(p,x)}
        if not region:continue
        obs=[x for x in ps if x!=p and le(proj(x),proj(p))]
        natural=(p[v+1] if b>1 else top)-p[v]+1
        C=min([natural]+[x[v]-p[v] for x in obs])
        assert C>=1
        stats["regions"]+=1
        stats["multiple_earlier_constraints"]+=int(len(obs)>1)
        stats["multiple_new_coordinates"]+=int(g>1)
        stats["tied_upper"]+=int(natural==1 and b>1)
        rows=Counter(proj(x) for x in region)
        keep=set()
        while len(keep)<len(rows):
            U={x for x in region if proj(x) not in keep}
            h=len(U)
            cs=min([C]+[rows[x] for x in keep])
            e=0
            while proj(change(p,u,e)) in keep:e+=1
            base=T-U
            assert all(pred(z)<=base for z in base)
            for n in {0,h,rng.randint(0,h)}:
                q,t=divmod(n,cs)
                heights=[cs]*q+([t] if t else [])+[1]*(h-n)
                X=set(base)
                for j,height in enumerate(heights):
                    for z in range(height):
                        x=change(change(p,u,e+j),v,z)
                        assert x not in X and pred(x)<=X
                        X.add(x)
                assert len(X)==len(T)
                assert pred(change(p,u,e+len(heights)))<=X
                stats["ordered_moves"]+=1
            avail=rows.keys()-keep
            minima=[y for y in avail if not any(z!=y and le(z,y) for z in avail)]
            chosen=max(sorted(minima),key=lambda y:rows[y])
            keep.add(chosen)
    stats["diagrams"]+=1
if __name__=="__main__":
    for i in range(216):
        test(1+i%2,1+(i//2)%3,1+(i//6)%3,3+(i//18)%6)
    print(json.dumps(stats,sort_keys=True,indent=2))
