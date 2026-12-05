"""Certification of split-class solutions (blind reviewer B, SNAPPASS) with python-flint ball arithmetic.

Chart: G(S) = C(S) = 2 (I - iS/2)^-1 - I  (Cayley; symmetric unitary for every real symmetric S, exactly).
Unknown: S = S0 + sum_b e_b B_b, B_b an exact rational traceless symmetric basis (9), slice transversal to phase.
Equations (mode ent): F_k = |w_k^T G w_k|^2 - |w_k^T w_k|^2,  k in a chosen square subset of 9 indices.
Krawczyk: K = c - Y F(c) + (I - Y J(X))(X - c);  K subset int(X)  =>  unique zero in X.
Inputs w_k are built in ball arithmetic from the exact integer instance.
"""
import sys, json, time
import numpy as np
import flint
from flint import arb, acb, acb_mat, arb_mat, ctx
from snapcore import gen_instance, MB, SIG

BAS = []
for i in range(4):
    for j in range(i + 1, 4):
        E = np.zeros((4, 4)); E[i, j] = E[j, i] = 1; BAS.append(E)
for d in range(3):
    E = np.zeros((4, 4)); E[d, d] = 1; E[d + 1, d + 1] = -1; BAS.append(E)


def W_ball(inst, m):
    """magic-basis coefficient rows w_k (acb lists) of normalised v_k."""
    H = [[acb(int(inst["H"][i, j].real), int(inst["H"][i, j].imag)) for j in range(4)] for i in range(4)]
    psi = [acb(int(z.real), int(z.imag)) for z in inst["psi"]]
    Kr = [psi]
    for _ in range(3):
        p = Kr[-1]; Kr.append([sum((H[i][j] * p[j] for j in range(4)), acb(0)) for i in range(4)])
    s2 = arb(2).sqrt() / 2
    # MB^dag v : MB columns (Phi+, iPhi-, iPsi+, Psi-) /sqrt2 ; conj transpose
    MBi = [[acb(round(MB[i, j].real * np.sqrt(2)), round(MB[i, j].imag * np.sqrt(2))) for j in range(4)] for i in range(4)]
    Ws = []
    for c in inst["coefs"][:m]:
        v = [sum((acb(c[j].real, c[j].imag) * Kr[j][i] if isinstance(c[j], complex) else arb(int(c[j])) * Kr[j][i]
                  for j in range(4)), acb(0)) for i in range(4)]
        nrm = sum((abs(x) ** 2 for x in v), arb(0)).sqrt()
        v = [x / nrm for x in v]
        w = [sum((MBi[j][i].conjugate() * v[j] for j in range(4)), acb(0)) * s2 for i in range(4)]
        Ws.append(w)
    return Ws


def Smat(S0, e):
    """S0: 4x4 list of arb (exact rationals as arb), e: 9 arb -> acb_mat S."""
    M = [[S0[i][j] + sum((e[b] * arb(int(BAS[b][i, j])) for b in range(9) if BAS[b][i, j] != 0), arb(0))
          for j in range(4)] for i in range(4)]
    return M


def evalF(Ws, idx, S0, e, need_jac=True):
    S = Smat(S0, e)
    A = acb_mat([[(acb(1) if i == j else acb(0)) - acb(0, 1) * S[i][j] / 2 for j in range(4)] for i in range(4)])
    R = A.inv()
    G = 2 * R - acb_mat([[1 if i == j else 0 for j in range(4)] for i in range(4)])
    F, J = [], []
    for k in idx:
        w = acb_mat([[x] for x in Ws[k]])
        q = (w.transpose() * G * w)[0, 0]
        q0 = (w.transpose() * w)[0, 0]
        F.append(abs(q) ** 2 - abs(q0) ** 2)
        if need_jac:
            Rw = R * w
            row = []
            for b in range(9):
                Bb = acb_mat(BAS[b].astype(int).tolist())
                dq = acb(0, 1) * (Rw.transpose() * Bb * Rw)[0, 0]
                row.append(2 * (q.conjugate() * dq).real)
            J.append(row)
    return F, J, G


def mid_float(x):
    return float(x.mid()) if isinstance(x, arb) else float(x.real.mid())


