"""GAP3 G1 / K1 / K3 (seal 02eaf74b49): exact maximal linear subspaces of the complexified data quartics, mod p.

In plain words: the real data of a cut S are one quartic polynomial E_S(u) = det(M_S(u) M_S(Wu)^T) on C^N. Every split
that fits the data has its "product across S" pieces (linear spaces a (x) C^{N/2}) inside the zero set of E_S. We find
ALL linear spaces of that dimension k inside {E_S = 0} with Groebner bases mod p, chart by chart over the whole
Grassmannian G(k, N), and test whether every one of them is a piece of T or of the twin theta(T).

Per (world, prime, cut):
  * random coordinate change G (seeded); standard charts J of G(k,N) in y = G^-1 u, main chart J = (0..k-1) first;
  * chart J: plane = rowspace C_J (identity on columns J, unknowns x elsewhere); u = G C_J^T s;
    I_J = all s-coefficients of E_S(u)  (the Fano scheme of k-planes, in that chart);
    P_J = Pluecker coordinates p_J'(C_J) of all earlier charts J' (points already seen elsewhere);
    K_T = s-coefficients of the 2x2 minors of M_S(u)   (zero set = pieces of T),
    K_Q = s-coefficients of the 2x2 minors of M_S(Wu)  (zero set = pieces of theta(T));
    test: std(I_J + P_J) = 1, or sat(sat(I_J + P_J, K_T), K_Q) = 1  ("every k-plane here is a T or twin piece");
    also std(K_T + K_Q + P_J) = 1 (the two families never meet).
    Every point of G(k,N) lies in exactly one "first chart", so all charts passing = global statement.
  * built-in controls in the main chart: a random member of each family satisfies I_J (must), a random plane does not.
  * reducedness, chart-free (python, exact): along each family the Zariski tangent space of the Fano scheme is
    1-dimensional for EVERY member: rank of the first-order map = k(N-k)-1 at a = infinity and for all finite a
    (gcd of two random-projection determinants, interpolated in a, is a nonzero constant).
  * three qubits: mixed labels excluded exactly: dim(A_rest(i) cap W^-1 A_j W) < 4 for all i != j.
Modes: K1 (2x2, seeds 6201-6203), G1 (2x2x2, 6001-6005), K3 (2x2x2, 6001-6005, complex data: E(u,y) = det(M(u)M(y)^T)
with y free, so the test asks for k-planes L with E(L, C^N) = 0; families: T only expected).
Usage: g1_fano.py <mode> [seeds comma] [out json]
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, time, itertools
import numpy as np
from flint import nmod_mat
sys.path.insert(0, _REPO + "/probe/gap3")
from gap3lib import (PRIMES, world, W_mod, rand_mat, inv_mod_mat, matmul, rank_mod, cut_matrix_entries, sing_matrix,
                     wsl_run, SINGDIR, HERE)

MODES = {"K1": ("2x2", [2, 2], [6201, 6202, 6203]),
         "G1": ("2x2x2", [2, 2, 2], [6001, 6002, 6003, 6004, 6005]),
         "K3": ("2x2x2", [2, 2, 2], [6001, 6002, 6003, 6004, 6005]),
         "K1det": ("2x2", [2, 2], [999]),        # detector check: saturate by K_T only -> twin family must show as EXTRA
         "G1det": ("2x2x2", [2, 2, 2], [999])}


def charts(N, k):
    main = tuple(range(k))
    rest = [J for J in itertools.combinations(range(N), k) if J != main]
    return [main] + rest


def chart_entries(J, N, k):
    """k x N symbolic chart: list of lists of strings."""
    others = [c for c in range(N) if c not in J]
    C = [["0"] * N for _ in range(k)]
    for r, c in enumerate(J):
        C[r][c] = "1"
    v = 1
    for r in range(k):
        for c in others:
            C[r][c] = f"x({v})"; v += 1
    return C


def plane_chart_coords(Lbasis, Ginv, J, p):
    """Lbasis: k vectors (u coords). Return x-values in chart J (or None if not in chart)."""
    Y = [[sum(Ginv[i][t] * l[t] for t in range(len(l))) % p for i in range(len(l))] for l in Lbasis]  # k x N rows
    k = len(Y); N = len(Y[0])
    A = [[Y[r][c] for c in J] for r in range(k)]
    try:
        Ai = inv_mod_mat(A, p)
    except ZeroDivisionError:
        return None
    Cm = matmul(Ai, Y, p)
    others = [c for c in range(N) if c not in J]
    return [Cm[r][c] for r in range(k) for c in others]


def piece_basis(dims, site, alpha):
    """basis of alpha (x) C^{N/2} across cut (site | rest), u coords; alpha = (a0, a1)."""
    N = int(np.prod(dims)); ent = cut_matrix_entries(dims, site)
    ncol = N // dims[site]
    B = []
    for j in range(ncol):
        u = [0] * N
        for i, (r, c) in enumerate(ent):
            if c == j:
                u[i] = alpha[r]
        B.append(u)
    return B


def script(mode, dims, site, W, G, p, ctrl_points, out_tag):
    N = int(np.prod(dims)); k = N // 2; nx = k * (N - k)
    ent = cut_matrix_entries(dims, site); ncol = N // 2
    svars = "*".join(f"s({j})" for j in range(1, k + 1))
    L = ['LIB "elim.lib";', "option(redSB);"]
    yv = f",y(1..{N})" if mode == "K3" else ""
    yord = f",dp({N})" if mode == "K3" else ""
    L.append(f"ring r = {p},(s(1..{k}){yv},x(1..{nx})),(dp({k}){yord},dp({nx}));")
    L.append(sing_matrix("G", G).strip()); L.append(sing_matrix("Wm", W).strip())
    L.append(f"matrix S[{k}][1]; int ii; int jj; for(ii=1;ii<={k};ii++){{S[ii,1]=s(ii);}}")
    if mode == "K3":
        L.append(f"matrix Yv[{N}][1]; for(ii=1;ii<={N};ii++){{Yv[ii,1]=y(ii);}}")
    L.append(f"ring rx = {p},(x(1..{nx})),dp;")
    L.append("int t; int nemp = 0; int npass = 0; int nfail = 0; int ndisj = 0;")
    L.append("setring r;")
    cl = charts(N, k)
    prev = []
    for ci, J in enumerate(cl):
        C = chart_entries(J, N, k)
        L.append("setring r;")
        L.append(f"matrix C[{k}][{N}] = " + ",".join(C[r][c] for r in range(k) for c in range(N)) + ";")
        L.append("matrix U = G*transpose(C)*S; matrix WU = Wm*U;")
        L.append(f"matrix MU[2][{ncol}]; matrix MW[2][{ncol}];")
        for i, (rr, cc) in enumerate(ent):
            L.append(f"MU[{rr+1},{cc+1}]=U[{i+1},1]; MW[{rr+1},{cc+1}]=WU[{i+1},1];")
        if mode == "K3":
            L.append(f"matrix MY[2][{ncol}];")
            for i, (rr, cc) in enumerate(ent):
                L.append(f"MY[{rr+1},{cc+1}]=Yv[{i+1},1];")
            L.append("poly E = det(MU*transpose(MY));")
            L.append(f"matrix CF = coef(E, {svars}*" + "*".join(f"y({j})" for j in range(1, N + 1)) + ");")
        else:
            L.append("poly E = det(MU*transpose(MW));")
            L.append(f"matrix CF = coef(E, {svars});")
        L.append("ideal I = 0; for(ii=1;ii<=ncols(CF);ii++){I = I, CF[2,ii];}")
        L.append("ideal KT = 0; ideal KQ = 0; ideal mU = minor(MU,2); ideal mW = minor(MW,2); matrix CC;")
        L.append(f"for(jj=1;jj<=ncols(mU);jj++){{CC = coef(mU[jj], {svars}); for(ii=1;ii<=ncols(CC);ii++){{KT = KT, CC[2,ii];}}}}")
        L.append(f"for(jj=1;jj<=ncols(mW);jj++){{CC = coef(mW[jj], {svars}); for(ii=1;ii<=ncols(CC);ii++){{KQ = KQ, CC[2,ii];}}}}")
        L.append("ideal P = 0;")
        for Jp in prev:
            L.append("P = P, det(submat(C,1.." + str(k) + ",intvec(" + ",".join(str(c + 1) for c in Jp) + ")));")
        L.append("setring rx; ideal I = imap(r, I); ideal KT = imap(r, KT); ideal KQ = imap(r, KQ); ideal P = imap(r, P);")
        if ci == 0:
            # built-in controls at known points
            for name, pt in ctrl_points:
                if pt is None:
                    L.append(f'print("CTRL {name} NOTINCHART");'); continue
                sub = "ideal Iv = I; " + " ".join(f"Iv = subst(Iv, x({v+1}), {pt[v]});" for v in range(nx))
                L.append(sub)
                L.append(f'if (size(Iv)==0) {{print("CTRL {name} ZERO");}} else {{print("CTRL {name} NONZERO");}}')
            L.append('int tt = timer; ideal Is = std(I); print("MAIN dim " + string(dim(Is)) + " ngens " + string(size(Is)));')
        L.append("ideal IP = std(I + P);")
        L.append("ideal DJ = std(KT + KQ + P); if (DJ[1]==1) {ndisj++;} else {print(\"MEET chart " + str(ci) + "\");}")
        L.append("if (IP[1]==1) {nemp++;} else {")
        if mode == "K3" or mode.endswith("det"):
            L.append("  ideal S2 = std(sat(IP, KT));")
        else:
            L.append("  ideal S2 = std(sat(sat(IP, KT), KQ));")
        L.append(f'  if (S2[1]==1) {{npass++;}} else {{nfail++; print("EXTRA chart {ci} J {J} dim " + string(dim(S2)) + " deg " + string(mult(S2)));}}')
        L.append("}")
        L.append("kill I, KT, KQ, P, IP, DJ; if (defined(S2)) {kill S2;} if (defined(Iv)) {kill Iv;} if (defined(Is)) {kill Is;}")
        L.append("setring r; kill C, U, WU, MU, MW, E, CF, I, KT, KQ, mU, mW, CC, P;" + (" kill MY;" if mode == "K3" else ""))
        prev.append(J)
    L.append(f'print("SUMMARY {out_tag} charts {len(cl)} empty " + string(nemp) + " pass " + string(npass) + " fail " + string(nfail) + " disjoint " + string(ndisj));')
    L.append("quit;")
    path = SINGDIR + f"{out_tag}.sing"
    open(path, "w").write("\n".join(L) + "\n")
    return path


# ------------------------------------------------------------------ reducedness (chart-free, exact)

def detN_grad(dims, site, W, u, w, p):
    """d/de det(M(u+e w) M(W(u+e w))^T) at e=0, mod p."""
    ent = cut_matrix_entries(dims, site); ncol = int(np.prod(dims)) // 2
    def M(v):
        A = [[0] * ncol for _ in range(2)]
        for i, (r, c) in enumerate(ent):
            A[r][c] = v[i]
        return A
    N = len(u)
    Wu = [sum(W[i][t] * u[t] for t in range(N)) % p for i in range(N)]
    Ww = [sum(W[i][t] * w[t] for t in range(N)) % p for i in range(N)]
    Mu, Mw, MWu, MWw = M(u), M(w), M(Wu), M(Ww)
    def prod(A, B):
        return [[sum(A[i][t] * B[j][t] for t in range(ncol)) % p for j in range(2)] for i in range(2)]
    Nn = prod(Mu, MWu)
    dN = [[(x + y) % p for x, y in zip(r1, r2)] for r1, r2 in zip(prod(Mw, MWu), prod(Mu, MWw))]
    adj = [[Nn[1][1], -Nn[0][1]], [-Nn[1][0], Nn[0][0]]]
    return (adj[0][0] * dN[0][0] + adj[0][1] * dN[1][0] + adj[1][0] * dN[0][1] + adj[1][1] * dN[1][1]) % p


def tangent_matrix(dims, site, W, p, basis_fn, a, spts):
    """rows: s-points; cols: (j, c) deformation n_j = e_c. Entry: grad E(u_s) . (s_j e_c)."""
    Lb = basis_fn(a)
    k = len(Lb); N = len(Lb[0])
    rows = []
    for s in spts:
        u = [sum(s[j] * Lb[j][i] for j in range(k)) % p for i in range(N)]
        g = []
        for c in range(N):
            e = [0] * N; e[c] = 1
            g.append(detN_grad(dims, site, W, u, e, p))
        rows.append([s[j] * g[c] % p for j in range(k) for c in range(N)])
    return rows


def reduced_check(dims, site, W, Winv, p, fam, rng):
    """True iff the Fano tangent space has dim 1 at every member of the family (a in F_p-bar and a = inf)."""
    N = int(np.prod(dims)); k = N // 2
    target = k * (N - k) - 1
    def basis_fn(a):
        al = (1, a) if a is not None else (0, 1)
        B = piece_basis(dims, site, al)
        if fam == "Q":
            B = [[sum(Winv[i][t] * b[t] for t in range(N)) % p for i in range(N)] for b in B]
        return B
    npts = target + 25
    spts = [[int(rng.integers(0, p)) for _ in range(k)] for _ in range(npts)]
    Minf = tangent_matrix(dims, site, W, p, basis_fn, None, spts)
    r_inf = nmod_mat(Minf, p).rank()
    R = [[[int(rng.integers(0, p)) for _ in range(npts)] for _ in range(target)] for _ in range(2)]
    Cm = [[[int(rng.integers(0, p)) for _ in range(target)] for _ in range(k * N)] for _ in range(2)]
    degbound = 3 * target
    avals = list(range(1, degbound + 6))
    dets = [[], []]
    for a in avals:
        Ma = nmod_mat(tangent_matrix(dims, site, W, p, basis_fn, a, spts), p)
        for q in range(2):
            dets[q].append(int((nmod_mat(R[q], p) * Ma * nmod_mat(Cm[q], p)).det()))
    from flint import nmod_poly
    polys = []
    for q in range(2):
        # interpolate on the first degbound+1 points, verify on the rest
        xs = avals[:degbound + 1]; ys = dets[q][:degbound + 1]
        P = nmod_poly([0], p)
        for i, (xi, yi) in enumerate(zip(xs, ys)):
            num = nmod_poly([1], p); den = 1
            for j, xj in enumerate(xs):
                if j != i:
                    num = num * nmod_poly([-xj % p, 1], p); den = den * (xi - xj) % p
            P = P + num * (yi * pow(den, p - 2, p) % p)
        ok = all(int(P(x)) == y for x, y in zip(avals[degbound + 1:], dets[q][degbound + 1:]))
        polys.append((P, ok))
    g = polys[0][0].gcd(polys[1][0])
    return dict(rank_inf=r_inf, target=target, interp_ok=all(o for _, o in polys),
                deg=[P.degree() for P, _ in polys], gcd_deg=g.degree(),
                reduced=(r_inf == target and all(o for _, o in polys) and g.degree() == 0 and polys[0][0].degree() >= 0))


# ------------------------------------------------------------------ mixed labels (three qubits)

def site_alg(dims, site):
    N = int(np.prod(dims)); ops = []
    for a in range(dims[site]):
        for b in range(dims[site]):
            mats = [np.eye(d, dtype=object) for d in dims]
            E = np.zeros((dims[site],) * 2, dtype=object); E[a, b] = 1; mats[site] = E
            M = mats[0]
            for m in mats[1:]:
                M = np.kron(M, m)
            ops.append(M)
    return ops


def rest_alg(dims, site):
    """commutant of site algebra = operators acting as identity on site."""
    rest = [j for j in range(len(dims)) if j != site]
    ops = []
    dr = [dims[j] for j in rest]
    for X in itertools.product(range(int(np.prod(dr))), repeat=2):
        Er = np.zeros((int(np.prod(dr)),) * 2, dtype=object); Er[X] = 1
        # embed: identity on site, Er on rest (reorder)
        N = int(np.prod(dims)); M = np.zeros((N, N), dtype=object)
        for i in range(N):
            bi = np.unravel_index(i, dims)
            for j in range(N):
                bj = np.unravel_index(j, dims)
                if bi[site] != bj[site]:
                    continue
                ri = int(np.ravel_multi_index([bi[t] for t in rest], dr)); rj = int(np.ravel_multi_index([bj[t] for t in rest], dr))
                M[i, j] = Er[ri, rj]
        ops.append(M)
    return ops


def mixed_check(dims, W, Winv, p):
    Wn = np.array(W, dtype=object); Wi = np.array(Winv, dtype=object)
    out = {}
    for i in range(len(dims)):
        Ar = [M.flatten().tolist() for M in rest_alg(dims, i)]
        for j in range(len(dims)):
            if i == j:
                continue
            Bj = [((Wi.dot(M).dot(Wn)) % p).flatten().tolist() for M in site_alg(dims, j)]
            dsum = rank_mod(Ar + Bj, p)
            out[f"{i},{j}"] = len(Ar) + len(Bj) - dsum
    return out


def main():
    mode = sys.argv[1]
    sysname, dims, seeds = MODES[mode]
    if len(sys.argv) > 2 and sys.argv[2]:
        seeds = [int(x) for x in sys.argv[2].split(",")]
    outname = sys.argv[3] if len(sys.argv) > 3 else f"out_{mode}.json"
    N = int(np.prod(dims)); k = N // 2
    sites = [0] if mode.startswith("K1") else list(range(len(dims)))
    res = []
    for sd in seeds:
        inst, Bre, Bim = world(sysname, sd)
        rec = dict(seed=sd, primes={})
        for p in PRIMES:
            t0 = time.time()
            W, Bp, Bc, io = W_mod(Bre, Bim, p)
            Winv = inv_mod_mat(W, p)
            G = rand_mat(N, p, [sd, p % 100000, 11])
            Ginv = inv_mod_mat(G, p)
            rng = np.random.default_rng([sd, p % 100000, 12])
            prec = dict(cuts={})
            for site in sites:
                al = (int(rng.integers(1, p)), int(rng.integers(1, p)))
                Tb = piece_basis(dims, site, al)
                Qb = [[sum(Winv[i][t] * b[t] for t in range(N)) % p for i in range(N)] for b in Tb]
                Rb = [[int(rng.integers(0, p)) for _ in range(N)] for _ in range(k)]
                main = tuple(range(k))
                ctrl = [("Tpiece", plane_chart_coords(Tb, Ginv, main, p)),
                        ("Qpiece", plane_chart_coords(Qb, Ginv, main, p)),
                        ("random", plane_chart_coords(Rb, Ginv, main, p))]
                tag = f"{mode}_{sd}_{p}_s{site}"
                path = script(mode, dims, site, W, G, p, ctrl, tag)
                ts = time.time()
                so, se = wsl_run(path)
                tsing = time.time() - ts
                lines = [l for l in so.splitlines() if l.strip()]
                summ = next((l for l in lines if l.startswith("SUMMARY")), None)
                c = dict(singular_s=round(tsing, 1), out=[l for l in lines if l.split()[0] in ("CTRL", "MAIN", "EXTRA", "MEET", "SUMMARY")],
                         err=se.strip()[-500:] if se.strip() else "")
                if summ:
                    w = summ.split()
                    c.update(charts=int(w[3]), empty=int(w[5]), passed=int(w[7]), failed=int(w[9]), disjoint=int(w[11]))
                ctl = {l.split()[1]: l.split()[2] for l in lines if l.startswith("CTRL")}
                c["ctrl"] = ctl
                if mode in ("K1", "G1"):
                    c["reduced_T"] = reduced_check(dims, site, W, Winv, p, "T", rng)
                    c["reduced_Q"] = reduced_check(dims, site, W, Winv, p, "Q", rng)
                    if mode == "K1":   # second ruling (site 1 pieces) lies on the same quartic
                        c["reduced_T_site1"] = reduced_check(dims, 1, W, Winv, p, "T", rng)
                        c["reduced_Q_site1"] = reduced_check(dims, 1, W, Winv, p, "Q", rng)
                prec["cuts"][str(site)] = c
                print(sd, p, site, json.dumps({kk: vv for kk, vv in c.items() if kk != "out"}), flush=True)
                for l in c["out"]:
                    if not l.startswith("SUMMARY"):
                        print("   ", l, flush=True)
            if mode == "G1":
                prec["mixed_dims"] = mixed_check(dims, W, Winv, p)
            prec["seconds"] = round(time.time() - t0, 1)
            rec["primes"][str(p)] = prec
        res.append(rec)
        json.dump(dict(mode=mode, primes=PRIMES, results=res), open(HERE + outname, "w"), indent=1)
    print("DONE", mode)


if __name__ == "__main__":
    main()
