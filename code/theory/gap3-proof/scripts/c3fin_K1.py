"""BAR-C3FIN K1: planted-curve control worlds (exact, mod p), and an exact proof that the planted curve is degree (1,1).

In plain words. Write u = (x; y) (site value 0 / 1), x, y in C^4, and beta(u, u') = u^T W u'. For L = C^2 (x) V with V a
2-plane in C^4, N(u) = M(u) M(Wu)^T has entries x_j . (Wu)_j' = beta(e_j (x) x_j, ...). If a vector w of V satisfies
beta(C^2 (x) w, L) = 0, then writing x_j = alpha_j w + b_j v (v the other basis vector of V),
      N|_L = b (W_vv b)^T,   W_vv = the 2 x 2 block beta(e_j (x) v, e_j' (x) v),
i.e. N|_L = c r^T with c = b and r = W_vv b both linear of rank 2: a degree-(1,1) plane with K_c = K_r = C^2 (x) w.
Two invertible symmetric W's (blocks W_ii' = beta(e_. (x) e_i, e_. (x) e_i'), i = 0..3, each 2 x 2):
  K1A (moving kernel, case A):  w(lam) = e0 + lam e1, v(lam) = e2 + lam e3. beta(w, w) = 0 and beta(w, v) = 0 identically
       in lam  <=>  W00 = W11 = 0, W01 antisymmetric, W02 = W13 = 0, W03 = -W12. K(lam) = C^2 (x) w(lam) moves.
  K1B (fixed kernel, case B(a)): w = e0, v(lam) = e1 + lam e2.  <=>  W00 = W01 = W02 = 0. K = C^2 (x) e0 fixed.
All other blocks random mod p; then a random change of coordinates u = (A (x) G) u~ (W~ = (A(x)G)^T W (A(x)G),
N~ = A^-1 N A, so degree-(1,1) planes map to degree-(1,1) planes) hides the coordinate structure from the charts.
Exact verification (Singular, symbolic lam): det N|_L(lam) = 0 identically in (s, lam); at one lam the 2 x 20 row and
column coefficient matrices of N|_L both have rank 2 (so neither C1 nor C2), hence C3* for all but finitely many lam.
Usage: c3fin_K1.py   -> writes sing/K1A.json, sing/K1B.json (W_sr per prime index) and prints the verification.
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json
import numpy as np
sys.path.insert(0, _REPO + "/theory/gap3-proof/scripts")
from c3lib import PRIMES, sing_matrix, wsl_run, SDIR, inv_mod_mat, matmul

IX = lambda j, i: 4 * j + i


def planted(kind, p, rng):
    r = lambda: int(rng.integers(1, p))
    B = {}
    for i in range(4):
        for k in range(i, 4):
            M = [[r(), r()], [r(), r()]]
            if i == k:
                M[1][0] = M[0][1]
            B[(i, k)] = M
    Z = [[0, 0], [0, 0]]
    if kind == "A":
        B[(0, 0)] = Z; B[(1, 1)] = Z; B[(0, 2)] = Z; B[(1, 3)] = Z
        al = r(); B[(0, 1)] = [[0, al], [p - al, 0]]
        B[(1, 2)] = [[(-x) % p for x in row] for row in B[(0, 3)]]
    else:
        B[(0, 0)] = Z; B[(0, 1)] = Z; B[(0, 2)] = Z
    W = [[0] * 8 for _ in range(8)]
    for (i, k), M in B.items():
        for j in range(2):
            for jj in range(2):
                W[IX(j, i)][IX(jj, k)] = M[j][jj] % p
                W[IX(jj, k)][IX(j, i)] = M[j][jj] % p
    return W


def kron(A, G, p):
    return [[A[a][b] * G[c][d] % p for b in range(2) for d in range(4)] for a in range(2) for c in range(4)]


def transpose(M):
    return [list(r) for r in zip(*M)]


def plane_basis(kind):
    """basis of L(lam) as polynomials in lam: list of 4 vectors, each entry (const, lam-coefficient)."""
    out = []
    for j in range(2):
        if kind == "A":
            w = {0: (1, 0), 1: (0, 1)}; v = {2: (1, 0), 3: (0, 1)}
        else:
            w = {0: (1, 0)}; v = {1: (1, 0), 2: (0, 1)}
        for vec in (w, v):
            e = [(0, 0)] * 8
            for i, cf in vec.items():
                e[IX(j, i)] = cf
            out.append(e)
    return out


def verify_script(W, Tinv, kind, p, tag):
    """W is the transformed W~, Tinv = (A (x) G)^-1 maps planted plane vectors to u~ coordinates."""
    bas = plane_basis(kind)
    L = [f"ring R = {p},(s(1..4),lam),dp; option(redSB); int i;", sing_matrix("Wt", W).strip(), sing_matrix("Ti", Tinv).strip(),
         "proc Mof(matrix u){matrix A[2][4]; int t; for(t=1;t<=4;t++){A[1,t]=u[t,1]; A[2,t]=u[4+t,1];} return(A);}",
         "matrix u[8][1];"]
    for k in range(8):
        terms = " + ".join(f"s({b+1})*({bas[b][k][0]} + {bas[b][k][1]}*lam)" for b in range(4))
        L.append(f"u[{k+1},1] = {terms};")
    L += ["matrix ut = Ti*u; matrix Nm = Mof(ut)*transpose(Mof(Wt*ut));",
          "poly E = Nm[1,1]*Nm[2,2]-Nm[1,2]*Nm[2,1];",
          'print("DETZERO " + string(E == 0));',
          "matrix N3 = subst(Nm, lam, 3);"]
    # use the 'coeffs' function w.r.t. the monomial basis: coeffs(ideal, ideal of monomials) returns coefficient matrix
    L += ["ideal mons = maxideal(2);",
          "matrix c11 = coeffs(ideal(N3[1,1]), mons); matrix c12 = coeffs(ideal(N3[1,2]), mons);",
          "matrix c21 = coeffs(ideal(N3[2,1]), mons); matrix c22 = coeffs(ideal(N3[2,2]), mons);",
          "matrix RowC = concat(transpose(concat(c11, c21)), transpose(concat(c12, c22)));",
          "matrix ColC = concat(transpose(concat(c11, c12)), transpose(concat(c21, c22)));",
          'print("ROWRANK " + string(rank(RowC)) + " COLRANK " + string(rank(ColC)) + " NZERO " + string(N3 == 0));',
          'print("DONE"); quit;']
    path = SDIR + f"K1verify_{tag}.sing"
    open(path, "w").write('LIB "matrix.lib";\n' + "\n".join(L) + "\n")
    return path


def main():
    for kind in ("A", "B"):
        rec = dict(kind=kind, Wsr={}, note="planted-curve control world, see c3fin_K1.py docstring")
        for pi, p in enumerate(PRIMES):
            rng = np.random.default_rng([4242, ord(kind), pi])
            while True:
                W = planted(kind, p, rng)
                try:
                    inv_mod_mat(W, p); break
                except ZeroDivisionError:
                    pass
            while True:
                A = [[int(rng.integers(1, p)) for _ in range(2)] for _ in range(2)]
                G = [[int(rng.integers(1, p)) for _ in range(4)] for _ in range(4)]
                T = kron(A, G, p)
                try:
                    Tinv = inv_mod_mat(T, p); break
                except ZeroDivisionError:
                    pass
            Wt = matmul(matmul(transpose(T), W, p), T, p)
            assert all(Wt[i][j] == Wt[j][i] for i in range(8) for j in range(8))
            inv_mod_mat(Wt, p)
            rec["Wsr"][str(pi)] = Wt
            so, se = wsl_run(verify_script(Wt, Tinv, kind, p, f"{kind}_{pi}"), timeout=600)
            print(kind, p, so.strip().replace("\n", " | "), se.strip()[-300:])
        json.dump(rec, open(SDIR + f"K1{kind}.json", "w"))


if __name__ == "__main__":
    main()
