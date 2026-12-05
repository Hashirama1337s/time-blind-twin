"""Exact witness: a 3-qubit local-unitary invariant that is ODD under complex conjugation.
I_(s2,s3)(psi) = sum prod_k rho23[(b_k,c_k),(b_{s2(k)},c_{s3(k)})],  rho23 = Tr_1 |psi><psi|  (k = 1..m copies).
It is a polynomial LU invariant (index contraction); conj(I_(s2,s3)) = I_(s2^-1,s3^-1).
If Im I != 0 for some psi, then psi and conj(psi) are not local-unitary equivalent, and Im I separates T from its twin.
Gaussian-integer psi, exact Python ints."""
import itertools, random, sys
def cm(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def inv_val(psi, s2, s3):
    m=len(s2)
    rho={}
    for b,c,b2,c2 in itertools.product(range(2),repeat=4):
        acc=(0,0)
        for a in range(2):
            x=psi[a*4+b*2+c]; y=psi[a*4+b2*2+c2]
            acc=(acc[0]+x[0]*y[0]+x[1]*y[1], acc[1]+x[1]*y[0]-x[0]*y[1])
        rho[(b,c,b2,c2)]=acc
    tot=(0,0)
    for idx in itertools.product(range(2),repeat=2*m):
        b=idx[:m]; c=idx[m:]
        p=(1,0)
        for k in range(m):
            e=rho[(b[k],c[k],b[s2[k]],c[s3[k]])]
            if e==(0,0): p=(0,0); break
            p=cm(p,e)
        tot=(tot[0]+p[0],tot[1]+p[1])
    return tot
random.seed(9601)
psi=[(random.randint(-3,3),random.randint(-3,3)) for _ in range(8)]
print("psi =",psi)
found=None
for m in (4,5,6):
    perms=list(itertools.permutations(range(m)))
    random.shuffle(perms)
    tries=0
    for s2 in perms[:40]:
        for s3 in perms[40:60]:
            tries+=1
            v=inv_val(psi,s2,s3)
            if v[1]!=0:
                found=(m,s2,s3,v); break
        if found: break
    print(f"m={m}: tried {tries} permutation pairs, found={found}")
    if found: break
if found:
    m,s2,s3,v=found
    cpsi=[(x,-y) for x,y in psi]
    print("I(psi) =",v," I(conj psi) =",inv_val(cpsi,s2,s3))
