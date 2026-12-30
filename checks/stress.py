"""Independent stress tests of the partial-cell and translation estimates.
These are finite arithmetic checks, not tests of the claimed limiting structure.
"""
from pathlib import Path
from math import comb
from collections import Counter,defaultdict
import csv,json
if not __debug__:raise SystemExit("Enable assertions")
cnt=Counter()
data=defaultdict(list)
for row in csv.DictReader((Path(__file__).resolve().parents[1]/"evidence"/"maxima_through_13.csv").open()):
    w,j,z,e=(int(row[f]) for f in ('n','r','m','edges'))
    assert len(data[w,j])==z
    data[w,j].append(e)

def signed(j,w,dx,z):
    # Old partial size z, signed. Coefficient after removing the
    # reference cell charge is 2*dx - j*(w-j). Check for deletion
    # independently by the score at full volume minus |z|.
    d=j*(w-j)
    vals=data[w,j]
    N=comb(w,j)
    assert len(vals)==N+1
    change=2*dx-d
    if z>=0:
        actual=change*z+2*vals[z]
    else:
        actual=2*(vals[N+z]-vals[N])+change*z
    assert actual==2*vals[abs(z)]-d*abs(z)+2*dx*z
    return actual

def crossing():
    # One freely removable and one freely addable cell, with different
    # widths and centered mean offsets. The common full state has value 0.
    for j in range(1,7):
        for w in range(2*j,13):
            v=w+1
            L=comb(w,j)
            U=comb(v,j)
            low=[signed(j,w,-1,-z) for z in range(L+1)]
            high=[signed(j,v,2,z) for z in range(U+1)]
            def error(W):return (j-1)*(W-j)*comb(W-1,j-1)
            for x in {1,L,max(1,L//2),max(1,L//3)}:
                for y in range(1,U+1):
                    assert abs(high[y]-low[x])<=(w-j+2)*x+(v-j+4)*y+error(w)+error(v)
                    cnt["crossings"]+=1
            for z in range(L+1):
                available=data[w,j][z]
                larger=data[v,j][z]
                assert available<=larger
                # average number of removed words is j*z/v
                assert v*(larger-available)<=j*(v-j)*j*z
                cnt["common_size_ground_changes"]+=1

def row(B,j,L,u,rest):
    # Sum volumes and doubled centered weights analytically along v.
    start=B+j-u
    count=comb(start+L,j+1)-comb(start,j+1)
    first=(j+1)*(comb(start+L,j+2)-comb(start,j+2))+(j-start)*count
    score=((j+2)*u+2*rest)*count+(j+2)*first
    if L<=80:
        assert count==sum(comb(start+z,j) for z in range(L))
        assert score==sum(comb(start+z,j)*((j+2)*(u+z)+2*rest) for z in range(L))
    return count,score

def translation():
    for j in range(1,10):
        for L in (9,17,50,101,500,5000,10**5,10**8):
            for B in (20*(j+1)*L,80*(j+1)*L,L*L+20*(j+1)*L):
                V=comb(B+j,j)
                for u in range(5):
                    for rest in range(4):
                        n,p=row(B,j,L,u,rest)
                        for e in range(5):
                            m,q=row(B,j,L,e,0)
                            dist=abs(e-u)+rest
                            # Matched changes in normalized volume are
                            # -j*(e-u)*L/B plus O_j(dist*L^2/B^2).
                            errV=abs(B*(m-n)+V*j*(e-u)*L)
                            assert errV*B<=4*(j+1)**2*dist*V*L*L
                            errS=abs((q-p)-V*L*((j+2)*(e-u)-2*rest))
                            assert errS*B<=10*(j+2)**2*dist*V*L*L
                            cnt["translated_lines"]+=1
                            cnt["large_squared_length"]+=int(L*L>B)

if __name__=="__main__":
    crossing()
    translation()
    print(json.dumps(cnt,sort_keys=True,indent=2))
