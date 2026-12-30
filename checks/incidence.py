"""Exhaustive tests of the finite incidence encoding.
No dependencies outside the standard library. All labels use zero-based letters.
"""
from collections import Counter
from itertools import combinations
from math import comb
import json

if not __debug__:
    raise SystemExit("Enable assertions")

counts=Counter()

def move(y,a,b):
    assert a in y and b not in y
    return tuple(sorted((set(y)-{a})|{b}))

def check_graph(n,r):
    words=list(combinations(range(n),r))
    edges=[(y,a,b,move(y,a,b)) for y in words for a in y for b in range(a) if b not in y]
    # An exchange is only legal if its target letter is absent.
    assert len(edges)*2==comb(n,r)*r*(n-r)
    for j in range(1,r):
        for A in range(r-j+1):
            B=r-A-j
            spec=tuple(range(A))+tuple(range(A+j,r))
            index={y:tuple(y[k]-k for k in spec) for y in words}
            codes=set()
            for y,alpha,beta,z in edges:
                if index[y]==index[z]:continue
                k=z.index(beta)
                if k in spec:
                    code=(0,y,y.index(alpha),spec.index(k),beta)
                    _,source,i,l,g=code
                    target=move(source,source[i],g)
                    assert g==index[z][l]+spec[l]
                    counts["direct"]+=1
                else:
                    gamma=z[A+j]
                    assert B>0 and gamma==y[A+j-1] and beta<gamma<alpha
                    other=move(y,gamma,beta)
                    assert index[other]==index[y]
                    assert all(p<=q for p,q in zip(other,y))
                    code=(1,other,other.index(beta)-A,other.index(alpha)-(A+j),gamma)
                    _,word,i,l,g=code
                    assert 0<=i<j and 0<=l<B
                    assert g==index[z][A]+A+j
                    source=move(word,word[A+i],g)
                    target=move(word,word[A+j+l],g)
                    counts["through_middle"]+=1
                assert (source,target)==(y,z)
                assert code not in codes
                codes.add(code)
            counts["splits"]+=1
            if not A or not B:counts["one_end_empty"]+=1
    counts["graphs"]+=1
    counts["edges_per_orientation"]+=len(edges)

def box_cases(n,r,A,B):
    # Test the edge loss of putting back distant words. Choose a lower ideal J
    # of whole cells, a larger word ideal Z, and shrink the box part of J
    # while keeping a whole-cell ideal K. Reverse and complement each edit too.
    j=r-A-B
    words=list(combinations(range(n),r))
    spec=tuple(range(A))+tuple(range(r-B,r))
    ix={w:tuple(w[i]-i for i in spec) for w in words}
    weight={w:sum(w)-comb(r,2) for w in words}
    edges=[(y,move(y,a,b)) for y in words for a in y for b in range(a) if b not in y]
    degree=r*(n-r)
    def score(F):
        hist=Counter(y[:i]+y[i+1:] for y in F for i in range(r))
        return 2*sum(comb(m,2) for m in hist.values())
    def reverse(X):
        return {tuple(n-1-c for c in reversed(y)) for y in X}
    allwords=set(words)
    for p in set(ix.values()):
        J={w for w in words if sum(ix[w])<=sum(p)}
        K={w for w in J if ix[w]!=p}
        for H in range(3):
            inner={w for w in words if max(abs(x-y) for x,y in zip(ix[w],p))<=H}
            Z=J|{w for w in words if weight[w]<=sum(p)+j*(n-r)//2+2}
            D=Z-J-inner
            if not D:continue
            bad=sum(1 for y,z in edges if y in D and z in inner)
            assert bad<=(r*(A+B)+j*B)*(2*H+1)*len(D)
            present=K|D
            missing=sum(1 for y,z in edges if y in D and z not in present)
            assert missing<=bad
            loss=2*sum(weight[y] for y in D)-(score(K|D)-score(K))
            assert loss==2*missing
            # Under reversal and complement the signed change is the same
            # after correcting by twice the graph degree per word.
            base=reverse(allwords-K)
            end=base-reverse(D)
            assert score(end)-score(base)+2*degree*len(D)==score(K|D)-score(K)
            counts["signed_cases"]+=2
            counts["strict_losses"]+=2*int(loss>0)
            counts["outside_to_inside"]+=bad

if __name__=="__main__":
    for n in range(4,13):
        for r in range(2,min(n-1,7)+1):
            check_graph(n,r)
    for r in (3,4,5):
        for j in range(1,r):
            for A in range(1,r-j+1):
                box_cases(9,r,A,r-j-A)
    print(json.dumps(counts,sort_keys=True,indent=2))
