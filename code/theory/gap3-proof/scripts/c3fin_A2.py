"""BAR-C3FIN Check A / A^r, instrument v2 (AMEND3): norm test via multiplication matrices. Exact mod p.

In plain words. Same check as c3fin_A.py (M(K) invertible at every point of N2 cap D_K, 28 K-charts, same Pluecker form
and same M(K)), decided differently. If the slice ideal SB is zero-dimensional with n = vdim, A = F_p[x]/SB has a
monomial basis and multiplication matrices X_1..X_12 (n x n, commuting). M(K) = M0 + sum_i x_i M_i with constant
12 x 12 matrices, so M(K) acting on A^12 is the 12n x 12n matrix  BIG = M0 (x) I_n + sum_i M_i (x) X_i.
For commuting blocks, det BIG = det_A(det M(K)) seen as a multiplication map = prod over points P of det M(K)(P)^mult(P).
Hence: M(K) is invertible at every point  <=>  rank BIG = 12 n (mod p). The rank defect also counts (with
multiplicity) the dimension of ker M(K) over A. Rank by numpy Gaussian elimination mod p (int64; p < 2^31).
If the slice is empty in the chart, the chart passes trivially; if it is positive-dimensional, the chart is reported
POSDIM (not completed by this instrument).
Usage: c3fin_A2.py seed site prime_index A|Ar kchart_from kchart_to [--wfile path.json]
Output: sing/<tag>.prog lines  NULLSLICE <chart> dim vdim sec / NORM <chart> n rankdefect sec / DONE
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, itertools, time, json, os
import numpy as np
sys.path.insert(0, _REPO + "/theory/gap3-proof/scripts")
from c3lib import PRIMES, get_W_cached, W_sr, sing_matrix, wsl_run, SDIR, N, inv_mod_mat
import c3fin_A as CA

from gap3lib import sing_side, host_side  # noqa (scrub.py)
LIN = sing_side(SDIR)


def chart_script(Wsr, p, Jk, tag, pc):
    """Reuse c3fin_A's construction of In (+ pK) and MM verbatim, then dump SB data instead of the module step."""
    base = CA.script(Wsr, p, [Jk], tag + "_base", pc)
    s = open(base).read()
    os.remove(base)
    cut = s.index("t0 = timer; module Mo")
    dat = LIN + tag + ".dat"
    prog = LIN + tag + ".prog"
    jt = "_".join(map(str, Jk))
    tail = f'''int nv = vdim(SB); int dd = dim(SB);
if (dd == 0) {{
  ideal B = kbase(SB);
  write(":w {dat}", "N " + string(nv));
  matrix M0 = MM; int a; for(a=1;a<=12;a++){{ M0 = subst(M0, x(a), 0); }}
  write(":a {dat}", "M0 " + string(M0));
  for(a=1;a<=12;a++){{ matrix Ma = diff(MM, x(a)); write(":a {dat}", "M " + string(a) + " " + string(Ma)); kill Ma; }}
  ideal XB; matrix CX; int b;
  for(a=1;a<=12;a++){{ XB = reduce(x(a)*B, SB); CX = coeffs(XB, B); write(":a {dat}", "X " + string(a) + " " + string(CX)); }}
  write(":a {dat}", "END");
}}
write(":a {prog}", "SLICEDATA {jt} dim " + string(dd) + " vdim " + string(nv) + " sec " + string(timer - t0));
print("DONE"); quit;
'''
    s = s[:cut] + tail
    path = SDIR + tag + ".sing"
    open(path, "w").write(s)
    return path, dat


