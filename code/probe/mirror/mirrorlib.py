"""MIRROR instruments (seal 0480214231): shared maths for BAR-MIRROR.

In plain words: builds the random worlds of the bar (H, psi, real polynomials R_k), the twin map
W = conj(B) B^-1 three independent ways (float spectral formula, ball arithmetic, high-precision mpmath),
and the readings (full local spectra of every subset of sites).

Conventions
  * Product basis = numpy C-order of the site list dims (site 0 most significant).
  * Twin split T_W has subsystem algebras W^dag A_i W, so its reading of a state v is the truth reading of W v.
  * B = [psi, H psi, ..., H^(D-1) psi] (exact Gaussian integers); v_k = R_k(H) psi = B c_k (c_k real integers).
  * Float W (spectral formula, the same matrix as conj(B) B^-1): H = V diag(lam) V^dag, c = V^dag psi,
    W = conj(V) diag(conj(c)/c) V^dag.  It is unitary and symmetric by construction; its link to the Krylov
    definition is checked separately (krylov_link_err) and against the ball/mp versions (C3, M1).
"""
import itertools
import numpy as np
import mpmath as mp
from flint import arb, acb, acb_mat, ctx, fmpz

SYSTEMS = {"2x2": [2, 2], "2x2x2": [2, 2, 2], "2x3": [2, 3], "3x3": [3, 3], "2x2x2x2": [2, 2, 2, 2]}
SYS_ID = {"2x2": 1, "2x2x2": 2, "2x3": 3, "3x3": 4, "2x2x2x2": 5}
SEEDS = list(range(8001, 8021))
NK = 30          # readings R_k, k = 1..30
TSTEP = 0.37


# ---------------------------------------------------------------- instances (exact integers)

def _gauss(rng, lo=-9, hi=9):
    return int(rng.integers(lo, hi + 1)), int(rng.integers(lo, hi + 1))


def gen_instance(sysname, seed, real_world=False):
    """Exact instance.  H: Hermitian, diagonal integers in [-9,9], off-diagonal a+ib with a,b in [-9,9].
    psi: Gaussian integers in [-9,9]^2 (redrawn if zero).  R_k (k=1..30): real integer coefficients in [-9,9],
    degree <= D-1 (redrawn if all zero).  Complex control coefficients Rc_k: Gaussian integers (C1).
    psi2: a second Gaussian-integer state (C2).  real_world=True: H real symmetric, psi real (M6), own stream.
    Streams: default_rng([seed, SYS_ID, s]) with s = 0 (world), 1 (C1 coefficients), 2 (psi2), 3 (M6 world)."""
    dims = SYSTEMS[sysname]; D = int(np.prod(dims))
    rng = np.random.default_rng([seed, SYS_ID[sysname], 3 if real_world else 0])
    Hr = np.zeros((D, D), dtype=object); Hi = np.zeros((D, D), dtype=object)
    for i in range(D):
        Hr[i, i] = int(rng.integers(-9, 10)); Hi[i, i] = 0
        for j in range(i + 1, D):
            a, b = _gauss(rng)
            if real_world:
                b = 0
            Hr[i, j] = a; Hi[i, j] = b; Hr[j, i] = a; Hi[j, i] = -b
    while True:
        ps = [_gauss(rng) for _ in range(D)]
        if real_world:
            ps = [(a, 0) for a, _ in ps]
        if any(a or b for a, b in ps):
            break
    pr = np.array([a for a, _ in ps], dtype=object); pi = np.array([b for _, b in ps], dtype=object)
    coefs = []
    for _ in range(NK):
        while True:
            c = [int(x) for x in rng.integers(-9, 10, size=D)]
            if any(c):
                break
        coefs.append(c)
    rc = np.random.default_rng([seed, SYS_ID[sysname], 1])
    ccoefs = []
    for _ in range(NK):
        while True:
            c = [_gauss(rc) for _ in range(D)]
            if any(a or b for a, b in c):
                break
        ccoefs.append(c)
    r2 = np.random.default_rng([seed, SYS_ID[sysname], 2])
    while True:
        ps2 = [_gauss(r2) for _ in range(D)]
        if any(a or b for a, b in ps2):
            break
    return dict(sys=sysname, seed=seed, dims=dims, D=D, Hr=Hr, Hi=Hi, pr=pr, pi=pi, coefs=coefs, ccoefs=ccoefs,
                p2r=np.array([a for a, _ in ps2], dtype=object), p2i=np.array([b for _, b in ps2], dtype=object),
                real_world=real_world)


