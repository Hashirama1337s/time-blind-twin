# Referee check: count zeros of delta on the spectral curve for random symmetric W (2d x 2d), mod p.
# System (affine charts eps=(1,e), a=(1,s), r=(1,r2..rd), b=(0,1)): r^T P(eps,a)=0 (d eqs), r^T Q(eps,b) r=0.
# Prediction of PROOF-GAP3-v2 Sec 7: 2d(d-1) solutions (4, 12, 24 for d=2,3,4).
import sys, random
from sympy import symbols, groebner, Matrix, GF, Poly
p = 32003
def run(d, seed):
    rnd = random.Random(seed)
    n = 2*d
    W = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            W[i][j] = W[j][i] = rnd.randrange(p)
    blk = lambda j, k: Matrix(d, d, lambda i, l: W[j*d+i][k*d+l])
    e, s = symbols('e s')
    rs = symbols('r2:%d' % (d+1))
    r = Matrix([1] + list(rs))
    eps = [1, e]; a = [1, s]
    P = sum((eps[j]*a[k]*blk(j, k) for j in range(2) for k in range(2)), Matrix.zeros(d, d))
    Q = eps[0]*blk(0, 1) + eps[1]*blk(1, 1)
    eqs = list((r.T*P)) + [(r.T*Q*r)[0]]
    gens = [e, s] + list(rs)
    G = groebner([x.expand() for x in eqs], *gens, modulus=p, order='grevlex')
    # count standard monomials (zero-dim check)
    lead = [Poly(g, *gens, modulus=p).monoms(order='grevlex')[0] for g in G.exprs]
    # enumerate standard monomials up to a degree bound
    from itertools import product
    B = 30
    cnt = 0
    def divisible(m):
        return any(all(m[i] >= l[i] for i in range(len(m))) for l in lead)
    # zero-dim requires pure power of each var among leads
    for i in range(len(gens)):
        if not any(l[i] > 0 and sum(l) == l[i] for l in lead):
            return 'not zero-dim'
    maxdeg = [min(l[i] for l in lead if l[i] > 0 and sum(l) == l[i]) for i in range(len(gens))]
    for m in product(*[range(md) for md in maxdeg]):
        if not divisible(m):
            cnt += 1
    return cnt
for d in [int(x) for x in sys.argv[1].split(',')]:
    for seed in (1, 2):
        print('d', d, 'seed', seed, 'count', run(d, seed), 'predicted', 2*d*(d-1), flush=True)