def rank_mod(Mx, p):
    A = Mx.copy() % p
    n, m = A.shape
    r = 0
    for c in range(m):
        piv = np.nonzero(A[r:, c])[0]
        if piv.size == 0:
            continue
        k = r + piv[0]
        if k != r:
            A[[r, k]] = A[[k, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        f = A[r + 1:, c].copy()
        nz = np.nonzero(f)[0]
        if nz.size:
            rows = r + 1 + nz
            A[rows] = (A[rows] - (f[nz, None] * A[r][None, :]) % p) % p
        r += 1
        if r == n:
            break
    return r


def matvec(X, v, p):
    """exact X v mod p without int64 overflow (split X into 15-bit halves)."""
    Xh, Xl = X >> 15, X & 32767
    return ((((Xh @ v) % p) << 15) % p + (Xl @ v) % p) % p


def parse_ints(s):
    return [int(t) for t in s.replace("\n", "").split(",")]


def norm_test(dat, p):
    lines = open(dat).read().split("\n")
    d = {}
    n = None; Ms = {}; Xs = {}; M0 = None
    for l in lines:
        if l.startswith("N "):
            n = int(l.split()[1])
        elif l.startswith("M0 "):
            M0 = np.array(parse_ints(l[3:]), dtype=np.int64).reshape(12, 12) % p
        elif l.startswith("M "):
            _, a, rest = l.split(" ", 2)
            Ms[int(a)] = np.array(parse_ints(rest), dtype=np.int64).reshape(12, 12) % p
        elif l.startswith("X "):
            _, a, rest = l.split(" ", 2)
            # coeffs(XB, B): rows = basis monomials B, columns = generators x_a*B[j]  => column j = NF(x_a B_j) in basis B
            Xs[int(a)] = np.array(parse_ints(rest), dtype=np.int64).reshape(n, n) % p
    assert n is not None and M0 is not None and len(Ms) == 12 and len(Xs) == 12 and "END" in lines
    # commutation sanity (exact): X_a X_b = X_b X_a
    rng = np.random.default_rng(5)
    v = rng.integers(0, p, size=n, dtype=np.int64)
    for a, b in ((1, 2), (3, 7), (5, 12)):
        assert np.array_equal(matvec(Xs[a], matvec(Xs[b], v, p), p), matvec(Xs[b], matvec(Xs[a], v, p), p)), "X not commuting"
    BIG = np.kron(M0, np.eye(n, dtype=np.int64)) % p
    for a in range(1, 13):
        BIG = (BIG + np.kron(Ms[a], Xs[a]) % p) % p
    return n, 12 * n - rank_mod(BIG, p)


def main():
    seed, site, pi = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    check = sys.argv[4]; k0, k1 = int(sys.argv[5]), int(sys.argv[6])
    p = PRIMES[pi]
    if "--wfile" in sys.argv:
        Wsr = json.load(open(sys.argv[sys.argv.index("--wfile") + 1]))["Wsr"][str(pi)]
        tagx = "K1" + os.path.basename(sys.argv[sys.argv.index("--wfile") + 1]).split(".")[0]
    else:
        Wsr = W_sr(get_W_cached(seed, p), site)
        tagx = ""
    if check == "Ar":
        Wsr = inv_mod_mat(Wsr, p)
    pc = CA.pluecker_coeffs(seed, site, pi, p)
    run = f"c3finA2{tagx}_{check}_{seed}_{site}_{pi}_{k0}_{k1}"
    prog = SDIR + run + ".prog"
    open(prog, "w").close()
    for Jk in list(itertools.combinations(range(N), 2))[k0:k1]:
        jt = "_".join(map(str, Jk))
        tag = f"{run}_c{jt}"
        open(SDIR + tag + ".prog", "w").close()
        t0 = time.time()
        path, dat = chart_script(Wsr, p, Jk, tag, pc)
        if os.path.exists(host_side(dat)):
            os.remove(host_side(dat))
        so, se = wsl_run(path, timeout=3000)
        sl = open(SDIR + tag + ".prog").read().split()
        dd, nv = int(sl[3]), int(sl[5])
        t1 = time.time()
        if dd == -1 or nv == 0:
            line = f"NORM {jt} n 0 defect 0 slice_empty sec {round(t1 - t0, 1)}"
        elif dd > 0:
            line = f"POSDIM {jt} dim {dd} sec {round(t1 - t0, 1)}"
        else:
            n, dfc = norm_test(host_side(dat), p)
            line = f"NORM {jt} n {n} defect {dfc} sec_sing {round(t1 - t0, 1)} sec_rank {round(time.time() - t1, 1)}"
            os.remove(host_side(dat))
        with open(prog, "a") as f:
            f.write(line + "\n")
        print(line, se.strip()[-200:], flush=True)
    with open(prog, "a") as f:
        f.write("DONE\n")


if __name__ == "__main__":
    main()
