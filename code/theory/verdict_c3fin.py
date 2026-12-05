"""Verdict for BAR-C3FIN. Usage: verdict_c3fin.py results_c3fin.json
Schema: {"P1": [{"cut": int, "check": "A"|"Ar"|"Ba"|"Bb", "completed": bool, "empty": bool}],   # 12 rows
         "P2": [{"seed": int, "count_p1": int, "count_p2": int}],                              # 5 rows
         "N1": [{"seed": int, "count": int}],                                                  # 5 rows
         "K1": {"completed": bool, "empty": bool}}"""
import json, sys

r = json.load(open(sys.argv[1]))
P1, P2, N1, K1 = r["P1"], r["P2"], r["N1"], r["K1"]
assert len(P1) == 12 and len(P2) == 5 and len(N1) == 5
assert {(x["cut"], x["check"]) for x in P1} == {(c, k) for c in (0, 1, 2) for k in ("A", "Ar", "Ba", "Bb")}

p1 = all(x["completed"] and x["empty"] for x in P1)
p2 = sum(x["count_p1"] == 12 and x["count_p2"] == 12 for x in P2)
n1 = sum(x["count"] == 24 for x in N1)
k1 = K1["completed"] and not K1["empty"]

print(f"P1 {'HOLDS' if p1 else 'FAILED'} ({sum(x['completed'] and x['empty'] for x in P1)}/12 checks empty)")
print(f"P2 {'HOLDS' if p2 == 5 else 'FAILED'} (count 12 in {p2}/5)")
print(f"N1 {'PASS' if n1 == 5 else 'FAIL'} ({n1}/5)")
print(f"K1 {'PASS' if k1 else 'FAIL'}")
print("CONTROLS", "PASS" if (n1 == 5 and k1) else "FAIL (verdict void)")
