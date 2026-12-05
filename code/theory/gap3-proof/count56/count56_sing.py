"""BAR-COUNT56 instrument: Singular port of theory/gap3-proof/referee/count2d.py, plus the bar's reducedness test.

In plain words: builds exactly the count2d.py system (same W generator, same affine charts eps=(1,e), a=(1,s),
r=(1,r2..rd), b=(0,1)), counts its solutions with multiplicity (vdim of a grevlex/dp standard basis), and checks
reducedness the way the bar fixes it: the eliminant of a random linear form L = sum c_i x_i (c_i from
random.Random(seed + 1000), variables in count2d order e, s, r2..rd) must be squarefree of degree = count.
Eliminant: lex basis via fglm with an extra variable z = L ordered last; its univariate element in z.
Usage: count56_sing.py d seed p [planted|squared|-] [timeout_s]
planted = N1 (blk(0,1)=0); squared = reducedness positive control (equation f replaced by f^2).
Prints one JSON line. Singular runs in WSL under ulimit -v 3000000 (3 GB).
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, random, json, time, subprocess, os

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
HERE = _REPO + "/theory/gap3-proof/count56/"


def make_W(d, seed, p, planted=False):
    rnd = random.Random(seed)                      # identical to count2d.py
    n = 2 * d
    W = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            W[i][j] = W[j][i] = rnd.randrange(p)
    if planted == "planted":                       # N1: blk(0,1) = blk(1,0) = 0
        for i in range(d):
            for l in range(d):
                W[i][d + l] = W[d + i][l] = 0
    return W


def script(d, seed, p, planted, tag):
    W = make_W(d, seed, p, planted)
    blk = lambda j, k: [[W[j * d + i][k * d + l] for l in range(d)] for i in range(d)]
    crnd = random.Random(seed + 1000)
    nv = d + 1                                     # e, s, r2..rd
    c = [crnd.randrange(1, p) for _ in range(nv)]
    rv = ",".join(f"r{i}" for i in range(2, d + 1))
    gens = ["e", "s"] + [f"r{i}" for i in range(2, d + 1)]
    L = [f"ring R = {p},({','.join(gens)},z),dp; option(redSB);"]
    for (j, k) in ((0, 0), (0, 1), (1, 0), (1, 1)):
        ent = ",".join(str(x) for row in blk(j, k) for x in row)
        L.append(f"matrix B{j}{k}[{d}][{d}] = {ent};")
    L.append(f"matrix rr[1][{d}] = 1,{rv};")
    L.append("matrix P = B00 + s*B01 + e*B10 + e*s*B11; matrix Q = B01 + e*B11;")
    L.append("matrix A = rr*P; matrix f = rr*Q*transpose(rr);")
    L.append(("ideal I = f[1,1]^2; int i;" if planted == "squared" else "ideal I = f[1,1]; int i;") + " for(i=1;i<=" + str(d) + ";i++){I = I, A[1,i];}")
    Lf = " + ".join(f"{ci}*{g}" for ci, g in zip(c, gens))
    L.append(f"ring R0 = {p},({','.join(gens)}),dp; option(redSB); ideal I0 = imap(R, I); ideal G0 = std(I0); int dm = dim(G0);")
    L.append('print("RES dim " + string(dm));')
    L.append('if (dm != 0) { print("RES notzerodim"); quit; }')
    L.append('print("RES count " + string(vdim(G0)));')
    L.append(f"setring R; ideal G = std(I + ideal(z - ({Lf})));")
    L.append(f"ring S = {p},({','.join(gens)},z),lp; ideal J = fglm(R, G);")
    L.append("poly u = J[1]; int okuni = (u == subst(u, " + ", ".join(f"{g}, 0" for g in gens) + "));")
    L.append("int du = deg(u); ideal sq = std(ideal(u, diff(u, z))); int sqf = (deg(sq[1]) == 0);")
    L.append('print("RES elim " + string(okuni) + " " + string(du) + " " + string(sqf));')
    L.append('print("DONE"); quit;')
    path = HERE + f"sing_{tag}.sing"
    open(path, "w").write("\n".join(L) + "\n")
    return path


def run(d, seed, p, planted=False, timeout=3600):
    tag = f"d{d}_s{seed}_p{p}" + (f"_{planted}" if planted else "")
    path = script(d, seed, p, planted, tag)
    t0 = time.time()
    try:
        r = subprocess.run(singular_cmd(path, 3000000), capture_output=True, timeout=timeout)
        so = r.stdout.decode("utf-8", "replace").replace("\x00", ""); se = r.stderr.decode("utf-8", "replace")
        timed_out = False
    except subprocess.TimeoutExpired:
        so, se, timed_out = "", "timeout", True
        subprocess.run(singular_kill(f"sing_{tag}.sing"))
    rec = dict(d=d, seed=seed, p=p, planted=planted, completed=("DONE" in so) or ("notzerodim" in so),
               seconds=round(time.time() - t0, 1), timed_out=timed_out, err=se.strip()[-300:])
    for l in so.splitlines():
        w = l.split()
        if w[:2] == ["RES", "dim"]: rec["dim"] = int(w[2])
        if w[:2] == ["RES", "count"]: rec["count"] = int(w[2])
        if w[:2] == ["RES", "elim"]:
            rec["elim_univariate"] = w[2] == "1"; rec["elim_deg"] = int(w[3]); rec["elim_squarefree"] = w[4] == "1"
    rec["zero_dim"] = rec.get("dim") == 0
    rec["reduced"] = bool(rec.get("elim_univariate") and rec.get("elim_squarefree") and rec.get("elim_deg") == rec.get("count"))
    return rec


if __name__ == "__main__":
    d, seed, p = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    planted = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] in ("planted", "squared") else False
    to = int(sys.argv[5]) if len(sys.argv) > 5 else 3600
    print(json.dumps(run(d, seed, p, planted, to)), flush=True)