def krylov_exact(inst, which="psi"):
    """List of D exact Gaussian-integer vectors (re, im) H^j psi, j = 0..D-1."""
    Hr, Hi = inst["Hr"], inst["Hi"]
    r, i = (inst["pr"], inst["pi"]) if which == "psi" else (inst["p2r"], inst["p2i"])
    out = [(r.copy(), i.copy())]
    for _ in range(inst["D"] - 1):
        r, i = Hr.dot(r) - Hi.dot(i), Hr.dot(i) + Hi.dot(r)
        out.append((r, i))
    return out


def comb_exact(K, c):
    """sum_j c_j K_j exactly; c_j int or (a, b) Gaussian."""
    D = len(K[0][0])
    r = np.zeros(D, dtype=object); i = np.zeros(D, dtype=object)
    for cj, (kr, ki) in zip(c, K):
        if isinstance(cj, tuple):
            a, b = cj
            r = r + a * kr - b * ki; i = i + a * ki + b * kr
        else:
            r = r + cj * kr; i = i + cj * ki
    return r, i


def to_np(v):
    r, i = v
    z = np.array([complex(float(a), float(b)) for a, b in zip(r, i)])
    return z / np.linalg.norm(z)


def H_np(inst):
    return np.array([[complex(float(inst["Hr"][a, b]), float(inst["Hi"][a, b])) for b in range(inst["D"])]
                     for a in range(inst["D"])])


def psi_np(inst):
    return to_np((inst["pr"], inst["pi"]))


# ---------------------------------------------------------------- readings

def subsets(n):
    return [A for r in range(1, n) for A in itertools.combinations(range(n), r)]


def local_spectra(v, dims):
    """dict subset -> sorted eigenvalues of rho_A (full length d_A; smaller side computed, zeros padded)."""
    n = len(dims); T = v.reshape(dims); out = {}
    for A in subsets(n):
        Ac = tuple(s for s in range(n) if s not in A)
        dA = int(np.prod([dims[s] for s in A])); dC = int(np.prod([dims[s] for s in Ac]))
        if dA <= dC:
            M = T.transpose(A + Ac).reshape(dA, dC)
            ev = np.linalg.eigvalsh(M @ M.conj().T)
        else:
            M = T.transpose(Ac + A).reshape(dC, dA)
            ev = np.concatenate([np.zeros(dA - dC), np.linalg.eigvalsh(M @ M.conj().T)])
        out[A] = np.sort(ev)
    return out


def spec_diff(v1, v2, dims):
    s1, s2 = local_spectra(v1, dims), local_spectra(v2, dims)
    return float(max(np.max(np.abs(s1[A] - s2[A])) for A in s1))


# ---------------------------------------------------------------- float W

def W_spectral(H, psi):
    lam, V = np.linalg.eigh(H)
    c = V.conj().T @ psi
    W = (V.conj() * (c.conj() / c)) @ V.conj().T
    gap = float(np.min(np.diff(lam))); cmin = float(np.min(np.abs(c)))
    return W, dict(min_gap=gap, min_abs_c=cmin)


def krylov_link_err(W, H, psi, kmax=None):
    """max_j || W H^j psi - conj(H^j psi) || / ||H^j psi||, j < D (float, normalised each step)."""
    D = len(psi); v = psi.copy(); e = 0.0
    for j in range(kmax or D):
        e = max(e, np.linalg.norm(W @ v - v.conj()) / np.linalg.norm(v))
        v = H @ v; v = v / np.linalg.norm(v)
    return float(e)


def unitary_err(W):
    return float(np.max(np.abs(W.conj().T @ W - np.eye(len(W)))))


def evolve(H, psi, t):
    from scipy.linalg import expm
    return expm(-1j * H * t) @ psi


# ---------------------------------------------------------------- ball arithmetic W (certified)

def B_acb(K):
    D = len(K)
    return acb_mat([[acb(fmpz(int(K[j][0][i])), fmpz(int(K[j][1][i]))) for j in range(D)] for i in range(D)])


def acb_conj(M):
    return M.conjugate()


