"""GAP3: assemble probe/gap3/results_gap3.json from the instrument outputs, per AMEND1 (914ddeb60b) definitions.
In plain words: reads the raw outputs and writes the one file the sealed verdict script scores. No judgement here."""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import json
H = _REPO + "/probe/gap3/"
ld = lambda f: json.load(open(H + f))

K1 = [dict(seed=r["seed"], only_T_and_twin=all(c.get("failed", 1) == 0 and c.get("charts") == c.get("empty", 0) + c.get("passed", 0)
                                                 for pr in r["primes"].values() for c in pr["cuts"].values()))
      for r in ld("out_K1.json")["results"]]
K3 = [dict(seed=r["seed"], only_T=all(c.get("failed", 1) == 0 and c.get("charts") == c.get("empty", 0) + c.get("passed", 0)
                                       and c["ctrl"].get("Qpiece") == "NONZERO" and c["ctrl"].get("Tpiece") == "ZERO"
                                       for pr in r["primes"].values() for c in pr["cuts"].values()))
      for r in ld("out_K3.json")["results"]]
g1 = ld("out_G1.json")
p1 = str(g1["primes"][0])
G1 = []
for r in g1["results"]:
    extra_any = any(c["done"] and (c["n_C1"] > 0 or c["n_C2"] > 0) and c["all_excl"] and c["all_E0"]
                    for pr in r["primes"].values() for c in pr["cuts"].values())
    complete = all(c["done"] for pr in r["primes"].values() for c in pr["cuts"].values())
    G1.append(dict(seed=r["seed"], families=2 + max(0, r["primes"][p1]["cuts"]["0"]["n_C1"]),
                   only_T_and_twin=(complete and not extra_any)))
G2 = [dict(seed=r["seed"], rank=r["rank"]) for r in ld("out_G2.json")["results"]]
G3 = [dict(seed=r["seed"], n_classes=r["n_classes"], twin_found=r["twin_found"]) for r in ld("out_G3.json")["results"]]
K2 = [dict(seed=r["seed"], n_classes=r["n_classes"]) for r in ld("out_K2.json")["results"]]
out = dict(G1=G1, G2=G2, G3=G3, K1=K1, K2=K2, K3=K3)
json.dump(out, open(H + "results_gap3.json", "w"), indent=1)
print(json.dumps(out, indent=1))
