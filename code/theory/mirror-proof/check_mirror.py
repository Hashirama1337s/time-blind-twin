"""Sanity checks for PROOF-MIRROR.md (proof reviewer, not a sealed test; seeds 9101+ only).

Run:  py -3.11 check_mirror.py
Sections:
 A  claims (a)-(d), theta = unique antiunitary commuting with H and fixing psi, W = C theta, twin readings
 B  trivial-twin cases: real world; spin-flip world (K = (sy x sy) C); C.SWAP world (twin = swapped split)
 C  T3 witness: d/dt purity at t=0 equals 4 a b (a^2-b^2) Im<00|H|11> (= 24 at a=2,b=1,H_{00,11}=i), exact integers
 D  exact Jacobian rank (mod p) of REAL-coefficient readings at the reference split
 E  two-qubit factorisation: purity = |x|^4 - 2 c(x) conj(c(x)) on the real form, rank of G = 4
"""
import sys, os, random, itertools
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "snap-proof"))
import jacobian_rank_check as jrc

def rand_herm(N, rng, real=False):
    A = rng.integers(-9, 10, (N, N)).astype(complex)
    if not real:
        A = A + 1j * rng.integers(-9, 10, (N, N))
    return (A + A.conj().T)

def rand_vec(N, rng, real=False):
    v = rng.integers(-9, 10, N).astype(complex)
    if not real:
        v = v + 1j * rng.integers(-9, 10, N)
    return v

def krylov(H, psi):
    N = len(psi); cols = [psi]
    for _ in range(N - 1):
        cols.append(H @ cols[-1])
    return np.array(cols).T

def krylov_scaled(H, psi):
    # same W, better conditioning: use H/s (real rescaling keeps conj(B) B^-1 unchanged)
    s = np.linalg.norm(H, 2)
    return krylov(H / s, psi / np.linalg.norm(psi))

def W_of(H, psi):
    B = krylov_scaled(H, psi)
    return B.conj() @ np.linalg.inv(B)