def W_ball(inst, rad_target=1e-40, prec0=256, with_c2=False):
    """W = conj(B) B^-1 in acb at increasing precision until every entry radius < rad_target.
    Returns (W, prec, maxrad) and, if with_c2, also W2 = conj(B2) B^-1 (C2 null)."""
    K = krylov_exact(inst); B = B_acb(K)
    B2 = B_acb(krylov_exact(inst, "psi2")) if with_c2 else None
    prec = prec0
    while True:
        ctx.prec = prec
        try:
            Bi = B.inv()
            W = acb_conj(B) * Bi
            mr = max(max(float(W[i, j].real.rad()), float(W[i, j].imag.rad()))
                     for i in range(W.nrows()) for j in range(W.ncols()))
        except ZeroDivisionError:
            mr = float("inf")
        if mr < rad_target:
            break
        prec *= 2
        if prec > 16384:
            raise RuntimeError("W_ball: precision blow-up (B singular?)")
    W2 = acb_conj(B2) * Bi if with_c2 else None
    return W, prec, mr, W2


def acb_to_np(M):
    return np.array([[complex(float(M[i, j].real.mid()), float(M[i, j].imag.mid())) for j in range(M.ncols())]
                     for i in range(M.nrows())])


def ball_unitary_err_upper(W):
    """certified upper bound of max |(W^dag W - I)_ij|."""
    D = W.nrows()
    Wd = W.conjugate().transpose()
    P = Wd * W
    ub = 0.0
    for i in range(D):
        for j in range(D):
            z = P[i, j] - (1 if i == j else 0)
            u = float((abs(z)).upper())
            ub = max(ub, u)
    return ub


def gell_mann(d):
    """orthogonal traceless Hermitian basis of d x d, each with Frobenius norm^2 = 2 (integer/sqrt entries)."""
    out = []
    for a in range(d):
        for b in range(a + 1, d):
            X = np.zeros((d, d), dtype=complex); X[a, b] = X[b, a] = 1; out.append(("re", a, b, X))
            Y = np.zeros((d, d), dtype=complex); Y[a, b] = -1j; Y[b, a] = 1j; out.append(("im", a, b, Y))
    for l in range(1, d):
        out.append(("diag", l, None, None))
    return out


def _site_op_acb(dims, site, kind, a, b):
    """acb_mat of the D x D operator I x ... x X(site) x ... x I, X a generalised Gell-Mann matrix (exact up to
    the sqrt(2/(l(l+1))) of the diagonal ones, which is a ball)."""
    d = dims[site]
    X = [[acb(0) for _ in range(d)] for _ in range(d)]
    if kind == "re":
        X[a][b] = acb(1); X[b][a] = acb(1)
    elif kind == "im":
        X[a][b] = acb(0, -1); X[b][a] = acb(0, 1)
    else:
        l = a
        s = (arb(2) / arb(l * (l + 1))).sqrt()
        for k in range(l):
            X[k][k] = acb(s)
        X[l][l] = acb(-l * s)
    left = int(np.prod(dims[:site])); right = int(np.prod(dims[site + 1:]))
    D = left * d * right
    M = [[acb(0) for _ in range(D)] for _ in range(D)]
    for L in range(left):
        for R in range(right):
            for p in range(d):
                for q in range(d):
                    if X[p][q] != 0:
                        M[(L * d + p) * right + R][(L * d + q) * right + R] = X[p][q]
    return acb_mat(M)


