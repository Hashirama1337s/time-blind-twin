"""REFEREE-GAP3-2: independent re-implementation of reducedness check (ii) (PROOF-GAP3-v3 Sec. 4.1) on ONE case:
world 6001, cut 0 (identity ordering), prime p1, the T-curve L(a) = a (x) C^4, a in P^1.  No lab script imported.

Tangent space of the Fano scheme {L : E|_L = 0}, E = det N, at L: phi in Hom(L, C^8/L) ~ 4x4 matrices Phi via
phi(a (x) w) = a' (x) Phi w (a' completes a). Condition: q(w) = tr(adj N(u) B(u, a' (x) Phi w)) = 0 identically in w,
u = a (x) w (first-order term of E(u + eps phi(u))). q is a quartic in w: 35 coefficients. I encode q by its values at 35
points where the quartic-monomial evaluation matrix is INVERTIBLE (checked), so the 35 x 16 value matrix has the same
rank as the exact coefficient matrix (no sampling loss). Tangent dim = 16 - rank. Need rank 15 for all a.
Finite a = (1, s), a' = (0, 1): entries are polynomials in s of degree <= 3 (verified by interpolation). Two random
15 x 15 compressions det(R A(s) C) -> polynomials of degree <= 45, interpolated on 46 points, verified on 14 more; gcd 1
=> rank 15 at every s in F_p-bar. a = inf: a = (0, 1), a' = (1, 0): rank checked directly.
Control: Phi = I (the T-curve's own direction) must be in the kernel for every s.
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import json, itertools
import numpy as np

P = 1073741833
W = [[int(v) % P for v in r] for r in json.load(open(_REPO + "/theory/gap3-proof/sing/W_6001_1073741833.json"))]
rng = np.random.default_rng(777)


def Nm(u, v):
    Wv = [sum(W[r][m] * v[m] for m in range(8)) % P for r in range(8)]
    return [[sum(u[4 * i + t] * Wv[4 * j + t] for t in range(4)) % P for j in range(2)] for i in range(2)]


def q_val(a, ap, Phi, w):
    u = [a[i] * w[t] % P for i in range(2) for t in range(4)]
    pw = [sum(Phi[r][c] * w[c] for c in range(4)) % P for r in range(4)]
    v = [ap[i] * pw[t] % P for i in range(2) for t in range(4)]
    N = Nm(u, u); B1 = Nm(u, v); B2 = Nm(v, u)
    B = [[(B1[i][j] + B2[i][j]) % P for j in range(2)] for i in range(2)]
    adj = [[N[1][1], -N[0][1]], [-N[1][0], N[0][0]]]
    return sum(adj[i][j] * B[j][i] for i in range(2) for j in range(2)) % P


def rank_mod(M):
    A = [list(r) for r in M]; n, m = len(A), len(A[0]); r = 0
    for c in range(m):
        k = next((i for i in range(r, n) if A[i][c] % P), None)
        if k is None:
            continue
        A[r], A[k] = A[k], A[r]; iv = pow(A[r][c], P - 2, P); A[r] = [x * iv % P for x in A[r]]
        for i in range(n):
            if i != r and A[i][c]:
                f = A[i][c]; A[i] = [(x - f * y) % P for x, y in zip(A[i], A[r])]
        r += 1
    return r


def det_mod(M):
    A = [list(r) for r in M]; n = len(A); d = 1
    for c in range(n):
        k = next((i for i in range(c, n) if A[i][c] % P), None)
        if k is None:
            return 0
        if k != c:
            A[c], A[k] = A[k], A[c]; d = -d
        d = d * A[c][c] % P; iv = pow(A[c][c], P - 2, P)
        for i in range(c + 1, n):
            if A[i][c]:
                f = A[i][c] * iv % P; A[i] = [(x - f * y) % P for x, y in zip(A[i], A[c])]
    return d % P


mons = [e for e in itertools.product(range(5), repeat=4) if sum(e) == 4]
assert len(mons) == 35
pts = [[int(rng.integers(0, P)) for _ in range(4)] for _ in range(35)]
V = [[int(np.prod([pow(w[t], e[t], P) for t in range(4)], dtype=object)) % P for e in mons] for w in pts]
print("monomial evaluation matrix rank", rank_mod(V), "(must be 35)")
units = []
for r in range(4):
    for c in range(4):
        E = [[0] * 4 for _ in range(4)]; E[r][c] = 1; units.append(E)


def Amat(a, ap):
    return [[q_val(a, ap, U, w) for U in units] for w in pts]


I4 = [[int(i == j) for j in range(4)] for i in range(4)]
ctrl = all(q_val((1, s), (0, 1), I4, w) == 0 for s in (2, 5, 99) for w in pts[:6])
print("control: T-curve direction Phi = I in kernel:", ctrl)
r_inf = rank_mod(Amat((0, 1), (1, 0)))
print("rank at a = inf:", r_inf, "(target 15)")
R = [[[int(rng.integers(0, P)) for _ in range(35)] for _ in range(15)] for _ in range(2)]
C = [[[int(rng.integers(0, P)) for _ in range(15)] for _ in range(16)] for _ in range(2)]
svals = list(range(1, 61)); dets = [[], []]; ranks = []
for s in svals:
    A = Amat((1, s), (0, 1))
    if s <= 3:
        ranks.append(rank_mod(A))
    An = np.array(A, dtype=object)
    for k in range(2):
        Mk = (np.array(R[k], dtype=object).dot(An).dot(np.array(C[k], dtype=object))) % P
        dets[k].append(det_mod(Mk.tolist()))
print("rank at s = 1, 2, 3:", ranks)


def interp(xs, ys):
    n = len(xs); c = list(ys)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            c[i] = (c[i] - c[i - 1]) * pow((xs[i] - xs[i - j]) % P, P - 2, P) % P
    poly = [c[-1]]
    for i in range(n - 2, -1, -1):
        poly = [0] + poly
        poly = [(poly[k] - xs[i] * (poly[k + 1] if k + 1 < len(poly) else 0)) % P for k in range(len(poly))]
        poly[0] = (poly[0] + c[i]) % P
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def peval(a, x):
    r = 0
    for c in reversed(a):
        r = (r * x + c) % P
    return r


def pgcd(a, b):
    def trim(z):
        z = [x % P for x in z]
        while z and z[-1] == 0:
            z.pop()
        return z
    a, b = trim(a), trim(b)
    while b:
        ib = pow(b[-1], P - 2, P)
        while len(a) >= len(b) and a:
            cf = a[-1] * ib % P; sh = len(a) - len(b)
            for i, bv in enumerate(b):
                a[sh + i] = (a[sh + i] - cf * bv) % P
            a = trim(a)
        a, b = b, a
    return a


polys = []
for k in range(2):
    pk = interp(svals[:46], dets[k][:46])
    ok = all(peval(pk, x) == y for x, y in zip(svals[46:], dets[k][46:]))
    polys.append(pk); print(f"compression {k}: degree {len(pk) - 1}, verified on 14 extra points: {ok}")
g = pgcd(polys[0], polys[1])
print("gcd degree", len(g) - 1)
print("VERDICT", "REDUCED (tangent dim 1 along the whole T-curve)" if (r_inf == 15 and len(g) == 1 and all(len(p) > 0 for p in polys) and ctrl) else "NOT CERTIFIED")
