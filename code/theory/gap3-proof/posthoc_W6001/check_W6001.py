"""POST HOC record check (REFEREE-GAP3-2 item 9): is the cached sing/W_6001_1073741833.json the mod-pi reduction of the
exact W(6001) = conj(B) B^-1 rebuilt from (H, psi)?

In plain words: the C3FIN Check A/A^r runs read W for world 6001 from a cache file. Theorem C does not need that file
to be right (Lemma SPEC only needs some W_0), but the Corollary "world 6001 is twin-only" does. Here we rebuild W from
the world generator with the lab's own get_W (scripts/c3lib.py -> probe/gap3/gap3lib.py world + W_mod; it does NOT
read the cache) and compare entrywise. Also compares the p2 cache file if present.
Usage: check_W6001.py
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import sys, json, time, hashlib
sys.path.insert(0, _REPO + "/theory/gap3-proof/scripts")
from c3lib import get_W, PRIMES, SDIR, sha  # get_W rebuilds from (H, psi); get_W_cached is NOT used

out = {}
for seed, p in [(6001, PRIMES[0]), (6001, PRIMES[1])]:
    f = SDIR + f"W_{seed}_{p}.json"
    try:
        cached = json.load(open(f))
    except FileNotFoundError:
        print(f"NOFILE {f}"); continue
    t0 = time.time()
    fresh = get_W(seed, p)
    dt = time.time() - t0
    n = len(fresh)
    mism = [(i, j) for i in range(n) for j in range(n) if int(fresh[i][j]) % p != int(cached[i][j]) % p]
    sym = all(fresh[i][j] == fresh[j][i] for i in range(n) for j in range(n))
    rec = dict(seed=seed, p=p, cache=f, cache_sha=sha(f), n=n, entries=n * n, mismatches=len(mism),
               first_mismatches=mism[:5], fresh_symmetric=sym, seconds=round(dt, 1),
               verdict=("EXACT MATCH" if not mism and len(cached) == n else "MISMATCH"))
    print(json.dumps(rec), flush=True)
    out[str(p)] = rec
json.dump(out, open(_REPO + "/theory/gap3-proof/posthoc_W6001/out_W6001.json", "w"), indent=1)
print("DONE")
