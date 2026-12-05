"""GAP3 G2 (seal 02eaf74b49): exact rank of the real-data Jacobian at T, three qubits, seeds 6001-6005.

In plain words: wiggle the split T in every direction (64 Hermitian generators; the 10 local ones do nothing) and ask
how many independent changes 60 real-R snapshots see in their single-site and two-site purities. Exact mod two primes
p = 1 mod 4 (i -> sqrt(-1) mod p); a mod-p rank is a lower bound for the rational rank, and 54 is the maximum.
Readings: v_k = B c_k, c_k real integer vectors in [-9,9]^8 from default_rng([seed, 2, 7]) (60 of them, zero redrawn).
Rows: dQ_S(v_k)/dK for S in {0},{1},{2},{0,1},{0,2},{1,2}; Q_S unnormalised purity; t = [exp(iK)] at K = 0.
Usage: g2_rank.py [seeds] [out]
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, time, itertools
import numpy as np
from flint import nmod_mat
sys.path.insert(0, _REPO + "/probe/gap3")
from gap3lib import PRIMES, world, sqrt_m1, HERE

DIMS = [2, 2, 2]; N = 8
SUBS = [(0,), (1,), (2,), (0, 1), (0, 2), (1, 2)]


def ptrace(R, keep, p):
    """R: N x N object array (mod p). Return reduced matrix on sites keep."""
    T = R.reshape(DIMS + DIMS)
    n = 3
    tr = [s for s in range(n) if s not in keep]
    for cnt, s in enumerate(sorted(tr, reverse=True)):
        nn = T.ndim // 2
        T = np.trace(T, axis1=s, axis2=s + nn)
    dk = int(np.prod([DIMS[s] for s in keep]))
    return T.reshape(dk, dk) % p


def herm_basis(io, p):
    B = []
    for j in range(N):
        E = np.zeros((N, N), dtype=object); E[j, j] = 1; B.append(E)
    for j, k in itertools.combinations(range(N), 2):
        E = np.zeros((N, N), dtype=object); E[j, k] = 1; E[k, j] = 1; B.append(E)
        F = np.zeros((N, N), dtype=object); F[j, k] = io; F[k, j] = (-io) % p; B.append(F)
    return B


def main():
    seeds = [6001, 6002, 6003, 6004, 6005]
    if len(sys.argv) > 1 and sys.argv[1]:
        seeds = [int(x) for x in sys.argv[1].split(",")]
    out = sys.argv[2] if len(sys.argv) > 2 else "out_G2.json"
    res = []
    for sd in seeds:
        t0 = time.time()
        inst, Bre, Bim = world("2x2x2", sd)
        rng = np.random.default_rng([sd, 2, 7])
        C = []
        while len(C) < 60:
            c = [int(x) for x in rng.integers(-9, 10, size=N)]
            if any(c):
                C.append(c)
        vre = [[sum(Bre[i][j] * c[j] for j in range(N)) for i in range(N)] for c in C]
        vim = [[sum(Bim[i][j] * c[j] for j in range(N)) for i in range(N)] for c in C]
        ranks = {}
        for p in PRIMES:
            io = sqrt_m1(p); KB = herm_basis(io, p)
            rows = []
            for a, b in zip(vre, vim):
                v = np.array([(x + io * y) % p for x, y in zip(a, b)], dtype=object)
                vc = np.array([(x - io * y) % p for x, y in zip(a, b)], dtype=object)
                R = np.outer(v, vc) % p
                rhos = {S: ptrace(R, S, p) for S in SUBS}
                derivs = []
                for K in KB:
                    dR = ((-io) * (K.dot(R) - R.dot(K))) % p
                    derivs.append({S: ptrace(dR, S, p) for S in SUBS})
                for S in SUBS:
                    rows.append([int(2 * np.sum(rhos[S] * d[S].T) % p) for d in derivs])
            ranks[str(p)] = nmod_mat(rows, p).rank()
        rk = max(ranks.values())   # each mod-p rank is a lower bound for the rational rank (<= 54)
        res.append(dict(seed=sd, rank=rk, ranks_mod_p=ranks, rows=len(rows), cols=64, seconds=round(time.time() - t0, 1)))
        print(res[-1], flush=True)
    json.dump(dict(primes=PRIMES, results=res), open(HERE + out, "w"), indent=1)


if __name__ == "__main__":
    main()