def nonlocal_part_frob2(Y, dims):
    """||Y - P(Y)||_F^2 (arb) with P the Frobenius-orthogonal projector onto span{I} + sum_j (traceless on site j)."""
    n = len(dims); D = int(np.prod(dims)); dims = [int(x) for x in dims]
    idx = list(itertools.product(*[range(d) for d in dims]))
    tr = sum((Y[i, i] for i in range(D)), acb(0))
    # reduced pieces Y_j = Tr_{not j} Y / (D/d_j)
    red = []
    for j in range(n):
        d = dims[j]; Rj = [[acb(0) for _ in range(d)] for _ in range(d)]
        for I in range(D):
            for J in range(D):
                ii, jj = idx[I], idx[J]
                if all(ii[s] == jj[s] for s in range(n) if s != j):
                    Rj[ii[j]][jj[j]] += Y[I, J]
        red.append([[x / int(D // d) for x in row] for row in Rj])
    tot = arb(0)
    for I in range(D):
        for J in range(D):
            ii, jj = idx[I], idx[J]
            p = acb(0)
            for j in range(n):
                if all(ii[s] == jj[s] for s in range(n) if s != j):
                    p += red[j][ii[j]][jj[j]]
            if I == J:
                p -= tr * int(n - 1) / int(D)
            z = Y[I, J] - p
            tot += z.real * z.real + z.imag * z.imag   # (x ** 2 of a ball around 0 gives nan in python-flint)
    return tot


def nonlocality_bounds(W, dims):
    """Certified lower bound on min_{L in local unitaries x subsystem permutations x U(1)} ||W - L||_op:
       max_X ||N(W X W^dag)||_F / (2 ||X||_F), X = I x .. x g x .. x I with g a Gell-Mann matrix on one site
       (||g||_F^2 = 2, so ||X||_F^2 = 2 D / d_site).  Proof: N kills L X L^dag (single-site), N is a contraction,
       ||W X W^dag - L X L^dag||_F <= 2 ||W - L||_op ||X||_F.
       Returns (lower bound, upper bound of the same functional) as floats."""
    Wd = W.conjugate().transpose()
    lo, hi = 0.0, 0.0
    for site, d in enumerate(dims):
        for kind, a, b, _ in gell_mann(d):
            X = _site_op_acb(dims, site, kind, a, b)
            Y = W * X * Wd
            f2 = nonlocal_part_frob2(Y, dims)
            if not f2.is_finite():
                raise RuntimeError("nonlocality functional not finite")
            f2 = arb(0).max(f2) if hasattr(arb, "max") else f2
            xn = (arb(2 * int(np.prod(dims)) // d)).sqrt()
            val = f2.sqrt() / (2 * xn) if not f2.contains(0) else None
            l = float(val.lower()) if val is not None else 0.0
            u = float(((abs(f2)).sqrt() / (2 * xn)).upper())
            lo = max(lo, l); hi = max(hi, u)
    return lo, hi


def ball_identity_err_upper(W):
    D = W.nrows()
    return max(float(abs(W[i, j] - (1 if i == j else 0)).upper()) for i in range(D) for j in range(D))


# ---------------------------------------------------------------- mpmath 50-digit pipeline (C3)

def mp_vec(v):
    r, i = v
    z = mp.matrix([mp.mpc(int(a), int(b)) for a, b in zip(r, i)])
    nrm = mp.sqrt(sum(abs(z[k]) ** 2 for k in range(len(z))))
    return z / nrm


def mp_W(inst, dps=None):
    K = krylov_exact(inst); D = inst["D"]
    B = mp.matrix(D, D)
    for j in range(D):
        for i in range(D):
            B[i, j] = mp.mpc(int(K[j][0][i]), int(K[j][1][i]))
    Bc = mp.matrix(D, D)
    for i in range(D):
        for j in range(D):
            Bc[i, j] = mp.conj(B[i, j])
    # W = conj(B) B^-1 (mpmath LU inverse at the working precision)
    return Bc * mp.inverse(B)


def mp_local_spectra(v, dims):
    n = len(dims); D = int(np.prod(dims)); dims = [int(x) for x in dims]
    idx = list(itertools.product(*[range(d) for d in dims]))
    out = {}
    for A in subsets(n):
        Ac = tuple(s for s in range(n) if s not in A)
        dA = int(np.prod([dims[s] for s in A])); dC = int(np.prod([dims[s] for s in Ac]))
        S, O = (A, Ac) if dA <= dC else (Ac, A)
        dS = min(dA, dC)
        sidx = list(itertools.product(*[range(dims[s]) for s in S]))
        oidx = list(itertools.product(*[range(dims[s]) for s in O]))
        pos = {t: k for k, t in enumerate(idx)}
        M = mp.matrix(dS, len(oidx))
        for a, sa in enumerate(sidx):
            for b, ob in enumerate(oidx):
                full = [0] * n
                for s, x in zip(S, sa): full[s] = x
                for s, x in zip(O, ob): full[s] = x
                M[a, b] = v[pos[tuple(full)]]
        rho = M * M.H
        E, _ = mp.eighe(rho)
        ev = sorted([mp.re(e) for e in E])
        if dA > dC:
            ev = [mp.mpf(0)] * (dA - dC) + ev
        out[A] = ev
    return out
