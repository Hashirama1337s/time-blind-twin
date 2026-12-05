"""Verdict for BAR-MIRROR. Usage: py -3.11 verdict_mirror.py probe/mirror/results_mirror.json
Schema (systems keys: "2x2","2x2x2","2x3","3x3","2x2x2x2"):
{
 "M1": {sys: [{"seed": int, "unitary_err": float, "max_spec_diff": float}]},
 "M2": {sys: [{"seed": int, "dist_lower_bound": float}]},
 "M3": {sys: [{"seed": int, "max_spec_diff": float}]},
 "M4": {sys: [{"seed": int, "forward_max_diff": float, "symmetric_max_diff": float}]},   # sys in 2x2, 2x3
 "M5": [{"seed": int, "m": int, "n_classes": int, "twin_found": bool}],                  # 2x2, m in 12, 15
 "M6": {sys: [{"seed": int, "is_local": bool}]},
 "C1": {sys: [{"seed": int, "max_diff": float}]},
 "C2": {sys: [{"seed": int, "max_diff": float}]},
 "C3": {sys: [{"seed": int, "agree": bool}]}
}
"""
import json, sys
d = json.load(open(sys.argv[1]))
SY = ["2x2", "2x2x2", "2x3", "3x3", "2x2x2x2"]
out = {}
def ok(k, c, n): out[k] = ("HOLDS" if c else "FAILED", n)
def full(block, systems, n=20): return all(len(block.get(s, [])) >= n for s in systems)

M1 = d["M1"]; ok("M1", full(M1, SY) and all(r["unitary_err"] <= 1e-12 and r["max_spec_diff"] <= 1e-10 for s in SY for r in M1[s]),
   "; ".join(f"{s}: {sum(r['unitary_err'] <= 1e-12 and r['max_spec_diff'] <= 1e-10 for r in M1.get(s, []))}/{len(M1.get(s, []))}" for s in SY))
M2 = d["M2"]; ok("M2", full(M2, SY) and all(sum(r["dist_lower_bound"] >= 1e-3 for r in M2[s]) >= 19 for s in SY),
   "; ".join(f"{s}: {sum(r['dist_lower_bound'] >= 1e-3 for r in M2.get(s, []))}/{len(M2.get(s, []))}" for s in SY))
M3 = d["M3"]; ok("M3", full(M3, SY) and all(r["max_spec_diff"] <= 1e-10 for s in SY for r in M3[s]),
   "; ".join(f"{s}: {sum(r['max_spec_diff'] <= 1e-10 for r in M3.get(s, []))}/{len(M3.get(s, []))}" for s in SY))
M4 = d["M4"]; S4 = ["2x2", "2x3"]
ok("M4", full(M4, S4) and all(r["forward_max_diff"] >= 1e-6 and r["symmetric_max_diff"] <= 1e-10 for s in S4 for r in M4[s]),
   "; ".join(f"{s}: {sum(r['forward_max_diff'] >= 1e-6 and r['symmetric_max_diff'] <= 1e-10 for r in M4.get(s, []))}/{len(M4.get(s, []))}" for s in S4))
M5 = d["M5"]; m12 = [r for r in M5 if r["m"] == 12]; m15 = [r for r in M5 if r["m"] == 15]
ok("M5", len(m12) >= 10 and len(m15) >= 10 and all(r["n_classes"] == 2 and r["twin_found"] for r in m12 + m15),
   f"m=12: {sum(r['n_classes'] == 2 and r['twin_found'] for r in m12)}/{len(m12)}; m=15: {sum(r['n_classes'] == 2 and r['twin_found'] for r in m15)}/{len(m15)}")
M6 = d["M6"]; ok("M6", full(M6, SY) and all(r["is_local"] for s in SY for r in M6[s]),
   "; ".join(f"{s}: {sum(r['is_local'] for r in M6.get(s, []))}/{len(M6.get(s, []))}" for s in SY))
ctrl = {
 "C1": full(d["C1"], SY) and all(r["max_diff"] >= 1e-6 for s in SY for r in d["C1"][s]),
 "C2": full(d["C2"], SY) and all(r["max_diff"] >= 1e-3 for s in SY for r in d["C2"][s]),
 "C3": all(r["agree"] for s in SY for r in d["C3"].get(s, [])) and all(len(d["C3"].get(s, [])) >= 2 for s in SY),
}
for k, (v, n) in out.items(): print(f"{k}: {v}  ({n})")
for k, v in ctrl.items(): print(f"{k}: {'PASS' if v else 'FAIL'}")
print("CONTROLS:", "PASS" if all(ctrl.values()) else "FAIL - predictions not interpretable")
