"""GAP-DEG exact checks (mod p) of the open conditions D1, D2, D3 of PROOF-GAP3-v2 (Lemma C1+).

In plain words: the C1 planes at the parameter a (a = the T-piece direction, gamma = a^perp) are the common isotropic
4-planes of the quadric pencil  F_eps(w0, w1) = w1^T P(eps, a) w0 + w1^T Q(eps, b) w1,  with
P(eps, a) = sum_{j,k} eps_j a_k W_jk (4x4 blocks of W in the (site value, rest) ordering) and Q(eps, b) likewise with b.
Lemma C1+ shows: if the pencil P(., a) is regular and cyclic (corank <= 1 at every eps), there are only finitely many
such planes. We check, for all (eps, a) in P^1 x P^1 over F_p-bar:
  D1: det P(eps, a) is not identically zero in eps, for every a   (the 5 eps-coefficients have no common zero in a);
  D2: rank P(eps, a) >= 3 everywhere                               (the 3x3 minors have no common zero on P^1 x P^1);
  D3: at a0 = (1, 2) the binary quartic det P(., a0) has 4 distinct roots and d_j != 0 at each, i.e. the system
      r^T P(eps, a0) = 0, r^T Q(eps, b0) r = 0, r != 0 has no solution (b0 = (0, 1)).
Each for W (case C1) and W^-1 (case C2). Output one line per (case, check): 1 = holds.
Usage: deg_check.py seeds site_list
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json
sys.path.insert(0, _REPO + "/theory/gap3-proof/scripts")
from c3lib import PRIMES, get_W, W_sr, blocks, sing_matrix, wsl_run, SDIR, inv_mod_mat


def script(Wsr_list, p, tag):
    L = [f"ring R = {p},(e0,e1,a0,a1,r(1..4)),dp; option(redSB); int i; int j;",
         "matrix rr[4][1] = r(1),r(2),r(3),r(4);"]
    for typ, Wsr in Wsr_list:
        B = blocks(Wsr)
        for (k, l), M in B.items():
            L.append(sing_matrix(f"B{k}{l}", M).strip())
        L.append("matrix P = e0*a0*B00 + e0*a1*B01 + e1*a0*B10 + e1*a1*B11;")
        # D2: minors 3x3 in the 4 affine charts of P^1 x P^1
        L.append("ideal M3 = minor(P,3); int ok2 = 1;")
        for ce in ("e0-1", "e1-1, e0"):
            for ca in ("a0-1", "a1-1, a0"):
                L.append(f"ideal Z = std(M3 + ideal({ce}) + ideal({ca}) + ideal(r(1),r(2),r(3),r(4))); if (Z[1]!=1) {{ok2 = 0;}} kill Z;")
        L.append(f'print("RES {typ} D2 " + string(ok2));')
        # D1: eps-coefficients of det P
        L.append("poly dP = det(P); matrix C = coef(dP, e0*e1); ideal D1 = 0; for(i=1;i<=ncols(C);i++){D1 = D1, C[2,i];}")
        L.append("int ok1 = 1;")
        for ca in ("a0-1", "a1-1, a0"):
            L.append(f"ideal Z = std(D1 + ideal({ca}) + ideal(r(1),r(2),r(3),r(4),e0,e1)); if (Z[1]!=1) {{ok1 = 0;}} kill Z;")
        L.append(f'print("RES {typ} D1 " + string(ok1));')
        # D3 at a0 = (1,2), b0 = (0,1)
        L.append("matrix P3 = subst(subst(P, a0, 1), a1, 2); matrix Q3 = e0*B01 + e1*B11;")
        L.append("poly d3 = det(P3); ideal SQ = d3, diff(d3,e0), diff(d3,e1); int okr = 1;")
        for ce in ("e0-1", "e1-1, e0"):
            L.append(f"ideal Z = std(SQ + ideal({ce}) + ideal(r(1),r(2),r(3),r(4),a0,a1)); if (Z[1]!=1) {{okr = 0;}} kill Z;")
        L.append("matrix A3 = transpose(rr)*P3; matrix f3 = transpose(rr)*Q3*rr; int ok3 = 1;")
        for ce in ("e0-1", "e1-1, e0"):
            for rc in range(4):
                rcs = f"r({rc+1})-1" + "".join(f", r({q+1})" for q in range(rc))
                L.append(f"ideal Z = std(ideal(A3[1,1],A3[1,2],A3[1,3],A3[1,4],f3[1,1]) + ideal({ce}) + ideal({rcs}) + ideal(a0,a1)); if (Z[1]!=1) {{ok3 = 0;}} kill Z;")
        L.append(f'print("RES {typ} D3regular " + string(okr)); print("RES {typ} D3 " + string(ok3));')
        # controls (must print 0): rank >= 4 everywhere is false; eigenvectors exist without the d-equation
        L.append("ideal M4 = minor(P,4); int c2 = 1;")
        L.append("ideal Z = std(M4 + ideal(e0-1) + ideal(a0-1) + ideal(r(1),r(2),r(3),r(4))); if (Z[1]!=1) {c2 = 0;} kill Z;")
        L.append("int c3 = 1; ideal Z = std(ideal(A3[1,1],A3[1,2],A3[1,3],A3[1,4]) + ideal(e0-1) + ideal(r(1)-1) + ideal(a0,a1)); if (Z[1]!=1) {c3 = 0;} kill Z;")
        L.append(f'print("RES {typ} CTRL_rank4_must0 " + string(c2)); print("RES {typ} CTRL_eig_must0 " + string(c3));')
        L.append("kill M4, c2, c3;")
        L.append("kill B00,B01,B10,B11,P,M3,ok2,dP,C,D1,ok1,P3,Q3,d3,SQ,okr,A3,f3,ok3;")
    L.append('print("DONE"); quit;')
    path = SDIR + f"deg_{tag}.sing"
    open(path, "w").write("\n".join(L) + "\n")
    return path


def main():
    seeds = [int(x) for x in sys.argv[1].split(",")]
    sites = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [0, 1, 2]
    out = {}
    for sd in seeds:
        for pi, p in enumerate(PRIMES):
            W = get_W(sd, p)
            Wi = inv_mod_mat(W, p)
            for site in sites:
                so, se = wsl_run(script([("C1", W_sr(W, site)), ("C2", W_sr(Wi, site))], p, f"{sd}_{pi}_{site}"))
                res = {l.split()[1] + "_" + l.split()[2]: int(l.split()[3]) for l in so.splitlines() if l.startswith("RES")}
                res["done"] = "DONE" in so
                out[f"{sd}_{p}_{site}"] = res
                print(sd, p, site, json.dumps(res), se.strip()[-200:], flush=True)
    json.dump(out, open(_REPO + "/theory/gap3-proof/out_deg.json", "w"), indent=1)


if __name__ == "__main__":
    main()
