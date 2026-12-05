"""reviewerB_snap core: instance generation and shared maths (blind reviewer B, SNAPPASS).

Conventions (all derived in NOTES.md, not taken from any other reviewer):
  * C^4 = C^2_A (x) C^2_B, index 2*a + b.
  * Hermitian basis G_ab = sigma_a (x) sigma_b, a,b in 0..3 (sigma_0 = I).
    U = exp(i sum x_ab G_ab).  Local directions: a == 0 or b == 0 (7 of them).
  * Magic basis matrix MB (columns = magic vectors).  For w = MB^dag v:
      concurrence C(v) = |w^T w| ,   S(v) = h((1 - sqrt(1 - C^2))/2).
  * Split class of U  <->  symmetric unitary G = U_M^T U_M (U_M = MB^dag U MB), mod phase.
"""
import numpy as np
import mpmath as mp

SIG = [np.eye(2, dtype=complex),
       np.array([[0, 1], [1, 0]], dtype=complex),
       np.array([[0, -1j], [1j, 0]], dtype=complex),
       np.array([[1, 0], [0, -1]], dtype=complex)]
GEN = [(a, b, np.kron(SIG[a], SIG[b])) for a in range(4) for b in range(4)]
LOCAL_IDX = [i for i, (a, b, _) in enumerate(GEN) if a == 0 or b == 0]
NONLOCAL_IDX = [i for i, (a, b, _) in enumerate(GEN) if a != 0 and b != 0]

s2 = 1 / np.sqrt(2)
# magic basis: Phi+, i Phi-, i Psi+, Psi-
MB = np.array([[1, 1j, 0, 0],
               [0, 0, 1j, 1],
               [0, 0, 1j, -1],
               [1, -1j, 0, 0]], dtype=complex) * s2


def gen_instance(seed, m=10, coef="real", eig_control=False):
    """Integer construction.  H: Hermitian, diag in [-3,3], offdiag a+ib, a,b in [-3,3].
    psi: Gaussian integers in [-3,3]^2.  R_k: degree<=3, integer coeffs in [-5,5]
    (coef='real') or Gaussian integer coeffs (coef='gauss'); all-zero redrawn.
    v_k = R_k(H) psi (exact Gaussian-integer vector; normalised later).
    eig_control: psi replaced by an eigenvector of H (float, then used at mp precision via mp.eighe)."""
    rng = np.random.default_rng(seed)
    H = np.zeros((4, 4), dtype=object)
    for i in range(4):
        H[i, i] = complex(int(rng.integers(-3, 4)), 0)
        for j in range(i + 1, 4):
            a, b = int(rng.integers(-3, 4)), int(rng.integers(-3, 4))
            H[i, j] = complex(a, b)
            H[j, i] = complex(a, -b)
    psi = [complex(int(rng.integers(-3, 4)), int(rng.integers(-3, 4))) for _ in range(4)]
    if all(p == 0 for p in psi):
        psi[0] = 1
    coefs = []
    for k in range(m):
        while True:
            if coef == "real":
                c = [int(x) for x in rng.integers(-5, 6, size=4)]
            else:
                c = [complex(int(x), int(y)) for x, y in zip(rng.integers(-5, 6, size=4), rng.integers(-5, 6, size=4))]
            if any(x != 0 for x in c):
                break
        coefs.append(c)
    return dict(seed=seed, H=H, psi=psi, coefs=coefs, coef=coef, eig_control=eig_control)


def instance_vectors_mp(inst):
    """Return list of normalised mp column vectors v_k (mp.matrix 4x1) at current mp.dps."""
    H = mp.matrix(4, 4)
    for i in range(4):
        for j in range(4):
            z = inst["H"][i, j]
            H[i, j] = mp.mpc(int(z.real), int(z.imag))
    if inst["eig_control"]:
        E, Q = mp.eighe(H)
        psi = Q[:, 1]
    else:
        psi = mp.matrix([mp.mpc(int(z.real), int(z.imag)) for z in inst["psi"]])
    Kr = [psi]
    for _ in range(3):
        Kr.append(H * Kr[-1])
    vs = []
    for c in inst["coefs"]:
        v = mp.matrix(4, 1)
        for j in range(4):
            cj = mp.mpc(c[j].real, c[j].imag) if isinstance(c[j], complex) else mp.mpf(c[j])
            v += cj * Kr[j]
        nrm = mp.sqrt(sum(abs(v[i]) ** 2 for i in range(4)))
        vs.append(v / nrm)
    return vs


def rhoA_mp(v):
    r = mp.matrix(2, 2)
    for a in range(2):
        for a2 in range(2):
            r[a, a2] = sum(v[2 * a + b] * mp.conj(v[2 * a2 + b]) for b in range(2))
    return r


def entropy_mp(v):
    """von Neumann entropy of Tr_B |v><v| (natural log), via mp.eighe of rho_A."""
    E, Q = mp.eighe(rhoA_mp(v))
    return -sum(l * mp.log(l) for l in E if l > 0)


def entropy_grad_mp(v, gens):
    """dS/dx_j at U = I for U = exp(i sum x_j G_j):  d v = i G_j v,
    d rho_A = Tr_B(dv v^dag + v dv^dag),  dS = -Tr(d rho_A log rho_A)."""
    rho = rhoA_mp(v)
    E, Q = mp.eighe(rho)
    L = mp.matrix(2, 2)
    for k in range(2):
        lk = mp.log(E[k])
        for a in range(2):
            for a2 in range(2):
                L[a, a2] += lk * Q[a, k] * mp.conj(Q[a2, k])
    out = []
    for G in gens:
        Gm = mp.matrix(G.tolist())
        dv = mp.mpc(0, 1) * (Gm * v)
        dr = mp.matrix(2, 2)
        for a in range(2):
            for a2 in range(2):
                dr[a, a2] = sum(dv[2 * a + b] * mp.conj(v[2 * a2 + b]) + v[2 * a + b] * mp.conj(dv[2 * a2 + b])
                                for b in range(2))
        tr = sum(dr[a, a2] * L[a2, a] for a in range(2) for a2 in range(2))
        out.append(-mp.re(tr))
    return out


# ---------------- float helpers for searches ----------------

def vecs_np(inst, dps=30):
    with mp.workdps(dps):
        vs = instance_vectors_mp(inst)
        return [np.array([complex(x) for x in v], dtype=complex) for v in vs]


def to_magic(v):
    return MB.conj().T @ v


def symexp(S):
    """exp(i S) for real symmetric S (numpy)."""
    th, O = np.linalg.eigh(S)
    return (O * np.exp(1j * th)) @ O.T


def class_of_U(U):
    UM = MB.conj().T @ U @ MB
    return UM.T @ UM


def same_class(G1, G2, tol=1e-8):
    return abs(abs(np.trace(G1.conj().T @ G2)) - 4) < tol


def entropy_np(v):
    M = v.reshape(2, 2)
    lam = np.linalg.eigvalsh(M @ M.conj().T)
    lam = lam[lam > 1e-300]
    return float(-np.sum(lam * np.log(lam)))
