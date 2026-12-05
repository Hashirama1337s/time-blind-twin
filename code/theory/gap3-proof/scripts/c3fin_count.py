"""BAR-C3FIN P2 / N1 instrument: number of distinct extra case-C1 planes (Prop E system) for a 2 x d cut.

In plain words: a world's purity quartic for a qubit cut hides isolated flat slices besides the T-pieces. They are the
solutions (gamma, (s:t), r) of  r^T (s P_0 - t P_1) = 0,  r^T (s Q_0 - t Q_1) r = 0,  (r^T P_0, r^T P_1) != 0
(probe/gap3/g1_witness.py, unchanged logic, generalised from d = 4 to any d: r in P^(d-1)). We count distinct solutions
over F_p-bar (vdim of the saturated chart ideal, accepted only if every point is simple:
ideal + full Jacobian minors = (1); otherwise the row reports -1 -- Singular's radical() needs p < 2^29), summed over the disjoint charts
gamma: (1, g) | (0, 1);  (s:t): (1:t) | (0:1);  r: first nonzero coordinate = 1.
Prediction 2d(d-1): 12 at d = 3 (2x3, qubit cut = site 0), 24 at d = 4 (2x2x2).
Usage: c3fin_count.py sysname site seeds(comma) prime_indices(comma) [out.json]
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, time
sys.path.insert(0, _REPO + "/probe/gap3")
sys.path.insert(0, _REPO + "/probe/mirror")
from gap3lib import PRIMES, world, W_mod, inv_mod_mat, cut_matrix_entries, sing_matrix, wsl_run
from mirrorlib import SYSTEMS

SDIR = _REPO + "/theory/gap3-proof/sing/"


def blocks(Wm, dims, site):
    N = len(Wm); H = N // dims[site]
    ent = cut_matrix_entries(dims, site)
    perm = [None] * N
    for i, (r, c) in enumerate(ent):
        perm[r * H + c] = i
    Wp = [[Wm[perm[i]][perm[j]] for j in range(N)] for i in range(N)]
    return {(k, l): [[Wp[k * H + i][l * H + j] for j in range(H)] for i in range(H)] for k in range(2) for l in range(2)}, H


def script(W, dims, site, p, tag, cases=("C1", "C2")):
    assert dims[site] == 2
    Winv = inv_mod_mat(W, p)
    _, d = blocks(W, dims, site)
    nv = d + 2
    L = ['LIB "primdec.lib"; LIB "elim.lib"; option(redSB);',
         f"ring R = {p},(g,t,r(1..{d})),dp;", "int i; ideal Z; ideal ND; ideal Is; int n; int nr;",
         f"matrix rr[{d}][1]; for(i=1;i<={d};i++){{rr[i,1]=r(i);}}"]
    for typ in cases:
        B, _ = blocks(W if typ == "C1" else Winv, dims, site)
        for (k, l), M in B.items():
            L.append(sing_matrix(f"B{typ}{k}{l}", M).strip())
        for gch in ("A", "B"):
            if gch == "A":
                L.append(f"matrix P0 = g*B{typ}00 - B{typ}01; matrix P1 = g*B{typ}10 - B{typ}11; matrix Q0 = B{typ}00; matrix Q1 = B{typ}10; ideal gc = 0;")
            else:
                L.append(f"matrix P0 = B{typ}00; matrix P1 = B{typ}10; matrix Q0 = B{typ}01; matrix Q1 = B{typ}11; ideal gc = g;")
            for tch in ("F", "I"):
                if tch == "F":
                    L.append("matrix A = transpose(rr)*(P0 - t*P1); matrix f = transpose(rr)*(Q0 - t*Q1)*rr; ideal tc = 0;")
                else:
                    L.append("matrix A = transpose(rr)*P1; matrix f = transpose(rr)*Q1*rr; ideal tc = t;")
                L.append("matrix rp0 = transpose(rr)*P0; matrix rp1 = transpose(rr)*P1;")
                L.append(f"ND = 0; for(i=1;i<={d};i++){{ND = ND, rp0[1,i], rp1[1,i];}}")
                for rch in range(d):
                    L.append(f"Z = gc + tc + ideal(f[1,1]) + ideal(r({rch+1})-1);"
                             + "".join(f" Z = Z + ideal(r({q+1}));" for q in range(rch))
                             + f" for(i=1;i<={d};i++){{Z = Z, A[1,i];}}")
                    L.append("Is = std(sat(std(Z), ND));")
                    L.append("if (Is[1]==1) {n = 0; nr = 0; int simp = 1;} else {")
                    L.append(f"  n = vdim(Is); ideal SJ = std(Is + minor(jacob(Z),{nv})); int simp = (SJ[1]==1); if (simp) {{nr = n;}} else {{nr = -1;}} kill SJ;}}")
                    L.append(f'print("RES {typ} {gch} {tch} {rch} " + string(n) + " " + string(nr) + " " + string(simp));')
                    L.append("kill simp;")
                L.append("kill A, f, tc, rp0, rp1;")
            L.append("kill P0, P1, Q0, Q1, gc;")
    L.append('print("DONE"); quit;')
    path = SDIR + f"cnt_{tag}.sing"
    open(path, "w").write("\n".join(L) + "\n")
    return path


def count(sysname, site, seed, pi):
    dims = SYSTEMS[sysname]
    p = PRIMES[pi]
    inst, Bre, Bim = world(sysname, seed)
    W, _, _, _ = W_mod(Bre, Bim, p)
    t0 = time.time()
    so, se = wsl_run(script(W, dims, site, p, f"{sysname}_{seed}_{site}_{pi}"), timeout=3000)
    rows = [l.split() for l in so.splitlines() if l.startswith("RES")]
    rec = dict(sys=sysname, seed=seed, site=site, p=p, done=("DONE" in so), err=se.strip()[-300:],
               seconds=round(time.time() - t0, 1))
    for typ in ("C1", "C2"):
        rs = [r for r in rows if r[1] == typ]
        rec[f"n_{typ}"] = sum(int(r[6]) for r in rs)          # distinct points (vdim when all simple; -1 rows poison the sum)
        rec[f"mult_{typ}"] = sum(int(r[5]) for r in rs)       # with multiplicity
        rec[f"simple_{typ}"] = all(r[7] == "1" for r in rs)
        rec[f"nrows_{typ}"] = len(rs)
    return rec


def main():
    sysname, site = sys.argv[1], int(sys.argv[2])
    seeds = [int(x) for x in sys.argv[3].split(",")]
    pis = [int(x) for x in sys.argv[4].split(",")]
    out = sys.argv[5] if len(sys.argv) > 5 else None
    res = []
    for sd in seeds:
        for pi in pis:
            rec = count(sysname, site, sd, pi)
            print(json.dumps(rec), flush=True)
            res.append(rec)
    if out:
        json.dump(dict(primes=PRIMES, results=res), open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
