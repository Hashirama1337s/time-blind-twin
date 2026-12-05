"""GAP3 G3 / K2 (seal 02eaf74b49): global search for every 2x3 split class fitting m real-R single-site purities.

In plain words: throw thousands of random splits of a qubit x qutrit world at the m readings, slide each one downhill
until it fits every reading, sort the fits into classes (splits equal up to local changes of basis), and prove each
class is a genuine isolated solution with interval arithmetic (Krawczyk). Count the classes; check the twin is one.

  * world: mirrorlib.gen_instance("2x3", seed); readings v_k = B c_k, c_k = inst["coefs"][:m] (real integers), normalised;
  * data: Q_k = Tr rho_A(v_k)^2 (site A = qubit; the qutrit purity is the same number for a pure state);
  * unknown split [V], V in U(6); chart V exp(iK), K in span{sigma_a (x) lambda_b} (24 = D, transversal to local unitaries);
  * search: Levenberg-Marquardt from Haar-random V, NSTART starts (>= 5000); converged if max|r| < 1e-12.
    Continuation: not available for 2x3 (the loop tracer of probe/reviewerB_snap is two-qubit specific): multistart only;
  * class signature Gamma(V) = sum_a vec(P_a) vec(P_a)^dag, P_a = V (sigma_a (x) 1) V^dag (local-unitary invariant,
    determines the split; no site swap possible at 2x3); classes merged at ||Gamma - Gamma'||_F < 1e-6;
  * m = 30 (G3): every class certified by Krawczyk in the exactly-unitary chart V0 Cay(K(xi)), V0 = Cay(H0), H0 an exact
    rational Hermitian matrix, on 24 of the 30 equations (python-flint balls, 256 bits); the other 6 equations are
    evaluated on the certified box (contains 0 required). n_classes = certified classes passing all 30;
  * m = 20 (K2): classes of converged points counted (a continuum is expected; no certification possible there);
  * twin: class of W^dag, W = conj(B) B^-1 (float spectral formula of mirrorlib); twin_found = matched by a search root.
Usage: g3_search.py <m> <seeds comma> <nstart> <out json>
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, time
import numpy as np
import mpmath as mp
from scipy.linalg import expm
sys.path.insert(0, _REPO + "/probe/mirror")
sys.path.insert(0, _REPO + "/probe/gap3")
from mirrorlib import gen_instance, krylov_exact, H_np, psi_np, W_spectral
from flint import arb, acb, acb_mat, arb_mat, ctx, fmpq

HERE = _REPO + "/probe/gap3/"
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]


def gell_mann3():
    L = []
    for j in range(3):
        for k in range(j + 1, 3):
            E = np.zeros((3, 3), complex); E[j, k] = E[k, j] = 1; L.append(E)
            F = np.zeros((3, 3), complex); F[j, k] = -1j; F[k, j] = 1j; L.append(F)
    L.append(np.diag([1, -1, 0]).astype(complex))
    L.append(np.diag([1, 1, -2]).astype(complex) / np.sqrt(3))
    return L


GM = gell_mann3()
BASIS = [np.kron(s, l) for s in SIG for l in GM]          # 24 Hermitian, orthogonal to local Lie algebra
BASIS_Q = []                                               # exact rational version for certification (sqrt3 dropped)
for s in SIG:
    for l in GM:
        l2 = l.copy()
        if abs(l2[2, 2]) > 1e-9:
            l2 = np.diag([1, 1, -2]).astype(complex)
        BASIS_Q.append(np.kron(s, l2))


def readings(inst, m):
    K = krylov_exact(inst)
    out_exact, out = [], []
    # Well-conditioned real readings (see AMEND1): v_k = B c_k with c_k = L^-T x_k exactly rational and real, where
    # B^dag B = L L^T (real Gram matrix of the Krylov basis, exact integers) and x_k ~ N(0,1)^6 from default_rng([seed,3,31]).
    # So v_k = Q x_k up to rounding of c_k (Q = B L^-T an orthonormal basis of F); every v_k lies in F exactly.
    mp.mp.dps = 90
    Bm = mp.matrix([[mp.mpc(int(K[j][0][i]), int(K[j][1][i])) for j in range(6)] for i in range(6)])
    Gm = mp.matrix(6, 6)
    for a in range(6):
        for b in range(6):
            Gm[a, b] = mp.re(sum(mp.conj(Bm[i, a]) * Bm[i, b] for i in range(6)))
    Lm = mp.cholesky(Gm)
    LTi = mp.inverse(Lm.T)
    rng = np.random.default_rng([inst["seed"], 3, 31])
    X = rng.standard_normal((m, 6))
    den = 2 ** 220
    for k in range(m):
        cv = LTi * mp.matrix([mp.mpf(float(x)) for x in X[k]])
        c = [fmpq(int(mp.nint(cv[j] * den)), den) for j in range(6)]
        re = [sum((c[j] * int(K[j][0][i]) for j in range(6)), fmpq(0)) for i in range(6)]
        im = [sum((c[j] * int(K[j][1][i]) for j in range(6)), fmpq(0)) for i in range(6)]
        out_exact.append((re, im))
        z = np.array([complex(float(mp.mpf(int(a.p)) / int(a.q)), float(mp.mpf(int(b.p)) / int(b.q))) for a, b in zip(re, im)])
        out.append(z / np.linalg.norm(z))
    return out_exact, np.array(out).T          # 6 x m


def purities(X):
    """X: 6 x m columns -> Tr rho_A^2 per column."""
    M = X.reshape(2, 3, -1)
    rho = np.einsum('aim,bim->abm', M, M.conj())
    return np.einsum('abm,bam->m', rho, rho).real


def resid_jac(V, Vk, targ):
    X = V.conj().T @ Vk
    M = X.reshape(2, 3, -1)
    rho = np.einsum('aim,bim->abm', M, M.conj())
    r = np.einsum('abm,bam->m', rho, rho).real - targ
    dX = np.einsum('bij,jm->bim', -1j * np.array(BASIS), X).reshape(24, 2, 3, -1)
    drho = np.einsum('caim,bim->cabm', dX, M.conj()) + np.einsum('aim,cbim->cabm', M, dX.conj())
    J = 2 * np.einsum('abm,cbam->mc', rho, drho).real
    return r, J


def haar(rng, n=6):
    Z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    Q, R = np.linalg.qr(Z)
    return Q * (np.diag(R) / np.abs(np.diag(R)))


def lm(V, Vk, targ, iters=400, tol=1e-12):
    lam = 1e-3
    r, J = resid_jac(V, Vk, targ); f = r @ r
    for it in range(iters):
        if it == 80 and np.max(np.abs(r)) > 1e-4:
            break
        A = J.T @ J; g = J.T @ r
        d = -np.linalg.solve(A + lam * np.diag(np.diag(A) + 1e-12), g)
        Vn = V @ expm(1j * np.tensordot(d, BASIS, axes=1))
        rn, Jn = resid_jac(Vn, Vk, targ); fn = rn @ rn
        if fn < f:
            V, r, J, f = Vn, rn, Jn, fn; lam = max(lam / 3, 1e-15)
            if np.max(np.abs(r)) < tol:
                return V, r, True
        else:
            lam *= 4
            if lam > 1e12:
                break
    return V, r, np.max(np.abs(r)) < tol


def gamma(V):
    P = [V @ np.kron(s, np.eye(3)) @ V.conj().T for s in SIG]
    return sum(np.outer(p.flatten(), p.flatten().conj()) for p in P)


# ------------------------------------------------------------------ Krawczyk certification

def to_acb_mat(A):
    return acb_mat([[acb(arb(fmpq(*float(x.real).as_integer_ratio())), arb(fmpq(*float(x.imag).as_integer_ratio())))
                     for x in row] for row in A])


def rational_herm(H, den=2 ** 40):
    """exact rational Hermitian approximation of H, as acb_mat."""
    n = H.shape[0]; rows = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append(acb(arb(fmpq(int(round(H[i, i].real * den)), den))))
            elif i < j:
                row.append(acb(arb(fmpq(int(round(H[i, j].real * den)), den)), arb(fmpq(int(round(H[i, j].imag * den)), den))))
            else:
                row.append(acb(arb(fmpq(int(round(H[j, i].real * den)), den)), -arb(fmpq(int(round(H[j, i].imag * den)), den))))
        rows.append(row)
    return acb_mat(rows)


def eye_acb(n):
    return acb_mat([[1 if i == j else 0 for j in range(n)] for i in range(n)])


def cay_acb(Hm):
    n = Hm.nrows(); I = eye_acb(n); h = Hm * acb(0, arb(1) / 2)
    return (I + h) * (I - h).inv()


def ball_readings(exact, idx):
    out = []
    for k in idx:
        re, im = exact[k]
        v = [acb(arb(a), arb(b)) for a, b in zip(re, im)]
        nrm = sum((abs(x) ** 2 for x in v), arb(0)).sqrt()
        out.append(acb_mat([[x / nrm] for x in v]))
    return out


def Q_ball(x):
    """x: 6x1 acb_mat -> purity of qubit (arb)."""
    e = [x[i, 0] for i in range(6)]
    rho = [[sum((e[3 * a + t] * e[3 * b + t].conjugate() for t in range(3)), acb(0)) for b in range(2)] for a in range(2)]
    return (rho[0][0] * rho[0][0] + rho[1][1] * rho[1][1] + 2 * rho[0][1] * rho[1][0]).real


def dQ_ball(x, dx):
    e = [x[i, 0] for i in range(6)]; d = [dx[i, 0] for i in range(6)]
    rho = [[sum((e[3 * a + t] * e[3 * b + t].conjugate() for t in range(3)), acb(0)) for b in range(2)] for a in range(2)]
    dr = [[sum((d[3 * a + t] * e[3 * b + t].conjugate() + e[3 * a + t] * d[3 * b + t].conjugate() for t in range(3)), acb(0))
           for b in range(2)] for a in range(2)]
    return (2 * sum((rho[a][b] * dr[b][a] for a in range(2) for b in range(2)), acb(0))).real


BQ = None


def FJ(W0s, targs, xi, need_jac=True):
    """W0s: list of V0^dag v_k (acb 6x1); xi: list of 24 arb (balls). Returns F (list arb), J (list of lists arb)."""
    global BQ
    if BQ is None:
        BQ = [acb_mat([[acb(int(round(B[i, j].real)), int(round(B[i, j].imag))) for j in range(6)] for i in range(6)])
              for B in BASIS_Q]
    K = acb_mat(6, 6)
    for b in range(24):
        K = K + BQ[b] * acb(xi[b])
    I = eye_acb(6)
    R = (I - K * acb(0, arb(1) / 2)).inv()
    Rd = R.conjugate().transpose()
    Cd = 2 * Rd - I
    F, J = [], []
    for w, t in zip(W0s, targs):
        x = Cd * w
        F.append(Q_ball(x) - t)
        if need_jac:
            y = Rd * w
            row = []
            for b in range(24):
                dx = (Rd * (BQ[b] * y)) * acb(0, -1)
                row.append(dQ_ball(x, dx))
            J.append(row)
    return F, J


def certify(Vf, exact, idx_sq, idx_extra, targs_all, prec=256, newton=30, r0=1e-30):
    ctx.prec = prec
    # exact unitary V0 = Cay(H0), H0 rational Hermitian with Cay(H0) ~ Vf
    I6 = np.eye(6)
    H0f = -2j * (Vf - I6) @ np.linalg.inv(Vf + I6)
    H0f = (H0f + H0f.conj().T) / 2
    V0 = cay_acb(rational_herm(H0f))
    V0d = V0.conjugate().transpose()
    allidx = list(idx_sq) + list(idx_extra)
    vk = ball_readings(exact, allidx)
    W0 = [V0d * v for v in vk]
    Wsq, Wex = W0[:len(idx_sq)], W0[len(idx_sq):]
    tsq = [targs_all[k] for k in idx_sq]; tex = [targs_all[k] for k in idx_extra]
    # Newton in floats-with-balls on midpoint
    xi = [arb(0)] * 24
    for _ in range(newton):
        F, J = FJ(Wsq, tsq, xi)
        Jm = np.array([[float(a.mid()) for a in row] for row in J]); Fm = np.array([float(a.mid()) for a in F])
        try:
            d = np.linalg.solve(Jm, Fm)
        except np.linalg.LinAlgError:
            return dict(ok=False, why="singular J")
        # high-precision Newton via arb_mat solve
        Ja = arb_mat([[a.mid() for a in row] for row in J]); Fa = arb_mat([[a.mid()] for a in F])
        try:
            da = Ja.solve(Fa)
        except Exception:
            return dict(ok=False, why="arb solve")
        xi = [(xi[b] - da[b, 0]).mid() for b in range(24)]
        if max(abs(float(a.mid())) for a in F) < 1e-70:
            break
    c = xi
    F, J = FJ(Wsq, tsq, c, need_jac=True)
    Jm = arb_mat([[a.mid() for a in row] for row in J])
    Y = Jm.inv()
    Ym = arb_mat([[Y[i, j].mid() for j in range(24)] for i in range(24)])
    r = r0
    for attempt in range(6):
        X = [arb(cb.mid(), r) for cb in c]
        FX, JX = FJ(Wsq, tsq, X, need_jac=True)
        Fc, _ = FJ(Wsq, tsq, c, need_jac=False)
        Fcm = arb_mat([[a] for a in Fc])
        JXm = arb_mat(JX)
        I24 = arb_mat([[1 if i == j else 0 for j in range(24)] for i in range(24)])
        dX = arb_mat([[arb(0, r)] for _ in range(24)])
        Kk = arb_mat([[cb] for cb in c]) - Ym * Fcm + (I24 - Ym * JXm) * dX
        inside = all(arb(c[b].mid(), r).contains(Kk[b, 0]) and float(Kk[b, 0].rad()) + abs(float((Kk[b, 0] - c[b]).mid())) < r
                     for b in range(24))
        if inside:
            Fex, _ = FJ(Wex, tex, X, need_jac=False)
            extra_contain = [bool(f.contains(0)) for f in Fex]
            extra_excl = [not f.contains(0) for f in Fex]
            return dict(ok=True, radius=r, extra_all_contain=all(extra_contain), extra_any_exclude=any(extra_excl),
                        max_extra_abs_mid=max(abs(float(f.mid())) for f in Fex) if Fex else 0.0)
        r *= 1e3
    return dict(ok=False, why="Krawczyk not contained")


def pick_square(J, m):
    """greedy 24 rows of J (m x 24) with good conditioning."""
    idx = []
    Q = np.zeros((0, 24))
    order = list(range(m))
    for _ in range(24):
        best, bn = None, -1
        for k in order:
            if k in idx:
                continue
            v = J[k] - (Q.T @ (Q @ J[k]) if len(Q) else 0)
            n = np.linalg.norm(v)
            if n > bn:
                best, bn = k, n
        idx.append(best)
        v = J[best] - (Q.T @ (Q @ J[best]) if len(Q) else 0)
        Q = np.vstack([Q, v / np.linalg.norm(v)])
    return sorted(idx)


def main():
    m = int(sys.argv[1]); seeds = [int(x) for x in sys.argv[2].split(",")]
    nstart = int(sys.argv[3]); out = sys.argv[4]
    res = []
    for sd in seeds:
        t0 = time.time()
        inst = gen_instance("2x3", sd)
        exact, Vk = readings(inst, m)
        targ = purities(Vk)
        # exact targets as balls
        ctx.prec = 256
        tb = [Q_ball(v) for v in ball_readings(exact, range(m))]
        H = H_np(inst); psi = psi_np(inst)
        W, wi = W_spectral(H, psi)
        G_T = gamma(np.eye(6)); G_Q = gamma(W.conj().T)
        rng = np.random.default_rng([sd, 3, 33])
        classes = []        # dicts: V, Gamma, hits, first
        nconv = 0
        for s in range(nstart):
            V, r, ok = lm(haar(rng), Vk, targ)
            if not ok:
                continue
            nconv += 1
            Gm = gamma(V)
            for c in classes:
                if np.linalg.norm(c["G"] - Gm) < 1e-6:
                    c["hits"] += 1; break
            else:
                classes.append(dict(V=V, G=Gm, hits=1, first=s))
        rec = dict(seed=sd, m=m, nstart=nstart, n_converged=nconv, n_raw_classes=len(classes),
                   W_min_gap=wi["min_gap"], W_min_abs_c=wi["min_abs_c"], search_seconds=round(time.time() - t0, 1))
        isT = [float(np.linalg.norm(c["G"] - G_T)) for c in classes]
        isQ = [float(np.linalg.norm(c["G"] - G_Q)) for c in classes]
        rec["twin_trivial_dist"] = float(np.linalg.norm(G_T - G_Q))
        if m >= 24:
            certs = []
            for c, dT, dQ in zip(classes, isT, isQ):
                _, J = resid_jac(c["V"], Vk, targ)
                sv = np.linalg.svd(J, compute_uv=False)
                idx = pick_square(J, m); extra = [k for k in range(m) if k not in idx]
                ce = certify(c["V"], exact, idx, extra, tb)
                certs.append(dict(hits=c["hits"], first=c["first"], dist_T=dT, dist_twin=dQ, sigma_min=float(sv[-1]),
                                  cond=float(sv[0] / sv[-1]), cert=ce))
            good = [x for x in certs if x["cert"].get("ok") and x["cert"].get("extra_all_contain")]
            rec["classes"] = certs
            rec["n_classes"] = len(good)
            rec["T_found"] = any(x["dist_T"] < 1e-6 for x in good)
            rec["twin_found"] = any(x["dist_twin"] < 1e-6 for x in good)
            rec["n_uncertified"] = len(certs) - len(good)
        else:
            rec["n_classes"] = len(classes)
            rec["T_found"] = any(d < 1e-6 for d in isT); rec["twin_found"] = any(d < 1e-6 for d in isQ)
            rec["hits_top"] = sorted([c["hits"] for c in classes], reverse=True)[:10]
        rec["seconds"] = round(time.time() - t0, 1)
        res.append(rec)
        print(json.dumps({k: v for k, v in rec.items() if k != "classes"}), flush=True)
        if "classes" in rec:
            for x in rec["classes"]:
                print("   ", json.dumps(x), flush=True)
        json.dump(dict(m=m, results=res), open(HERE + out, "w"), indent=1)
    print("DONE")


if __name__ == "__main__":
    main()
