"""Verdict for BAR-GAP3. Usage: py -3.11 verdict_gap3.py probe/gap3/results_gap3.json
Schema:
{"G1": [{"seed": int, "families": int, "only_T_and_twin": bool}],   # seeds 6001-6005
 "G2": [{"seed": int, "rank": int}],
 "G3": [{"seed": int, "n_classes": int, "twin_found": bool}],         # seeds 6101-6105, m = 30
 "K1": [{"seed": int, "only_T_and_twin": bool}],                     # 6201-6203
 "K2": [{"seed": int, "n_classes": int}],                            # m = 20
 "K3": [{"seed": int, "only_T": bool}]}
"""
import json, sys
d = json.load(open(sys.argv[1]))
out = {}
def ok(k, c, n): out[k] = ("HOLDS" if c else "FAILED", n)
ok("G1", len(d["G1"]) >= 5 and all(r["only_T_and_twin"] and r["families"] == 2 for r in d["G1"]), f"{sum(r['only_T_and_twin'] and r['families'] == 2 for r in d['G1'])}/{len(d['G1'])}")
ok("G2", len(d["G2"]) >= 5 and all(r["rank"] == 54 for r in d["G2"]), f"{sum(r['rank'] == 54 for r in d['G2'])}/{len(d['G2'])}")
ok("G3", len(d["G3"]) >= 5 and all(r["n_classes"] == 2 and r["twin_found"] for r in d["G3"]), f"{sum(r['n_classes'] == 2 and r['twin_found'] for r in d['G3'])}/{len(d['G3'])}")
ctrl = {"K1": len(d["K1"]) >= 3 and all(r["only_T_and_twin"] for r in d["K1"]),
        "K2": len(d["K2"]) >= 5 and all(r["n_classes"] >= 50 for r in d["K2"]),
        "K3": len(d["K3"]) >= 5 and all(r["only_T"] for r in d["K3"])}
for k, (v, n) in out.items(): print(f"{k}: {v}  ({n})")
for k, v in ctrl.items(): print(f"{k}: {'PASS' if v else 'FAIL'}")
print("CONTROLS:", "PASS" if all(ctrl.values()) else "FAIL - predictions not interpretable")
