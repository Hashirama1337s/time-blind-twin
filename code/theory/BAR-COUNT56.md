# BAR-COUNT56: does the stray-slice count stay 2d(d-1) at d = 5 and 6? (sealed 2026-12-05)

## In plain words
The proof reviewer derived that a qubit x d cut has exactly 2d(d-1) "stray slices" (4, 12, 24 seen at d = 2, 3, 4; 12 confirmed on
real qubit x qutrit worlds in C3FIN). We predict 40 at d = 5 and 60 at d = 6, as distinct points (no hidden double points). It
fails if any seed gives another number or a non-reduced answer.

## Disclosed before sealing
The where-else reviewer ran referee/count2d.py once at d = 5, seed 1, p = 32003: count 40 with multiplicity (reducedness not checked).
Seed 1 is excluded below.

## Objects (fixed)
- System: exactly theory/gap3-proof/referee/count2d.py (random symmetric 2d x 2d W mod p, seeded by Python random.Random(seed);
  equations r^T P(eps, a) = 0, r^T Q(eps, b) r = 0 in the affine charts there). Count = number of solutions with multiplicity
  (standard monomials of a grevlex Groebner basis, zero-dimensional).
- Reduced: the eliminant of a random linear form L = sum c_i x_i (c_i from random.Random(seed + 1000)) is squarefree of degree
  equal to the count (shape-lemma test), at that prime.
- Seeds: d = 5 seeds 2, 3, 4; d = 6 seeds 1, 2, 3. Primes p1 = 32003 and p2 = 1073741789 (second prime only where the first
  disagrees with the prediction, to rule out bad reduction).
- Instrument: count2d.py logic; the reviewer may port it to Singular (std, vdim, and a squarefree check of the eliminant) if sympy is
  too slow, cross-checking the port at d = 3, 4 (must give 12, 24) before the main run.

## Predictions (scored)
- P1. d = 5: count 40 and reduced, 3/3 seeds. FAILED otherwise (after the second-prime check).
- P2. d = 6: count 60 and reduced, 3/3 seeds. FAILED otherwise. If a d = 6 run cannot finish under the kill condition, P2 is
  FAILED-INCONCLUSIVE.

## Controls
- K1: the same instrument gives 12 at d = 3 and 24 at d = 4 (seeds 7, 8), reduced.
- N1 (null with teeth): a planted degenerate W (W block-diagonal in the eps grading, i.e. blk(0,1) = 0) must NOT give 2d(d-1) at
  d = 4 (count differs or the system is not zero-dimensional).

## Seal fields
formula_ref: BAR-COUNT56.md:5-7
calibrated_on: e65ab9a2c4
depends_on: e65ab9a2c4
null_not_symmetry: N1 plants a degenerate W whose answer changes (count off or positive-dimensional)
target_form: integer counts 40 (d=5), 60 (d=6), reduced, 3/3 seeds each
parameters: d = 5 seeds 2-4; d = 6 seeds 1-3; p = 32003 (+ 1073741789 on disagreement); K1 seeds 7, 8
instruments: theory/gap3-proof/referee/count2d.py (or a Singular port cross-checked at d = 3, 4), pinned by sha256
tolerances: exact
ceiling: the stray-slice count 2d(d-1) for every qubit x d cut (a classical-style intersection number for tensor splits)
toy_model: K1 (d = 3, 4)

## Verdict
Scored by theory/verdict_count56.py on theory/gap3-proof/count56/results_count56.json. No re-scoring.
