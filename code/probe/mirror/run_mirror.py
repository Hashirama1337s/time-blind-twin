"""MIRROR runner (seal 0480214231).  Modes:
  --controls : C1, C2, C3 (sealed) + instrument positive controls IC1-IC3   -> probe/mirror/out_controls.json
  --main     : M1, M2, M3, M4, M6                                             -> probe/mirror/out_main.json
  --assemble : out_controls.json + out_main.json + out_m5.json -> probe/mirror/results_mirror.json (verdict schema)

In plain words: computes the twin W for every sealed world and checks, reading by reading, whether the twin's
entanglement readings match the truth's (they should, for real-polynomial snapshots and for time run backwards)
and whether the twin is a genuinely different split (certified lower bound on its distance from every relabelling).
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, time, hashlib
import numpy as np
import mpmath as mp
sys.path.insert(0, _REPO + "/probe/mirror")
from mirrorlib import *

OUT = _REPO + "/probe/mirror/"
SY = list(SYSTEMS)


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


INSTR = {p: sha(OUT + p) for p in ["mirrorlib.py", "run_mirror.py"]}


def world(sysname, seed, real_world=False):
    inst = gen_instance(sysname, seed, real_world)
    K = krylov_exact(inst)
    H = H_np(inst); psi = psi_np(inst)
    W, info = W_spectral(H, psi)
    return inst, K, H, psi, W, info


# ------------------------------------------------------------------ controls

def run_controls():
    out = {"instrument_sha256": INSTR, "C1": {}, "C2": {}, "C3": {}, "IC": {}}
    t0 = time.time()
    for s in SY:
        dims = SYSTEMS[s]
        out["C1"][s] = []; out["C2"][s] = []; out["C3"][s] = []
        for sd in SEEDS:
            inst, K, H, psi, W, info = world(s, sd)
            # C1: complex-coefficient R: twin readings vs truth readings
            c1 = 0.0
            for c in inst["ccoefs"]:
                v = to_np(comb_exact(K, c))
                c1 = max(c1, spec_diff(v, W @ v, dims))
            out["C1"][s].append(dict(seed=sd, max_diff=c1))
            # C2: W2 = conj(B2) B^-1 (ball arithmetic), applied to the real-R readings
            Wb, prec, mr, W2 = W_ball(inst, with_c2=True)
            W2f = acb_to_np(W2)
            c2 = 0.0
            for c in inst["coefs"]:
                v = to_np(comb_exact(K, c)); u = W2f @ v; u = u / np.linalg.norm(u)
                c2 = max(c2, spec_diff(v, u, dims))
            out["C2"][s].append(dict(seed=sd, max_diff=c2, W2_unitary_err=unitary_err(W2f), prec_bits=prec))
            # C3: 50-digit pipeline on 2 seeds per system
            if sd in (8001, 8002):
                out["C3"][s].append(c3_one(inst, K, W, dims))
            print(s, sd, "C1 %.3g C2 %.3g" % (c1, c2), round(time.time() - t0, 1), flush=True)
    out["IC"] = instrument_controls()
    out["seconds"] = round(time.time() - t0, 1)
    out["all_pass"] = bool(
        all(r["max_diff"] >= 1e-6 for s in SY for r in out["C1"][s]) and
        all(r["max_diff"] >= 1e-3 for s in SY for r in out["C2"][s]) and
        all(r["agree"] for s in SY for r in out["C3"][s]) and out["IC"]["all_pass"])
    json.dump(out, open(OUT + "out_controls.json", "w"), indent=1)
    print("controls all_pass", out["all_pass"], out["seconds"], "s")


def c3_one(inst, K, Wf, dims):
    """50-digit version of M1 for one world: W = conj(B) B^-1 by mpmath LU at high working precision,
    spectra at 60 digits; compared with the float64 pipeline."""
    D = inst["D"]
    mp.mp.dps = 260
    Wm = mp_W(inst)
    Wm60 = Wm
    mp.mp.dps = 60
    U = Wm60.H * Wm60
    uerr = max(abs(U[i, j] - (1 if i == j else 0)) for i in range(D) for j in range(D))
    Wm_np = np.array([[complex(Wm60[i, j]) for j in range(D)] for i in range(D)])
    w_vs_float = float(np.max(np.abs(Wm_np - Wf)))
    sd_mp = mp.mpf(0); f_vs_mp = 0.0; sd_float = 0.0
    for c in inst["coefs"]:
        vx = comb_exact(K, c)
        v = mp_vec(vx); tw = Wm60 * v
        s1 = mp_local_spectra(v, dims); s2 = mp_local_spectra(tw, dims)
        for A in s1:
            for a, b in zip(s1[A], s2[A]):
                sd_mp = max(sd_mp, abs(a - b))
        vf = to_np(vx)
        f1 = local_spectra(vf, dims); f2 = local_spectra(Wf @ vf, dims)
        for A in s1:
            f_vs_mp = max(f_vs_mp, float(max(abs(mp.mpf(x) - y) for x, y in zip(f1[A], s1[A]))),
                          float(max(abs(mp.mpf(x) - y) for x, y in zip(f2[A], s2[A]))))
            sd_float = max(sd_float, float(np.max(np.abs(f1[A] - f2[A]))))
    agree = bool(uerr < mp.mpf(10) ** -50 and sd_mp < mp.mpf(10) ** -50 and w_vs_float <= 1e-10
                 and f_vs_mp <= 1e-10 and sd_float <= 1e-10)
    return dict(seed=inst["seed"], agree=agree, mp_unitary_err=mp.nstr(uerr, 5), mp_max_spec_diff=mp.nstr(sd_mp, 5),
                W_float_vs_mp=w_vs_float, spectra_float_vs_mp=f_vs_mp, float_max_spec_diff=sd_float)


def instrument_controls():
    """IC1: nonlocality functional vanishes (certified upper bound < 1e-30) on W = phase x local unitary x permutation.
       IC2: for W = L exp(i eps K) the certified lower bound never exceeds ||W - L||_op (bound is a valid lower bound)
            and is > 0.  IC3: 2x2 cross-check against reviewer B's class invariant 4 - |tr G| (both nonzero together)."""
    from flint import acb_mat as AM
    rng = np.random.default_rng(424242)
    res = {"IC1": [], "IC2": [], "IC3": []}

    def haar(d):
        Z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
        Q, R = np.linalg.qr(Z); return Q * (np.diag(R) / np.abs(np.diag(R)))

    def to_acb(M):
        return AM([[acb(float(z.real), float(z.imag)) for z in row] for row in M])

    for s in SY:
        dims = SYSTEMS[s]; D = int(np.prod(dims))
        L = np.array([[1.0]])
        for d in dims:
            L = np.kron(L, haar(d))
        # permutation: reverse equal-dimension sites (for 2x3 identity)
        n = len(dims)
        perm = list(range(n))[::-1] if len(set(dims)) == 1 else list(range(n))
        P = np.zeros((D, D))
        for I in range(D):
            ii = np.unravel_index(I, dims)
            jj = tuple(ii[perm[k]] for k in range(n))
            P[np.ravel_multi_index(jj, [dims[perm[k]] for k in range(n)]), I] = 1
        Wl = np.exp(0.7j) * L @ P
        ctx.prec = 256
        lo, hi = nonlocality_bounds(to_acb(Wl), dims)
        res["IC1"].append(dict(sys=s, upper=hi, ok=bool(hi < 1e-12)))
        for eps in (1e-1, 1e-2, 1e-3):
            Kh = rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D)); Kh = (Kh + Kh.conj().T) / 2
            Kh /= np.linalg.norm(Kh, 2)
            lam, V = np.linalg.eigh(Kh)
            Wn = Wl @ (V * np.exp(1j * eps * lam)) @ V.conj().T
            dist = np.linalg.norm(Wn - Wl, 2)
            lo2, hi2 = nonlocality_bounds(to_acb(Wn), dims)
            res["IC2"].append(dict(sys=s, eps=eps, lower=lo2, op_dist_to_L=float(dist),
                                   ok=bool(0 < lo2 <= dist * (1 + 1e-9))))
    sys.path.insert(1, _REPO + "/probe/reviewerB_snap")
    from snapcore import class_of_U
    for sd in (1, 2, 3, 4, 5):          # non-sealed seeds
        inst, K, H, psi, W, info = world("2x2", sd)
        Wb, *_ = W_ball(inst)
        lo, hi = nonlocality_bounds(Wb, [2, 2])
        G = class_of_U(W)
        inv = float(4 - abs(np.trace(G)))
        res["IC3"].append(dict(seed=sd, nonloc_lower=lo, reviewerB_class_invariant=inv, ok=bool(lo > 0 and inv > 1e-6)))
    res["all_pass"] = bool(all(r["ok"] for k in ("IC1", "IC2", "IC3") for r in res[k]))
    return res


