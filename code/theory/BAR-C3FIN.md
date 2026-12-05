# BAR-C3FIN: the last finite check for twin-only at three qubits, and the 2d(d-1) count (sealed 2026-12-05)

## In plain words
The proof reviewer (theory/gap3-proof/PROOF-GAP3-v2.md) reduced "time-blind data fix a generic three-qubit split up to its twin"
(Theorem C) to one finite exact computation on one world: the degree-(1,1) locus of each cut contains no curve (Checks A, A^r,
B(a), B(b)). It also derived the stray-slice count 2d(d-1) for a 2 x d cut (4 at 2x2, 24 at 2x2x2 cuts, as seen). We predict
the checks come out empty on world 6001 (all 3 cuts), and that the count is 12 for the qubit cut of qubit x qutrit worlds.
Either can fail: a non-empty check means a curve of impostor slices may exist; a count other than 12 breaks the formula.

## Objects (fixed)
- Checks A, A^r, B(a), B(b) exactly as defined in PROOF-GAP3-v2.md Sec. 9 (curve trichotomy), world seed 6001 (BAR-GAP3
  generator), cuts 0, 1, 2, one prime p > 2^30 plus a second prime for any non-empty answer.
- Count: number of distinct extra case-C1 4-planes (Prop E system, as in probe/gap3/g1_witness.py, adapted to the cut) for the
  qubit|qutrit cut of 2x3 worlds seeds 6101-6105 (BAR-GAP3 generator), two primes.

## Predictions (scored)
- P1 (Theorem C becomes unconditional). On world 6001, for each of the 3 cuts, Checks A, A^r, B(a), B(b) are all EMPTY (exact,
  complete cover of every chart the proof requires). FAILED if any check is non-empty at both primes, or cannot be completed.
- P2 (the count). Extra C1 planes = 12 for 5/5 worlds at both primes. FAILED otherwise.

## Controls and nulls
- N1: the same P2 code on the three-qubit worlds 6001-6005 (cut 0) returns 24 in 5/5 (reproduces GAP3).
- K1: the same P1 check code on a deliberately degenerate control world with a planted curve of degree-(1,1) planes (the reviewer
  constructs it and states how) returns NON-EMPTY. Shows the check can see a curve.

## Seal fields
formula_ref: BAR-C3FIN.md:6-9
calibrated_on: 02eaf74b49
depends_on: 02eaf74b49
null_not_symmetry: K1 is a planted-curve world where the answer is non-empty (different answer); N1 reproduces the known 24
target_form: P1 emptiness (4 checks x 3 cuts); P2 integer 12 (5/5)
parameters: world 6001 cuts 0-2; 2x3 seeds 6101-6105; primes > 2^30
instruments: none - the reviewer writes theory/gap3-proof/scripts (shape-position fast version) and pins them before the main run
tolerances: exact (mod p); second prime for any non-empty answer
ceiling: twin-only at three qubits proved for generic worlds (closes GAP-T2 there); 2d(d-1) confirmed off the 2^n line
toy_model: N1 (three-qubit count 24) and K1 (planted curve)

Baseline (dumb): dimension count says codim 9 makes transversal (1,1) pairs empty, but positive-dimensional degenerate
components (A, A^r, B) are not excluded by counting.

## Verdict
Scored by theory/verdict_c3fin.py on theory/gap3-proof/results_c3fin.json. No re-scoring.
