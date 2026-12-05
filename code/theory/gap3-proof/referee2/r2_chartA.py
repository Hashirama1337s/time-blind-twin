"""REFEREE-GAP3-2 independent re-implementation of ONE chart of Check A (does not import any lab script).

Formulation (different from c3fin_A2.py's norm test): build the slice ideal N2 cap D_K in the chart from the
definitions (PROOF-GAP3-v3 Sec. 1, 5.1, 5.3) with my own variable order, add a random separating form t, get the lex
basis by FGLM, require SHAPE position (x_j = g_j(t) mod f(t)) and f squarefree (=> deg f distinct reduced points), then
h(t) = det M(K)(g(t)) by evaluation + interpolation in Python, and PASS iff gcd(h mod f, f) = 1.
Usage: r2_chartA.py <W json> <wkey or -> <seed> <site> <pi> <j1> <j2> <tag> [inv]
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, subprocess, time
import numpy as np

P = 1073741833
# --- Singular call, configurable (inserted by scrub.py; see README "How to check") ---
import os as _os_s, shlex as _shlex_s


def _sing_split():
    return _shlex_s.split(_os_s.environ.get("SINGULAR_CMD", "Singular"))


def _sing_is_wsl():
    c = _sing_split()
    return bool(c) and _os_s.path.basename(c[0]).lower() in ("wsl", "wsl.exe")


def _wslpath(flag, p):
    import subprocess
    pre = _sing_parts()[0]
    r = subprocess.run(pre + ["wslpath", flag, p], capture_output=True)
    return r.stdout.decode("utf-8", "replace").strip()


def sing_side(path):
    """Path as Singular sees it: translated by wslpath under a wsl prefix, otherwise the absolute host path."""
    tail = "/" if str(path).endswith(("/", "\\")) else ""
    p = _os_s.path.abspath(path).replace("\\", "/")
    if _sing_is_wsl():
        p = _wslpath("-u", p)
    return p.rstrip("/") + tail if tail else p


def host_side(path):
    """Inverse of sing_side for files Singular wrote."""
    p = str(path)
    if _sing_is_wsl() and p.startswith("/"):
        p = _wslpath("-m", p)
    return p


def _sing_parts():
    c = _sing_split()
    if _sing_is_wsl():
        k = c.index("--") + 1 if "--" in c else 1
        return c[:k], c[k:] or ["Singular"]
    return [], c


def singular_cmd(script_path, mem_kb):
    """argv that runs Singular on script_path with a memory cap of mem_kb kB where the platform allows it."""
    pre, sing = _sing_parts()
    s = " ".join(_shlex_s.quote(x) for x in sing)
    if pre:
        return pre + ["bash", "-lc", f"ulimit -v {mem_kb}; {s} -q --no-warn {_shlex_s.quote(sing_side(script_path))}"]
    if _os_s.name == "posix":
        return ["bash", "-c", f"ulimit -v {mem_kb}; exec {s} -q --no-warn {_shlex_s.quote(sing_side(script_path))}"]
    return sing + ["-q", "--no-warn", sing_side(script_path)]


def singular_kill(pattern):
    pre, _ = _sing_parts()
    if pre:
        return pre + ["bash", "-lc", f"pkill -f '{pattern}'"]
    return ["pkill", "-f", pattern] if _os_s.name == "posix" else ["cmd", "/c", "rem"]
# --- end Singular call ---


SING = __import__("os").environ.get("SINGULAR_CMD", "Singular")
HERE = _REPO + "/theory/gap3-proof/referee2/"
LIN = sing_side(HERE)


def inv_mat(A, p):
    n = len(A); M = [list(map(int, r)) + [int(i == j) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        k = next(r for r in range(c, n) if M[r][c] % p)
        M[c], M[k] = M[k], M[c]
        iv = pow(M[c][c], p - 2, p); M[c] = [v * iv % p for v in M[c]]
        for r in range(n):
            if r != c and M[r][c]:
                f = M[r][c]; M[r] = [(v - f * w) % p for v, w in zip(M[r], M[c])]
    return [r[n:] for r in M]


def det_mod(A, p):
    A = [list(r) for r in A]; n = len(A); d = 1
    for c in range(n):
        k = next((r for r in range(c, n) if A[r][c] % p), None)
        if k is None:
            return 0
        if k != c:
            A[c], A[k] = A[k], A[c]; d = -d
        d = d * A[c][c] % p; iv = pow(A[c][c], p - 2, p)
        for r in range(c + 1, n):
            if A[r][c]:
                f = A[r][c] * iv % p; A[r] = [(v - f * w) % p for v, w in zip(A[r], A[c])]
    return d % p


def Nmat(u, v, W, p):
    """N(u, v) = M(u) M(W v)^T, M(u) = [u[0:4]; u[4:8]]."""
    Wv = [sum(W[r][m] * v[m] for m in range(8)) % p for r in range(8)]
    return [[sum(u[4 * i + t] * Wv[4 * j + t] for t in range(4)) % p for j in range(2)] for i in range(2)]


def Bmat(u, v, W, p):
    a = Nmat(u, v, W, p); b = Nmat(v, u, W, p)
    return [[(a[i][j] + b[i][j]) % p for j in range(2)] for i in range(2)]


def Mnum(k1, k2, W, p, Jk):
    free = [c for c in range(8) if c not in Jk]
    cols = []
    for which in (0, 1):           # unknowns: a_free (6) then b_free (6)
        for c in free:
            e = [0] * 8; e[c] = 1
            a = e if which == 0 else [0] * 8
            b = e if which == 1 else [0] * 8
            col = []
            for k in (k1, k2):
                Ba = Bmat(k, a, W, p); Bb = Bmat(k, b, W, p)
                col += [Ba[1][0], Ba[1][1], Bb[0][0], Bb[0][1], (Ba[0][0] - Bb[1][0]) % p, (Ba[0][1] - Bb[1][1]) % p]
            cols.append(col)
    return [[cols[j][i] for j in range(12)] for i in range(12)]


def pmod(a, p):
    a = [x % p for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def pdivmod(a, b, p):
    a = pmod(a, p); b = pmod(b, p); q = [0] * max(1, len(a) - len(b) + 1)
    ib = pow(b[-1], p - 2, p)
    while len(a) >= len(b) and a:
        c = a[-1] * ib % p; s = len(a) - len(b); q[s] = c
        for i, bv in enumerate(b):
            a[s + i] = (a[s + i] - c * bv) % p
        a = pmod(a, p)
    return q, a


def pgcd(a, b, p):
    a = pmod(a, p); b = pmod(b, p)
    while b:
        a, b = b, pdivmod(a, b, p)[1]
    return a


def peval(a, x, p):
    r = 0
    for c in reversed(a):
        r = (r * x + c) % p
    return r


def interp(xs, ys, p):
    """Newton interpolation mod p, returns coefficient list (low first)."""
    n = len(xs); c = list(ys)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            c[i] = (c[i] - c[i - 1]) * pow((xs[i] - xs[i - j]) % p, p - 2, p) % p
    poly = [c[-1]]
    for i in range(n - 2, -1, -1):
        poly = [0] + poly                                  # times t
        poly = [(poly[k] - xs[i] * (poly[k + 1] if k + 1 < len(poly) else 0)) % p for k in range(len(poly))]
        poly[0] = (poly[0] + c[i]) % p
    return pmod(poly, p)


def main():
    wfile, wkey, seed, site, pi, j1, j2, tag = sys.argv[1:9]
    seed, site, pi = int(seed), int(site), int(pi); Jk = (int(j1), int(j2))
    d = json.load(open(wfile))
    W = d if wkey == "-" else d["Wsr"][wkey]
    W = [[int(v) % P for v in r] for r in W]
    assert all(W[i][j] == W[j][i] for i in range(8) for j in range(8)), "W not symmetric"
    assert site == 0, "only cut 0 (identity ordering: site 0 = most significant bit) implemented"
    if "inv" in sys.argv[9:]:
        W = inv_mat(W, P)
    rng = np.random.default_rng([seed, site, pi, 77])
    pc = [[int(rng.integers(1, P)) for _ in range(8)] for _ in range(8)]
    free = [c for c in range(8) if c not in Jk]
    k1s = ["0"] * 8; k2s = ["0"] * 8
    k1s[Jk[0]] = "1"; k2s[Jk[1]] = "1"
    for i, c in enumerate(free):             # my variable order: k1 free entries x(1..6), k2 free entries x(7..12)
        k1s[c] = f"x({i + 1})"; k2s[c] = f"x({i + 7})"

    def Wv(v):
        return [" + ".join(f"{W[r][m]}*({v[m]})" for m in range(8) if v[m] != "0") for r in range(8)]

    def Ns(u, v):
        wv = Wv(v)
        return [[" + ".join(f"({u[4 * i + t]})*({wv[4 * j + t]})" for t in range(4) if u[4 * i + t] != "0") or "0"
                 for j in range(2)] for i in range(2)]
    eqs = []
    A11, A22 = Ns(k1s, k1s), Ns(k2s, k2s)
    A12, A21 = Ns(k1s, k2s), Ns(k2s, k1s)
    for i in range(2):
        for j in range(2):
            eqs += [A11[i][j], A22[i][j], f"({A12[i][j]}) + ({A21[i][j]})"]
    pl = " + ".join(f"{pc[i][j]}*(({k1s[i]})*({k2s[j]}) - ({k1s[j]})*({k2s[i]}))" for i in range(8) for j in range(i + 1, 8))
    eqs.append(pl)
    crng = np.random.default_rng(20261205)
    cs = [int(crng.integers(1, P)) for _ in range(12)]
    eqs.append("t - (" + " + ".join(f"{cs[i]}*x({i + 1})" for i in range(12)) + ")")
    out = LIN + tag + ".out"
    S = [f"ring r1 = {P},(x(1..12),t),dp; option(redSB);",
         "ideal I = " + ",\n".join(eqs) + ";",
         ("LIB \"primdec.lib\"; ideal G = std(radical(I));" if "rad" in sys.argv[9:] else "int t0 = timer; ideal G = std(I);"),
         f'write(":w {out}", "DP dim " + string(dim(G)) + " vdim " + string(vdim(G)));',
         f"ring r2 = {P},(x(1..12),t),lp; option(redSB);",
         "ideal L = fglm(r1, G); ideal KB = kbase(L); int nv = vdim(L); int ok = 1; int j;",
         "for (j = 1; j <= size(KB); j++) { if (KB[j] != t^(deg(KB[j]))) { ok = 0; } }",
         f'write(":a {out}", "LEX vdim " + string(nv) + " shape_kbase " + string(ok));',
         "poly f = L[1]; matrix C = coeffs(f, t);",
         f'write(":a {out}", "F " + string(nrows(C)) + " " + string(C));',
         "poly g; matrix Cg;",
         "for (j = 1; j <= 12; j++) { g = reduce(x(j), L); Cg = coeffs(g, t);",
         f'  write(":a {out}", "G " + string(j) + " " + string(nrows(Cg)) + " " + string(Cg)); }}',
         f'write(":a {out}", "END");', "quit;"]
    sp = HERE + tag + ".sing"
    open(sp, "w").write("\n".join(S) + "\n")
    t0 = time.time()
    r = subprocess.run(singular_cmd(HERE + tag + ".sing", 3000000),
                       capture_output=True, timeout=500)
    print("singular sec", round(time.time() - t0, 1), r.stderr.decode()[-300:])
    lines = open(HERE + tag + ".out").read().replace("\n,", ",").split("\n")
    print(lines[0]); print(lines[1])
    assert "shape_kbase 1" in lines[1], "not in shape position"
    def ints(s):
        return [int(v) % P for v in s.replace("\n", "").split(",")]
    f = None; g = {}
    for l in lines:
        w = l.split(" ", 2)
        if w[0] == "F":
            f = ints(w[2])
        elif w[0] == "G":
            j, rest = int(w[1]), l.split(" ", 3)[3]
            g[j] = ints(rest)
    assert "END" in lines and f is not None and len(g) == 12
    f = pmod(f, P); deg = len(f) - 1
    df = pmod([i * f[i] for i in range(1, len(f))], P)
    sqf = len(pgcd(f, df, P)) == 1
    # sanity: the g_j satisfy every slice equation mod f at a random check (evaluate N|_K at the generic point of A)
    gl = [pmod(g[j], P) for j in range(1, 13)]
    print("deg f", deg, "squarefree", sqf, "max deg g", max(len(x) - 1 for x in gl))
    D = 12 * (deg - 1)
    xs = list(range(1, D + 12)); ys = []
    for t0v in xs:
        xv = [peval(gj, t0v, P) for gj in gl]
        k1 = [0] * 8; k2 = [0] * 8; k1[Jk[0]] = 1; k2[Jk[1]] = 1
        for i, c in enumerate(free):
            k1[c] = xv[i]; k2[c] = xv[i + 6]
        ys.append(det_mod(Mnum(k1, k2, W, P, Jk), P))
    h = interp(xs[:D + 1], ys[:D + 1], P)
    ver = all(peval(h, x, P) == y for x, y in zip(xs[D + 1:], ys[D + 1:]))
    hm = pdivmod(h, f, P)[1]
    gg = pgcd(hm, f, P)
    # slice residual: each of the 12 null equations + Pluecker form, evaluated at x = g(t), is 0 mod f
    D2 = 2 * (deg - 1); xs2 = list(range(1, D2 + 4)); vals = [[] for _ in range(13)]
    for t0v in xs2:
        xv = [peval(gj, t0v, P) for gj in gl]
        k1 = [0] * 8; k2 = [0] * 8; k1[Jk[0]] = 1; k2[Jk[1]] = 1
        for i, c in enumerate(free):
            k1[c] = xv[i]; k2[c] = xv[i + 6]
        e = [x for M_ in (Nmat(k1, k1, W, P), Nmat(k2, k2, W, P), Bmat(k1, k2, W, P)) for r_ in M_ for x in r_]
        e.append(sum(pc[i][j] * (k1[i] * k2[j] - k1[j] * k2[i]) for i in range(8) for j in range(i + 1, 8)) % P)
        for q in range(13):
            vals[q].append(e[q])
    resid = [len(pdivmod(interp(xs2, vals[q], P), f, P)[1]) for q in range(13)]
    print("slice residual zero mod f:", all(r_ == 0 for r_ in resid))
    print("interp_verified", ver, "deg h", len(h) - 1, "gcd(h mod f, f) degree", len(gg) - 1)
    print("VERDICT", "PASS (M(K) invertible at all", deg, "points)" if len(gg) == 1 and sqf and ver else "NOT PASS / inconclusive")


if __name__ == "__main__":
    main()
