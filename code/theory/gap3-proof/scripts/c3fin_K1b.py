"""BAR-C3FIN K1, variant A2 (moving kernel, fewer forced zeros than K1A of c3fin_K1.py).

In plain words. Same identity as c3fin_K1.py: N|_{C^2 (x) V} = b (W_vv b)^T whenever some w in V has
beta(C^2 (x) w, C^2 (x) V) = 0. Here w(lam) = e0 + lam e1 moves and v = e2 is constant, V(lam) = span(w(lam), e2):
beta(w, w) = 0 and beta(w, e2) = 0 identically in lam  <=>  W00 = W11 = 0, W01 antisymmetric, W02 = W12 = 0.
K_c = K_r = C^2 (x) w(lam) moves (case A). Then a random A (x) G change of coordinates. Exact verification as in
c3fin_K1.py (det N|_L(lam) = 0 in F_p[s, lam]; row and column coefficient ranks 2 at lam = 3).
Why a variant: K1A's null-plane scheme has a component of dimension >= 2, so its Pluecker slice is positive-dimensional
and the Check A module step did not finish in 330 s (probe, chart {0,1}).
Usage: c3fin_K1b.py [slice]   -> writes sing/K1A2.json; with 'slice', also times the N2 cap D_K slice in chart {0,1}.
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json
import numpy as np
sys.path.insert(0, _REPO + "/theory/gap3-proof/scripts")
from c3lib import PRIMES, sing_matrix, wsl_run, SDIR, inv_mod_mat, matmul
import c3fin_K1 as K


def planted_A2(p, rng):
    r = lambda: int(rng.integers(1, p))
    B = {}
    for i in range(4):
        for k in range(i, 4):
            M = [[r(), r()], [r(), r()]]
            if i == k:
                M[1][0] = M[0][1]
            B[(i, k)] = M
    Z = [[0, 0], [0, 0]]
    B[(0, 0)] = Z; B[(1, 1)] = Z; B[(0, 2)] = Z; B[(1, 2)] = Z
    al = r(); B[(0, 1)] = [[0, al], [p - al, 0]]
    W = [[0] * 8 for _ in range(8)]
    for (i, k), M in B.items():
        for j in range(2):
            for jj in range(2):
                W[K.IX(j, i)][K.IX(jj, k)] = M[j][jj] % p
                W[K.IX(jj, k)][K.IX(j, i)] = M[j][jj] % p
    return W


def basis_A2():
    out = []
    for j in range(2):
        for vec in ({0: (1, 0), 1: (0, 1)}, {2: (1, 0)}):
            e = [(0, 0)] * 8
            for i, cf in vec.items():
                e[K.IX(j, i)] = cf
            out.append(e)
    return out


def main():
    K.plane_basis = lambda kind: basis_A2()
    rec = dict(kind="A2", Wsr={}, note="planted moving-kernel control, see c3fin_K1b.py")
    for pi, p in enumerate(PRIMES):
        rng = np.random.default_rng([4242, 2, pi])
        while True:
            W = planted_A2(p, rng)
            try:
                inv_mod_mat(W, p); break
            except ZeroDivisionError:
                pass
        while True:
            A = [[int(rng.integers(1, p)) for _ in range(2)] for _ in range(2)]
            G = [[int(rng.integers(1, p)) for _ in range(4)] for _ in range(4)]
            T = K.kron(A, G, p)
            try:
                Tinv = inv_mod_mat(T, p); break
            except ZeroDivisionError:
                pass
        Wt = matmul(matmul(K.transpose(T), W, p), T, p)
        inv_mod_mat(Wt, p)
        rec["Wsr"][str(pi)] = Wt
        so, se = wsl_run(K.verify_script(Wt, Tinv, "A2", p, f"A2_{pi}"), timeout=600)
        print("A2", p, so.strip().replace("\n", " | "), se.strip()[-300:])
    json.dump(rec, open(SDIR + "K1A2.json", "w"))
    if "slice" in sys.argv:
        import c3fin_A as CA
        Wt = rec["Wsr"]["0"]; p = PRIMES[0]
        tag = "K1A2_sliceprobe"
        path = CA.script(Wt, p, [(0, 1)], tag, CA.pluecker_coeffs(4242, 0, 0, p))
        s = open(path).read().replace("t0 = timer; module Mo", 'quit; module Mo')   # slice only
        open(path, "w").write(s)
        open(SDIR + tag + ".prog", "w").close()
        wsl_run(path, timeout=250)
        print(open(SDIR + tag + ".prog").read())


if __name__ == "__main__":
    main()