def S0_from_G(G):
    """real symmetric S0 (exact dyadic rationals) with C(S0) = e^{i phi} G, phi chosen to keep eigenphases off pi."""
    a = 0.3717
    _, O = np.linalg.eigh(a * G.real + (1 - a) * G.imag)
    D = np.einsum('ji,jk,ki->i', O, G, O)
    th = np.angle(D)
    # choose phi so that max |theta+phi| is minimal on the circle (centre the phases at 0)
    best, bphi = 9, 0
    for phi in np.linspace(-np.pi, np.pi, 721):
        t = np.angle(np.exp(1j * (th + phi)))
        if np.max(np.abs(t)) < best: best, bphi = np.max(np.abs(t)), phi
    t = np.angle(np.exp(1j * (th + bphi)))
    S0 = (O * (2 * np.tan(t / 2))) @ O.T
    return S0, best


def certify(Ws, idx, Gfloat, prec=256, newton=40, r0=1e-30, extra_idx=()):
    ctx.prec = prec
    S0f, maxph = S0_from_G(Gfloat)
    S0 = [[arb(float(S0f[i, j])) for j in range(4)] for i in range(4)]
    # symmetrise exactly
    for i in range(4):
        for j in range(i):
            S0[i][j] = S0[j][i]
    e = [arb(0)] * 9
    for it in range(newton):
        F, J, _ = evalF(Ws, idx, S0, e)
        Jm = arb_mat([[x.mid() for x in row] for row in J])
        Fm = arb_mat([[x.mid()] for x in F])
        d = Jm.solve(Fm)
        e = [arb((e[b] - d[b, 0]).mid()) for b in range(9)]
        if max(abs(mid_float(x)) for x in F) < 1e-70 and it > 3:
            break
    F, J, _ = evalF(Ws, idx, S0, e)
    res_mid = max(abs(mid_float(x)) for x in F)
    Jm = np.array([[mid_float(x) for x in row] for row in J])
    svals = np.linalg.svd(Jm, compute_uv=False)
    Y = arb_mat([[arb(float(x)) for x in row] for row in np.linalg.inv(Jm)])
    c = e
    ok, rad = False, r0
    for attempt in range(6):
        X = [c[b] + arb(0, rad) for b in range(9)]
        Fc, _, _ = evalF(Ws, idx, S0, c, need_jac=False)
        try:
            _, JX, _ = evalF(Ws, idx, S0, X)
        except ZeroDivisionError:
            break
        JXm = arb_mat(JX)
        Fcm = arb_mat([[x] for x in Fc])
        Dm = arb_mat([[X[b] - c[b]] for b in range(9)])
        I9 = arb_mat([[1 if i == j else 0 for j in range(9)] for i in range(9)])
        K = arb_mat([[c[b]] for b in range(9)]) - Y * Fcm + (I9 - Y * JXm) * Dm
        inside = all((abs(K[b, 0] - c[b]) < arb(rad)) for b in range(9))
        if inside:
            ok = True; break
        rad *= 1e5
    out = dict(certified=bool(ok), box_radius=rad, residual_mid=res_mid, jac_svals=[float(s) for s in svals],
               max_eigphase=float(maxph))
    try:
        _, _, Gb = evalF(Ws, idx, S0, [c[b] + arb(0, rad) for b in range(9)], need_jac=False)
    except ZeroDivisionError:
        Gb = None
    out["G_ball"] = Gb
    # extra equations evaluated on the whole box
    if extra_idx:
        X = [c[b] + arb(0, rad) for b in range(9)]
        Fx, _, _ = evalF(Ws, list(extra_idx), S0, X, need_jac=False)
        out["extra_eqs"] = [dict(k=int(k), contains_zero=bool(f.contains(0)), value=f.str(5, radius=True))
                            for k, f in zip(extra_idx, Fx)]
    return out


def class_distance_lower(G1, G2):
    """lower bound of 4 - |tr(G1^dag G2)| ; > 0 certifies distinct classes mod phase."""
    t = acb(0)
    for i in range(4):
        for j in range(4):
            t += G1[j, i].conjugate() * G2[j, i]
    return arb(4) - abs(t)
