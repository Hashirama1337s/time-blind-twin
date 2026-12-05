"""MIRROR M5 (seal 0480214231): certified global search for every two-qubit split class that reproduces m real-R
entanglement readings (m = 12, 15), seeds 8001-8010.  Built on blind reviewer B's method (probe/reviewerB_snap), reused as is:
  * class space SymU(4)/phase via G = U_M^T U_M (magic basis); classes are splits mod local unitaries + swap;
  * arm A: continuation sweeps of the m = 8 solution loops (p9_trace.trace_loop), f_9 sign changes refined (refine9);
    two step sizes / start streams;  arm B: Levenberg-Marquardt multistart directly on all m equations;
  * closure under the involution U -> conj(U) W (maps solutions to solutions for real R);
  * every candidate certified by Krawczyk (cert.certify, 256-bit balls) on 9 equations, the remaining m - 9
    equations evaluated on the certified box (contains zero / excludes zero).
n_classes = number of certified candidates whose box satisfies all m equations (no extra equation excludes zero).
twin_found = the twin class (class of W) is among them AND was found by a search arm (not only by closure).
Usage: m5_search.py <seeds comma list> [out json name]
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, time, hashlib
import numpy as np
sys.path.insert(0, _REPO + "/probe/mirror")
sys.path.insert(1, _REPO + "/probe/reviewerB_snap")
from mirrorlib import gen_instance, H_np, psi_np, W_spectral
from snapcore import vecs_np, to_magic, class_of_U, same_class, entropy_np, MB
from p3_fast import lm, random_symU, resid_jac, sqrt_sym
from p9_trace import trace_loop, refine9
from cert import W_ball as W_ball_B, certify, class_distance_lower
from flint import ctx

OUT = _REPO + "/probe/mirror/"
MS = (12, 15)
ARMS = [dict(h0=0.02, nstart=1000, rseed=77), dict(h0=0.01, nstart=600, rseed=78)]
NSTART_B = 300


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def reviewerB_inst(sd, m):
    inst = gen_instance("2x2", sd)
    H = np.zeros((4, 4), dtype=object)
    for i in range(4):
        for j in range(4):
            H[i, j] = complex(int(inst["Hr"][i, j]), int(inst["Hi"][i, j]))
    psi = [complex(int(a), int(b)) for a, b in zip(inst["pr"], inst["pi"])]
    return inst, dict(seed=sd, H=H, psi=psi, coefs=inst["coefs"][:m], coef="real", eig_control=False)


def U_of_G(G):
    return MB @ sqrt_sym(G) @ MB.conj().T


def sweep(Wm, targ, arm):
    rng = np.random.default_rng(arm["rseed"]); h0 = arm["h0"]
    loops, sol9, newat = [], [], []
    for s in range(arm["nstart"]):
        G, r, _ = lm(Wm[:8], targ[:8], random_symU(rng), "ent", iters=2000)
        if np.max(np.abs(r)) > 1e-11:
            continue
        if any(np.sqrt(np.maximum(0.0, 4 - np.abs(np.einsum('ij,nij->n', G.conj(), L)))).min() < 2 * h0 for L in loops):
            continue
        pts, cr, closed, length = trace_loop(Wm, targ, G, h0=h0)
        loops.append(np.array(pts)); newat.append(s)
        for (Ga, Gb) in cr:
            for Gs in refine9(Wm, targ, Ga, Gb):
                if not any(same_class(Gs, X, 1e-7) for X in sol9):
                    sol9.append(Gs)
    return sol9, dict(nloops=len(loops), new_loop_at=newat, n_sol9=len(sol9),
                      loop_lengths=[float(len(L)) for L in loops])


def run_seed(sd):
    t0 = time.time()
    mmax = max(MS)
    inst, bi = reviewerB_inst(sd, mmax)
    vs = vecs_np(bi)
    Wm = np.array([to_magic(v) for v in vs])
    targ = np.abs(np.einsum('ki,ki->k', Wm, Wm)) ** 2
    Wt, _ = W_spectral(H_np(inst), psi_np(inst))
    Gtw = class_of_U(Wt)
    cands, src = [], []

    def add(G, tag):
        for i, X in enumerate(cands):
            if same_class(G, X, 1e-6):
                src[i].add(tag); return
        cands.append(G); src.append({tag})

    arminfo = []
    for k, arm in enumerate(ARMS):
        ta = time.time()
        sol9, info = sweep(Wm, targ, arm)
        info["seconds"] = round(time.time() - ta, 1); arminfo.append(info)
        for G in sol9:
            add(G, f"sweep{k}")
    rows = []
    for m in MS:
        tb = time.time()
        rng = np.random.default_rng(1000 + m)
        nB = 0
        for s in range(NSTART_B):
            G, r, _ = lm(Wm[:m], targ[:m], random_symU(rng), "ent", iters=400)
            if np.max(np.abs(r)) < 1e-11:
                nB += 1; add(G, f"multistart_m{m}")
        tB = round(time.time() - tb, 1)
        # closure under U -> conj(U) W
        for G in list(cands):
            add(class_of_U(U_of_G(G).conj() @ Wt), "closure")
        ctx.prec = 256
        Ws = W_ball_B(bi, m)
        recs = []
        for i, G in enumerate(cands):
            c = certify(Ws, list(range(9)), G, extra_idx=tuple(range(9, m)))
            U = U_of_G(G)
            recs.append(dict(certified=c["certified"], box_radius=c["box_radius"],
                             all_extra_contain_zero=all(x["contains_zero"] for x in c["extra_eqs"]),
                             is_identity=bool(same_class(G, np.eye(4), 1e-7)), is_twin=bool(same_class(G, Gtw, 1e-7)),
                             sources=sorted(src[i]), entropy_recheck=float(max(abs(entropy_np(U @ v) - entropy_np(v))
                                                                               for v in vs[:m])),
                             G_ball=c["G_ball"]))
        sols = [r for r in recs if r["certified"] and r["all_extra_contain_zero"]]
        uncert = [i for i, r in enumerate(recs) if not r["certified"]]
        third = [r for r in sols if not (r["is_identity"] or r["is_twin"])]
        tw = [r for r in sols if r["is_twin"]]
        idn = [r for r in sols if r["is_identity"]]
        twin_found = bool(tw and any(t != "closure" for t in tw[0]["sources"]))
        sep = None
        if tw and idn:
            d = class_distance_lower(tw[0]["G_ball"], idn[0]["G_ball"]); sep = float(d.mid()) - float(d.rad())
        rows.append(dict(seed=sd, m=m, n_classes=len(sols), twin_found=twin_found, truth_found=bool(idn),
                         n_third=len(third), n_candidates=len(recs), n_uncertified=len(uncert),
                         n_certified_excluded=sum(1 for r in recs if r["certified"] and not r["all_extra_contain_zero"]),
                         twin_sources=tw[0]["sources"] if tw else None, truth_twin_sep_lower=sep,
                         multistart_converged=nB, multistart_seconds=tB,
                         max_box_radius=max(r["box_radius"] for r in recs),
                         max_entropy_recheck_solutions=max((r["entropy_recheck"] for r in sols), default=None)))
        print(json.dumps(rows[-1]), flush=True)
    return rows, dict(seed=sd, arms=arminfo, seconds=round(time.time() - t0, 1))


if __name__ == "__main__":
    seeds = [int(x) for x in sys.argv[1].split(",")]
    name = sys.argv[2] if len(sys.argv) > 2 else "out_m5.json"
    allrows, info = [], []
    for sd in seeds:
        r, i = run_seed(sd); allrows += r; info.append(i)
        print("seed", sd, "done", i["seconds"], "s", flush=True)
    json.dump(dict(instrument_sha256={p: sha(OUT + p) for p in ["mirrorlib.py", "m5_search.py"]},
                   rows=allrows, seed_info=info), open(OUT + name, "w"), indent=1)
