"""GAP3 G1 main instrument (seal 02eaf74b49, AMEND1): exact search for extra linear subspaces in the data quartics.

In plain words: the full Grassmannian Groebner computation (g1_fano.py, used for K1 and K3) does not finish at three
qubits (> 7 min and 3.3 GB on one chart of 70, for one cut of one world). Structure does the job instead. If a
4-plane L lies in {E_S = 0} then N(u) = M_S(u) M_S(Wu)^T has rank <= 1 on L, so (UFD) N|_L = c r^T with deg c in
{0, 1, 2}. In the case deg c = 0 (case C1) there is a fixed gamma with gamma^T N|_L = 0: L is a common isotropic
4-plane of two quadrics F_0, F_1 that both contain the T-piece Pi_gamma. Classifying those (theory/gap3-proof/NOTE.md,
Lemma C1) gives, besides Pi_gamma itself, the planes
      L = { a(x)(k + lam m) + b(x)(lam r) : rho . k = 0 },   rho = P_1^T r  (or P_0^T r at s = 0),
for every solution (gamma, (s:t), r) of   r^T (s P_0 - t P_1) = 0,   r^T (s Q_0 - t Q_1) r = 0,   (r^T P_0, r^T P_1) != 0,
where, for gamma = (1, g):  a = (g, -1), b = (1, 0), P_j = g W_j0 - W_j1, Q_j = W_j0  (blocks W_jk of W in the
(site S value, rest) ordering);  for gamma = (0, 1): a = (1, 0), b = (0, 1), P_j = W_j0, Q_j = W_j1.
Case C2 (deg c = 2) is case C1 for W^-1 (E(u) = det(M(u') M(W^-1 u')^T), u' = W u).
Per (world, prime, cut, case): the zero-dimensional ideal is solved exactly mod p in all charts (gamma: 2, (s:t): 2,
r: first nonzero coordinate = 1: 4), saturated by the non-degeneracy ideal; we report the number of distinct points
over F_p-bar (vdim of the radical), check exactly that E vanishes on test vectors of every such L (reduction mod the
ideal), and that no such L is a piece of T or of theta(T) (ideal + test-vector minors = (1)).
Extras found => only_T_and_twin = False (AMEND1 operational definition).
Char-0 certificate: one C1 solution per cut is Krawczyk-certified over C (python-flint balls, W = conj(B) B^-1 exact
in balls), and a 2x2 minor of M_S(W u*) is certified nonzero on the box (so that L is not a twin piece).
Also (descriptive, not scored): reducedness of the T and twin families (chart-free tangent rank), mixed-label dims.
Usage: g1_witness.py [seeds] [out]
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, time
import numpy as np
sys.path.insert(0, _REPO + "/probe/gap3")
sys.path.insert(0, _REPO + "/probe/mirror")
from gap3lib import (PRIMES, world, W_mod, inv_mod_mat, cut_matrix_entries, sing_matrix, wsl_run, SINGDIR, HERE)
from g1_fano import reduced_check, mixed_check
from flint import acb, arb, acb_mat, ctx

DIMS = [2, 2, 2]; N = 8; H = 4


def perm_for(site):
    ent = cut_matrix_entries(DIMS, site)
    perm = [None] * N
    for i, (r, c) in enumerate(ent):
        perm[r * H + c] = i
    return perm, ent


def blocks(Wm, perm):
    Wp = [[Wm[perm[i]][perm[j]] for j in range(N)] for i in range(N)]
    return {(k, l): [[Wp[k * H + i][l * H + j] for j in range(H)] for i in range(H)] for k in range(2) for l in range(2)}


def script(Wfull, site, p, tag):
    perm, ent = perm_for(site)
    Winv = inv_mod_mat(Wfull, p)
    L = ['LIB "primdec.lib"; LIB "elim.lib"; option(redSB);',
         f"ring R = {p},(g,t,r(1..4)),dp;", "int i; int j; int n; ideal Is; ideal Ir; ideal Z; ideal ND; ideal TH;",
         "matrix rr[4][1]; for(i=1;i<=4;i++){rr[i,1]=r(i);}",
         "matrix Mx[2][4]; matrix MWx[2][4]; matrix u[8][1]; matrix wu[8][1]; poly Ev; matrix pr[8][1];"]
    # permutation matrix from (site,rest) ordering to product ordering: u_prod[perm[q]] = u_sr[q]
    for typ, Wx in (("C1", Wfull), ("C2", Winv)):
        B = blocks(Wx, perm)
        for (k, l), M in B.items():
            L.append(sing_matrix(f"B{typ}{k}{l}", M).strip())
        L.append(sing_matrix(f"WX{typ}", Wx).strip())
        for gch in ("A", "B"):
            if gch == "A":
                L.append(f"matrix P0 = g*B{typ}00 - B{typ}01; matrix P1 = g*B{typ}10 - B{typ}11; matrix Q0 = B{typ}00; matrix Q1 = B{typ}10;")
                L.append("matrix av[2][1] = g,-1; matrix bv[2][1] = 1,0; ideal gc = 0;")
            else:
                L.append(f"matrix P0 = B{typ}00; matrix P1 = B{typ}10; matrix Q0 = B{typ}01; matrix Q1 = B{typ}11;")
                L.append("matrix av[2][1] = 1,0; matrix bv[2][1] = 0,1; ideal gc = g;")
            for tch in ("F", "I"):
                if tch == "F":
                    L.append("matrix A = transpose(rr)*(P0 - t*P1); matrix f = transpose(rr)*(Q0 - t*Q1)*rr; ideal tc = 0;")
                    L.append("matrix rho = transpose(P1)*rr; poly sig = (transpose(rr)*Q1*rr)[1,1];")
                else:
                    L.append("matrix A = transpose(rr)*P1; matrix f = transpose(rr)*Q1*rr; ideal tc = t;")
                    L.append("matrix rho = transpose(P0)*rr; poly sig = (transpose(rr)*Q0*rr)[1,1];")
                L.append("matrix rp0 = transpose(rr)*P0; matrix rp1 = transpose(rr)*P1;")
                L.append("ND = 0; for(i=1;i<=4;i++){ND = ND, rp0[1,i], rp1[1,i];}")
                for rch in range(4):
                    L.append(f"Z = gc + tc + ideal(f[1,1]) + ideal(r({rch+1})-1);"
                             + "".join(f" Z = Z + ideal(r({q+1}));" for q in range(rch))
                             + " for(i=1;i<=4;i++){Z = Z, A[1,i];}")
                    L.append("Is = std(sat(std(Z), ND));")
                    L.append("if (Is[1]==1) {print(\"RES " + f"{typ} {gch} {tch} {rch}" + " 0 0 1 1\");} else {")
                    L.append("  ideal SJ = std(Is + minor(jacob(Z),6)); if (SJ[1]==1) {n = vdim(Is);} else {n = -1;} kill SJ;")
                    # test vectors: u* = a(x)(-sig rho) + b(x)((rho.rho) r); u_ij = a(x)(rho_j e_i - rho_i e_j)
                    L.append("  poly rr2 = 0; for(i=1;i<=4;i++){rr2 = rr2 + rho[i,1]^2;}")
                    L.append("  matrix wsr[8][1]; for(i=1;i<=4;i++){wsr[i,1] = av[1,1]*(-sig*rho[i,1]) + bv[1,1]*rr2*rr[i,1]; wsr[4+i,1] = av[2,1]*(-sig*rho[i,1]) + bv[2,1]*rr2*rr[i,1];}")
                    L.append("  list TV = wsr; int i2; int j2; matrix kk[4][1];")
                    L.append("  for(i2=1;i2<=4;i2++){for(j2=i2+1;j2<=4;j2++){for(i=1;i<=4;i++){kk[i,1]=0;} kk[i2,1] = rho[j2,1]; kk[j2,1] = -rho[i2,1]; matrix wk[8][1]; for(i=1;i<=4;i++){wk[i,1] = av[1,1]*kk[i,1]; wk[4+i,1] = av[2,1]*kk[i,1];} TV = insert(TV, wk, size(TV)); kill wk;}}")
                    # map (site,rest) coords to product coords and build M_S(u), M_S(Wx u)
                    L.append("  TH = Is; int ok = 1; poly Etot = 0;")
                    L.append("  for(j=1;j<=size(TV);j++){ matrix ws = TV[j]; matrix up[8][1];")
                    for q in range(N):
                        L.append(f"    up[{perm[q]+1},1] = ws[{q+1},1];")
                    L.append(f"    matrix wup = WX{typ}*up; matrix MU[2][4]; matrix MW[2][4];")
                    for i, (rr_, cc_) in enumerate(ent):
                        L.append(f"    MU[{rr_+1},{cc_+1}] = up[{i+1},1]; MW[{rr_+1},{cc_+1}] = wup[{i+1},1];")
                    L.append("    TH = TH + minor(MW,2);")
                    L.append("    kill ws, up, wup, MU, MW;}")
                    # E on a generic combination of test vectors: sum_j j*TV[j]
                    L.append("  matrix ws = TV[1]; for(j=2;j<=size(TV);j++){ws = ws + j*TV[j];} matrix up[8][1];")
                    for q in range(N):
                        L.append(f"  up[{perm[q]+1},1] = ws[{q+1},1];")
                    L.append(f"  matrix wup = WX{typ}*up; matrix MU[2][4]; matrix MW[2][4];")
                    for i, (rr_, cc_) in enumerate(ent):
                        L.append(f"  MU[{rr_+1},{cc_+1}] = up[{i+1},1]; MW[{rr_+1},{cc_+1}] = wup[{i+1},1];")
                    L.append("  Ev = det(MU*transpose(MW)); int ez = (reduce(Ev, Is)==0);")
                    L.append("  ideal THs = std(TH); int tex = (THs[1]==1);")
                    L.append("  print(\"RES " + f"{typ} {gch} {tch} {rch}" + " \" + string(vdim(Is)) + \" \" + string(n) + \" \" + string(tex) + \" \" + string(ez));")
                    L.append("  kill rr2, wsr, TV, i2, j2, kk, ok, Etot, ws, up, wup, MU, MW, ez, THs, tex;")
                    L.append("}")
                L.append("kill A, f, tc, rho, sig, rp0, rp1;")
            L.append("kill P0, P1, Q0, Q1, av, bv, gc;")
    L.append('print("DONE");')
    L.append("quit;")
    path = SINGDIR + f"wit_{tag}.sing"
    open(path, "w").write("\n".join(L) + "\n")
    return path


# ------------------------------------------------------------------ char-0 Krawczyk certificate (one C1 point)

def W_ball(Bre, Bim):
    ctx.prec = 300
    Bm = acb_mat([[acb(Bre[i][j], Bim[i][j]) for j in range(N)] for i in range(N)])
    Bc = acb_mat([[acb(Bre[i][j], -Bim[i][j]) for j in range(N)] for i in range(N)])
    return Bc * Bm.inv()


def float_solutions(Wf, site, rng, tries=3000):
    perm, _ = perm_for(site)
    Wp = Wf[np.ix_(perm, perm)]
    Bk = lambda k, l: Wp[k * H:(k + 1) * H, l * H:(l + 1) * H]
    def F(x):
        g, t = x[0], x[1]; r = np.concatenate([[1], x[2:]])
        P0 = g * Bk(0, 0) - Bk(0, 1); P1 = g * Bk(1, 0) - Bk(1, 1)
        return np.concatenate([r @ (P0 - t * P1), [r @ (Bk(0, 0) - t * Bk(1, 0)) @ r]])
    def J(x, e=1e-7):
        f0 = F(x); M = np.zeros((5, 5), complex)
        for i in range(5):
            d = np.zeros(5, complex); d[i] = e; M[:, i] = (F(x + d) - f0) / e
        return M
    sols = []
    for _ in range(tries):
        x = (rng.standard_normal(5) + 1j * rng.standard_normal(5)) * 2
        for _ in range(60):
            try:
                x = x - np.linalg.solve(J(x), F(x))
            except np.linalg.LinAlgError:
                break
            if np.linalg.norm(F(x)) < 1e-13:
                break
        if np.linalg.norm(F(x)) < 1e-10 and np.all(np.abs(x) < 1e4) and not any(np.linalg.norm(x - y) < 1e-6 for y in sols):
            sols.append(x)
    return sols


def krawczyk_C1(Wb, site, x0, r0=1e-40):
    """complex Krawczyk for F(g,t,r2,r3,r4) = 0, r1 = 1. Returns dict."""
    ctx.prec = 300
    perm, ent = perm_for(site)
    Wp = [[Wb[perm[i], perm[j]] for j in range(N)] for i in range(N)]
    Bk = lambda k, l: acb_mat([[Wp[k * H + i][l * H + j] for j in range(H)] for i in range(H)])
    B00, B01, B10, B11 = Bk(0, 0), Bk(0, 1), Bk(1, 0), Bk(1, 1)
    def FJ(x):
        g, t = x[0], x[1]; r = acb_mat([[acb(1)]] + [[x[2 + i]] for i in range(3)])
        P0 = B00 * g - B01; P1 = B10 * g - B11
        A = (P0 - P1 * t).transpose() * r                     # 4x1: (P0 - t P1)^T r
        Qm = B00 - B10 * t
        f = (r.transpose() * Qm * r)[0, 0]
        F = [A[i, 0] for i in range(4)] + [f]
        # Jacobian columns: d/dg, d/dt, d/dr2..r4
        dA_g = (B00 - B10 * t).transpose() * r
        dA_t = (P1 * acb(-1)).transpose() * r
        df_g = acb(0)
        df_t = (r.transpose() * (B10 * acb(-1)) * r)[0, 0]
        cols = [[dA_g[i, 0] for i in range(4)] + [df_g], [dA_t[i, 0] for i in range(4)] + [df_t]]
        M = (P0 - P1 * t).transpose()
        Qs = Qm + Qm.transpose()
        for q in range(3):
            e = acb_mat([[acb(1) if i == q + 1 else acb(0)] for i in range(4)])
            dA = M * e
            dfq = (r.transpose() * Qs * e)[0, 0]
            cols.append([dA[i, 0] for i in range(4)] + [dfq])
        Jm = acb_mat([[cols[c][rw] for c in range(5)] for rw in range(5)])
        return F, Jm
    c = [acb(complex(z).real, complex(z).imag) for z in x0]
    for _ in range(12):           # Newton at 300 bits
        F, Jm = FJ(c)
        d = Jm.solve(acb_mat([[f] for f in F]))
        c = [acb((c[i] - d[i, 0]).real.mid(), (c[i] - d[i, 0]).imag.mid()) for i in range(5)]
    F, Jm = FJ(c)
    Jmid = acb_mat([[acb(Jm[i, j].real.mid(), Jm[i, j].imag.mid()) for j in range(5)] for i in range(5)])
    Y = Jmid.inv()
    Y = acb_mat([[acb(Y[i, j].real.mid(), Y[i, j].imag.mid()) for j in range(5)] for i in range(5)])
    r = r0
    for _ in range(8):
        X = [acb(arb(ci.real.mid(), r), arb(ci.imag.mid(), r)) for ci in c]
        FX, JX = FJ(X)
        Fc, _ = FJ(c)
        I5 = acb_mat([[1 if i == j else 0 for j in range(5)] for i in range(5)])
        dX = acb_mat([[acb(arb(0, r), arb(0, r))] for _ in range(5)])
        K = acb_mat([[ci] for ci in c]) - Y * acb_mat([[f] for f in Fc]) + (I5 - Y * JX) * dX
        inside = all(float(K[i, 0].real.rad()) + abs(float((K[i, 0].real - c[i].real).mid())) < r and
                     float(K[i, 0].imag.rad()) + abs(float((K[i, 0].imag - c[i].imag).mid())) < r for i in range(5))
        if inside:
            # certify the plane is not a twin piece: some minor of M_S(W u*) nonzero, u* = a(x)(-sig rho) + b(x)((rho.rho) r)
            g, t = X[0], X[1]; rv = acb_mat([[acb(1)]] + [[X[2 + i]] for i in range(3)])
            P1 = B10 * g - B11
            rho = P1.transpose() * rv
            sig = (rv.transpose() * B10 * rv)[0, 0]
            rr2 = sum((rho[i, 0] ** 2 for i in range(4)), acb(0))
            a = [g, acb(-1)]; b = [acb(1), acb(0)]
            wsr = [a[0] * (-sig * rho[i, 0]) + b[0] * rr2 * rv[i, 0] for i in range(4)] + \
                  [a[1] * (-sig * rho[i, 0]) + b[1] * rr2 * rv[i, 0] for i in range(4)]
            up = [None] * N
            for q in range(N):
                up[perm[q]] = wsr[q]
            upm = acb_mat([[z] for z in up])
            wup = Wb * upm
            MW = [[acb(0)] * 4 for _ in range(2)]; MU = [[acb(0)] * 4 for _ in range(2)]
            for i, (rr_, cc_) in enumerate(ent):
                MW[rr_][cc_] = wup[i, 0]; MU[rr_][cc_] = up[i]
            mins = [MW[0][j] * MW[1][k] - MW[0][k] * MW[1][j] for j in range(4) for k in range(j + 1, 4)]
            nz = any(not m.contains(0) for m in mins)
            minsU = [MU[0][j] * MU[1][k] - MU[0][k] * MU[1][j] for j in range(4) for k in range(j + 1, 4)]
            nzU = any(not m.contains(0) for m in minsU)
            Nm = [[sum((MU[i][q] * MW[j][q] for q in range(4)), acb(0)) for j in range(2)] for i in range(2)]
            Ev = Nm[0][0] * Nm[1][1] - Nm[0][1] * Nm[1][0]
            return dict(ok=True, radius=r, not_twin_piece=bool(nz), not_T_piece=bool(nzU), E_contains0=bool(Ev.contains(0)),
                        g=[float(c[0].real.mid()), float(c[0].imag.mid())], t=[float(c[1].real.mid()), float(c[1].imag.mid())])
        r *= 1e4
    return dict(ok=False)


def main():
    seeds = [6001, 6002, 6003, 6004, 6005]
    if len(sys.argv) > 1 and sys.argv[1]:
        seeds = [int(x) for x in sys.argv[1].split(",")]
    out = sys.argv[2] if len(sys.argv) > 2 else "out_G1.json"
    from mirrorlib import gen_instance, H_np, psi_np, W_spectral
    res = []
    for sd in seeds:
        t0 = time.time()
        inst, Bre, Bim = world("2x2x2", sd)
        rec = dict(seed=sd, primes={}, cert={})
        for p in PRIMES:
            W, Bp, Bc, io = W_mod(Bre, Bim, p)
            Winv = inv_mod_mat(W, p)
            rng = np.random.default_rng([sd, p % 100000, 21])
            prec = dict(cuts={})
            for site in range(3):
                ts = time.time()
                so, se = wsl_run(script(W, site, p, f"{sd}_{p}_s{site}"))
                lines = [l.split() for l in so.splitlines() if l.startswith("RES")]
                rows = [dict(typ=l[1], gch=l[2], tch=l[3], rch=int(l[4]), vdim=int(l[5]), npts=int(l[6]),
                             theta_excl=int(l[7]), E_zero=int(l[8])) for l in lines]
                c = dict(singular_s=round(time.time() - ts, 1), done=("DONE" in so), err=se.strip()[-300:],
                         n_C1=sum(r["npts"] for r in rows if r["typ"] == "C1"),
                         n_C2=sum(r["npts"] for r in rows if r["typ"] == "C2"),
                         all_excl=all(r["theta_excl"] == 1 for r in rows), all_E0=all(r["E_zero"] == 1 for r in rows),
                         rows=rows)
                c["reduced_T"] = reduced_check(DIMS, site, W, Winv, p, "T", rng)
                c["reduced_Q"] = reduced_check(DIMS, site, W, Winv, p, "Q", rng)
                prec["cuts"][str(site)] = c
                print(sd, p, site, json.dumps({k: v for k, v in c.items() if k != "rows"}), flush=True)
            prec["mixed_dims"] = mixed_check(DIMS, W, Winv, p)
            rec["primes"][str(p)] = prec
        # char-0 certificates
        Wf, _ = W_spectral(H_np(inst), psi_np(inst))
        Wb = W_ball(Bre, Bim)
        rng = np.random.default_rng([sd, 22])
        for site in range(3):
            sols = float_solutions(Wf, site, rng, tries=1500)
            ce = dict(n_float=len(sols))
            for x0 in sols:
                k = krawczyk_C1(Wb, site, x0)
                if k.get("ok") and k.get("not_twin_piece"):
                    ce.update(k); break
            rec["cert"][str(site)] = ce
            print(sd, "cert", site, json.dumps(ce), flush=True)
        rec["seconds"] = round(time.time() - t0, 1)
        res.append(rec)
        json.dump(dict(primes=PRIMES, results=res), open(HERE + out, "w"), indent=1)
    print("DONE")


if __name__ == "__main__":
    main()
