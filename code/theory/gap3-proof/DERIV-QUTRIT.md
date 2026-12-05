# DERIV-QUTRIT: the stray-slice question at a qutrit cut (3 x d), incl. 3 x 3 and the qutrit side of qubit x qutrit

Derivation reviewer, 2026-12-05. Author line for any later write-up: Moki & Julio (AI-assisted).
Builds on PROOF-GAP3-v2.md ([V2]), NOTE.md ([NOTE]), REFEREE-GAP3-1.md, REPORT-C3FIN.md, WHERE-ELSE.md (C3FIN lead 2).
Labels: PROVED, PROVED (classical input, NOT OPENED), HEURISTIC, OPEN. Compute: one tiny mod-p identity check (Sec. 2);
the decisive test of Sec. 7 was NOT run.

## In plain words
At a qubit cut the data are one quartic, and a rival split must hide a one-parameter family of flat slices in it. The
slices beside the true ones (T) and the twin's are isolated points (2d(d-1) of them), and isolated points cannot conspire.
At a qutrit cut two things change. First, the purity of a qutrit is NOT the determinant: it is the second symmetric
function e2 of the 3 x 3 matrix N, again a quartic; the determinant (a cubic in N, degree 6 in the state) only enters if
third moments Tr rho^3 are measured. Second, a split's slices now come in a two-parameter family (one for each qutrit
state), and a dimension count shows that at the 3 x 3 cut (and on the qutrit side of qubit x qutrit) the flat slices in
the purity quartic form a family of dimension at least 3. So the strays are NOT isolated: the "strays can't move"
argument breaks at qutrit cuts. That does not mean twin-only fails; it means this route cannot prove it. With
third-moment data the 3 x 3 cut is closed by a classical theorem (Frobenius on determinant-preserving maps): only T
and the twin fit. The one sealable number: the stray family at a generic true slice of the 3 x 3 cut is smooth of
dimension exactly 3.

**Magic-trick line.** For two qutrits the purity fingerprint hides a whole 3-dimensional cloud of flat slices around
every true one, yet adding one more moment collapses everything back to "you or your twin".
**Ceiling line.** A theorem for 3 x 3 cuts with second+third moments (done here, modulo a classical citation to open);
for purity-only data, a precise statement of why the slice route fails and what a proof must use instead.

## 1. Setting (PROVED; same algebra as [NOTE] Sec. 1)
Cut S with dim S = 3, rest of dim d, N = 3d. For v in F, conj(v) = W v, rho_S = M(v) M(v)^dag with M the 3 x d reshaping,
M(v)^dag = M(Wv)^T on F. Put N(u) = M(u) M(Wu)^T (3 x 3, entries quadratic forms in u in C^{3d}).
Moments: p1 = tr N = u^T W u (split-independent: conj(V') V'^T = 1 for unitary V'), and
  Tr rho^2 = p1^2 - 2 e2(N),   Tr rho^3 = p1^3 - 3 p1 e2(N) + 3 det N.
So:
- **purity data** at a qutrit cut = the quartic E2(u) := e2(N(u)) = sum over 2 x 2 minors mu of mu(M(u)) mu(M(Wu))
  (Cauchy-Binet on each principal 2 x 2 minor of N). PROVED.
- **third-moment data** add E3(u) := det N(u), cubic in the entries of N, degree 6 in u; by Cauchy-Binet
  E3 = sum over 3 x 3 minors nu of nu(M(u)) nu(M(Wu)); for d = 3, E3 = det M(u) det M(Wu). PROVED.
(For a qubit cut e2 = det, which is why [V2] could work with det N; at a qutrit they separate.) The lead's framing
"E = det N (cubic)" is therefore the third-moment datum, not the purity datum. A rival split t' = [V'] fits iff
E2^{t'} = E2^T (and E3^{t'} = E3^T if third moments are data), exactly as in [NOTE] Sec. 1.

Pieces. T-pieces are Pi_alpha = alpha (x) C^d, alpha in P^2: a **two**-parameter family of d-planes (the T-surface);
twin pieces W^-1 Pi_alpha (twin surface). On Pi_alpha, M(u) = alpha w^T has rank 1, so every 2 x 2 minor of M(u)
vanishes, hence E2 = E3 = 0 there. A fitting t' has its own pieces V'(alpha (x) C^d) inside {E2 = 0}: an irreducible
surface (image of P^2) in the Fano scheme F := {d-planes L in C^{3d} : E2|_L = 0} subset Gr(d, 3d). PROVED.
So the qutrit analogue of "the C1 4-planes" is F itself, and the question is whether F contains any 2-dimensional
family besides the T- and twin surfaces.

## 2. Qutrit side of a qubit x qutrit world (PROVED)
For u in C^6 = C^2 (x) C^3, the qutrit reshaping is M(u)^T. Then N_t = M(u)^T M(Wu) (3 x 3) and N_q = M(u) M(Wu)^T
(2 x 2) have the same nonzero spectrum (with A = M(u), B = M(Wu): N_t = A^T B and B A^T = N_q^T share their nonzero
eigenvalues), so
  e2(N_t) = det(N_q) = E_qubit,   det N_t == 0.
