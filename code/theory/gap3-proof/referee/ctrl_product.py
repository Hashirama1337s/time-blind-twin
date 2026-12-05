_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
# Referee positive control: deg_check's Singular script on a planted LOCAL (product) W = W_S (x) W_R.
# Then P(eps,a) = (eps^T W_S a) W_R has rank 0 on a curve, so D2 MUST report 0. Also one random symmetric W.
import sys, random
sys.path.insert(0, _REPO + "/theory/gap3-proof/scripts")
import deg_check
from c3lib import PRIMES, inv_mod_mat, wsl_run
deg_check.SDIR = _REPO + "/theory/gap3-proof/referee/"
p = PRIMES[0]; rnd = random.Random(7)
def sym(n):
    A = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            A[i][j] = A[j][i] = rnd.randrange(p)
    return A
WS, WR = sym(2), sym(4)
Wp = [[WS[i//4][j//4]*WR[i%4][j%4] % p for j in range(8)] for i in range(8)]
Wr = sym(8)
for tag, W in (("product", Wp), ("random", Wr)):
    path = deg_check.script([("C1", W), ("C2", inv_mod_mat(W, p))], p, "ref_" + tag)
    so, se = wsl_run(path)
    print(tag, [l for l in so.splitlines() if l.startswith("RES") or "DONE" in l], se[-200:])
