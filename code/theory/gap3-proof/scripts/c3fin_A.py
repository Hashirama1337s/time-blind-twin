"""BAR-C3FIN Check A / A^r (fast route), exact mod p.

In plain words. If a curve of degree-(1,1) planes had a MOVING left kernel K = ker c, then K would sweep a curve G of
null 2-planes on which the 12 x 12 linear system M(K)(a, b) = 0 (equations (ii) of PROOF-GAP3-v2 Sec. 6.2, (a, b)
normalised mod K) has a nonzero solution, i.e. M(K) is singular at EVERY point of G. Every projective curve meets
the hyperplane section D_K = {p(K) = 0} (p a fixed random Pluecker form), so Check A = "M(K) is invertible at every
point of N2 cap D_K". Check A^r is the same for W^-1 (right kernels of W are left kernels of W^-1 on W L).

Fast route (replaces the 12 (a, b)-sub-charts of c3cert2.py): per K-chart Jk (K = row span with identity on columns
Jk; 28 charts cover G(2,8)), compute one Groebner basis SB of N2 cap D_K in the 12 K-variables, then decide in ONE
module computation whether M(K) is invertible over A = F_p[x]/SB: the cokernel A^12 / M(K) A^12 is zero iff M(K) is
invertible at every point of the slice (over F_p-bar, any multiplicities, any dimension of the slice). We report
vdim of that cokernel (0 = pass; > 0 or -1 = some point has M(K) singular).
(Equivalent to the designed "shape position + univariate gcd" test -- det M(K) is a unit in A iff it vanishes at no
point -- but needs neither shape position nor a radical, and det M(K) is never expanded.)

Usage: c3fin_A.py seed site prime_index A|Ar kchart_from kchart_to [--wfile path.json (planted control W_sr)]
Progress lines -> theory/gap3-proof/sing/<tag>.prog:  NULLSLICE <chart> dim vdim sec / COKER <chart> vdim sec
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, itertools, time, json
import numpy as np
sys.path.insert(0, _REPO + "/theory/gap3-proof/scripts")
from c3lib import PRIMES, get_W_cached, W_sr, sing_matrix, wsl_run, SDIR, N, inv_mod_mat

from gap3lib import sing_side, host_side  # noqa (scrub.py)
LIN = sing_side(SDIR)


def pluecker_coeffs(seed, site, pi, p):
    rng = np.random.default_rng([seed, site, pi, 77])
    return [[int(rng.integers(1, p)) for _ in range(N)] for _ in range(N)]


def script(Wsr, p, kcharts, tag, pc):
    prog = LIN + tag + ".prog"
    L = [f"ring R = {p},(x(1..12),y(1..12)),dp; option(redSB); int i; int j; int t0;",
         f"ring Rx = {p},(x(1..12)),dp; option(redSB);",
         "setring R;",
         sing_matrix("Wsr", Wsr).strip(),
         "proc Mof(matrix u){matrix A[2][4]; int t; for(t=1;t<=4;t++){A[1,t]=u[t,1]; A[2,t]=u[4+t,1];} return(A);}",
         "proc Nf(matrix u, matrix v){return(Mof(u)*transpose(Mof(Wsr*v)));}",
         "proc Bf(matrix u, matrix v){return(Nf(u,v)+Nf(v,u));}",
         'system("--ticks-per-sec", 1);']
    for Jk in kcharts:
        jt = "_".join(map(str, Jk))
        L.append("setring R; matrix k1[8][1]; matrix k2[8][1]; matrix a[8][1]; matrix b[8][1];")
        v = 1; w = 1
        for r in range(N):
            if r in Jk:
                L.append(f"k1[{r+1},1] = {1 if Jk.index(r)==0 else 0}; k2[{r+1},1] = {1 if Jk.index(r)==1 else 0};")
                L.append(f"a[{r+1},1] = 0; b[{r+1},1] = 0;")
            else:
                L.append(f"k1[{r+1},1] = x({v}); k2[{r+1},1] = x({v+1});"); v += 2
                L.append(f"a[{r+1},1] = y({w}); b[{r+1},1] = y({w+1});"); w += 2
        L.append("ideal In = ideal(Nf(k1,k1)) + ideal(Nf(k2,k2)) + ideal(Bf(k1,k2));")
        pl = " + ".join(f"{pc[i][j]}*(k1[{i+1},1]*k2[{j+1},1]-k1[{j+1},1]*k2[{i+1},1])" for i in range(N) for j in range(i + 1, N))
        L.append(f"poly pK = {pl}; In = In, pK;")
        # the 12 linear equations (ii) in (a, b) and their 12 x 12 coefficient matrix (entries in x only)
        L.append("ideal I2 = 0; matrix Ba; matrix Bb;")
        for kk in ("k1", "k2"):
            L.append(f"Ba = Bf({kk},a); Bb = Bf({kk},b);")
            L.append("I2 = I2, Ba[2,1], Ba[2,2], Bb[1,1], Bb[1,2], Ba[1,1]-Bb[2,1], Ba[1,2]-Bb[2,2];")
        L.append("I2 = simplify(I2, 2); matrix MM[12][12]; for(i=1;i<=12;i++){for(j=1;j<=12;j++){MM[i,j] = diff(I2[i], y(j));}}")
        L.append("if (size(I2) != 12) { ERROR(\"I2 size\"); }")
        L.append("setring Rx; ideal In = imap(R, In); matrix MM = imap(R, MM);")
        L.append("t0 = timer; ideal SB = std(In);")
        L.append(f'write(":a {prog}", "NULLSLICE {jt} dim " + string(dim(SB)) + " vdim " + string(vdim(SB)) + " sec " + string(timer - t0));')
        L.append("t0 = timer; module Mo = module(MM) + SB*freemodule(12); Mo = std(Mo); int cv = vdim(Mo);")
        L.append(f'write(":a {prog}", "COKER {jt} " + string(cv) + " sec " + string(timer - t0));')
        L.append("kill In, MM, SB, Mo, cv; setring R; kill k1, k2, a, b, In, pK, I2, Ba, Bb, MM;")
    L.append(f'write(":a {prog}", "DONE");')
    L.append('print("DONE"); quit;')
    path = SDIR + f"{tag}.sing"
    open(path, "w").write("\n".join(L) + "\n")
    return path


def main():
    seed, site, pi = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    check = sys.argv[4]; k0, k1 = int(sys.argv[5]), int(sys.argv[6])
    p = PRIMES[pi]
    if "--wfile" in sys.argv:
        Wsr = json.load(open(sys.argv[sys.argv.index("--wfile") + 1]))["Wsr"][str(pi)]
        tagx = "K1"
    else:
        Wsr = W_sr(get_W_cached(seed, p), site)
        tagx = ""
    if check == "Ar":
        Wsr = inv_mod_mat(Wsr, p)
    pc = pluecker_coeffs(seed, site, pi, p)
    kch = list(itertools.combinations(range(N), 2))[k0:k1]
    tag = f"c3finA{tagx}_{check}_{seed}_{site}_{pi}_{k0}_{k1}"
    open(SDIR + tag + ".prog", "w").close()
    t0 = time.time()
    so, se = wsl_run(script(Wsr, p, kch, tag, pc), timeout=40000)
    print(so[-300:]); print(se[-600:]); print("seconds", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
