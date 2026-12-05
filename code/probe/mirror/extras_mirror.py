"""MIRROR descriptive extras (NOT scored, POST HOC where marked).  Non-sealed seeds only (9001+).
(a) twin distance vs strength of time-reversal breaking: H_eps = Re H + i eps Im H, psi_eps = Re psi + i eps Im psi.
(b) 8-qubit chaotic chain with broken time reversal, real product initial state: S(t) vs S(-t), twin check,
    level-spacing ratio; time-symmetric chain as control.
(c) oddity probes: W symmetric, W conj(W) = I (hidden antiunitary A = W^-1 K with A^2 = 1, [A, H] = 0, A psi = psi);
    spread of the 30 real-R readings at D = 16.
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, time
import numpy as np
from scipy.linalg import expm
sys.path.insert(0, _REPO + "/probe/mirror")
from mirrorlib import *
from flint import acb_mat as AM

OUT = _REPO + "/probe/mirror/"
res = {}


def to_acb(M):
    return AM([[acb(float(z.real), float(z.imag)) for z in row] for row in M])


# (a)
t0 = time.time()
EPS = [0.0, 1e-4, 1e-3, 1e-2, 0.03, 0.1, 0.3, 1.0]
ra = {}
for s in ("2x2", "2x3", "3x3", "2x2x2"):
    dims = SYSTEMS[s]; rows = []
    for sd in range(9001, 9006):
        inst = gen_instance(s, sd); H0 = H_np(inst)
        p0 = np.array([complex(float(a), float(b)) for a, b in zip(inst["pr"], inst["pi"])])
        for mode in ("H_only", "H_and_psi"):
            line = []
            for e in EPS:
                H = H0.real + 1j * e * H0.imag
                p = p0.real + 1j * e * p0.imag if mode == "H_and_psi" else p0.real.astype(complex)
                p = p / np.linalg.norm(p)
                W, _ = W_spectral(H, p)
                ctx.prec = 128
                lo, hi = nonlocality_bounds(to_acb(W), dims)
                line.append(dict(eps=e, imH_rel=float(np.linalg.norm(H.imag) / np.linalg.norm(H)), nonloc=hi))
            rows.append(dict(seed=sd, mode=mode, curve=line))
    ra[s] = rows
res["a_trs_scan"] = ra
print("(a) done", round(time.time() - t0, 1), flush=True)

# (b)
X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1.0, -1.0]).astype(complex)
I2 = np.eye(2)


def op(o, i, n):
    M = np.array([[1.0 + 0j]])
    for k in range(n):
        M = np.kron(M, o if k == i else I2)
    return M


def chain(n, rng, trs_break=True):
    H = np.zeros((2 ** n, 2 ** n), complex)
    for i in range(n - 1):
        H += (1 + 0.1 * rng.normal()) * op(Z, i, n) @ op(Z, i + 1, n)
        if trs_break:
            H += (0.4 + 0.1 * rng.normal()) * (op(X, i, n) @ op(Y, i + 1, n) - op(Y, i, n) @ op(X, i + 1, n))
    for i in range(n):
        H += (0.9045 + 0.1 * rng.normal()) * op(X, i, n) + (0.809 + 0.1 * rng.normal()) * op(Z, i, n)
        if trs_break:
            H += (0.3 + 0.1 * rng.normal()) * op(Y, i, n)
    return H


def S_half(v, n, cut):
    M = v.reshape(2 ** cut, -1)
    lam = np.linalg.svd(M, compute_uv=False) ** 2
    lam = lam[lam > 1e-300]
    return float(-np.sum(lam * np.log(lam)))


def rratio(ev):
    s = np.diff(np.sort(ev)); s = s[s > 1e-12]
    r = np.minimum(s[1:], s[:-1]) / np.maximum(s[1:], s[:-1])
    return float(np.mean(r))


rb = []
for n in (6, 8):
    for trs in (True, False):
        rng = np.random.default_rng(9100 + n)
        H = chain(n, rng, trs)
        th = rng.uniform(0, np.pi, n)
        psi = np.array([1.0 + 0j])
        for k in range(n):
            psi = np.kron(psi, np.array([np.cos(th[k] / 2), np.sin(th[k] / 2)], complex))
        lam, V = np.linalg.eigh(H)
        ts = np.linspace(0.25, 10, 40)
        Sp, Sm, Stw = [], [], []
        W, info = W_spectral(H, psi)
        cut = n // 2
        for t in ts:
            pf = V @ (np.exp(-1j * lam * t) * (V.conj().T @ psi)); pb = V @ (np.exp(1j * lam * t) * (V.conj().T @ psi))
            Sp.append(S_half(pf, n, cut)); Sm.append(S_half(pb, n, cut)); Stw.append(S_half(W @ pf, n, cut))
        Sp, Sm, Stw = map(np.array, (Sp, Sm, Stw))
        # all-cut / single-site check of twin(t) = truth(-t) at a few times
        dims = [2] * n
        tw_vs_back = max(spec_diff(W @ (V @ (np.exp(-1j * lam * t) * (V.conj().T @ psi))),
                                   V @ (np.exp(1j * lam * t) * (V.conj().T @ psi)), dims) for t in (0.5, 2.0, 7.0))
        # real-function data: cos(Ht) psi readings match for the twin
        cosd = max(spec_diff(*(lambda c: (c / np.linalg.norm(c), W @ c / np.linalg.norm(c)))(
            V @ (np.cos(lam * t) * (V.conj().T @ psi))), dims) for t in (0.5, 2.0, 7.0))
        # mid-spectrum level statistics (middle half)
        mid = lam[len(lam) // 4: 3 * len(lam) // 4]
        rb.append(dict(n=n, trs_broken=trs, r_ratio=rratio(mid), max_abs_S_t_minus_S_minus_t=float(np.max(np.abs(Sp - Sm))),
                       mean_abs_S_t_minus_S_minus_t=float(np.mean(np.abs(Sp - Sm))),
                       max_twin_S_vs_truth_S_minus_t=float(np.max(np.abs(Stw - Sm))),
                       max_twin_S_vs_truth_S_forward=float(np.max(np.abs(Stw - Sp))),
                       allcuts_twin_t_vs_truth_minus_t=tw_vs_back, cosHt_twin_vs_truth=cosd,
                       W_minus_I=float(np.max(np.abs(W - np.eye(len(W))))), min_abs_c=info["min_abs_c"],
                       imH_rel=float(np.linalg.norm(H.imag) / np.linalg.norm(H)),
                       S_samples=[[float(t), float(a), float(b)] for t, a, b in zip(ts[::5], Sp[::5], Sm[::5])]))
        print("(b)", rb[-1]["n"], trs, {k: v for k, v in rb[-1].items() if k != "S_samples"}, flush=True)
res["b_chain"] = rb

# (c)
rc = []
for s in SYSTEMS:
    dims = SYSTEMS[s]
    for sd in range(9001, 9004):
        inst = gen_instance(s, sd); H = H_np(inst); psi = psi_np(inst)
        W, _ = W_spectral(H, psi)
        A_comm = float(np.max(np.abs(np.linalg.inv(W) @ H.conj() @ W - H)))   # A H A^-1 = W^-1 conj(H) W
        K = krylov_exact(inst)
        vs = [to_np(comb_exact(K, c)) for c in inst["coefs"]]
        spread = max(spec_diff(vs[0], v, dims) for v in vs[1:])
        rc.append(dict(sys=s, seed=sd, W_sym=float(np.max(np.abs(W - W.T))),
                       W_conjW=float(np.max(np.abs(W.conj() @ W - np.eye(len(W))))),
                       A_commutes_H=A_comm, A_fixes_psi=float(np.max(np.abs(np.linalg.inv(W) @ psi.conj() - psi))),
                       readings_spread_vs_v1=spread))
res["c_oddities"] = rc
json.dump(res, open(OUT + "out_extras.json", "w"), indent=1)
print("extras done", round(time.time() - t0, 1))
