"""Fast global search (own Levenberg-Marquardt in a moving chart on SymU(4)/phase).
Same object as p3_search.py (which is kept as the slow scipy cross-check).
Chart at G: G(E) = V exp(iE) V, V = G^(1/2) symmetric (Takagi G = O D O^T, O real), E traceless real symmetric (9).
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, time
import numpy as np
from snapcore import *

import os
SEARCH_ITERS = int(os.environ.get("SEARCH_ITERS", "200"))
TRI = [(i, j) for i in range(4) for j in range(i, 4)]
_B = []
for (i, j) in TRI:
    E = np.zeros((4, 4)); E[i, j] = E[j, i] = 1; _B.append(E.ravel())
_B = np.array(_B)
_Iv = np.eye(4).ravel()
_B = _B - np.outer(_B @ _Iv, _Iv) / 4
_, _, _Vt = np.linalg.svd(_B)
BASIS = np.array([_Vt[k].reshape(4, 4) for k in range(9)])   # orthonormal traceless symmetric


def takagi(G):
    a = 0.3717
    _, O = np.linalg.eigh(a * G.real + (1 - a) * G.imag)
    D = np.einsum('ji,jk,ki->i', O, G, O)
    return O, D


def sqrt_sym(G):
    O, D = takagi(G)
    return (O * np.sqrt(D)) @ O.T


def resid_jac(W, targ, G, mode):
    V = sqrt_sym(G)
    q = np.einsum('ki,ij,kj->k', W, G, W)
    WV = W @ V                                   # rows: (V w_k)^T  (V symmetric)
    dq = 1j * np.einsum('ki,bij,kj->kb', WV, BASIS, WV)   # m x 9
    if mode == "ent":
        r = np.abs(q) ** 2 - targ
        J = 2 * np.real(np.conj(q)[:, None] * dq)
    else:
        r = np.concatenate([q.real, q.imag])
        J = np.vstack([dq.real, dq.imag])
    return r, J, V


def step(V, e):
    E = np.einsum('b,bij->ij', e, BASIS)
    G = V @ symexp(E) @ V
    return 0.5 * (G + G.T)


def lm(W, targ, G, mode, iters=200, tol=1e-13):
    lam = 1e-3
    r, J, V = resid_jac(W, targ, G, mode)
    c = r @ r
    for it in range(iters):
        A = J.T @ J
        g = J.T @ r
        e = -np.linalg.solve(A + lam * (np.diag(np.diag(A)) + 1e-12 * np.eye(9)), g)
        G2 = step(V, e)
        r2, J2, V2 = resid_jac(W, targ, G2, mode)
        c2 = r2 @ r2
        if c2 < c:
            G, r, J, V, c = G2, r2, J2, V2, c2
            lam = max(lam / 5, 1e-12)
            if np.max(np.abs(r)) < tol:
                break
        else:
            lam *= 4
            if lam > 1e10:
                break
    return G, r, J


def haar_O(rng):
    Q, R = np.linalg.qr(rng.normal(size=(4, 4)))
    return Q * np.sign(np.diag(R))


def random_symU(rng):
    O = haar_O(rng)
    return (O * np.exp(1j * rng.uniform(0, 2 * np.pi, 4))) @ O.T


def search(W, mode, nstarts, rng, tol=1e-11):
    targ = np.abs(np.einsum('ki,ki->k', W, W)) ** 2
    sols, hits, first, nconv = [], [], [], 0
    for s in range(nstarts):
        G, r, J = lm(W, targ, random_symU(rng), mode, iters=SEARCH_ITERS)
        if np.max(np.abs(r)) > tol:
            continue
        nconv += 1
        for idx, H in enumerate(sols):
            if same_class(G, H, 1e-7):
                hits[idx] += 1; break
        else:
            sols.append(G); hits.append(1); first.append(s)
    return sols, hits, first, nconv


def spinflip_class(inst):
    """Predicted extra class for real-coefficient instances: U' = (sy x sy) conj(B) B^-1, B = [psi,H psi,H^2 psi,H^3 psi]."""
    H = np.array(inst["H"], dtype=complex); psi = np.array(inst["psi"], dtype=complex)
    B = np.column_stack([np.linalg.matrix_power(H, j) @ psi for j in range(4)])
    U = np.kron(SIG[2], SIG[2]) @ B.conj() @ np.linalg.inv(B)
    return U, class_of_U(U)


def instance_W(mode, sd, m, coef):
    if mode == "ent":
        inst = gen_instance(sd, coef=coef)
        vs = vecs_np(inst)[:m]
    else:
        inst = None
        r2 = np.random.default_rng(sd)
        vs = []
        for k in range(m):
            a = r2.integers(-20, 21, 2) + 1j * r2.integers(-20, 21, 2)
            b = r2.integers(-20, 21, 2) + 1j * r2.integers(-20, 21, 2)
            v = np.kron(a, b); vs.append(v / np.linalg.norm(v))
    return inst, vs, np.array([to_magic(v) for v in vs])


if __name__ == "__main__":
    mode = sys.argv[1]; m = int(sys.argv[2])
    seeds = [int(s) for s in sys.argv[3].split(",")]
    nstarts = int(sys.argv[4]); coef = sys.argv[5] if len(sys.argv) > 5 else "real"
    rseed = int(sys.argv[6]) if len(sys.argv) > 6 else 99
    rng = np.random.default_rng(rseed)
    out = []
    for sd in seeds:
        t0 = time.time()
        inst, vs, W = instance_W(mode, sd, m, coef)
        sols, hits, first, nconv = search(W, mode, nstarts, rng)
        pred = None
        if mode == "ent":
            Usf, Gsf = spinflip_class(inst)
            pred = dict(unitarity_err=float(np.abs(Usf.conj().T @ Usf - np.eye(4)).max()),
                        is_identity_class=bool(same_class(Gsf, np.eye(4), 1e-7)),
                        found=bool(any(same_class(Gsf, G, 1e-6) for G in sols)),
                        entropy_err=float(max(abs(entropy_np(Usf @ v) - entropy_np(v)) for v in vs)))
        info = []
        targ = np.abs(np.einsum('ki,ki->k', W, W)) ** 2
        for G, h, fh in zip(sols, hits, first):
            r, J, _ = resid_jac(W, targ, G, mode)
            sv = np.linalg.svd(J, compute_uv=False)
            info.append(dict(hits=h, first_start=fh, is_identity=bool(same_class(G, np.eye(4), 1e-7)),
                             is_spinflip=bool(mode == "ent" and same_class(G, Gsf, 1e-6)),
                             maxres=float(np.abs(r).max()), sv_min=float(sv.min()),
                             G=[[repr(complex(z)) for z in row] for row in G]))
        rec = dict(seed=sd, m=m, mode=mode, coef=coef, nstarts=nstarts, start_rng=rseed, nconverged=nconv,
                   nclasses=len(sols), spinflip=pred, classes=info, seconds=round(time.time() - t0, 1))
        print(sd, m, mode, coef, "conv", nconv, "classes", len(sols), "hits", hits[:20], "first", first[:20],
              "id", [i['is_identity'] for i in info][:6], "sf", [i['is_spinflip'] for i in info][:6], "pred", pred,
              "svmin", [float('%.3g' % i['sv_min']) for i in info][:8], rec["seconds"], "s", flush=True)
        out.append(rec)
    json.dump(out, open(_REPO + f"/probe/reviewerB_snap/out_p3f_{mode}_m{m}_{coef}_{seeds[0]}_n{nstarts}.json", "w"), indent=1)