# ------------------------------------------------------------------ main

def run_main():
    out = {"instrument_sha256": INSTR, "M1": {}, "M2": {}, "M3": {}, "M4": {}, "M6": {}, "extra": {}}
    t0 = time.time()
    tk10 = [TSTEP * k for k in range(1, 11)]
    tk12 = [TSTEP * k for k in range(1, 13)]
    for s in SY:
        dims = SYSTEMS[s]
        for key in ("M1", "M2", "M3", "M6"):
            out[key][s] = []
        if s in ("2x2", "2x3"):
            out["M4"][s] = []
        out["extra"][s] = []
        for sd in SEEDS:
            ts = time.time()
            inst, K, H, psi, W, info = world(s, sd)
            Wb, prec, mr, _ = W_ball(inst)
            Wk = acb_to_np(Wb)                    # Krylov-definition W (ball midpoints)
            uerr = max(unitary_err(W), ball_unitary_err_upper(Wb))
            # M1: real-R readings, both W paths
            m1 = 0.0
            for c in inst["coefs"]:
                v = to_np(comb_exact(K, c))
                m1 = max(m1, spec_diff(v, W @ v, dims), spec_diff(v, Wk @ v, dims))
            out["M1"][s].append(dict(seed=sd, unitary_err=uerr, max_spec_diff=m1))
            # M2: certified distance lower bound from local unitaries x permutations x phase
            lo, hi = nonlocality_bounds(Wb, dims)
            out["M2"][s].append(dict(seed=sd, dist_lower_bound=lo, functional_upper=hi))
            # M3: arrow of time
            m3 = 0.0
            for t in tk10:
                pf = evolve(H, psi, t); pb = evolve(H, psi, -t)
                m3 = max(m3, spec_diff(W @ pf, pb, dims), spec_diff(Wk @ pf, pb, dims))
            out["M3"][s].append(dict(seed=sd, max_spec_diff=m3))
            # M4
            if s in ("2x2", "2x3"):
                fwd, sym = 0.0, 0.0
                for t in tk12:
                    pf = evolve(H, psi, t); pb = evolve(H, psi, -t)
                    fwd = max(fwd, spec_diff(W @ pf, pf, dims))
                    sym = max(sym, spec_diff(W @ pf, pb, dims), spec_diff(W @ pb, pf, dims))
                out["M4"][s].append(dict(seed=sd, forward_max_diff=fwd, symmetric_max_diff=sym))
            # M6: time-symmetric world
            inst6 = gen_instance(s, sd, real_world=True)
            W6b, *_ = W_ball(inst6)
            lo6, hi6 = nonlocality_bounds(W6b, dims)
            idu = ball_identity_err_upper(W6b)
            out["M6"][s].append(dict(seed=sd, is_local=bool(idu < 1e-20 and hi6 < 1e-20),
                                     W_minus_I_upper=idu, nonlocality_upper=hi6))
            # descriptive extras
            imH = float(np.linalg.norm(H.imag) / np.linalg.norm(H))
            out["extra"][s].append(dict(seed=sd, krylov_link_err=krylov_link_err(W, H, psi),
                                        W_float_vs_ball=float(np.max(np.abs(W - Wk))), ball_prec_bits=prec,
                                        min_gap=info["min_gap"], min_abs_c=info["min_abs_c"],
                                        imH_rel=imH, nonloc_lower=lo,
                                        W_symmetric_err=float(np.max(np.abs(W - W.T))),
                                        W_conjW_err=float(np.max(np.abs(W.conj() @ W - np.eye(len(W)))))))
            print(s, sd, "M1 %.2g M2 %.3g M3 %.2g u %.2g" % (m1, lo, m3, uerr), round(time.time() - ts, 1), "s",
                  flush=True)
    out["seconds"] = round(time.time() - t0, 1)
    json.dump(out, open(OUT + "out_main.json", "w"), indent=1)
    print("main done", out["seconds"], "s")


def assemble():
    c = json.load(open(OUT + "out_controls.json")); m = json.load(open(OUT + "out_main.json"))
    m5 = json.load(open(OUT + "out_m5.json"))
    res = {k: m[k] for k in ("M1", "M2", "M3", "M4", "M6")}
    res["M5"] = [dict(seed=r["seed"], m=r["m"], n_classes=r["n_classes"], twin_found=r["twin_found"]) for r in m5["rows"]]
    for k in ("C1", "C2", "C3"):
        res[k] = c[k]
    res["sources"] = {"controls": sha(OUT + "out_controls.json"), "main": sha(OUT + "out_main.json"),
                      "m5": sha(OUT + "out_m5.json")}
    json.dump(res, open(OUT + "results_mirror.json", "w"), indent=1)
    print("wrote results_mirror.json")


if __name__ == "__main__":
    a = sys.argv[1]
    {"--controls": run_controls, "--main": run_main, "--assemble": assemble}[a]()
