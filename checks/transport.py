"""Integer tests of the error estimates for a matched pair of cells.
Use the actual binomial capacities. No asymptotic threshold is tested."""
from collections import Counter
from math import comb
from random import Random
import json

if not __debug__:
    raise SystemExit("Enable assertions.")
rng=Random(170119)
stats=Counter()

def vec(m,budget):
    cuts=sorted([0,budget]+[rng.randint(0,budget) for _ in range(m)])
    return tuple(b-a for a,b in zip(cuts,cuts[1:]))[:-1]

def test(r,j,A,B,h,x,y):
    K=4*(r+1)
    V=comb(B+j,j)
    def cell(x):
        a=x[A-1]
        b=x[A] if A<len(x) else 0
        z=b-a
        cap=comb(B+j+z,j)
        score=2*sum(x)+j*(a+b)
        return cap,score,z
    u,s,z=cell(x)
    v,t,w=cell(y)
    d=sum(abs(a-b) for a,b in zip(x,y))
    assert max(sum(x),sum(y))<=2*h
    assert min(u,v)*4>=3*V and max(u,v)<=2*V
    assert B*abs(v-u)<=4*r*d*V
    assert B*abs(B*(v-u)-V*j*(w-z))<=K**4*h*d*V
    assert B*abs(t*v-s*u-V*(t-s))<=K**4*h*d*V
    stats["pairs"]+=1
    stats["unit_moves"]+=int(d==1)
    stats["one_sided"]+=int(A==len(x))
    stats["nonlinear_capacity"]+=int(B*(v-u)!=V*j*(w-z))
    stats["same_capacity"]+=int(x!=y and u==v)

if __name__=="__main__":
    for r in range(3,13):
        for j in range(1,r):
            for A in range(1,r-j+1):
                for h in (1,7,97,10**6,10**40):
                    for step in range(40):
                        B=32*r*h+rng.randint(0,h)
                        x=vec(r-j,h)
                        if step%2:
                            i=rng.randrange(r-j)
                            y=x[:i]+(x[i]+1,)+x[i+1:]
                        else:
                            y=vec(r-j,2*h)
                        test(r,j,A,B,h,x,y)
    print(json.dumps(stats,sort_keys=True,indent=2))
