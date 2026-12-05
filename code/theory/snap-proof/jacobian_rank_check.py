"""Exact Jacobian-rank check for Lemma T2 (PROOF-SNAP.md).

Reading map: t=[W] -> Q_i(t,v_k) = Tr[(Tr_{not i} W^+ v v^+ W)^2]  (unnormalised purity).
Jacobian at the reference TPS W=1 along the Cayley chart W=(1-iK)(1+iK)^{-1}:
    dQ_i/dK_j = 4i Tr(K_j [P, A_i]),   P = v v^+,  A_i = rho_i (x) 1 (embedded at site i).
All entries are integers when the v_k are Gaussian-integer vectors.
rank over F_p <= rank over Q <= D, so rank_p == D certifies rank_Q == D.
Gaussian integers are stored as (re, im) pairs of Python ints: exact.
"""
import random, sys

def cmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def cadd(a, b): return (a[0]+b[0], a[1]+b[1])
def csub(a, b): return (a[0]-b[0], a[1]-b[1])
def conj(a): return (a[0], -a[1])
Z = (0, 0)

def matmul(X, Y):
    n = len(X); m = len(Y[0]); k = len(Y)
    R = [[Z]*m for _ in range(n)]
    for i in range(n):
        for l in range(k):
            x = X[i][l]
            if x == Z: continue
            row = Y[l]
            for j in range(m):
                if row[j] != Z:
                    R[i][j] = cadd(R[i][j], cmul(x, row[j]))
    return R

def digits(idx, n, d):
    out = []
    for _ in range(n):
        out.append(idx % d); idx //= d
    return out[::-1]  # site 0 is most significant

def reduced(v, n, d, site):
    N = d**n
    rho = [[Z]*d for _ in range(d)]
    for a in range(N):
        da = digits(a, n, d)
        for b in range(N):
            db = digits(b, n, d)
            if all(da[s] == db[s] for s in range(n) if s != site):
                rho[da[site]][db[site]] = cadd(rho[da[site]][db[site]], cmul(v[a], conj(v[b])))
    return rho

def embed(rho, n, d, site):
    N = d**n
    A = [[Z]*N for _ in range(N)]
    for a in range(N):
        da = digits(a, n, d)
        for b in range(N):
            db = digits(b, n, d)
            if all(da[s] == db[s] for s in range(n) if s != site):
                A[a][b] = rho[da[site]][db[site]]
    return A

def jac_rows(v, n, d):
    N = d**n
    P = [[cmul(v[a], conj(v[b])) for b in range(N)] for a in range(N)]
    rows = []
    sites = [0] if n == 2 else list(range(n))  # n=2: Q_0 == Q_1 (Schmidt)
    for s in sites:
        A = embed(reduced(v, n, d, s), n, d, s)
        PA = matmul(P, A); AP = matmul(A, P)
        C = [[csub(PA[a][b], AP[a][b]) for b in range(N)] for a in range(N)]
        row = []
        # Hermitian basis: E_aa ; E_ab+E_ba ; i(E_ab-E_ba)  (a<b)
        for a in range(N):
            t = C[a][a]                       # Tr(E_aa C)
            row.append(cmul((0, 4), t))
        for a in range(N):
            for b in range(a+1, N):
                t = cadd(C[b][a], C[a][b])    # Tr((E_ab+E_ba) C)
                row.append(cmul((0, 4), t))
                t = cmul((0, 1), csub(C[b][a], C[a][b]))  # Tr(i(E_ab-E_ba) C)
                row.append(cmul((0, 4), t))
        for e in row:
            assert e[1] == 0, "Jacobian entry not real"
        rows.append([e[0] for e in row])
    return rows

def rank_mod_p(M, p):
    M = [[x % p for x in r] for r in M]
    rank = 0; cols = len(M[0]); rws = len(M)
    for c in range(cols):
        piv = None
        for r in range(rank, rws):
            if M[r][c]:
                piv = r; break
        if piv is None: continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][c], p-2, p)
        M[rank] = [(x*inv) % p for x in M[rank]]
        for r in range(rws):
            if r != rank and M[r][c]:
                f = M[r][c]
                M[r] = [(x - f*y) % p for x, y in zip(M[r], M[rank])]
        rank += 1
    return rank

def main(n, d, nvec, seed, p=2**61-1):
    random.seed(seed)
    N = d**n
    D = N*N - n*(d*d-1) - 1
    J = []
    for _ in range(nvec):
        v = [(random.randint(-3, 3), random.randint(-3, 3)) for _ in range(N)]
        J += jac_rows(v, n, d)
    r = rank_mod_p(J, p)
    print(f"n={n} d={d} N={N} D={D} vectors={nvec} scalar_readings={len(J)} "
          f"columns={len(J[0])} rank_mod_p={r}  certified rank_Q>={r}  (rank_Q<=D always)")

if __name__ == "__main__":
    n, d, nvec, seed = map(int, sys.argv[1:5])
    main(n, d, nvec, seed)
