"""Verdict for BAR-COUNT56. Usage: verdict_count56.py results_count56.json
Schema: {"runs": [{"d": int, "seed": int, "completed": bool, "count": int, "reduced": bool}],   # d=5 seeds 2-4, d=6 seeds 1-3
         "K1": [{"d": int, "count": int, "reduced": bool}],                                    # d=3, d=4
         "N1": {"zero_dim": bool, "count": int}}"""
import json, sys

r = json.load(open(sys.argv[1]))
R, K, N = r["runs"], r["K1"], r["N1"]
assert {(x["d"], x["seed"]) for x in R} == {(5, 2), (5, 3), (5, 4), (6, 1), (6, 2), (6, 3)}
pred = {5: 40, 6: 60}
def score(d):
    xs = [x for x in R if x["d"] == d]
    if not all(x["completed"] for x in xs):
        return "FAILED-INCONCLUSIVE" if d == 6 else "FAILED", sum(x["completed"] for x in xs)
    ok = sum(x["count"] == pred[d] and x["reduced"] for x in xs)
    return ("HOLDS" if ok == 3 else "FAILED"), ok
for i, d in ((1, 5), (2, 6)):
    v, n = score(d)
    print(f"P{i} {v} (d={d}: {n}/3)")
k1 = {x["d"]: (x["count"], x["reduced"]) for x in K} == {3: (12, True), 4: (24, True)}
n1 = (not N["zero_dim"]) or N["count"] != 24
print(f"K1 {'PASS' if k1 else 'FAIL'}")
print(f"N1 {'PASS' if n1 else 'FAIL'}")
print("CONTROLS", "PASS" if (k1 and n1) else "FAIL (verdict void)")
