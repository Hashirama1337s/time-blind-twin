"""POST HOC shared-a check (REFEREE-GAP3-2 item 10 / single next strike). NOT part of any sealed prediction.

In plain words: the C3FIN count (scripts/c3fin_count.py, pinned 08752dd26d, unchanged) counted the *solutions*
(gamma, (s:t), r) of the Prop E system. Each solution gives one extra plane L_{j} at the parameter a determined by gamma.
Two solutions at the same a would give 2^2 - 1 = 3 planes, not 2 (Lemma C1+(c)), so "#planes = #solutions" needs that no
two solutions share an a. This script recounts the same chart ideals (identical Singular code for Is, copied from
c3fin_count.script) and, per gamma-chart, eliminates (t, r) to get the polynomial in g whose roots are the a-values,
then counts DISTINCT a-values:
  gamma-chart A (a = (g, -1)): dist_A = deg of the squarefree part of the product of the per-subchart eliminants;
  gamma-chart B (a = (1, 0) fixed): every solution there has the same a.
No shared a  <=>  dist_A == nsol_A  and  nsol_B <= 1.
Built-in sanity: the squarefree degree of FA*FA must equal that of FA (prints SQOK 1).
P2 was scored on solutions; this check only decides whether the word "planes" may be used.
Usage: shared_a.py sysname site seeds(comma) prime_indices(comma) out.json
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, time
sys.path.insert(0, _REPO + "/theory/gap3-proof/scripts")
sys.path.insert(0, _REPO + "/probe/gap3")
sys.path.insert(0, _REPO + "/probe/mirror")
from c3fin_count import blocks  # unchanged block extraction
from gap3lib import PRIMES, world, W_mod, inv_mod_mat, sing_matrix, wsl_run
from mirrorlib import SYSTEMS

HERE = _REPO + "/theory/gap3-proof/posthoc_shared_a/"


def script(W, dims, site, p, tag):
    Winv = inv_mod_mat(W, p)
    _, d = blocks(W, dims, site)
    nv = d + 2
    relim = "*".join(f"r({q+1})" for q in range(d))
    L = ['LIB "primdec.lib"; LIB "elim.lib"; option(redSB);',
         f"ring R = {p},(g,t,r(1..{d})),dp;", "int i; ideal Z; ideal ND; ideal Is; int n; int nr; ideal E; poly fe; poly FA; int nsol; int dist; int dist2;",
         f"matrix rr[{d}][1]; for(i=1;i<={d};i++){{rr[i,1]=r(i);}}"]
    for typ in ("C1", "C2"):
        B, _ = blocks(W if typ == "C1" else Winv, dims, site)
        for (k, l), M in B.items():
            L.append(sing_matrix(f"B{typ}{k}{l}", M).strip())
        for gch in ("A", "B"):
            L.append("FA = 1; nsol = 0;")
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
                    L.append("if (Is[1]==1) {n = 0; nr = 0; int simp = 1; fe = 1;} else {")
                    L.append(f"  n = vdim(Is); ideal SJ = std(Is + minor(jacob(Z),{nv})); int simp = (SJ[1]==1); if (simp) {{nr = n;}} else {{nr = -1;}} kill SJ;")
                    L.append(f"  E = std(eliminate(Is, t*{relim})); fe = E[1];}}")
                    L.append("FA = FA*fe; nsol = nsol + n;")
                    L.append(f'print("SUB {typ} {gch} {tch} {rch} " + string(n) + " " + string(nr) + " " + string(simp) + " degfe " + string(deg(fe)) + " ngen " + string(size(E)));')
                    L.append("kill simp; E = 0;")
                L.append("kill A, f, tc, rp0, rp1;")
            L.append("if (deg(FA) > 0) {dist = deg(FA) - deg(gcd(FA, diff(FA, g))); dist2 = deg(FA*FA) - deg(gcd(FA*FA, diff(FA*FA, g)));} else {dist = 0; dist2 = 0;}")
            L.append(f'print("SHA {typ} {gch} nsol " + string(nsol) + " degFA " + string(deg(FA)) + " dist " + string(dist) + " SQOK " + string(dist == dist2));')
            L.append("kill P0, P1, Q0, Q1, gc;")
    L.append('print("DONE"); quit;')
    path = HERE + f"sha_{tag}.sing"
    open(path, "w").write("\n".join(L) + "\n")
    return path


def run(sysname, site, seed, pi):
    dims = SYSTEMS[sysname]
    p = PRIMES[pi]
    inst, Bre, Bim = world(sysname, seed)
    W, _, _, _ = W_mod(Bre, Bim, p)
    t0 = time.time()
    so, se = wsl_run(script(W, dims, site, p, f"{sysname}_{seed}_{site}_{pi}"), mem_kb=3000000, timeout=540)
    sha_rows = [l.split() for l in so.splitlines() if l.startswith("SHA")]
    sub = [l.split() for l in so.splitlines() if l.startswith("SUB")]
    rec = dict(sys=sysname, seed=seed, site=site, p=p, done=("DONE" in so), err=se.strip()[-300:],
               seconds=round(time.time() - t0, 1))
    for typ in ("C1", "C2"):
        rA = [r for r in sha_rows if r[1] == typ and r[2] == "A"][0]
        rB = [r for r in sha_rows if r[1] == typ and r[2] == "B"][0]
        nA, distA, nB = int(rA[4]), int(rA[8]), int(rB[4])
        rec[f"{typ}_nsol"] = nA + nB
        rec[f"{typ}_nsol_A"] = nA
        rec[f"{typ}_dist_a_A"] = distA
        rec[f"{typ}_nsol_B"] = nB
        rec[f"{typ}_distinct_a"] = distA + (1 if nB > 0 else 0)
        rec[f"{typ}_sqok"] = rA[10] == "1" and rB[10] == "1"
        rec[f"{typ}_all_simple"] = all(r[7] == "1" for r in sub if r[1] == typ)
        rec[f"{typ}_shared_a"] = not (distA == nA and nB <= 1)
    return rec


def main():
    sysname, site = sys.argv[1], int(sys.argv[2])
    seeds = [int(x) for x in sys.argv[3].split(",")]
    pis = [int(x) for x in sys.argv[4].split(",")]
    out = sys.argv[5]
    res = []
    for sd in seeds:
        for pi in pis:
            rec = run(sysname, site, sd, pi)
            print(json.dumps(rec), flush=True)
            res.append(rec)
    json.dump(dict(label="POST HOC", primes=PRIMES, results=res), open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
