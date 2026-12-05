"""BAR-C3FIN Checks B(a), B(b) via Check Z (exact, mod p). See theory/BAR-C3FIN-AMEND1.md for the proof that Check Z
covers both cases.

In plain words. If a curve of degree-(1,1) planes L has BOTH kernels fixed, they share a nonzero vector z (case (a):
K_c = K_r; case (b): K_c cap K_r a line). Then c(z) = r(z) = 0 on every L, so N(z) = 0 and B(z, v) = 0 for all v in
every L: every L lies in R(z) = {v : B(z, v) = 0}, cut out by 4 linear equations. If dim R(z) = 4, L = R(z) could not
move. So such a curve needs a nonzero z with
      N(z) = 0   and   rank B(z, .) <= 3,
where B(u, v) = N(u, v) + N(v, u), N(u, v) = M(u) M(W v)^T (2 x 2), and B(z, .) is the 4 x 8 matrix whose column m is
the flattened B(z, e_m). Check Z: this set is EMPTY in P^7 (8 disjoint charts: z_c = 1, z_i = 0 for i < c).
Ideal per chart: the 4 quadrics N(z) and the 70 maximal (4 x 4) minors of B(z, .). Pass = std is (1) in every chart.

Refinement (Check Z2, AMEND1). The set Zset = {z : N(z) = 0, rank B(z,.) <= 3} is in general NOT empty (dev world
6002: 24 points, all in T-cone cap twin-cone, rank exactly 3). What is decided per chart instead:
  (Ba) Zset is finite (dim <= 0 in every chart). Case (a) needs a whole projective line P(K) inside Zset.
  (Bb) {z in Zset : rank B(z,.) <= 2} is empty, AND at every point of Zset, E is not identically zero on R(z):
       certified by E(v(z)) being a unit modulo the chart ideal, where v(z) = Psi s(z) in R(z) is the cofactor kernel
       vector of the 3 x 4 matrix G B(z,.) Psi (G, Psi fixed random; v(z) lies in R(z) identically by Cramer). Two
       independent (G, Psi) are tried; pass needs  ideal + E(v1) + E(v2) = (1).
       Why it suffices: with dim R(z) = 5, N(z + w) = N(w) on R(z), so E|R(z) is pulled back from a quartic on
       R(z)/z = C^4, and each L/z of a fixed-kernel curve is a hyperplane on which it vanishes; a nonzero quartic has
       at most 4 linear factors, so a curve of L forces E|R(z) = 0.
Usage: c3fin_Z.py seed site prime_index W|Winv [--wfile path.json]
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, time, json
sys.path.insert(0, _REPO + "/theory/gap3-proof/scripts")
from c3lib import PRIMES, get_W_cached, W_sr, sing_matrix, wsl_run, SDIR, N, inv_mod_mat

from gap3lib import sing_side, host_side  # noqa (scrub.py)
LIN = sing_side(SDIR)


def script(Wsr, p, tag, rseed):
    import numpy as np
    rng = np.random.default_rng(rseed)
    prog = LIN + tag + ".prog"
    L = ['LIB "matrix.lib";', f"ring R = {p},(z(1..8)),dp; option(redSB); int i; int m; int t0;", sing_matrix("Wsr", Wsr).strip(),
         "proc Mof(matrix u){matrix A[2][4]; int t; for(t=1;t<=4;t++){A[1,t]=u[t,1]; A[2,t]=u[4+t,1];} return(A);}",
         "proc Nf(matrix u, matrix v){return(Mof(u)*transpose(Mof(Wsr*v)));}",
         "proc Bf(matrix u, matrix v){return(Nf(u,v)+Nf(v,u));}",
         'system("--ticks-per-sec", 1);',
         "matrix zz[8][1]; for(i=1;i<=8;i++){zz[i,1]=z(i);}",
         "matrix Bz[4][8]; matrix em[8][1]; matrix Bm;",
         "for(m=1;m<=8;m++){em = 0; em[m,1] = 1; Bm = Bf(zz, em); Bz[1,m]=Bm[1,1]; Bz[2,m]=Bm[1,2]; Bz[3,m]=Bm[2,1]; Bz[4,m]=Bm[2,2];}",
         "ideal I0 = ideal(Nf(zz,zz)) + minor(Bz, 4);",
         f'write(":a {prog}", "NGENS " + string(size(I0)));',
         "list Gm; list Ps;"]
    for tr in (1, 2):
        G = [[int(rng.integers(1, p)) for _ in range(4)] for _ in range(3)]
        P = [[int(rng.integers(1, p)) for _ in range(4)] for _ in range(8)]
        L.append(sing_matrix(f"G{tr}", G).strip()); L.append(sing_matrix(f"P{tr}", P).strip())
        L.append(f"Gm = insert(Gm, G{tr}, size(Gm)); Ps = insert(Ps, P{tr}, size(Ps));")
    for c in range(8):
        L.append(f"ideal CH = z({c+1})-1" + "".join(f", z({t+1})" for t in range(c)) + ";")
        L.append("t0 = timer; ideal S = std(I0 + CH);")
        L.append(f'write(":a {prog}", "ZCHART {c} dim " + string(dim(S)) + " vdim " + string(vdim(S)) + " one " + string(S[1]==1) + " sec " + string(timer - t0));')
        L.append("if (S[1] != 1) {")
        L.append("  ideal S2 = std(S + minor(Bz, 3));")
        L.append(f'  write(":a {prog}", "RANK2 {c} one " + string(S2[1]==1));')
        L.append("  if (dim(S) == 0) { ideal SE = S;")
        L.append("    for (int tr = 1; tr <= 2; tr++) {")
        L.append("      matrix CP[3][4] = reduce(Gm[tr]*Bz*Ps[tr], S); matrix sv[4][1]; int q;")
        for q in range(1, 5):
            cols = ",".join(str(c2) for c2 in range(1, 5) if c2 != q)
            L.append(f"      sv[{q},1] = {(-1) ** (q + 1)}*reduce(det(submat(CP,intvec(1,2,3),intvec({cols}))), S);")
        L.append("      ideal Iv0 = std(S + ideal(reduce(Ps[tr]*sv, S)));")
        L.append(f'      write(":a {prog}", "VZERO {c} try " + string(tr) + " vdim " + string(vdim(Iv0))); kill Iv0;')
        L.append("      matrix vv = Ps[tr]*sv; vv = reduce(vv, S); matrix Nv = reduce(Nf(vv,vv), S);")
        L.append("      poly Ev = reduce(Nv[1,1]*Nv[2,2]-Nv[1,2]*Nv[2,1], S); SE = SE + Ev;")
        L.append("      ideal SEt = std(S + Ev);")
        L.append(f'      write(":a {prog}", "EUNIT {c} try " + string(tr) + " one " + string(SEt[1]==1) + " zeros " + string(vdim(SEt)));')
        L.append("      kill CP, sv, q, vv, Nv, Ev, SEt; }")
        L.append("    SE = std(SE);")
        L.append(f'    write(":a {prog}", "EUNITALL {c} one " + string(SE[1]==1));')
        L.append("    kill SE, tr; }")
        L.append("  kill S2; }")
        L.append("kill CH, S;")
    L.append(f'write(":a {prog}", "DONE");')
    L.append('print("DONE"); quit;')
    path = SDIR + f"{tag}.sing"
    open(path, "w").write("\n".join(L) + "\n")
    return path


def main():
    seed, site, pi, which = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    p = PRIMES[pi]
    if "--wfile" in sys.argv:
        Wsr = json.load(open(sys.argv[sys.argv.index("--wfile") + 1]))["Wsr"][str(pi)]
        tagx = "K1"
    else:
        Wsr = W_sr(get_W_cached(seed, p), site)
        tagx = ""
    if which == "Winv":
        Wsr = inv_mod_mat(Wsr, p)
    tag = f"c3finZ{tagx}_{which}_{seed}_{site}_{pi}"
    open(SDIR + tag + ".prog", "w").close()
    t0 = time.time()
    so, se = wsl_run(script(Wsr, p, tag, [seed, site, pi, 91]), timeout=20000)
    print(open(SDIR + tag + ".prog").read()); print(se[-600:]); print("seconds", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
