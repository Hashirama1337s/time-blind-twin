# BAR-GAP3 AMENDMENT 1 (amends seal 02eaf74b49; written and sealed BEFORE any bar-seed data)

## In plain words
Before touching the bar's worlds, the lead reviewer built and tested the instruments on a non-bar world (seed 999). Two
things happened. (1) The brute-force algebra (find every 4-dimensional linear space inside the data quartic, chart by
chart) is too heavy at three qubits, so G1 needs a structured method; this file fixes that method. (2) The structured
method found, on the test world, 24 + 24 isolated extra 4-planes per cut inside the complexified data quartic that are
neither pieces of T nor of its twin. So G1, read as written ("exactly the families from T and theta(T), and no
others"), is expected to FAIL. The prediction is NOT changed; this file only fixes operational definitions and
discloses what was seen on the non-bar world. Isolated planes cannot be pieces of a split (a split's pieces come in a
one-parameter family), so this does not by itself give a third split.

## A. Disclosures (dev world seed 999 only; no bar seed 6001-6005, 6101-6105, 6201-6203 touched)
- Full Groebner over G(4,8) (probe/gap3/g1_fano.py) at 2x2x2, seed 999, cut 0: the main chart alone ran > 7 min and
  reached 3.3 GB without finishing (Singular 4.4.1); msolve 0.10.1 segfaulted at a 7 GB cap. Infeasible for 70 charts
  x 3 cuts x 5 worlds x 2 primes.
- Structure (theory/gap3-proof/NOTE.md, Lemma C1): a 4-plane L in {E_S = 0} has N|_L = c r^T (UFD) with deg c in
  {0, 1, 2}. deg c = 0 (case C1) means L is a common isotropic 4-plane of two quadrics containing a T-piece; their
  classification yields extra planes from the zero-dimensional system r^T(sP_0 - tP_1) = 0, r^T(sQ_0 - tQ_1)r = 0.
  Seed 999, both primes, all 3 cuts: 24 such planes (case C1) and 24 more (case C2 = C1 for W^-1), all simple points,
  E_S vanishes on them (exact), none is a T-piece or a twin piece (exact). One per cut Krawczyk-certified over C.
- At two qubits the same system has 4 solutions per cut and they ARE twin pieces (float check), consistent with T2-A.
- Instruments were also run on seed 999 for K1, K3, G2, G3 (debugging only).

## B. Operational definitions (scored fields of results_gap3.json)
- **G1** (2x2x2, seeds 6001-6005) runs probe/gap3/g1_witness.py. Per world: `families` = 2 + n_C1, where n_C1 = number
  of distinct extra 4-planes of case C1 found in cut 0 at the first prime (a lower bound on the number of components of
  the Fano scheme of 4-planes; each isolated extra plane is its own component). `only_T_and_twin` = False if any cut
  at either prime exhibits an extra 4-plane that passes the exact checks (E_S = 0 on it; not a T or twin piece);
  True otherwise (with the caveat, stated in the report, that strata deg c = 1 and degenerate gamma are not searched,
  so True would not be a proof).
- **K1** (2x2, seeds 6201-6203) runs g1_fano.py K1: full cover by all 6 standard charts of G(2,4) after a random
  coordinate change; `only_T_and_twin` = every chart gives std(I + P) = 1 or sat(sat(I + P, K_T), K_Q) = 1.
- **K3** (2x2x2, seeds 6001-6005) runs g1_fano.py K3: complex-coefficient data complexify to E(u, y) =
  det(M_S(u) M_S(y)^T) with y free; we find all 4-planes L with E(L, C^8) = 0 (full 70-chart cover, all 3 cuts, both
  primes). `only_T` = every chart gives std(I + P) = 1 or sat(I + P, K_T) = 1, and the twin-piece control point is
  NOT in the zero set.
- **G2**: 60 real coefficient vectors from default_rng([seed, 2, 7]) (integers in [-9, 9]^8, zero redrawn); rows =
  derivatives of unnormalised purities of {0},{1},{2},{0,1},{0,2},{1,2}; `rank` = max of the two mod-p ranks (each a
  lower bound for the rational rank, which is <= 54).
- **G3 / K2** (2x3, seeds 6101-6105): readings must be well conditioned (integer R_k give condition ~1e10 and LM
  cannot converge): v_k = B c_k, c_k = L^-T x_k rounded to rationals (denominator 2^220), B^dag B = L L^T (exact real
  Gram matrix), x_k ~ N(0,1)^6 from default_rng([seed, 3, 31]); every v_k lies exactly in F. NSTART = 20000 (G3) and 5000 (K2) Haar starts
  per world (default_rng([seed, 3, 33])), LM, converged if max|r| < 1e-12; classes by Gamma(V) = sum_a vec(P_a)vec(P_a)^dag,
  merge tol 1e-6. Continuation: not available at 2x3 (multistart only). G3 (m = 30): each class Krawczyk-certified
  (256 bits, 24 of 30 equations, other 6 must contain 0 on the box); `n_classes` = certified classes passing all 30;
  `twin_found` = a certified class within 1e-6 of Gamma(W^dag). K2 (m = 20, the first 20 of the same readings):
  `n_classes` = number of distinct converged classes (a continuum cannot be Krawczyk-certified).
- Descriptive, unscored: reducedness of the T and twin families (chart-free tangent rank), mixed-label intersection
  dimensions dim(A_rest(i) cap W^-1 A_j W), and Krawczyk certificates of extra planes over C.

## C. Compute notes
Singular 4.4.1 / msolve run inside WSL Ubuntu under `ulimit -v 6000000` (memcap cannot see WSL memory); all Python
under memcap. At most 2 heavy jobs.
