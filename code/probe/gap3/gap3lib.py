"""GAP3 instruments (seal 02eaf74b49): shared exact maths.

In plain words: builds the bar's worlds (Gaussian-integer H, psi), the twin matrix W = conj(B) B^-1 reduced mod a prime
p = 1 mod 4 (i -> a square root of -1), and writes Singular scripts that find every linear subspace of the right
dimension inside the complexified data quartics.

Conventions (same as probe/mirror/mirrorlib.py, whose gen_instance is reused unchanged):
  * product basis = C-order of the site list, site 0 most significant;
  * u = product-basis vector; real-R snapshot v = B x, x real; the complexified real data for cut S are
        E_S(u) = det( M_S(u) M_S(W u)^T ),  M_S(u) = u reshaped (site S) x (rest),
    since Tr rho_S^2 = |v|^4 - 2 det rho_S for a qubit S and conj(v) = W v on F (Cauchy-Binet);
  * the split T has product pieces a (x) C^{N/2}; its twin theta(T) has pieces W^-1 (a (x) C^{N/2}).
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import os, sys, subprocess, hashlib
import numpy as np
sys.path.insert(0, _REPO + "/probe/mirror")
from mirrorlib import gen_instance, krylov_exact  # noqa: E402

HERE = _REPO + "/probe/gap3/"
# --- Singular call, configurable (inserted by scrub.py; see README "How to check") ---
import os as _os_s, shlex as _shlex_s


def _sing_split():
    return _shlex_s.split(_os_s.environ.get("SINGULAR_CMD", "Singular"))


def _sing_is_wsl():
    c = _sing_split()
    return bool(c) and _os_s.path.basename(c[0]).lower() in ("wsl", "wsl.exe")


def _wslpath(flag, p):
    import subprocess
    pre = _sing_parts()[0]
    r = subprocess.run(pre + ["wslpath", flag, p], capture_output=True)
    return r.stdout.decode("utf-8", "replace").strip()


def sing_side(path):
    """Path as Singular sees it: translated by wslpath under a wsl prefix, otherwise the absolute host path."""
    tail = "/" if str(path).endswith(("/", "\\")) else ""
    p = _os_s.path.abspath(path).replace("\\", "/")
    if _sing_is_wsl():
        p = _wslpath("-u", p)
    return p.rstrip("/") + tail if tail else p


def host_side(path):
    """Inverse of sing_side for files Singular wrote."""
    p = str(path)
    if _sing_is_wsl() and p.startswith("/"):
        p = _wslpath("-m", p)
    return p


def _sing_parts():
    c = _sing_split()
    if _sing_is_wsl():
        k = c.index("--") + 1 if "--" in c else 1
        return c[:k], c[k:] or ["Singular"]
    return [], c


def singular_cmd(script_path, mem_kb):
    """argv that runs Singular on script_path with a memory cap of mem_kb kB where the platform allows it."""
    pre, sing = _sing_parts()
    s = " ".join(_shlex_s.quote(x) for x in sing)
    if pre:
        return pre + ["bash", "-lc", f"ulimit -v {mem_kb}; {s} -q --no-warn {_shlex_s.quote(sing_side(script_path))}"]
    if _os_s.name == "posix":
        return ["bash", "-c", f"ulimit -v {mem_kb}; exec {s} -q --no-warn {_shlex_s.quote(sing_side(script_path))}"]
    return sing + ["-q", "--no-warn", sing_side(script_path)]


def singular_kill(pattern):
    pre, _ = _sing_parts()
    if pre:
        return pre + ["bash", "-lc", f"pkill -f '{pattern}'"]
    return ["pkill", "-f", pattern] if _os_s.name == "posix" else ["cmd", "/c", "rem"]
# --- end Singular call ---


SING = __import__("os").environ.get("SINGULAR_CMD", "Singular")
SINGDIR = HERE + "sing/"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def primes_1mod4(count=2, start=2 ** 30):
    out, n = [], start + 1
    while len(out) < count:
        if n % 4 == 1 and is_prime(n):
            out.append(n)
        n += 1
    return out


PRIMES = primes_1mod4(2)          # two primes in (2^30, 2^31), p = 1 mod 4 (Singular limit 2^31)


def sqrt_m1(p):
    for g in range(2, 1000):
        r = pow(g, (p - 1) // 4, p)
        if r * r % p == p - 1:
            return r
    raise ValueError


def inv_mod_mat(A, p):
    n = len(A)
    M = [[A[i][j] % p for j in range(n)] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c]), None)
        if piv is None:
            raise ZeroDivisionError("singular mod p")
        M[c], M[piv] = M[piv], M[c]
        iv = pow(M[c][c], p - 2, p)
        M[c] = [x * iv % p for x in M[c]]
        for r in range(n):
            if r != c and M[r][c]:
                f = M[r][c]
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[c])]
    return [row[n:] for row in M]


def matmul(A, B, p):
    n, m, k = len(A), len(B[0]), len(B)
    return [[sum(A[i][t] * B[t][j] for t in range(k)) % p for j in range(m)] for i in range(n)]


def rank_mod(A, p):
    M = [[x % p for x in row] for row in A]
    r, rows, cols = 0, len(M), len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = pow(M[r][c], p - 2, p)
        M[r] = [x * iv % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        r += 1
        if r == rows:
            break
    return r


def world(sysname, seed):
    inst = gen_instance(sysname, seed)
    K = krylov_exact(inst)                       # columns H^j psi as (re, im) object arrays
    N = inst["D"]
    Bre = [[int(K[j][0][i]) for j in range(N)] for i in range(N)]
    Bim = [[int(K[j][1][i]) for j in range(N)] for i in range(N)]
    return inst, Bre, Bim


def W_mod(Bre, Bim, p):
    """W = conj(B) B^-1 mod p, i -> iota; also returns B mod p, conj(B) mod p, iota."""
    io = sqrt_m1(p)
    N = len(Bre)
    Bp = [[(Bre[i][j] + io * Bim[i][j]) % p for j in range(N)] for i in range(N)]
    Bc = [[(Bre[i][j] - io * Bim[i][j]) % p for j in range(N)] for i in range(N)]
    W = matmul(Bc, inv_mod_mat(Bp, p), p)
    return W, Bp, Bc, io


def rand_mat(n, p, seed):
    rng = np.random.default_rng(seed)
    while True:
        G = [[int(rng.integers(0, p)) for _ in range(n)] for _ in range(n)]
        try:
            inv_mod_mat(G, p)
            return G
        except ZeroDivisionError:
            pass


def cut_matrix_entries(dims, site):
    """For each u index i: (row, col) of the (site) x (rest) reshaping."""
    n = len(dims); N = int(np.prod(dims))
    rest = [j for j in range(n) if j != site]
    out = []
    for i in range(N):
        b = np.unravel_index(i, dims)
        col = 0
        for j in rest:
            col = col * dims[j] + int(b[j])
        out.append((int(b[site]), col))
    return out


def sing_matrix(name, A):
    n, m = len(A), len(A[0])
    flat = ",".join(str(int(x)) for row in A for x in row)
    return f"matrix {name}[{n}][{m}] = {flat};\n"


def wsl_run(script_path, mem_kb=6000000, timeout=None):
    cmd = singular_cmd(script_path, mem_kb)
    r = subprocess.run(cmd, capture_output=True, timeout=timeout)
    return r.stdout.decode("utf-8", "replace").replace("\x00", ""), r.stderr.decode("utf-8", "replace").replace("\x00", "")
