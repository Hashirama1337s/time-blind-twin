# REPORT-GAP3 (seal 02eaf74b49, AMEND1 914ddeb60b), settled FAILED (G1) 2026-12-04
(Saved by the lead from the reviewer's final message; lead re-ran verdict_gap3.py and got the same output.)

## In plain words
Is the time-reversed twin the only impostor split at three qubits and at qubit x qutrit? At 2x3 a 20000-start global search
over 5 worlds found exactly two certified splits each, T and its twin (completeness empirical). At three qubits no nearby
impostor exists (rank 54, 5/5). The referee's algebraic route FAILED as sealed: each cut's data quartic holds 24 + 24 extra
isolated flat 4-slices (exact, both primes, all worlds and cuts; one per cut certified over C). Isolated slices cannot be
pieces of a split, so this is not a third split; it means that route cannot close three qubits by itself. AMEND1 disclosed
the expected G1 failure from a non-bar dev world before any bar seed was touched; no threshold changed.

## Verdict (verbatim)
G1 FAILED (0/5); G2 HOLDS (5/5); G3 HOLDS (5/5); K1 PASS; K2 PASS; K3 PASS; CONTROLS PASS.

## Proof state (theory/gap3-proof/NOTE.md)
PROVED: data-quartic identity E_S(u) = det(M_S(u) M_S(Wu)^T); three-case split (deg c = 0, 1, 2); Prop E (extra planes from
r^T(sP0 - tP1) = 0, r^T(sQ0 - tQ1)r = 0); Lemma C1 at regular gamma (normal form F1 = sum x_j y_j, F0 = sum(t_j x_j y_j +
d_j y_j^2); isotropic 4-planes L_J with d_j = 0 on J); conditional theorem: if the 1-dim part of each cut's slice set is the
T and twin families, then twin-only (uses mixed-label dims = 1 and SNAP Lemma 3).
GAPS: GAP-DEG (non-regular gamma), GAP-C3 (degree (1,1) case; null 2-planes appear positive-dimensional, 807+ found).
Descriptive: T and twin families reduced (tangent dim 1); POST HOC 18 extra planes have deformation kernel 16 (isolated).

## Disclosures
Structured G1 method (brute-force Groebner infeasible: >7 min, 3.3 GB per chart; msolve segfault at 7 GB); well-conditioned
rational real readings at 2x3 (integer readings cond ~1e10); WSL Singular/msolve under ulimit -v 6 GB; scripts pinned before
main run (gap3lib 66f13b2f, g1_fano 236148b5, g1_witness 393d1582, g2_rank b68e18e9, g3_search d16c6cc4, assemble 28b9ac2a).

## Timings
K1 ~40 s; K3 ~1 min; K2 ~1.7 min/world; G2 7 s; G1 ~30 s/world; G3 ~10.5 min/world (43-227 of 20000 starts converged).

## Oddities (UNTESTED)
1. Extra-plane count is always 24 (6 worlds incl. dev, 3 cuts, both cases, both primes; 4 at two qubits, all twin pieces).
2. Null 2-planes not finite (807+ distinct on seed 999) - blocks the obvious GAP-C3 route.
3. Lemma C1 likely classical (isotropic subspaces of quadric pencils, Segre symbol [2,2,2,2]); literature unchecked.
4. Extra slices complex, isolated, no visible symmetry.
Files: probe/gap3/ (gap3lib.py, g1_*.py, g2_rank.py, g3_search.py, assemble.py, out_*.json, results_gap3.json, dev/).
