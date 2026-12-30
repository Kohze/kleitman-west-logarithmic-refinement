"""Independent finite tests for signed residuals and the obstruction in R17.
Model ground in normalized tuple coordinates x_i - i. Each test actually
forms the complete families, obtains edges via (r-1)-subset incidence, finds
maximum-contact lines and checks both signed edits. No paper code imported.
"""
from itertools import combinations
from pathlib import Path
from collections import Counter
import json
import numpy as np
from math import comb
if not __debug__:raise SystemExit("Require assertions")

def graph(N,r):
    W=list(combinations(range(1,N+1),r))
    x=np.array(W,dtype=int)-np.arange(1,r+1)
    ids={c:i for i,c in enumerate(combinations(range(1,N+1),r-1))}
    lines=np.array([[ids[c] for c in combinations(w,r-1)] for w in W])
    def counts(F):
        return np.bincount(lines[F].ravel(),minlength=len(ids))
    def score(F):
        c=counts(F)
        return int(c@(c-1))//2
    return x,lines,counts,score

def all_ideals(A,b,d,cap,maxq):
    # Shifted cells if projected offsets form a down-set. At a new
    # smallest low entry, a cap can be imposed by an earlier missing pair.
    curr={frozenset()}
    for q in range(maxq):
        nxt=set()
        for T in curr:
            def dec(x,i):return x[:i]+(x[i]-1,)+x[i+1:]
            def legal(x):
                return all(x[i]<=x[i+1] for i in range(A+b-1) if i!=A-1) and (not b or (x[-1]<d and x[A]<cap))
            c={(0,)*(A+b)}
            for y in T:
                for i in range(A+b):c.add(y[:i]+(y[i]+1,)+y[i+1:])
            for w in c-T:
                if legal(w) and all(dec(w,i) in T for i,u in enumerate(w) if u and legal(dec(w,i))):
                    nxt.add(T|{w})
        curr=nxt
        yield from curr

def test(r,b,B,d,cap,maxq):
    A=r-b-1
    assert A>=1
    low=int(A>=2)
    high=B+low-1
    p=(low,)*A+(high,)*b
    N=high+r+(d-1 if b else 0)
    x,lines,counts,score=graph(N,r)
    w=x.sum(axis=1)
    m=sum(p)+low
    center=2*m+B-1
    F=(x[:,0]<low)
    if b:F=(x[:,A+1]<high)|(F&(x[:,A+1]<high+cap))
    eF=score(F)
    assert eF==w[F].sum()
    project=np.delete(x,A,axis=1)-np.array(p)
    cells={}
    for i,rec in enumerate(map(tuple,project)):
        if not F[i] and min(rec)>=0:cells.setdefault(rec,[]).append(i)
    out=Counter()
    def change(J,c,s,t,contact):
        # realize a clique by choosing one (r-1)-line, independently of the paper's choice
        candidates=np.flatnonzero((J==(s<0))&(c==contact))
        a=np.bincount(lines[candidates].ravel())
        chosen=candidates[np.any(lines[candidates]==a.argmax(),axis=1)]
        assert len(chosen)>=t,(r,b,B,d,cap,s,t,len(chosen))
        return chosen[:t] if s>0 else chosen[::-1][:t]
    curves={}
    for T in all_ideals(A,b,d,cap,maxq):
        J=F.copy()
        delta=vol=0
        for v in T:
            lo=v[A-1]
            hi=v[A] if b else 0
            L=B+hi-lo
            assert len(cells[v])==L
            delta+=(2*sum(v)+lo+hi)*L
            vol+=L
            J[cells[v]]=True
        e=score(J)
        assert e==w[J].sum() # equality iff each downward exchange is present
        assert vol==J.sum()-F.sum() and delta==2*(e-eF)-center*vol
        c=counts(J)[lines].sum(axis=1)-r*J
        out['diagrams']+=1
        curves[T]=(vol,{0:delta})
        for s in (-1,1):
            contact=int(c[J].min() if s<0 else c[~J].max())
            offset=contact-(m+B-1 if s<0 else m)
            trial=J.copy()
            for h,j in enumerate(change(J,c,s,B//2,contact),1):
                trial[j]=(s>0)
                t=s*h
                val=2*(score(trial)-eF)-center*(vol+t)
                assert val==delta-B*abs(t)+t*t+2*t*offset
                curves[T][1][t]=val
                out['add' if s>0 else 'delete']+=1
    for T,(vol,values) in curves.items():
        P=frozenset((0,)*(A-1)+(i,)+(0,)*b for i in range(len(T)))
        newvol,other=curves[P]
        z=vol-newvol
        assert z==comb(len(T),2)+sum((v[A] if b else 0)-v[A-1] for v in T)>=0
        if P==T:continue
        for t in values:
            if t+z in other:
                assert vol+t==newvol+t+z
                out['matched_sizes']+=1
                if t<0<t+z:out['cross_zero']+=1
    if b==1 and A==2 and cap==1:
        # Without the cap, substituting a j-line of length 2 is illegal.
        bad=F.copy()
        for v in [(0,0,0),(0,0,1)]:bad[cells[v]]=True
        assert score(bad)<w[bad].sum()
        out['uncapped_failure_reproduced']+=1
    return dict(r=r,b=b,B=B,d=d,cap=cap,N=N,**out)
if __name__=="__main__":
    results=[]
    for r,b,d,cap in [(3,1,4,4),(4,1,3,1),(4,1,4,2),(4,1,4,4),(5,0,1,1),(5,1,4,2),(5,2,4,2),(5,2,4,4),(5,3,4,4)]:
        row=test(r,b,12,d,cap,5)
        results.append(row)
        print(row,flush=True)
    Path(__file__).with_name("residuals.json").write_text(json.dumps(results,indent=2))
