"""Assemble theory/gap3-proof/results_c3fin.json (schema of theory/verdict_c3fin.py) from the progress files.

P1 rows: Check A / Ar from sing/c3finA2_<A|Ar>_6001_<cut>_0_0_28.prog (AMEND3) (or chart-range pieces covering 0..27);
B(a), B(b) from sing/c3finZ_W_6001_<cut>_0.prog (AMEND1 definitions). P2 / N1 from out_c3fin_P2.json / out_c3fin_N1.json.
K1 from sing/c3finA2K1K1A2_A_4242_0_0_*.prog (defect > 0 in some chart; AMEND2/3) and sing/c3finZK1_W_4242_0_0.prog (Zset positive-dim).
A row is completed only if all 28 charts reported COKER (A) or all 8 charts reported ZCHART + DONE (Z).
"""
_REPO = __import__("os").path.normpath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../..")).replace("\\", "/")  # repository root (inserted by scrub.py)
import json, glob, itertools, os
H = _REPO + "/theory/gap3-proof/"
S = H + "sing/"
CH = ["_".join(map(str, c)) for c in itertools.combinations(range(8), 2)]


def a_rows(check, seed, cut, pi, tagx=""):
    """AMEND3 instrument (c3fin_A2.py): NORM <chart> n <n> defect <d> ...; POSDIM charts are not counted as done."""
    cok = {}
    for f in glob.glob(S + f"c3finA2{tagx}_{check}_{seed}_{cut}_{pi}_*.prog"):
        for l in open(f):
            w = l.split()
            if w and w[0] == "NORM":
                cok[w[1]] = int(w[5])
    return cok


def z_row(seed, cut, pi, tagx=""):
    f = S + f"c3finZ{tagx}_W_{seed}_{cut}_{pi}.prog"
    if not os.path.exists(f):
        return None
    zc, r2, eu, done = {}, {}, {}, False
    for l in open(f):
        w = l.split()
        if not w:
            continue
        if w[0] == "ZCHART":
            zc[int(w[1])] = dict(dim=int(w[3]), one=w[7] == "1")
        elif w[0] == "RANK2":
            r2[int(w[1])] = w[3] == "1"
        elif w[0] == "EUNITALL":
            eu[int(w[1])] = w[3] == "1"
        elif w[0] == "DONE":
            done = True
    comp = done and len(zc) == 8
    finite = comp and all(v["dim"] <= 0 for v in zc.values())
    nonempty = [c for c, v in zc.items() if not v["one"]]
    bb = finite and all(r2.get(c, False) and eu.get(c, False) for c in nonempty)
    return dict(completed=comp, Ba_empty=finite, Bb_empty=bb, charts=zc)


def main():
    P1, detail = [], {}
    for cut in (0, 1, 2):
        for check in ("A", "Ar"):
            cok = a_rows(check, 6001, cut, 0)
            comp = all(c in cok for c in CH)
            P1.append(dict(cut=cut, check=check, completed=comp, empty=comp and all(v == 0 for v in cok.values())))
            detail[f"{check}_{cut}"] = dict(charts_done=len(cok), nonzero={k: v for k, v in cok.items() if v != 0})
        z = z_row(6001, cut, 0)
        for check, key in (("Ba", "Ba_empty"), ("Bb", "Bb_empty")):
            P1.append(dict(cut=cut, check=check, completed=bool(z and z["completed"]), empty=bool(z and z[key])))
        detail[f"Z_{cut}"] = z
    P2r = json.load(open(H + "out_c3fin_P2.json"))["results"]
    P2 = []
    for sd in sorted({r["seed"] for r in P2r}):
        rs = {r["p"]: r["n_C1"] for r in P2r if r["seed"] == sd}
        ps = sorted(rs)
        P2.append(dict(seed=sd, count_p1=rs[ps[0]], count_p2=rs[ps[1]]))
    N1 = [dict(seed=r["seed"], count=r["n_C1"]) for r in json.load(open(H + "out_c3fin_N1.json"))["results"]]
    ka = a_rows("A", 4242, 0, 0, "K1K1A2")
    kz = z_row(4242, 0, 0, "K1")
    ka_nonempty = any(v != 0 for v in ka.values())
    kz_nonempty = bool(kz and kz["completed"] and not kz["Ba_empty"])
    K1 = dict(completed=bool(ka) and bool(kz and kz["completed"]), empty=not (ka_nonempty and kz_nonempty))
    out = dict(P1=P1, P2=P2, N1=N1, K1=K1,
               detail=dict(P1=detail, K1A_coker=ka, K1B_Z=kz, amendments="AMEND1 1abc8ee3cb, AMEND2, AMEND3 (gap3-proof/)"))
    json.dump(out, open(H + "results_c3fin.json", "w"), indent=1)
    print(json.dumps(dict(P1=P1, P2=P2, N1=N1, K1=K1), indent=0))


if __name__ == "__main__":
    main()