Tiny check (mod 32003, random symmetric 6 x 6 W, 20 random u): 20/20 (scratch script, not a result file).
So the qutrit side carries **no new data**: same quartic X = {E = 0} in P^5. Its pieces are the planes C^2 (x) beta
(lines in P^5), a P^2-family. The Fano scheme of lines on ANY quartic hypersurface of P^5 has every component of
dimension >= 2*5 - 3 - 4 = 3 (Gr(2,6) has dim 8; lines on a quartic: 5 conditions). It is nonempty (T-lines), so the
qutrit-side stray lines form a family of dimension >= 3 -- positive-dimensional. PROVED.
Consequence: in a qubit x qutrit world the split is decided at the qubit side (finite strays, 12 = 2d(d-1) at d = 3,
C3FIN P2), not at the qutrit side; the qutrit side neither helps nor hurts. No break of twin-only follows.

## 3. The 3 x 3 cut, purity data: strays are positive-dimensional (PROVED)
X = {E2 = 0} subset P^8 is a quartic 7-fold; pieces are P^2's (3-planes in C^9). F subset Gr(3,9) is the zero scheme of
a section of Sym^4(S^*) (rank h^0(O_{P^2}(4)) = 15) on the smooth 18-dimensional Gr(3,9). By Krull's height theorem every
irreducible component of F has dimension >= 18 - 15 = 3. The component through any T-piece therefore has dimension >= 3,
while T-surface u twin surface is 2-dimensional. Hence: **F contains planes that are neither T- nor twin pieces, in a
family of dimension >= 3 through every T-piece.** PROVED (no genericity needed; holds for every W).
General 3 x d: expected dim F = dim Gr(d, 3d) - C(d+3, 4) = 2d^2 - C(d+3,4): d = 2: 8 - 5 = 3 (Sec. 2); d = 3: 18 - 15 = 3;
d = 4: 32 - 35 = -3; d = 5: 50 - 70 = -20. So the lower bound bites exactly at d = 2, 3. PROVED (arithmetic).
Compare the qubit cuts: dim Gr(d, 2d) - C(d+3, 4) = 4-5, 9-15, 16-35 for d = 2, 3, 4 -- always negative, which is why
only the special structure (T, twin, 2d(d-1) strays) survives there.

