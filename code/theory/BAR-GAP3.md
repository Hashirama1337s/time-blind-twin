# BAR-GAP3: is the time-reversed twin the ONLY extra split at three qubits and at qubit x qutrit? (sealed 2026-12-04)

## In plain words
At two qubits we proved real-coefficient snapshot data fix a world's split exactly up to its time-reversed twin (PROOF-MIRROR
T2-A, referee CORRECT WITH FIXES). At three qubits and at 2x3 this is open (GAP-T2). The referee's route: a split t is fixed by
which vectors it calls "product across a cut"; real data determine, for each cut, a quartic on the real form F whose
complexification's zero set must contain the product cone of t. We predict the only splits compatible with the data are t and
its twin theta(t). This can fail by exhibiting a third split.

## Objects (fixed)
- Worlds: random admissible (H, psi), Gaussian-integer entries in [-9, 9]; seeds 6001-6005 for 2x2x2, 6101-6105 for 2x3.
- Data: for each bipartition cut S|S^c of the split, the purity Q_S(v) = Tr rho_S(v)^2 for all v in F = {R(H)psi : R real}
  (equivalently the quartic form Q_S restricted to F, complexified).
- Candidate splits: all TPSs t' (up to local unitaries and site permutations) with Q_S(t', v) = Q_S(T, v) for all v in F and all S.

## Predictions (scored)
- G1 (three qubits, algebraic). For each world 6001-6005: an exact (mod p, two primes > 2^30) computation of the maximal
  linear subspaces of the complexified data quartics of the dimension of a product cone's linear pieces (a (x) C^4 type, per cut)
  finds exactly the families coming from T and theta(T), and no others. FAILED if any world shows another family.
- G2 (three qubits, local). Exact rank of the real-data Jacobian (single-site + bipartition purities, 60 generic real R) at T
  equals D = 54 in 5/5 worlds. FAILED otherwise. (Corroborates PROOF-MIRROR T2-D on fresh seeds.)
- G3 (2x3, global). For each world 6101-6105: a global search of the stated effort (>= 5,000 starts, continuation where
  available, Krawczyk certification of every root) with m = 30 real readings (single-site purities) finds exactly 2 classes,
  T and theta(T). FAILED if a third certified class appears or theta(T) is missing. Completeness empirical: say so.

## Controls and nulls
- K1: the same G1 computation at two qubits (world seeds 6201-6203) returns exactly T and theta(T) families (proved case).
- K2: G3 search with m = 20 (< D = 24) finds a continuum (>= 50 classes) in 5/5.
- K3 (null with teeth): G1 with data from complex-coefficient R (Gaussian-integer coefficients) returns only T's family (twin
  broken) in 5/5. Changes the answer because complex data carry the orientation of i.

## Seal fields
formula_ref: BAR-GAP3.md:12-14
calibrated_on: none - first bar on this question; thresholds are exact integers / class counts
depends_on: 0480214231
null_not_symmetry: K3 replaces real by complex coefficients, which breaks the antiunitary link (not a relabel)
target_form: integers: family counts (2), rank 54, class counts (2)
parameters: systems 2x2x2 and 2x3; m = 20, 30 (2x3); primes two > 2^30
instruments: none - lead reviewer writes the probe/gap3 scripts; pinned before the main run
tolerances: Krawczyk radius <= 1e-20; exact ranks mod p
ceiling: proof of twin-only at three qubits (closes GAP-T2 there) or a certified third split (a new obstruction)
toy_model: K1 (two qubits, proved case)

Baseline (dumb): naive dimension count says generic finitely many solutions at m >= D; a third split is not excluded by counting.

## Verdict
Scored by theory/verdict_gap3.py on probe/gap3/results_gap3.json. No re-scoring.
