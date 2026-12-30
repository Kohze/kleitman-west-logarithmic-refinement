"""Exact coefficient checks for the numerical margins in the finite line count.

Each entry is a Laurent polynomial in K. Multiply by a nonnegative power
of K, substitute K = 12 + z, and verify nonnegative coefficients with
a positive constant. Thus a test covers every real K >= 12.
The reduction to each margin and the structural arguments are paper proofs.
"""
from collections import defaultdict
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json

if not __debug__:
    raise SystemExit("Enable assertions.")


class Laurent:
    def __init__(self, x):
        if isinstance(x, Laurent):
            self.coef = x.coef
            return
        if not isinstance(x, dict):
            x = {0:x}
        assert all(isinstance(d,int) and isinstance(v,(int,Q)) for d,v in x.items())
        self.coef = {d:Q(v) for d,v in x.items() if v}

    def __add__(self, other):
        a = defaultdict(Q,self.coef)
        for i,b in Laurent(other).coef.items():
            a[i] += b
        return Laurent(a)

    __radd__=__add__

    def __neg__(self):
        return Laurent({k:-v for k,v in self.coef.items()})

    def __sub__(self, other):
        return self+(-Laurent(other))

    def __rsub__(self,other):
        return Laurent(other)+(-self)

    def __mul__(self, other):
        a = defaultdict(Q)
        for i,b in self.coef.items():
            for k,c in Laurent(other).coef.items():
                a[i+k] += b*c
        return Laurent(a)

    __rmul__=__mul__

    def __pow__(self,p):
        assert isinstance(p,int) and len(self.coef)==1
        (i,x), = self.coef.items()
        return Laurent({p*i:x**p})

    def __truediv__(self,d):
        return self*Laurent(d)**-1

    def __rtruediv__(self,n):
        return Laurent(n)*self**-1

report={}
def positive(label, value):
    """Prove strict positivity even at the left endpoint."""
    c=Laurent(value).coef
    assert c and label not in report
    shift=max(0,-min(c))
    a=defaultdict(Q)
    for i,x in c.items():
        k=i+shift
        for j in range(k+1):
            a[j] += x*comb(k,j)*12**(k-j)
    assert a[0]>0 and min(a.values())>=0, label
    report[label]=[shift,max(a),sum(x>0 for x in a.values())]

K=Laurent({1:1})
H=K**100
P=K**12
# r,j <= R. The ratios h/B <= Z and (s+1)/h <= U hold in comparisons.
R=K/4
Z=H**-2
U=H**-1
tau=1/(8*K)
err=K**-45
small=K**-35
positive("box_volume", Q(1,4)-20*R*Z)
positive("capacity_derivative", K**4-161*R**2)
positive("score_derivative", K**4-16*R*(R+2))
positive("volume_displacement", Q(1,20)-16*R*Z)
positive("signed_ground", K**4-20*R-160*R**2)
positive("box_linear_term", K**2-20*R)
positive("record_cost", K**4-84*R**2)
positive("change_in_one_cell", K**2-20)
positive("partial_endpoints",20*K**2-2*(2*K**2+4*R))
positive("charge_absorption",K**6-5*K**4-20*K**2)
positive("matched_error",P-K**6*(1+4*R)-2*K**4)
positive("all_offsets", err-R*(3*U+2*K**-50))
positive("pair_error", K**-40-err-P*(U+4*Z))
positive("short_rows",K-1-2*R)
positive("average",Q(1,2)-4*K**-40)
positive("defect",small*(1/(2*R)-U)-2*K**-40)
positive("direction_excluded",1-small-1/K)
positive("parallel_axis",1-2*small-2*U)
positive("neutral_gain",(1-U)/2-2*small-2*err-Q(1,3))
positive("neutral_budget",Q(1,3)-4*P*Z-Q(1,4))
positive("neutral_residual",17*P**2-P-16*P**2)
positive("absorb_short",Q(1,2)-small-U-R*(small+U)/2-err-4*P*Z)
positive("short_exceptions",K**26-2*(1+17*P**2))
positive("peel_drop",1/(16*K**2)-(1+2*K)*U)
positive("retained_length",1/K-1/(16*K**2)-1/(2*K))
positive("two_line_floor",1/(16*K**2)-U)
positive("two_line_tail",1/(256*K**4)-1/(2*K**8)-1/(512*K**4))
positive("packing_gain",1/(512*K**4)-(1+R)*(K**8*U+err)-K**-8)
positive("packing_price",K**-8-P*(U+4*Z))
positive("unique_longest",1-2*tau-1/(16*K**2))
positive("absorb_long",Q(1,2)-tau-U-err-R*(tau+U)-4*P*Z)
positive("translation_s",1-2*P*Z)
positive("long_exceptions",K**26-2*(2*P+R+2))
positive("terminal_cap",H-K**26-1)
positive("inherited_excess",1/K-1/(16*K**2)-1/(2*K)-1/(4*K))
positive("support_ratio",(1-2*tau)-(1+1/(4*K))*(1-1/(2*K)))
positive("bernoulli",1+8*K**2/(4*K)-2*K)
L=16*K**2
positive("projection_budget",L-8*K**2-1-4*K)
positive("total_frontier",K**110-1-(2*R+1)*(L+1)*(1+4*K*H))
positive("return_cost",K**120-K**110-1)
positive("terminal_cost",K**120-1-(R+1)*(2*R+1)-R-1)

if __name__=="__main__":
    result={"checks":len(report),
            "columns":["clearing power","translated degree","positive coefficients"],
            "positive_margins":report}
    print(json.dumps(result,indent=2,sort_keys=True))
