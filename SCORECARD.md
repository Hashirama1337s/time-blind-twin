# Scorecard

## In plain words
Every sealed test this paper relies on, as recorded in the lab's append-only seal ledger: the prediction file was
hashed before the run, and the verdict is the scored outcome. FAILED rows are results, not deletions; two of them
shaped the paper (Section 6). Rows were written by the ledger tool (`lab.py scorecard`, one run per seal tag),
merged here in time order; only absolute lab folder names were shortened to repository-relative ones. The ledger
warnings are kept and are explained in PAPER.md Section 9 (Record notes); the ledger rows are in LEDGER-EXCERPT.md.

| Test | Verdict | Measured | Sealed |
|---|---|---|---|
| SNAP: bar-snap.md, verdict_snap.py<br>⚠ instrument: pinned instrument missing: probe/snap/snap_search.py (+1 more) | 🔴 FAILED | P1 HOLDS 50/50 (exact); C1 C2 N1 C3 PASS; P2a HOLDS 20/20 (consistent with topol | 2026-12-04 `6f1bfb264d` |
| MIRROR: bar-mirror.md, verdict_mirror.py<br>↳ amended: operational definitions for BAR-MIRROR, before main-run data `682cea2eee` | 🟢 HOLD | M1-M6 all HOLD (20/20 per system x5; M4 20/20 x2; M5 m=12 10/10, m=15 10/10 exac | 2026-12-04 `0480214231` |
| GAP3: bar-gap3.md, verdict_gap3.py<br>↳ amended: AMEND1: G1 structured method (full Groebner infeasible), ope `914ddeb60b` | 🔴 FAILED | G1 FAILED 0/5 (24+24 isolated extra 4-planes per cut in data quartic; not splits | 2026-12-04 `02eaf74b49` |
| C3FIN: bar-c3fin.md, verdict_c3fin.py<br>↳ amended: bar-c3fin-amend1.md `1abc8ee3cb`<br>↳ amended: bar-c3fin-amend2.md `c19a7a1c51`<br>↳ amended: bar-c3fin-amend3.md `51e647eaba`<br>⚠ instrument: pinned instrument CHANGED since 2026-12-05T07:04:26+00:00: theory/gap3-proof/scripts (+1 more) | 🟢 HOLD | P1 12/12 checks empty (A, Ar, Ba, Bb x cuts 0-2, world 6001); P2 count 12 in 5/5 | 2026-12-05 `e65ab9a2c4` |
| COUNT56: bar-count56.md, verdict_count56.py<br>⚠ instrument: STALE: results_count56.json names instrument hash(es) 73ce3087cd25d86068a0... but none is a pinned i | 🟢 HOLD | P1 d=5 count 40 reduced 3/3; P2 d=6 count 60 reduced 3/3; K1 12, 24; N1 planted  | 2026-12-05 `eecb132a19` |

3 HOLD · 2 FAILED · 0 VOID · 0 open.
