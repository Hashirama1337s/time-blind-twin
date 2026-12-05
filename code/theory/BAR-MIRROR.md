# BAR-MIRROR: the time-reversed twin of a quantum world's parts (sealed 2026-12-04)

## In plain words
Blind reviewer B (probe/reviewerB_snap/REPORT-B.md, DISCLOSED) found that for two qubits, when snapshots are real-coefficient
polynomials of H applied to psi, a second split ("mirror") reproduces every entanglement reading, for any number of readings.
Lead derivation (UNTESTED until this bar): with B = [psi, H psi, ..., H^(N-1) psi], W = conj(B) B^-1 is unitary (B^dag B is real),
W R(H) psi = conj(R(H) psi) for every real polynomial R, and W H W^-1 = conj(H). Complex conjugation in a product basis preserves
every local spectrum, so the split T_W defined through W is a twin that matches all real-R data, for ANY number of parties and
dimensions, and for every local-unitary-invariant measure. For time evolution, W psi(t) = conj(psi(-t)): the twin sees the
entanglement history run backwards. Soulas-Franzmann-Di Biagio (2512.07468, around eq. 18-19) use complex polynomials
(Q+iQ)[X], which break the twin; neither they nor Stoica (2603.07674) mention it (lead grep of both html texts, 2026-12-04).
We predict the twin is general, exact, and the ONLY extra ambiguity, and that one-directional time data removes it.

## Objects (fixed)
- Systems: S1 = 2x2, S2 = 2x2x2, S3 = 2x3, S4 = 3x3, S5 = 2x2x2x2. Random H: Hermitian, Gaussian-integer entries in [-9,9];
  psi Gaussian-integer; real polynomials R_k: integer coefficients in [-9,9], degree <= N-1. Seeds 8001-8020 per system.
- Truth TPS T = standard product basis. Twin T_W: subsystem algebras W^dag A_i W. Readings: full local spectra of every
  single-site and every bipartition reduced state.
- Time data: psi(t) = exp(-iHt) psi at t_k = 0.37 k, k = 1..m (forward); symmetric set +-t_k.

## Predictions (scored)
- M1 (exact twin, general). For S1-S5, 20/20 seeds each: W unitary to 1e-12, and all local spectra of R_k(H)psi (k = 1..30) under
  T and T_W agree to 1e-10. FAILED if any instance disagrees.
- M2 (twin is a different world). For S1-S5, the class of T_W differs from T (distance from local unitaries + subsystem
  permutations >= 1e-3, certified lower bound) in >= 19/20 seeds each. FAILED otherwise.
- M3 (arrow of time). S1-S5, 20/20: local spectra of psi(t) under T_W equal those of psi(-t) under T to 1e-10, for t in
  {0.37 k, k = 1..10}. FAILED if any instance disagrees.
- M4 (forward time removes the twin). S1 and S3: with forward-only time data (m = 12 times), the twin's readings differ from the
  truth's by >= 1e-6 at some t_k in 20/20; with the symmetric set (+-t_k) they agree to 1e-10 in 20/20. FAILED otherwise.
- M5 (the twin is the only extra ghost, two qubits). S1, real-R data, m = 12 and m = 15 readings, seeds 8001-8010: a certified
  global search (continuation sweeps of the m = 8 solution loops + Krawczyk certification, method of probe/reviewerB_snap) finds
  exactly 2 classes (truth + twin) in 10/10 for each m. FAILED if any instance has a third certified class or the twin is missing.
- M6 (time-symmetric worlds have no twin). S1-S5: H and psi with real entries in the product basis -> W is local (in fact
  diagonal +-1 times identity on the Krylov frame; class equal to T) in 20/20. FAILED otherwise.

## Controls and nulls
- C1: complex-coefficient R (Gaussian-integer coefficients): the twin's readings differ from the truth's by >= 1e-6 at some k
  in 20/20 (S1-S5). (Blind reviewer saw the complex case break at m = 10, disclosed.)
- C2 (null with teeth): replace W by conj(B') B^-1 with B' built from a DIFFERENT psi': M1 must fail (>= 1e-3 discrepancy) in
  20/20. This keeps the antiunitary form but breaks the Krylov link, so it is not a relabel.
- C3: M1 at 50-digit precision on 2 seeds per system agrees with float64.

## Seal fields
formula_ref: BAR-MIRROR.md:7-10
calibrated_on: none - thresholds from float/certificate precision; reviewer B's 2-qubit counts are disclosed, not reused (fresh seeds)
depends_on: none - controls internal (C1-C3)
null_not_symmetry: C2 swaps the Krylov frame for another state's frame, keeping the antiunitary form: the answer changes because the link W R(H)psi = conj(R(H)psi) breaks
target_form: equalities to 1e-10; class counts exactly 2 (M5); distinctness >= 1e-3
parameters: systems 2x2, 2x2x2, 2x3, 3x3, 2x2x2x2; m = 12, 15 (M5); time step 0.37 (and t_k up to 3.7)
instruments: none - lead reviewer writes the probe/mirror scripts; pinned before the main run
tolerances: 1e-10 equality vs float64 error ~1e-13 at N <= 16 (3 orders headroom); distinctness 1e-3 vs generic O(1)
ceiling: theorem for all finite systems + exact count at two qubits; time-symmetric worlds are the exception
toy_model: M6 (real H, real psi: no twin, known exactly)

Baseline (dumb): no-twin hypothesis (SFD-style uniqueness with real data) predicts 1 class at m >= 10; reviewer B saw 2.

## Verdict
Scored by theory/verdict_mirror.py on probe/mirror/results_mirror.json (schema in the script). No re-scoring.
