"""Finite incidence and projected-predecessor checks for the last refinement."""
from collections import Counter, defaultdict
from itertools import product
from math import comb
from pathlib import Path
import json

if not __debug__:
    raise SystemExit("Enable assertions")


def below(x,y):
    return all(a<=b for a,b in zip(x,y))


def omit(x,i):
    return x[:i]+x[i+1:]


def layer(U,V,s,u,v,B,record):
    h=len(U)
    e=sum(not any(omit(x,u)) for x in V)
    assert e<=s
    K=comb(h,2)+e*h
    assert all(sum(x)<=h+s for x in U)
    assert sum(x[u] for x in U)<=K
    pair=0
    families=[]
    for i in range(len(next(iter(U)))):
        lines=defaultdict(list)
        for x in U:
            lines[omit(x,i)].append(x[i])
        families.append(lines)
        for coord,xs in lines.items():
            first=min(xs)
            assert max(xs)-first+1==len(xs)
            if i==v:
                assert first==0
            assert first<=s or comb(first-s+2,2)<=h+s*(first-s+1)
            pair+=comb(len(xs),2)
    R=comb(h,2)-pair
    assert R>=0
    W=max(map(len,families[v].values()))
    assert R>=(W-1)*(h-W)
    P=sum(comb(len(a),2) for a in families[v].values())
    if W*3<=h:
        assert 4*P<=3*R
    # Compare sums of all individual word weights with the formula.
    lhs=rhs=0
    for x in U:
        t=B+x[v]-x[u]
        assert t>0
        lhs+=sum(2*(sum(x)+x[u]+z)-B+1 for z in range(t))
        rhs+=(2*sum(x)+x[u]+x[v])*t
    assert lhs==rhs
    z=K+sum(x[v]-x[u] for x in U)
    assert z>=0
    old=sum(2*sum(x)+x[u]+x[v] for x in U)
    assert 3*K-old-z==2*(K-sum(sum(x)+x[v] for x in U))
    record["steps"]+=1
    record["cells"]+=h
    record["pairs"]+=comb(h,2)
    remaining=families[v]
    axis=max(remaining,key=lambda p:len(remaining[p]))
    lower=[p for p in remaining if below(p,axis)]
    p=min(lower,key=lambda p:(sum(p),p))
    assert not any(below(a,p) and a!=p for a in remaining)
    if v+1<len(next(iter(U))):
        a=axis[v]
        assert min(a,W//2)+1<=s+2*h//W
        assert len(remaining[p])>=W-a
    else:
        assert len(remaining[p])>=W
    if 3*W>=h and h>36*(s+1):
        assert len(remaining[p])*4>=h
        record["longChecks"]+=1
    return {x for x in U if omit(x,v)==p}


def run():
    record=Counter()
    for n in (3,4,5):
        for v in range(1,n):
            u=v-1
            for gap in (0,1,3):
                grid=[x for x in product(range(4),repeat=n)
                      if all(i==u or x[i]<=x[i+1]+gap for i in range(n-1))]
                # Low-high separation B, gaps inside the blocks as specified.
                for slope in range(n):
                    for radius in (3,5,8,11,15):
                        U={x for x in grid if sum(x)+2*x[slope]<=radius}
                        V=set()
                        s=0
                        record["regions"]+=1
                        while U:
                            take=layer(U,V,s,u,v,13,record)
                            U-=take
                            V|=take
                            s+=1
                            if s>=7:
                                break
    for n in (3,4,5):
        for v in range(1,n):
            for m in (120,240,480):
                U=set()
                for z in range(m):
                    for a in range(1+int(z<m//3)+int(z<m//8)):
                        U.add(tuple(z if i==v else a if i==v-1 else 0
                                    for i in range(n)))
                # In these regions the upper gap after v exceeds m.
                record["regions"]+=1
                V=set()
                s=0
                while U:
                    take=layer(U,V,s,v-1,v,13,record)
                    U-=take
                    V|=take
                    s+=1
    return dict(record)


if __name__=="__main__":
    result=run()
    dest=Path(__file__).resolve().parents[1]/"evidence"/"last-lines-extended.json"
    if dest.exists():
        assert json.loads(dest.read_bytes())==result
    else:
        dest.write_text(json.dumps(result,indent=2)+"\n",encoding="ascii")
    print(result)
