"""GAP3 v2 proof reviewer: shared helpers (exact, mod p). Reuses probe/gap3/gap3lib.py for the worlds and W mod p.

Coordinates for a cut S: u is written in the (site S value, rest) ordering, u = (x; y), x = row 0 of M_S(u), y = row 1.
Wsr = W permuted to that ordering. M(u) = [x^T; y^T], M(Wu) = [(Wsr u)[0:4]; (Wsr u)[4:8]], N(u) = M(u) M(Wu)^T.
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, subprocess, os, hashlib
sys.path.insert(0, _REPO + "/probe/gap3")
sys.path.insert(0, _REPO + "/probe/mirror")
from gap3lib import PRIMES, world, W_mod, inv_mod_mat, matmul, rank_mod, cut_matrix_entries, sing_matrix, SING  # noqa

HERE = _REPO + "/theory/gap3-proof/"
SDIR = HERE + "sing/"
DIMS = [2, 2, 2]; N = 8; H = 4


def perm_for(site):
    ent = cut_matrix_entries(DIMS, site)
    perm = [None] * N
    for i, (r, c) in enumerate(ent):
        perm[r * H + c] = i
    return perm


def W_sr(W, site):
    perm = perm_for(site)
    return [[W[perm[i]][perm[j]] for j in range(N)] for i in range(N)]


def blocks(Wsr):
    return {(k, l): [[Wsr[k * H + i][l * H + j] for j in range(H)] for i in range(H)] for k in range(2) for l in range(2)}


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


def wsl_run(script_path, mem_kb=6000000, timeout=None):
    cmd = singular_cmd(script_path, mem_kb)
    r = subprocess.run(cmd, capture_output=True, timeout=timeout)
    return r.stdout.decode("utf-8", "replace").replace("\x00", ""), r.stderr.decode("utf-8", "replace").replace("\x00", "")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:10]


def get_W(seed, p, sysname="2x2x2"):
    inst, Bre, Bim = world(sysname, seed)
    W, Bp, Bc, io = W_mod(Bre, Bim, p)
    return W


def get_W_cached(seed, p):
    """W mod p, cached in theory/gap3-proof/sing/W_<seed>_<p>.json (the exact Krylov build is slow)."""
    import json
    f = SDIR + f"W_{seed}_{p}.json"
    if os.path.exists(f):
        return json.load(open(f))
    W = get_W(seed, p)
    json.dump(W, open(f, "w"))
    return W
