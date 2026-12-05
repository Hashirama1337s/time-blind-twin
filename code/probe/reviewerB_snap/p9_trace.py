"""Curve-sweep search (blind reviewer B, SNAPPASS): an independent, completeness-oriented global search for m = 9, 10.

Idea: the solution set of the first 8 entropy equations is a compact 1-manifold (certified rank 8 at I), i.e. a union of
closed loops in SymU(4)/phase.  (1) multistart on the 8 equations (underdetermined, easy convergence) lands on loops;
(2) each new loop is traced in full by predictor-corrector continuation; (3) sign changes of f_9 along a loop are refined
with Newton on 9 equations -> every m = 9 solution lying on a found loop; f_10 is then tested at each.
Loops are identified by proximity to stored traced points.
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, time
import numpy as np
from snapcore import *
from p3_fast import resid_jac, step, lm, random_symU, sqrt_sym, BASIS, instance_W

TRI = None
ITERS = 2000


def tangent(J, prev=None):
    _, s, Vt = np.linalg.svd(J)
    t = Vt[-1]
    return t, s


def amb(V, e):
    return V @ (1j * np.einsum('b,bij->ij', e, BASIS)) @ V


def correct(W8, t8, G, iters=8):
    for _ in range(iters):
        r, J, V = resid_jac(W8, t8, G, "ent")
        if np.max(np.abs(r)) < 1e-13:
            return G, True
        d = -np.linalg.pinv(J) @ r
        G = step(V, d)
    r, J, V = resid_jac(W8, t8, G, "ent")
    return G, np.max(np.abs(r)) < 1e-10


def cdist(G1, G2):
    return np.sqrt(max(0.0, 4 - abs(np.trace(G1.conj().T @ G2))))


def trace_loop(W, targ, G0, h0=0.02, maxsteps=200000):
    W8, t8 = W[:8], targ[:8]
    pts = [G0]; G = G0
    r, J, V = resid_jac(W8, t8, G, "ent")
    t, _ = tangent(J)
    T_prev = amb(V, t)
    f9 = lambda G: resid_jac(W[8:9], targ[8:9], G, "ent")[0][0]
    fprev = f9(G); crossings = []
    h = h0; travelled = 0.0; closed = False
    for it in range(maxsteps):
        Gp = step(V, h * t)
        Gc, ok = correct(W8, t8, Gp)
        if not ok or cdist(Gc, G) > 3 * h:
            h /= 2
            if h < 1e-7:
                break
            continue
        travelled += cdist(Gc, G)
        r, J, V2 = resid_jac(W8, t8, Gc, "ent")
        t2, s = tangent(J)
        T2 = amb(V2, t2)
        if np.real(np.vdot(T_prev, T2)) < 0:
            t2 = -t2; T2 = -T2
        fc = f9(Gc)
        if np.sign(fc) != np.sign(fprev):
            crossings.append((G, Gc))
        G, V, t, T_prev, fprev = Gc, V2, t2, T2, fc
        pts.append(G)
        if h < h0: h = min(h0, h * 1.5)
        if travelled > 10 * h0 and cdist(G, G0) < 0.75 * h0:
            closed = True; break
    return pts, crossings, closed, travelled


def refine9(W, targ, Ga, Gb):
    sols = []
    for G in (Ga, Gb):
        Gs, r, _ = lm(W[:9], targ[:9], G, "ent", iters=ITERS)
        if np.max(np.abs(r)) < 1e-11:
            sols.append(Gs)
    return sols


def run(sd, coef, nstart8, rng, h0):
    inst, vs, W = instance_W("ent", sd, 10, coef)
    targ = np.abs(np.einsum('ki,ki->k', W, W)) ** 2
    loops = []          # list of arrays of points
    sol9 = []
    nconv8 = 0; nnewloop_at = []
    t0 = time.time()
    for s in range(nstart8):
        G, r, _ = lm(W[:8], targ[:8], random_symU(rng), "ent", iters=ITERS)
        if np.max(np.abs(r)) > 1e-11:
            continue
        nconv8 += 1
        known = False
        for L in loops:
            d = np.sqrt(np.maximum(0.0, 4 - np.abs(np.einsum('ij,nij->n', G.conj(), L))))
            if d.min() < 2 * h0:
                known = True; break
        if known:
            continue
        pts, cr, closed, length = trace_loop(W, targ, G, h0=h0)
        loops.append(np.array(pts)); nnewloop_at.append(s)
        for (Ga, Gb) in cr:
            for Gs in refine9(W, targ, Ga, Gb):
                if not any(same_class(Gs, H, 1e-7) for H in sol9):
                    sol9.append(Gs)
        print(f"  seed {sd} start {s}: new loop #{len(loops)} closed={closed} length={length:.3f} "
              f"pts={len(pts)} crossings={len(cr)} total sol9={len(sol9)}", flush=True)
    r10 = []
    for G in sol9:
        r = resid_jac(W, targ, G, "ent")[0]
        r10.append(float(abs(r[9])))
    return dict(seed=sd, coef=coef, nstart8=nstart8, nconv8=nconv8, nloops=len(loops), new_loop_at=nnewloop_at,
                loop_closed=None, n_sol9=len(sol9),
                sol9_is_identity=[bool(same_class(G, np.eye(4), 1e-7)) for G in sol9],
                sol9_abs_f10=r10, n_sol10=sum(1 for x in r10 if x < 1e-9),
                G9=[[[repr(complex(z)) for z in row] for row in G] for G in sol9],
                seconds=round(time.time() - t0, 1))


if __name__ == "__main__":
    seeds = [int(s) for s in sys.argv[1].split(",")]
    nstart8 = int(sys.argv[2]); coef = sys.argv[3]; h0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.02
    rng = np.random.default_rng(int(sys.argv[5]) if len(sys.argv) > 5 else 77)
    out = []
    for sd in seeds:
        rec = run(sd, coef, nstart8, rng, h0)
        print(json.dumps({k: v for k, v in rec.items() if k != "G9"}), flush=True)
        out.append(rec)
    json.dump(out, open(_REPO + f"/probe/reviewerB_snap/out_p9_{coef}_{seeds[0]}_n{nstart8}_h{h0}.json", "w"), indent=1)