What this means for twin-only (HEURISTIC): a rival needs E2^{t'} = E2^T as polynomials, far stronger than "its pieces lie
in F". A >= 3-dimensional F can contain other surfaces, so the [V2] route ("every surface/curve in F is T or twin")
cannot close the 3 x 3 cut; twin-only there is neither proved nor refuted by this note. OPEN.

## 4. The 3 x 3 cut with third-moment data: twin-only (PROVED, classical input NOT OPENED)
If Tr rho^3 is data, E3^{t'} = E3^T, i.e. for d = 3:
  det M(V'^dag u) * det M(V'^T W u) = det M(u) * det M(Wu)   for all u in C^9.
The generic 3 x 3 determinant is irreducible, and stays irreducible after an invertible linear substitution. C[u] is a
UFD, so up to scalars either (a) det M(V'^dag u) = c det M(u), or (b) det M(V'^dag u) = c det M(Wu).
Classical input (Frobenius 1897, linear determinant preservers; NOT OPENED here, standard): a linear map on M_3(C)
with det T(X) = c det X (c != 0) is X -> A X B or X -> A X^T B. So in (a) V'^dag = A (x) B^T up to the swap of the two
qutrits: the same split T (local unitaries; V' unitary forces A, B to be scalar multiples of unitaries). In (b)
V'^dag W^-1 is of that form, so V'^dag = (A (x) B^T) W (up to swap), and the pieces of t' are
V'(alpha (x) C^3) = W^-1(alpha' (x) C^3): the twin. Hence **with second and third moments, a 3 x 3 split is fixed up
to its twin (and the label swap)**. PROVED given the classical theorem; to be opened before any claim leaves the lab.
Remark (UNTESTED link): the same two lines at d = 2 (det of a 2 x 2 matrix is a nondegenerate quadric whose linear
preservers are again X -> A X B, A X^T B) give twin-only at two qubits from purity alone, matching the MIRROR two-qubit
result; whether MIRROR's proof is this one was not checked.
Remark (OPEN): for 3 x d with d > 3, E3 = sum of products of 3 x 3 minors is not a product; the UFD step is lost.

## 5. The C1 analogue at a qutrit cut (PROVED structure; count OPEN)
The qubit C1 stratum (constant left kernel gamma of N|_L) becomes, for the strata that contain the T-pieces, a constant
**2-dimensional** left kernel Gamma subset C^3 (N|_L = alpha r^T with alpha constant, Gamma = alpha^perp); then E2 and E3
vanish on L. With Gamma^T alpha = 0, Gamma^T (b1, b2) = 1_2 and u = alpha (x) w0 + b1 (x) w1 + b2 (x) w2, the condition is
that L be totally isotropic for the **six** quadrics F_{i,eps} = w_i^T (P_eps w0 + Q_{eps,1} w1 + Q_{eps,2} w2)
(i = 1, 2; eps = 1, 2, 3), P_eps = (e_eps^T (x) 1) W (alpha (x) 1), Q_{eps,i} = (e_eps^T (x) 1) W (b_i (x) 1); Pi_alpha
= {w1 = w2 = 0} is one such plane. PROVED (direct substitution, as [NOTE] Sec. 3).
Polarising at k in K = L cap Pi_alpha: (w1, w2)(L) is orthogonal (blockwise) to U = P_1 K + P_2 K + P_3 K, giving only
d - kappa <= 2(d - dim U): much weaker than the qubit rigidity "K is T-invariant". So Lemma C1+ has no direct analogue
and no intersection-number count of strays is derived here. OPEN. (But F is not exhausted by this stratum: e2 = 0
does not force rank <= 1, so Sec. 3's bound is the operative statement at d = 2, 3.)

## 6. Status table
| statement | label |
|---|---|
| qutrit purity datum is E2 = e2(N), quartic; det N is the third-moment datum, sextic in u | PROVED |
| qubit x qutrit: qutrit side has the same quartic; stray lines >= 3-dimensional; split decided at qubit side | PROVED |
| 3 x 3, purity only: stray planes form a >= 3-dim family through every T-piece | PROVED |
| 3 x 3, purity + Tr rho^3: only T and twin fit | PROVED (Frobenius, NOT OPENED) |
| 3 x 3, purity only: twin-only | OPEN |
| 3 x d, d >= 4: expected dim of F negative; count of strays | HEURISTIC / OPEN |
| stray family at a generic T-piece of 3 x 3 is smooth of dim exactly 3 | HEURISTIC -> sealable below |

## 7. ONE sealable prediction (for the lead to seal; NOT run here)

**Prediction Q3.** At the 3 x 3 cut with purity data, the stray set is **positive-dimensional**, and precisely: the
Fano scheme F of 3-planes in {E2 = 0} subset C^9 has Zariski tangent space of dimension **exactly 3** at a generic
T-piece Pi_alpha (equivalently the 15 x 18 first-order system below has rank 15). With Sec. 3 (local dim >= 3) this
makes F smooth of dimension exactly 3 there, i.e. each true slice sits in a 3-dimensional family whose generic member is
neither a T- nor a twin piece.

**Decisive exact test (system, chart, prime).**
- W: 9 x 9 random symmetric mod p, generated exactly as referee/count2d.py does (random.Random(seed), i <= j loop,
  randrange(p)), n = 9; seeds 1, 2, 3. u indexed u_{3i + k} (i = qutrit S value = row of M, k = rest value).
- alpha: random in F_p^3 from random.Random(seed + 1000), alpha_0 != 0.
- Chart: L_phi = {alpha (x) w + phi(w) : w in C^3} with phi in Hom(C^3, C^9 / Pi_alpha), coordinates a 3 x 6 matrix
  (complement spanned by e_j (x) e_k for j in {1, 2} after a basis change making alpha = e_0, or equivalently the
  complement of Pi_alpha given by the two basis vectors of C^3 not used to normalise alpha).
- Tangent system: q_phi(w) = d/dt E2(alpha (x) w + t phi(w)) at t = 0, a quartic form in w (15 coefficients),
  linear in phi (18 unknowns). Compute rank over F_p, p1 = 32003; recompute at p2 = 1073741789 only for a seed with
  rank < 15 at p1 (rank mod p <= rank over Q, so rank 15 mod p certifies rank 15 over Q-bar for that integral W).
- Built-in check: the 2 directions phi(w) = alpha' (x) w (moving along the T-surface) must lie in the kernel.
- Predicted: rank 15, kernel dimension 3, for 3/3 seeds.

**Controls.**
- K (calibration, known answer): the same code on the qubit 2 x 4 cut (8 x 8 W, pieces alpha (x) C^4, 35 quartic
  coefficients, 16 unknowns) must give kernel 1 (rank 15), as [V2] Sec. 4 "(ii)" / probe/gap3 reduced_T already
  recorded (if the lead wants a second calibration: 2 x 3, 6 x 6 W, expected kernel 1 / rank 8 -- NOT previously
  recorded, so unscored).
- **N1 (null with teeth):** a planted local W = W_A (x) W_B (W_A, W_B random symmetric 3 x 3) at the 3 x 3 cut. Then
  M(Wu) = W_A M(u) W_B^T has rank 1 on Pi_alpha, both minor factors of E2 vanish there, E2 vanishes to order 2 along
  Pi_alpha, and the tangent system is identically zero: kernel must be **18**, not 3 (PROVED in this note). An instrument
  that reports 3 here, or anything but 18, is broken.

**What counts as failure.** Any seed with rank < 15 at both primes (kernel >= 4): Q3 FAILED (then F may be singular or
bigger than 3-dimensional at T-pieces; the positive-dimensionality of Sec. 3 still stands, as it is proved). A kernel
< 3 or missing T-directions, or N1 != 18, or K != 1: instrument void, no verdict.
What it would NOT decide: twin-only at the 3 x 3 cut with purity-only data (Sec. 3, OPEN either way).