def spectra(v, dims):
    """sorted spectra of all nontrivial bipartition reduced states of v (normalised)."""
    n = len(dims); t = (v / np.linalg.norm(v)).reshape(dims); out = []
    for r in range(1, n // 2 + 1):
        for S in itertools.combinations(range(n), r):
            rest = [i for i in range(n) if i not in S]
            M = np.transpose(t, list(S) + rest).reshape(int(np.prod([dims[i] for i in S])), -1)
            sv = np.linalg.svd(M, compute_uv=False) ** 2
            out.append(np.sort(sv))
    return np.concatenate(out)

def expmi(H, t):
    w, V = np.linalg.eigh(H)
    return (V * np.exp(-1j * w * t)) @ V.conj().T

def secA():
    print("== A: claims (a)-(d) and theta ==")
    worst = dict(unit=0, b=0, c=0, d=0, inv=0, comm=0, fix=0, read=0, uniq=0)
    for dims in [(2, 2), (2, 3), (2, 2, 2), (3, 3)]:
        N = int(np.prod(dims))
        for seed in range(9101, 9106):
            rng = np.random.default_rng(seed)
            H = rand_herm(N, rng); psi = rand_vec(N, rng)
            s = np.linalg.norm(H, 2); Hs = H / s
            W = W_of(H, psi)
            worst['unit'] = max(worst['unit'], np.abs(W.conj().T @ W - np.eye(N)).max())
            for _ in range(5):
                r = rng.integers(-9, 10, N).astype(float)
                v = sum(r[k] * np.linalg.matrix_power(Hs, k) @ psi for k in range(N))
                worst['b'] = max(worst['b'], np.abs(W @ v - v.conj()).max() / np.linalg.norm(v))
            worst['c'] = max(worst['c'], np.abs(W @ Hs @ W.conj().T - Hs.conj()).max())
            for t in (0.37, 1.11, 3.7):
                a = W @ (expmi(Hs, t) @ psi); b = (expmi(Hs, -t) @ psi).conj()
                worst['d'] = max(worst['d'], np.abs(a - b).max() / np.linalg.norm(psi))
            # theta as antilinear map v -> conj(W v) ; matrix form theta(v) = Th conj(v), Th = conj(W)
            Th = W.conj()
            worst['inv'] = max(worst['inv'], np.abs(Th @ Th.conj() - np.eye(N)).max())      # theta^2 = 1
            worst['comm'] = max(worst['comm'], np.abs(Th @ Hs.conj() - Hs @ Th).max())      # theta H = H theta
            worst['fix'] = max(worst['fix'], np.abs(Th @ psi.conj() - psi).max() / np.linalg.norm(psi))
            # eigenbasis description: theta = conjugation in eigenbasis phased so <w_j|psi> > 0
            w, V = np.linalg.eigh(Hs); c = V.conj().T @ psi; Vp = V * (c / np.abs(c))
            Th2 = Vp @ Vp.T
            worst['uniq'] = max(worst['uniq'], np.abs(Th2 - Th).max())
            # twin readings at an ARBITRARY vector v equal true readings at theta v
            v = rand_vec(N, rng)
            worst['read'] = max(worst['read'], np.abs(spectra(W @ v, dims) - spectra(Th @ v.conj(), dims)).max())
    for k, x in worst.items():
        print(f"  max err {k:5s} = {x:.2e}")
    return max(worst.values())

def is_local_2q(W):
    """operator-Schmidt rank 1 across the 2|2 cut."""
    R = W.reshape(2, 2, 2, 2).transpose(0, 2, 1, 3).reshape(4, 4)
    sv = np.linalg.svd(R, compute_uv=False)
    return sv[1] / sv[0]

def secB():
    print("== B: trivial-twin cases (two qubits) ==")
    Y = np.kron(np.array([[0, -1j], [1j, 0]]), np.array([[0, -1j], [1j, 0]]))
    SW = np.eye(4)[[0, 2, 1, 3]]
    res = []
    for seed in range(9201, 9206):
        rng = np.random.default_rng(seed)
        # generic: W non-local
        H = rand_herm(4, rng); psi = rand_vec(4, rng)
        g = is_local_2q(W_of(H, psi))
        # real world
        Hr = rand_herm(4, rng, real=True); pr = rand_vec(4, rng, real=True)
        e_real = np.abs(W_of(Hr, pr) - np.eye(4)).max()
        # spin-flip world: K = Y C
        M = rand_herm(4, rng); phi = rand_vec(4, rng)
        Hk = M + Y @ M.conj() @ Y.conj().T; pk = phi + Y @ phi.conj()
        Wk = W_of(Hk, pk)                         # expect C K = conj(Y) = Y
        e_sf = np.abs(Wk - Y.conj()).max()
        # C.SWAP world
        Hs = M + SW @ M.conj() @ SW; ps = phi + SW @ phi.conj()
        Ws = W_of(Hs, ps)                         # expect SWAP
        e_sw = np.abs(Ws - SW).max()
        res.append((g, e_real, e_sf, e_sw, is_local_2q(Ws)))
        print(f"  seed {seed}: generic nonlocality s2/s1={g:.3f} | real: |W-1|={e_real:.1e} | "
              f"spin-flip: |W-YxY|={e_sf:.1e} | C.SWAP: |W-SWAP|={e_sw:.1e} (SWAP s2/s1={res[-1][4]:.2f})")
    return res

def secC():
    print("== C: T3 witness, exact ==")
    # psi = a|00> + b|11>, H Hermitian with H[00,11] = i ; purity Q(v) = Tr rho_1^2 (unnormalised)
    a, b = 2, 1
    H = [[(0, 0)] * 4 for _ in range(4)]
    H[0][3] = (0, 1); H[3][0] = (0, -1)
    psi = [(a, 0), (0, 0), (0, 0), (b, 0)]
    # dQ/dt = 2 Tr(rho1 rho1dot), rho1dot = Tr_2( -i[H,P] ) ; compute with Gaussian integers
    Hp = [jrc.Z] * 4
    for i in range(4):
        acc = jrc.Z
        for j in range(4):
            acc = jrc.cadd(acc, jrc.cmul(H[i][j], psi[j]))
        Hp[i] = acc
    dpsi = [jrc.cmul((0, -1), x) for x in Hp]                       # -i H psi
    def red(u, v):  # Tr_2 |u><v| , 2x2
        r = [[jrc.Z] * 2 for _ in range(2)]
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    r[i][j] = jrc.cadd(r[i][j], jrc.cmul(u[2 * i + k], jrc.conj(v[2 * j + k])))
        return r
    rho = red(psi, psi); d1 = red(dpsi, psi); d2 = red(psi, dpsi)
    tr = jrc.Z
    for i in range(2):
        for j in range(2):
            tr = jrc.cadd(tr, jrc.cmul(rho[i][j], jrc.cadd(d1[j][i], d2[j][i])))
    dQ = (2 * tr[0], 2 * tr[1])
    print(f"  dQ/dt at 0 = {dQ}  (formula 4ab(a^2-b^2) Im H_00,11 = {4*a*b*(a*a-b*b)})")
    # float confirmation of non-evenness for a random admissible instance, fixed t0 = 0.37
    rng = np.random.default_rng(9301); Hh = rand_herm(4, rng); p = rand_vec(4, rng)
    Hh = Hh / np.linalg.norm(Hh, 2)
    q = lambda t: np.sum(spectra(expmi(Hh, t) @ p, (2, 2)) ** 2)
    print(f"  random 2-qubit instance: purity(+0.37)-purity(-0.37) = {q(0.37)-q(-0.37):+.6f}")
    return dQ

def secD(n, d, seed, extra=0):
    N = d ** n; D = N * N - n * (d * d - 1) - 1
    random.seed(seed)
    gi = lambda lo, hi: (random.randint(lo, hi), random.randint(lo, hi))
    H = [[jrc.Z] * N for _ in range(N)]
    for i in range(N):
        H[i][i] = (random.randint(-2, 2), 0)
        for j in range(i + 1, N):
            H[i][j] = gi(-2, 2); H[j][i] = jrc.conj(H[i][j])
    psi = [gi(-2, 2) for _ in range(N)]
    K = [psi]
    for _ in range(N - 1):
        K.append([c[0] for c in jrc.matmul(H, [[x] for x in K[-1]])])
    per = 1 if n == 2 else n
    nvec = -(-D // per) + extra
    J = []
    for _ in range(nvec):
        r = [random.randint(-2, 2) for _ in range(N)]           # REAL integer coefficients
        v = [jrc.Z] * N
        for k in range(N):
            v = [jrc.cadd(v[i], (r[k] * K[k][i][0], r[k] * K[k][i][1])) for i in range(N)]
        J += jrc.jac_rows(v, n, d)
    rk = jrc.rank_mod_p(J, 2 ** 61 - 1)
    print(f"  D: n={n} d={d} D={D} real-coefficient vectors={nvec} scalar readings={len(J)} rank mod p={rk}")
    return rk, D

def secE():
    print("== E: two-qubit factorisation on the real form ==")
    worst = 0; ranks = []
    for seed in range(9401, 9406):
        rng = np.random.default_rng(seed)
        H = rand_herm(4, rng); psi = rand_vec(4, rng)
        w, V = np.linalg.eigh(H); c = V.conj().T @ psi; Om = V * (c / np.abs(c))   # theta-real orthonormal basis
        # c(x) = det mat(Om x) = x^T G x
        G = np.zeros((4, 4), complex)
        m = [Om[:, a].reshape(2, 2) for a in range(4)]
        for a in range(4):
            for b in range(4):
                G[a, b] = 0.5 * (m[a][0, 0] * m[b][1, 1] + m[b][0, 0] * m[a][1, 1]
                                 - m[a][0, 1] * m[b][1, 0] - m[b][0, 1] * m[a][1, 0])
        ranks.append(np.linalg.matrix_rank(G))
        for _ in range(5):
            x = rng.normal(size=4)
            v = Om @ x
            A = v.reshape(2, 2); rho = A @ A.conj().T
            Q = np.trace(rho @ rho).real
            cx = x @ G @ x
            worst = max(worst, abs(Q - ((x @ x) ** 2 - 2 * (cx * np.conj(cx)).real)))
        # twin quadric = conj(G): G not proportional to conj(G) generically
        ratio = np.linalg.svd(np.array([G.ravel(), G.conj().ravel()]), compute_uv=False)
        ranks.append(round(float(ratio[1] / ratio[0]), 3))
    print(f"  max |Q - (|x|^4 - 2 c c*)| = {worst:.2e}; (rank G, G-vs-conj(G) independence) per seed: {ranks}")

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "ABCE"
    if "A" in which: secA()
    if "B" in which: secB()
    if "C" in which: secC()
    if "E" in which: secE()
    if "D" in which:
        print("== D: exact rank of real-coefficient Jacobian ==")
        n, d = int(sys.argv[2]), int(sys.argv[3])
        secD(n, d, 9501)
        if n == 2 and d == 2:
            secD(2, 2, 9502, extra=3)
