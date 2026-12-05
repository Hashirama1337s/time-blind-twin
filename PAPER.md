# Time-blind data cannot see past a quantum split's mirror image: the hidden mirror W = conj(B)B^-1 and twin-only at two and three qubits

**Moki & Julio (AI-assisted)** · 2026 · version 1.0 (released 2026-12-05)

---

## In plain words

**The question.** A quantum world is given by an energy operator H and one state psi. Nothing in that pair says how
the world is divided into parts (qubits, particles, subsystems). Soulas, Franzmann and Di Biagio showed that the
division can be recovered from how mixed the parts are in a list of test states built from H and psi. We ask what
happens when the test states are "time-blind": built with real numbers only, so that no reading can tell a film of the
world run forwards from the same film run backwards.

**The analogy.** Hand someone a film reel of a billiard game with no label saying which end is the start. Every
frame is a perfectly good photograph; what the frames alone cannot say is which way to run the film. Time-blind data
are the frames. They can never tell the true parts from the parts of the same world with the film run backwards. For
two qubits, and for almost every three-qubit world (computer-assisted), that is the only thing they miss: they fix the
parts except for this one exchange. Beyond those cases we have not proved that nothing else is missed.

**What we prove.**
- Every such world carries a hidden mirror, an explicit matrix W = conj(B) B^-1 built from nothing but H and psi
  (B is the matrix whose columns are psi, H psi, H^2 psi, ...). Holding the parts up to the mirror gives a second
  division, the *twin*, that passes every time-blind reading of every reduced spectrum. It reads the world's history
  backwards. (That such a mirror-image theory always exists was already noted by earlier authors; what we add is
  the explicit formula from H and psi and the fact that time-blind data can never remove this twin.)
- For two qubits, and (computer-assisted) for almost every three-qubit world, the twin is the *only* impostor:
  time-blind single-qubit purities fix the division up to the twin and nothing else.
- For generic worlds, one extra bit removes the twin: which way time runs (equivalently, which square root of -1 is called i).

**Magic-trick line.** Every quantum world carries a mirror built from its own energy and state; the time-blind
fingerprint of a generic three-qubit world hides 24 + 24 stray "slices" per cut, yet they can never team up into a third
impostor, because a stray slice cannot move and an impostor's slices must.

**Ceiling line.** "Up to the twin" cannot be improved: the twin always fits. What is still missing: the exceptional
three-qubit worlds form a measure-zero set that we do not describe by equations; only one specific world is proved
twin-only on its own; and the three-qubit theorem does not extend, as proved here, beyond three qubits.

---

## Abstract

Let H be a Hermitian operator with simple spectrum on a finite tensor product Hilbert space and psi a state with
nonzero overlap on every eigenvector. We show that there is a unique antiunitary theta with theta H = H theta and
theta psi = psi; it is complex conjugation in the Krylov (equivalently Lanczos) basis of (H, psi), and W = C theta =
conj(B) B^-1, with B the Krylov matrix, is a symmetric unitary. The split theta(T) (the *twin* of the reference split
T) reproduces every conjugation-even reading, in particular every reduced spectrum, of every real-coefficient snapshot
R(H) psi, and reads psi(s) as T reads psi(-s). This makes explicit, in the state-assisted setting of Soulas, Franzmann
and Di Biagio, the transposition ambiguity noted by Cotler, Penington and Ranard; real coefficients cannot separate T
from theta(T), and a choice of i (equivalently a time orientation) is needed. The twin is absent exactly when a local
antiunitary (times a permutation of equal-dimension sites) fixes (H, psi). For two qubits, real-coefficient purity data
fix the split exactly up to the twin for every admissible world (19 generic readings, citing [DG], or 35 fixed
readings). Our main new
result is the three-qubit case: for generic three-qubit worlds, namely every three-qubit world outside a proper Zariski-closed set of twin matrices (a
Lebesgue-null set of worlds), real-snapshot single-qubit purities determine the split up to its twin and nothing else.
The proof is computer-assisted: it reduces the statement to exact finite computations at one world, certified mod a
prime of Z[i] and transferred to characteristic zero. We also prove an intersection number 2d(d-1) for the "stray"
solutions at a 2 x d cut (24 at three qubits) and give evidence for it as a generic count for d = 3..6.

---

## 1. Introduction

Quantum mereology asks whether the division of a Hilbert space into subsystems is determined by physics or has to be
put in by hand. For a Hamiltonian alone, Cotler, Penington and Ranard [CPR] showed that a local tensor product
structure is generically unique, with equivalence taken up to local unitaries, permutations of subsystems and
transposition. Stoica [St1, St2] argued that H alone cannot single out a structure without further input. Soulas,
Franzmann and Di Biagio [SFD] added a state: their Theorem 3.9 shows that, for an admissible pair (H, psi), the
entanglement of the vectors R(H) psi, with R ranging over complex polynomials (already over (Q + iQ)[X]), fixes the
split up to the unitary symmetries. Their footnote 7 notes, after [CPR], that a transposed theory always gives the
same predictions, and that the true symmetry group may be U(H) x Z/2Z, without affecting their results.

This paper asks which data see that Z/2Z and what it looks like once a state is present. The answer is short:

1. **The hidden mirror** (Section 3). The existence of a transposition dual is known [CPR; SFD, fn. 7]; we make it
   explicit for state-assisted split selection. The pair (H, psi) has exactly one antiunitary symmetry theta fixing
   psi, and W = C theta = conj(B) B^-1. Real-coefficient (equivalently, time-symmetric) snapshots cannot separate the reference
   split T from theta(T). SFD's theorem stands as written; its "i" does real work, and with Q[X] in place of (Q+iQ)[X]
   it would be false: the twin always survives (and differs from T outside the null set of Theorem 2(C)).
2. **Twin-only** (Sections 3.5 and 4). For two qubits the twin is the only extra split, for every admissible world.
   For three qubits we prove the same for almost every world (Theorem C), computer-assisted, and for one explicit
   world unconditionally given the certificates.
3. **The stray count** (Section 5). The data quartic at a qubit cut contains, besides the true and twin families,
   isolated stray solutions. Their number, counted with multiplicity and under the complete-intersection and
   delta-not-identically-zero hypotheses of Section 5, is an intersection number 2d(d-1) on P^1 x P^1 x P^(d-1); the
   count is counted exactly at d = 3, ..., 6 (at d = 2 the value 4 agrees with a floating-point check).

This continues our earlier work on how a quantum system splits into parts [MKJ1] and on certified computation in that
setting [MKJ2]. Relation to prior work is discussed in Section 7. What is known and what is new is stated there per
item; in short, the existence of a transposition dual is known, while its explicit state-assisted form, the uniqueness
("twin-only") theorems and the stray count are, to our search, not in print. The triviality criterion (Theorem 2) was
not separately searched.

---

## 2. Setup

**Systems.** Hs = C^{d_1} (x) ... (x) C^{d_n}, N = prod d_i, n >= 2. C denotes complex conjugation in the product basis
(antiunitary, C^2 = 1). A_i is the operator algebra of site i; L is the group of local unitaries (with a phase). A
split is t = [V], V in U(N), with site algebras V A_i V^dag; the reference split is T = [1]. For an antiunitary K,
K(t) is the split with site algebras K A_i^t K^-1.

**Admissible worlds.** (H, psi) is admissible if H is Hermitian with simple spectrum and psi has nonzero overlap with
every eigenvector; equivalently the Krylov matrix B = [psi, H psi, ..., H^(N-1) psi] is invertible. The admissible
set Adm is open and connected (its complement has real codimension >= 2).

**Data.** The real snapshots are F = { R(H) psi : R a real polynomial } = B R^N. A *reading* is a function of the
reduced states of a snapshot in a split: a reduced spectrum, a purity Tr(rho_S^2), an entropy. A reading is
*conjugation-even* if it is invariant under local unitaries and under complex conjugation; every function of reduced
spectra is conjugation-even.

**Labels.** PROVED: a written proof here or in the cited supplement file. CERTIFIED: an exact finite computation mod a
prime whose meaning is a unit-ideal or rank statement, transferred to characteristic zero (Section 4.3). PROVED
(computer-assisted): a proof whose inputs include CERTIFIED steps. NUMERICAL, CONJECTURED, NOT PROVED as usual.
Supplement files are cited by their path inside the repository (Section 9).

---

## 3. The hidden mirror

### 3.1 The canonical time reversal of a world

**Lemma 1 (PROVED).** Let (H, psi) be admissible. There is exactly one antiunitary theta with theta H = H theta and
theta psi = psi. Moreover:
1. theta^2 = 1;
2. theta is complex conjugation in the eigenbasis of H phased so that every <omega_j | psi> > 0;
3. theta = B C B^-1: it sends sum_k r_k H^k psi to sum_k conj(r_k) H^k psi. Equivalently it is conjugation in the
   Lanczos basis of (H, psi), in which H is real symmetric tridiagonal;
4. Fix(theta) = F, a real form of Hs (Hs = F + iF);
5. theta e^{-iHs} = e^{iHs} theta, so theta psi(s) = psi(-s);
6. theta is covariant: theta_{UHU^dag, U psi} = U theta_{H, psi} U^dag.

*Proof sketch.* Existence from 2. Uniqueness: an antiunitary commuting with a simple-spectrum H maps each eigenline to
itself, theta omega_j = e^{i a_j} omega_j, and theta psi = psi forces e^{i a_j} = c_j / conj(c_j) with c_j =
<omega_j|psi> != 0. Item 3: an antilinear map commuting with H and fixing psi conjugates Krylov coefficients; the
Lanczos vectors are real combinations of Krylov vectors because the Gram entries <psi|H^{j+k}|psi> are real. Items
4-6 follow. Full proof: supplement theory/mirror-proof/PROOF-MIRROR.md, Lemma M1.

The ingredients are classical: every normal operator is complex symmetric with respect to a conjugation [GPP], and in
the Krylov basis complex conjugation acts as t -> -t [RSSS]. The point here is that the state psi selects one
conjugation, explicitly.

### 3.2 The mirror theorem

**Theorem 1 (Mirror; PROVED).** Let (H, psi) be admissible, t any split and theta(t) its twin.
- (i) For every vector v and site subset S, the reduced state of v on S in theta(t) is, up to a local unitary, the
  transpose of the reduced state of theta v on S in t. So every conjugation-even reading f obeys
  f(theta(t), v) = f(t, theta v).
- (ii) For v in F: f(theta(t), v) = f(t, v). **The twin reproduces every conjugation-even reading of every real
  snapshot**, for any number of readings, parties and local dimensions.
- (iii) f(theta(t), psi(s)) = f(t, psi(-s)) for all s: the twin reads the entanglement history backwards.
- (iv) theta(theta(t)) = t.

For t = T, the bar object of our sealed tests is **W = C theta = conj(B) B^-1**, and:
- (a) W is unitary and symmetric (W^T = W, from theta^2 = 1); every symmetric unitary arises from some admissible world;
- (b) W R(H) psi = conj(R(H) psi) for every real polynomial R;
- (c) W H W^-1 = conj(H) = H^T;
- (d) W e^{-iHs} psi = conj(e^{iHs} psi);
- the twin's site algebras are W^dag A_i W = theta A_i theta; replacing C by any other local antiunitary changes W by a
  local unitary and leaves the twin unchanged.

*Proof sketch.* For a in A_S^t, <v| theta a theta |v> = <theta v| a^dag |theta v>; the map a -> theta a^dag theta is
a linear anti-isomorphism of matrix algebras, so it carries reduced states to transposes, which have the same spectra.
(ii)-(iv) follow from Lemma 1; (a)-(d) are one-line computations. Supplement: PROOF-MIRROR.md, Theorem MIRROR.

**Conjugation-odd readings (a correction we had to make).** "Every local-unitary-invariant reading" is too strong
from three parties up. A polynomial local-unitary invariant I satisfies I(conj v) = conj(I(v)), so Im I is negated by
the twin. Exact witness (three qubits, Gaussian-integer state, seed 9601, a degree-12 invariant built from six copies of
the two-qubit reduced state): I(psi) = 2396731250 - 3566250 i and I(conj psi) = 2396731250 + 3566250 i
(supplement theory/mirror-proof/check_conj_odd_invariant.py). For two parties every local-unitary invariant is a
function of the Schmidt spectrum, so there the stronger statement holds. All results below use conjugation-even
readings (purities, spectra) only.

### 3.3 When is there no twin?

**Theorem 2 (Trivial twin; PROVED).** Let (H, psi) be admissible and t a split.
- (A) theta(t) = t with every site matched to itself iff some local antiunitary K of t has K H K^-1 = H and
  K psi = e^{ia} psi; then theta = e^{-ia} K is itself local.
- (B) With sites of equal dimension allowed to be permuted (the sense of [SFD]): theta(t) = t iff such a K exists of the
  form (local antiunitary) o (permutation of equal-dimension sites).
- (C) The admissible worlds with trivial twin form a closed, Lebesgue-null subset of Adm.

Real worlds (real H and psi in a product basis) are twin-free with W = 1, but they are not the only ones: the two-qubit
spin flip (sigma_y (x) sigma_y) C and the swap-conjugation C o SWAP also give trivial twins. Supplement: PROOF-MIRROR.md,
Theorem TRIVIAL.

### 3.4 The arrow of time and the one missing bit

**Theorem 3 (Arrow; PROVED).** Let (H, psi) be admissible, T a split, f conjugation-even.
- (i) f(theta(T), psi(s)) = f(T, psi(-s)).
- (ii) **Time-blind conjugation-even readings never remove the twin.** F is the real span of cos(Hs) psi and
  sin(Hs) psi; any data set unchanged under s -> -s is identical for T and theta(T).
- (iii) **Forward readings generically remove it.** Outside a closed null set of worlds, Delta(s) =
  Q_1(T, psi(s)) - Q_1(T, psi(-s)) is not identically zero (Q_1 the purity of site 1), so one forward reading at a
  generic time separates T from theta(T). (Witness of non-vanishing: psi = 2|00..0> + |110..0> with matrix element
  <00..0|H|110..0> = i gives dQ_1/ds(0) = 24; this psi is unnormalised, |psi|^2 = 5, and Q_1 is the
  quartic Tr(rho_1^2) of the unnormalised state; normalising divides the value by 25 and does not affect non-vanishing.)
  (The arithmetic of this witness is checked in Lean, Section 9; the derivation of the rate is not.)
- (iv) **One bit.** Wherever "twin-only" is proved (Sections 3.5 and 4) and theta is non-local, the real data plus the
  sign of one odd quantity (for instance dQ_1/ds at s = 0) determine T, and the real data leave that sign free.

The missing bit is equally "which square root of -1 is i" relative to the real form F. For n >= 3 a conjugation-odd
invariant read at a single instant also fixes it (Section 3.2), so the direction of time is not its only carrier. In
twin-free worlds (Theorem 2) zero bits are missing. The statement is finite-dimensional and about one (H, psi); it
does not derive a thermodynamic arrow, says nothing about why the past was low-entropy, and does not touch CPT. Since
psi lies in F, T and its twin assign the same entanglement to the present state; they disagree about which half of the
history is the future.

**Consequence for [SFD] Theorem 3.9.** With real coefficients the readings cover only F and cannot separate T from
theta(T); with complex coefficients they cover Hs, and for generic worlds the twin fails them (iii). Their footnote 7
is not wrong (uniqueness up to U(H) x Z/2Z survives), but which data see the Z/2Z is left unstated there. Theorem 3.9
needs a choice of i, equivalently a time orientation.

### 3.5 Twin-only for two qubits, and the counts

**Theorem 4 (two qubits; PROVED).** Let n = 2, d = 2, (H, psi) admissible. If a split t' has the same real-snapshot
purities as t, then t' is t or theta(t), up to exchanging the two sites.

*Proof sketch.* In theta-fixed coordinates, Q_1(t, x) = |x|^4 - 2 |c_t(x)|^2 for real x, where c_t(z) = det of the
2 x 2 reshaping of V^dag z is an irreducible quadric (rank 4). Equality on R^4 extends to C^4, and unique
factorisation gives c_t' proportional to c_t or to its coefficient-conjugate c_t*. The zero sets are the product
vectors of t and of theta(t), and product vectors fix the split. Supplement: PROOF-MIRROR.md, Theorem T2-A.

**Counts (PROVED for two qubits).** With the invariant-embedding theorem of Dym and Gortler [DG]: 2D + 1 = 19 generic
real readings determine the split up to the twin, for every admissible world (per world, almost every choice of
readings); D + 1 = 10 do so for splits outside a lower-dimensional set; at least D = 9 are needed; and one fixed list of
35 = C(7, 4) readings (any unisolvent set for real quartic forms) works for every world simultaneously. The 19 and 10
inherit textbook ingredients of [DG] that we cite but did not re-prove.

**Two equal parts of any size and 2k qubits (conditional).** Replacing purities by full local spectra, the same
factorisation argument gives twin-only for two equal parts of any dimension d, and for 2k qubits (k >= 2, generic
worlds) from balanced-cut spectra, provided a classical linear-preserver theorem is granted: linear maps preserving the singular matrices (or the
determinant) are two-sided multiplications, possibly composed with transposition (Frobenius 1897 for determinant
preservers, as restated in [Fro2], Thm 1.1; the original papers were not consulted). We list these as PROVED modulo
that citation and do not lean on them.

### 3.6 Sealed numerical checks

A pre-registered test (seal 0480214231, amendment 682cea2eee; five systems 2x2, 2x2x2, 2x3, 3x3, 2x2x2x2; seeds
8001-8020 per system; Gaussian-integer H and psi) found all six predictions holding:

| item | what it tests | result |
|---|---|---|
| M1 | twin reproduces local spectra of real snapshots | 20/20 x 5; max spectral difference 6e-15 |
| M2 | twin is a different split | 20/20 x 5; certified distance from local unitaries x permutations >= 0.280 (2x2), >= 0.417 (others) |
| M3 | twin reads psi(s) as T reads psi(-s) | 20/20 x 5; 1.6e-14 |
| M4 | forward data separate, symmetric data do not | forward >= 0.082; symmetric <= 2.5e-14 (2x2, 2x3) |
| M5 | two qubits: global search finds exactly truth + twin | m = 12 and 15 readings, 10/10 each; Krawczyk-certified radius 1e-30; completeness empirical |
| M6 | real worlds have no twin | W = 1 to within 6e-52, 100/100 |

Honesty notes. M1, M3, the symmetric half of M4 and M6 are identity checks that the theorem predicts exactly; only
M2, forward M4 and M5 test new content, and M5's completeness is empirical (now superseded by Theorem 4). The M2
functional was seen on seeds 8001-8005 before it was pinned (values 0.41-0.47; threshold 1e-3). The instrument hashes
were recorded in the lab ledger at launch, but no hash line was written to the running log before the run.

---

## 4. Twin-only at three qubits

### 4.1 Statement

Three qubits: Hs = C^8 = C^2 (x) C^2 (x) C^2. The data are the three single-qubit purities as functions on F. For a
pure three-qubit state the reduced state of a qubit pair has the same nonzero spectrum as the remaining qubit, so these
data already contain all bipartite purities.

For a cut S (one qubit against the other two), write u in C^8 as a 2 x 4 matrix M(u), let W_S be W in the matching
ordering, N(u) = M(u) M(W_S u)^T (2 x 2), and E_S(u) = det N(u), a quartic form. A split t' fits the real data of cut S
iff its quartic equals E_S. F_S(W) is the variety of 4-planes L in C^8 on which E_S vanishes. The *T-curve* is
{a (x) C^4 : a in P^1} and the *twin curve* is its image under W^-1.

Genericity conditions on a world with twin matrix W, for each cut S:
- **(G1)** the degeneracy conditions D1-D3 hold for W and W^-1 (Section 4.2, step 2);
- **(G2) "C3*-locus finite"**: the degree-(1,1) part of F_S(W) is finite;
- **(G3)** dim(A_rest(i) cap W^-1 A_j W) < 4 for all i != j (no mixed labels).

**Theorem B (PROVED).** Let (H, psi) be an admissible three-qubit world whose twin matrix W satisfies (G1), (G2),
(G3). Then every split t' whose real-snapshot single-qubit purities equal those of T is T or theta(T).

**Corollary (PROVED; CERTIFIED inputs).** The explicit Gaussian-integer world 6001 is twin-only.

**Theorem C (PROVED (computer-assisted: trusts Singular std/kbase/reduce; 1 of 168 Check-A charts independently
replicated)).** There is a proper Zariski-closed subset Z of the symmetric 8 x 8 complex matrices such that for every
admissible three-qubit world (H, psi) with W = conj(B) B^-1 not in Z, every split t' of C^8 into three qubits whose
real-snapshot single-qubit purities agree with those of T is T or theta(T). The set of admissible worlds where this can
fail is closed and Lebesgue-null.

Z is not explicit: it comes from properness and semicontinuity, not from equations. The explicitly checkable
sufficient condition at a given world is (G1)-(G3).

### 4.2 Proof outline

**Step 1: a rival split must hide a curve of slices.** If t' fits, then for each cut S its "pieces"
V'(a (x) C^4), a in P^1, form an irreducible curve inside F_S(W). Product-vector arguments then fix the label of each
cut (product-vector lemmas of supplement theory/snap-proof/PROOF-SNAP.md, used as in theory/gap3-proof/NOTE.md, Sec. 5), (G3) excludes mixed labels, and so it suffices to
show that **the one-dimensional part of F_S(W) is exactly the T-curve and the twin curve**.

**Step 2: trichotomy and the C1/C2 loci (PROVED; inputs CERTIFIED).** On a slice L in F_S, N restricted to L factors as
c r^T with linear c, r (unique factorisation). Either a constant row vector kills N|_L (C1), or a constant column vector
does (C2, which is C1 for W^-1), or both c and r have rank 2 (C3*). A C1 slice at gamma is a common isotropic 4-plane
of a pencil of quadrics; Lemma C1+ shows there are at most 16 per gamma and identifies them through the invariant
subspaces of a cyclic 4 x 4 operator (the classical mechanism for pencils of quadrics, cf. [Re, Wa]). Under three conditions on W (D1: det P(., a) never identically zero; D2: rank
P >= 3 everywhere; D3: one regular fibre with all four eigen-conditions nonzero), the C1 locus is the T-curve plus
finitely many planes (Proposition T-section), and likewise the C2 locus with the twin curve. D1-D3 and their W^-1
versions are certified for worlds 6001-6005, all three cuts, at two primes (30/30).

**Step 3: no curve of C3* slices (CERTIFIED at world 6001).** A curve of C3* slices either has a moving left kernel
(case A), a moving right kernel (case A^r, which is case A for W^-1), or fixed kernels (case B). Case A forces a 2-plane
K, null for N and on a fixed Pluecker hyperplane, at which a 12 x 12 matrix M(K) is singular (a projective curve meets
every hyperplane). Case B forces a point z with N(z) = 0 and dim{v : B(z, v) = 0} >= 5 (Lemma Z), and then either a
positive-dimensional such locus or a vanishing of E on a 5-space. Four exact checks exclude all of this:
- **Check A / A^r:** in all 28 standard charts of G(2,8), for each of the three cuts, for W and W^-1 (168 charts), the
  slice ideal is zero-dimensional of degree 48 and det M(K) is a unit of the quotient ring (rank of the 12n x 12n norm
  matrix is full, defect 0). So M(K) is invertible at every point.
- **Check B(a):** the locus Zset is finite (7 of 8 charts give the unit ideal; chart 0 is zero-dimensional, degree 24).
- **Check B(b):** at no point of Zset does rank B(z, .) drop to 2, and at every point an explicit vector of R(z) has
  E != 0.
All twelve (four checks x three cuts) came out empty; (G2) holds at world 6001.

**Step 4: one world suffices (Lemma SPEC; PROVED).** If at one W_0 the variety F_S(W_0) is T-curve u twin curve u
finite set, and its tangent space is one-dimensional along both curves (certified separately: rank 15 of the tangent
system along each curve, all five worlds, three cuts, two primes), then outside a proper closed set of W the
one-dimensional part of F_S(W) is exactly the two curves. Symmetric unitaries are Zariski dense in the symmetric
matrices and every symmetric unitary is some W(H, psi), so the bad set pulls back to a closed null set of worlds.

### 4.3 From mod p to the complex numbers

World 6001 has Gaussian-integer (H, psi), so W has entries in Q(i). For p = 1 mod 4 choose iota with iota^2 = -1 mod p
and work over the discrete valuation ring Z[i]_(pi), pi = (p, i - iota), with residue field F_p. W is pi-integral
whenever det B is a pi-unit (the code inverts B mod pi or stops). Every coefficient drawn at random mod p is lifted to an
integer in [0, p-1]. Transfer principle: if a projective scheme over this ring has empty special fibre, its complex
fibre is empty; if its special fibre is finite, so is its complex fibre. One prime suffices for each certificate; the
second prime (where run) is replication. Primes: p1 = 1073741833 and p2 = 1073741857.

### 4.4 What each computation certifies

| computation | exact statement computed | what it certifies (after Section 4.3) |
|---|---|---|
| D1-D3, D1'-D3' (deg_check.py) | unit ideal in every chart; worlds 6001-6005 x cuts 0-2 x p1, p2 (30/30) | (G1) for the five worlds |
| planted-failure control (ctrl_product.py) | product W: D2 = D3 = 0, D1 = 1; random W: all 1 | the D-instrument reports planted failures |
| tangent dimension (g1_fano.py) | rank 15 at infinity; two nonzero determinant polynomials of degree <= 45 with gcd 1; 5 worlds x 3 cuts x 2 primes, T and twin | tangent dimension 1 along both curves (SPEC (ii)) |
| mixed labels (g1_fano.py output) | intersection dimensions = 1 for all i != j | (G3) for the five worlds |
| Check A, A^r (c3fin_A2.py) | 168 charts: dimension 0, degree 48, norm defect 0; p1 | no curve of C3* slices with a moving kernel, world 6001 |
| Check B(a), B(b) (c3fin_Z.py) | Zset: 7 charts unit, chart 0 dimension 0 degree 24; rank <= 2 locus unit; E-test unit; p1 | no curve of C3* slices with fixed kernels, world 6001 |
| Zset cross-check | same shape for W at p2 and W^-1 at p1 | replication only |
| planted-curve controls (c3fin_K1b.py) | planted moving-kernel curve: Check A defect 128; planted fixed-kernel curve: Zset dimension 1; both primes | the checks see curves when present |
| W(6001) record check (check_W6001.py, POST HOC) | fresh rebuild of W from (H, psi) equals the cached W, 64/64 entries at p1 and p2 | the certificates are about W(6001) (Corollary) |
| independent re-implementation (r2_chartA.py, r2_reduced.py) | Check A chart {0,1}, cut 0: 48 distinct points, M(K) invertible at all; tangent dimension, T-curve, cut 0, p1 | replication of 1 of 168 charts and one tangent case |

Sealed record: Check A/B ran under seal e65ab9a2c4 with amendments 1abc8ee3cb (operational definitions, Lemma Z),
c19a7a1c51 (control replaced) and 51e647eaba (norm-test instrument), all sealed before any world-6001 Check A data;
verdict P1 HOLDS 12/12 checks empty, N1 PASS, K1 PASS, controls PASS.

### 4.5 Trust statement

What is computed: exact standard bases, vector-space dimensions and ranks over F_p (Singular 4.4.1 std/vdim/kbase/
reduce, numpy rank mod p). What is proved by hand: the meaning of each answer (emptiness or finiteness of an explicit
closed subscheme of a projective scheme over Z[i]_(pi)), the transfer to C, the reduction of the theorem to these
answers, and the one-world-suffices lemma. What is trusted: the correctness of Singular and of the rank code on these
inputs. One of the 168 Check-A charts and one tangent-dimension case were rebuilt from the definitions by an
independent implementation (different variable order, standard basis then FGLM to lex) and agree. That replication's
own positive control was inconclusive (the planted slice was not in shape position), so its power to see a failure is
not demonstrated; the lab pipeline's planted controls show that pipeline reports non-empty answers when it should.
Checks B(a), B(b) and the other 167 charts were not independently replicated.

---

## 5. The stray count 2d(d-1)

At a 2 x d cut the extra C1 solutions are the solutions (gamma, a, r) of the system r^T P(eps, a) = 0,
r^T Q(eps, b) r = 0 with (r^T P_0, r^T P_1) != 0. On the spectral curve C in P^1 x P^1 x P^(d-1), the second equation is
delta(eps, a, r) det[a b] with delta a section of O(1, -1, 2).

**Proposition (intersection number; PROVED).** If C is a complete-intersection curve and delta vanishes identically on
none of its components, the number of zeros of delta with multiplicity is the coefficient of h1 h2 h3^(d-1) in
(h1 + h2 + h3)^d (h1 - h2 + 2 h3), namely **2d(d-1)**: 4, 12, 24, 40, 60 for d = 2, ..., 6.

**At three qubits (d = 4; PROVED under stated simplicity hypotheses).** Under D1-D3, with all zeros simple, over regular
a, and none removed by the saturation, the number of distinct solutions is exactly 24 per case (C1, C2).

**Evidence (exact counts mod p).**

| d | setting | count per case | instances | status |
|---|---|---|---|---|
| 2 | 2 x 2 | 4 | development worlds (floating-point check; no record shipped) | NOT CERTIFIED; at d = 2 the 4 solutions are the twin's own pieces, not strays |
| 3 | qubit x qutrit, seeds 6101-6105 | 12 solutions (C1 and C2), all simple, two primes | 5/5 (sealed, seal e65ab9a2c4 P2; see note) | CERTIFIED solution counts; 12 distinct a-values (POST HOC) |
| 4 | three qubits, worlds 6001-6005 and others | 24 + 24, all simple | all worlds, cuts, primes tested | CERTIFIED; 24 distinct planes on cut 0 of 6001-6005 (POST HOC) |
| 5 | random symmetric W mod 32003 | 40, reduced | 3/3 seeds (sealed test BAR-COUNT56, seal eecb132a19, P1 HOLD) | CERTIFIED counts |
| 6 | random symmetric W mod 32003 | 60, reduced | 3/3 seeds (sealed test BAR-COUNT56, seal eecb132a19, P2 HOLD) | CERTIFIED counts |

*Note on the d = 3 row (wording slip in the sealed bar).* Prediction P2 of seal e65ab9a2c4 was sealed as "distinct
extra case-C1 4-planes = 12", but the instrument (c3fin_count.py) counts Proposition-E *solutions*, and P2 was scored on
solutions: 12 solutions in 5/5 worlds. A POST HOC check (posthoc_shared_a/shared_a.py) shows the 12 solutions sit at 12
distinct a-values in every row. Reading them as 12 distinct *planes* at d = 3 needs the d = 3 analogue of Lemma C1+,
which is not written out; the row therefore claims solutions, not planes.

A planted degenerate W gives no solutions (negative control), and a squared eliminant is correctly reported as
non-reduced (positive control for the reducedness test).

**Conjecture.** For generic symmetric W the count is 2d(d-1) for every d. The intersection number is proved for all d;
the d x d analogues of D1-D3 are not written out or checked except through the counts at d = 3, ..., 6.

Why the strays are harmless at three qubits: they are isolated points of F_S(W), and a rival split needs a curve.

---

## 6. Limits: what is not proved

1. **Z is not explicit.** We give no equations for the exceptional three-qubit worlds and no criterion beyond
   Theorem B for a given world.
2. **Individual worlds.** Only world 6001 is proved twin-only on its own; worlds 6002-6005 satisfy (G1), (G3) but (G2)
   was not computed there.
3. **Beyond three qubits.** Nothing in Section 4 covers four or more qubits or mixed local dimensions. At qubit x qutrit,
   twin-only is empirical only (certified global search on five worlds: exactly truth and twin, completeness
   empirical). At a qutrit cut the stray slices in the purity quartic form a positive-dimensional family, so the
   "strays cannot move" route fails there; twin-only for 3 x 3 from purities alone is open (with third moments it
   follows modulo the classical citation of Section 3.5).
4. **2d(d-1) for general d** is conjectured. At d = 3 the shown statement is "12 solutions at 12 distinct a"; the
   planes reading needs the d = 3 analogue of Lemma C1+, not written out.
5. **Software trust** (Section 4.5).
6. **Counts beyond two qubits.** The "2D + 1 readings up to the twin" count is proved for two qubits only.
7. **Conditional results.** Two equal parts of size d >= 3 and 2k qubits rest on an unopened classical citation.
8. **Conjugation-odd readings.** For n >= 3 our statements are about conjugation-even readings; handed invariants see
   the twin.
9. **Classical credit for Lemma C1+.** The invariant-subspace description of common isotropic subspaces of a pencil of
   quadrics is classical [Re, Wa]; we opened [Wa] but not the 1972 thesis [Re], so whether our exact statement appears
   there is unchecked.

**Failed sealed tests that bound these claims.** We report them because they shaped the result.
- A sealed test of "ten real snapshots pin a two-qubit split uniquely" FAILED (0/20): every instance kept a second
  certified class, which turned out to be the twin. That failure is how the mirror was found.
- A sealed test predicting that the three-qubit data quartic contains no flat slices beyond the true and twin families
  FAILED (0/5): every world, cut and prime showed 24 + 24 isolated extra slices. They are not splits; Section 5 counts
  them and Section 4 shows they cannot assemble into one.

---

## 7. Related work

**Known (we claim no novelty).**
- The transposition dual. [CPR] define equivalence of tensor product structures up to local unitaries, permutations
  and transposition, and note that otherwise every non-real-symmetric Hamiltonian would have its transpose as a dual.
  For Hamiltonian-only locality the twin is therefore in the literature: H in the twin split is the transpose of H in T,
  with the same interaction graph and spectrum. [SFD] footnote 7 repeats this for their setting.
- Conjugations commuting with normal operators [GPP]; t -> -t as conjugation in the Krylov basis [RSSS]; antiunitaries
  in the symmetry group of a Hamiltonian-only construction [St1].
- Stoica's eigenbasis with positive overlaps on psi [St2] is exactly the basis in which theta is conjugation
  (Lemma 1.2); the conjugation itself and the twin do not appear there.
- Many-body chirality and LU-inequivalence of psi and conj(psi) [MBC, Kr] are the context for the conjugation-odd
  readings of Section 3.2.

**Analogues (different objects).**
- Conjugate phase retrieval [EL]: recovery of a vector up to conjugacy and phase from real frames. The closest analogue
  of "up to the twin", for vectors rather than tensor splits.
- Self-testing with complex amplitudes up to conjugation [MM], for all pure multipartite entangled qubit states [ST24],
  and its operator-algebraic characterisation [CST25]: these fix states or correlations in Bell scenarios, not a split
  from (H, psi) data.
- Hamiltonian-only non-uniqueness [St3]: no state, no twin.

**What we believe is new**, on the search described here: the explicit state-assisted twin W = conj(B) B^-1 and its
arrow-of-time reading (the prior-art gate rated the latter PARTIAL); the statement that real-coefficient data fix the
split exactly up to the twin (two qubits, all worlds; three qubits, generic worlds, computer-assisted); and the 2d(d-1)
count.

**Not separately searched:** the triviality criterion (Theorem 2). We make no novelty claim for it.

**Prior art per claim.** We searched arXiv, Zenodo and INSPIRE citation trails up to early December 2026; the
citation trails of the mathematics papers [EL, Kr2, Wa] could not be traced (two citation databases were unavailable),
so for those the search rests on keyword queries. The verdicts below are a search floor, not a proof of absence.
- *The twin and its explicit form (Section 3).* That a transposed (complex-conjugate) theory always reproduces the
  predictions is known [CPR; SFD, fn. 7], and so is the general principle that real-coefficient statistics cannot see
  i [MM]: self-testing characterisations hold only up to complex conjugation [ST24, CST25], and there are multi-qubit
  states with the same bipartite entanglement across every cut as their complex conjugate yet not LU-equivalent to it
  [Kr2] (using the LU criterion of [Kr]). We claim no novelty for the twin's existence. Our contribution is to make it explicit for state-assisted
  split selection: we build it from (H, psi) as W = conj(B) B^-1 and show that time-blind data never remove this
  twin (and, for two qubits and generic three-qubit worlds, nothing else). This is the tensor-split counterpart of the "up to complex conjugation" clause of self-testing
  and of multi-qubit LU classification.
- *Twin-only (Theorems 4, B and C).* To our knowledge this is the first twin-only reconstruction theorem for a tensor
  split from real data. [SFD] proved uniqueness from complex data on all of Hs; we show what survives with real data
  alone: exactly the twin (two qubits, every world; three qubits, almost every world, computer-assisted). The nearest
  analogue is conjugate phase retrieval [EL], which recovers a *vector* up to conjugacy and phase from real frames; in
  that vocabulary our results are a form of *conjugate split retrieval*. Self-testing results [ST24, CST25] and LU
  classification [Kr, Kr2] concern states, not splits.
- *The stray count (Section 5).* The number 2d(d-1) is a routine intersection number, and we found no earlier
  occurrence of it in this or any related problem. Lemma C1+ uses the classical description of the common isotropic
  subspaces of a pencil of quadrics through invariant subspaces of the associated operator; we credit that mechanism
  to the literature on pencils of quadrics [Re, Wa]. Wang's count of maximal linear spaces in the base locus of a
  generic pencil is a different count from ours.
- *Recent neighbours.* Two recent notes treat tensor-product-structure ambiguity: one includes transposition in its
  equivalence relation and gives exact rigidity certificates in a four-qubit model [Og]; the other shows that maps
  commuting with the total Hamiltonian leave a residual (unitary) split ambiguity in finite Page-Wootters models [Ri].
  Neither constructs the state-assisted twin or proves a twin-only statement.

---

## 8. Discussion

The mirror answers a narrow question exactly: what does a relational, entanglement-based definition of "parts" see
when it is fed time-blind data? At best, everything up to one exchange, and the exchange is time reversal: no
time-blind data remove it. For two qubits and for generic three-qubit worlds that best is reached; in other cases we have
not proved that nothing else is missed. In twin-free worlds the exchange is trivial. The three-qubit theorem shows that the exchange is the only ambiguity well beyond the two-qubit
case where factorisation arguments suffice, at the price of a computer-assisted proof. The open steps are an explicit
exceptional set, a proof at qutrit cuts (where the present route provably fails), and the general-d stray count.

---

## 9. Reproducibility

**Environment** (versions read from the interpreter and Singular binary that ran the scripts). Python 3.11.9 (64-bit),
numpy 2.4.4, scipy 1.17.1, mpmath 1.3.0, python-flint 0.9.0 (arb balls for the certified MIRROR steps); Singular 4.4.1
(x86_64-Linux build 44105, with FLINT 3.6.0, GMP 6.3.0, NTL 11.6.0), run under WSL Ubuntu with a 6 GB memory cap. All
certificates run in seconds to minutes per chart on a desktop PC; the full Check A/A^r set took 13.0-23.6 s Singular
time per chart (from the six .prog records), peak memory 0.42 GB.

**Release copies.** The pinned hashes below are those of the lab originals, as recorded in the seal ledger. The
shipped files are scrubbed copies made by the deterministic script scrub.py: absolute lab paths become paths relative
to the repository root, the Singular call reads the environment variable SINGULAR_CMD (default "Singular"; a "wsl ..."
prefix is supported), and internal role words and the memory-cap wrapper are neutralised. HASHES.md lists, for every
shipped file, the original sha256 and the scrubbed-copy sha256, and the sha256 of scrub.py itself; LEDGER-EXCERPT.md
quotes the seal, amendment, pin, go and settle rows (with timestamps) for every seal cited here. The SNAP bar, its
verdict script and instruments are not shipped; only its FAILED verdict is cited (SCORECARD).

**What is checked in Lean.** Only arithmetic and algebra on numbers that the written proofs supply; Lean does not check
any theorem of this paper. The file lean/TwinWitness.lean (Lean 4, Mathlib, toolchain v4.36.0-rc2, sha256
6c76e884bbcf72a7) holds six short theorems: (1) the identity 2x x' + 2y y' = 4ab(a^2 - b^2)m for x = a^2, y = b^2,
x' = 2abm, y' = -2abm, its value 24 at a = 2, b = 1, m = 1, and 2^2 + 1^2 = 5, 5^2 = 25, for the Theorem 3(iii) witness
(Lean does not derive x' and y' from H and psi, and does not check that the witness world is admissible); (2) the
identity d - d + 2d(d-1) = 2d(d-1) for the last step of the Proposition of Section 5, and the values 2d(d-1) = 4, 12,
24, 40, 60 for d = 2, ..., 6 (Lean does not check that d, d and d(d-1) are the multinomial coefficients, the
intersection-theory setup, or any solution count of the table in Section 5); (3) the equalities 2*9 + 1 = 19, 9 + 1 =
10 and C(7, 4) = 35 of Section 3.5 (Lean does not check D = 9, that 35 is the dimension of the real quartic forms, or
anything from [DG]). Lean does not check Theorems 1-4, Theorem B, the Corollary, Theorem C, the Proposition of Section 5
as a whole, or the conjectured count 2d(d-1) for general d. Everything else is a written proof, an exact computation by
computer algebra (Singular and the rank code; Sections 4 and 5), an exact or floating-point computation in Python
(Sections 3.2, 3.4 and 3.6), or a cited result; none of the certificates is checked in a proof assistant. The tags
"Lean candidate" in the shipped supplement mark steps that could be checked, not steps that were; only the items above
are. Mathlib revision 9d581dfff2e41de989072ea63abf3daf69311520; build files lean-toolchain, lakefile.toml and
lake-manifest.json are in lean/.

**Seeds and primes.**
- MIRROR sealed test: seeds 8001-8020 per system (M5: 8001-8010); descriptive runs 9001+; proof-stage checks seeds
  9101-9601.
- Three-qubit worlds: 6001-6005 (Gaussian-integer generator in gap3lib.py); qubit x qutrit worlds 6101-6105; dev world
  6002 (amendment development only).
- Primes: p1 = 1073741833, p2 = 1073741857 (both 1 mod 4); count runs at d = 5, 6: p = 32003; proof-stage rank checks:
  p = 2^61 - 1.
- Check A Pluecker form: default_rng([seed, cut, prime_index, 77]); Check B(b) test vectors: default_rng([seed, cut,
  pi, 91]); D3 fixed point a_0 = (1, 2), b_0 = (0, 1).

**Pinned scripts (sha256; recorded in the lab seal ledger before the corresponding run unless noted).**

| file | sha256 |
|---|---|
| probe/mirror/mirrorlib.py | 8ae93ca41ab2cfefccbb5572b1e0cf82fd566a59cbde926c9e7063c6c6f96588 |
| probe/mirror/run_mirror.py | 0600cbb8d02a70fa7a0f6034de6c84c61c59733fd0a1e5dd503482f6c879bbe6 |
| probe/mirror/m5_search.py | 514173e520706dfc924d9b1e27b476f59471fd77d263c5485a901716777f5820 |
| probe/mirror/results_mirror.json | 4fd36ccfc2b4fca913d9e96a77f818699c3fa51c65ca6d9b567d7005df27976e |
| probe/gap3/gap3lib.py | 66f13b2fb5459e225cafc431c99b9bc8d0d9077b03b6d25c4cb187f1c862778b |
| probe/gap3/g1_fano.py | 236148b576efc862e46dee0fa8d1956b9e228bd965293cf2c8a5e51c1df3b902 |
| probe/gap3/g1_witness.py | 393d1582ecfde1dc05f1e4c452ff9582f6814b20145e34a7e5ed6a62900f8169 |
| probe/gap3/g2_rank.py | b68e18e94428963c6a7891cd81e8a360f935e3dc5b1de708ddcb87d2f6736dfa |
| probe/gap3/g3_search.py | d16c6cc490032b36a5bff6cb51fc9ee6a1452d36f7dd16838e396d42dd0e3a2a |
| probe/gap3/assemble.py | 28b9ac2a74b4c53ce335fe9a7941008e9be06e7e12de19ffeef7c5bf205d49b0 |
| probe/gap3/results_gap3.json | 4216e2adb89a10141f3f7fa49844a823d4b7e5e62245fe8ee6655d33b2e16bbd |
| theory/gap3-proof/scripts/c3lib.py | 3240cc8adf09297d02abba2237f1b734c402b44d30fe8c30bc29dfe755a5e0f7 |
| theory/gap3-proof/scripts/c3fin_A.py | 703b23769a8b53a5bf9c752b7fe4764f2e7b6e52396c0f083184d2c7c5ad0552 |
| theory/gap3-proof/scripts/c3fin_A2.py | efa78c1e692dd20835942b754b82b7523f5c83bc2c85038700a19c7e02b61e03 |
| theory/gap3-proof/scripts/c3fin_Z.py | f2381c59bd5763cb21373fa4e79afafa10aa2025aa493fcdce9fe869d494658d |
| theory/gap3-proof/scripts/c3fin_K1b.py | d3745cb0628b2c487168ce33da649d725afeeba905f2d41975e9578a83bb04f9 |
| theory/gap3-proof/scripts/c3fin_count.py | 08752dd26dccacc5170e05e8bea2a68e0c49075ed61f7bd66d9bc35918a8883d |
| theory/gap3-proof/scripts/c3fin_assemble.py | 003f8fa637a1d655da43c9bcb1ffce6c70be4c93bf55ae32ce0c938c3981dc5a (re-pinned after an earlier pin) |
| theory/gap3-proof/scripts/run_c3fin_A_main.sh | 852dd1b30ed837aada7cf1d876dd6b198febec6198667028231f3c9b75f3c7ed (re-pinned after an earlier pin) |
| theory/gap3-proof/results_c3fin.json | 29308540046d42a43a4d9d5f0d886e7e5d9852fe2f3c0557404355c05e846703 |
| theory/gap3-proof/count56/count56_sing.py | 73ce3087cd25d86068a029eeb004d244c48703384224f7aa6b4ee026e5b18927 (pre-run record in count56/PINS.md; no ledger pin) |
| theory/gap3-proof/count56/results_count56.json | 962134702d854decb47aa3066b01529acc2b22c59a73e086d934c36e851fd309 |
| theory/gap3-proof/referee/count2d.py | bb3468b3682757b37a91e6627a600c68a0fb4b05624c1256efd1ee740ed9b338 |

Unpinned (written and run after the sealed runs, or during the proof and referee rounds; hashes as shipped):

| file | sha256 |
|---|---|
| theory/gap3-proof/scripts/deg_check.py | 9ef8e042fad8f9dac9810dbf7c8eca12a905235c3bc63aa3fae1ac71af26b457 |
| theory/gap3-proof/referee/ctrl_product.py | 43c11eea892e7f3e50f711a54b9f274497e7aef9d695a79e20cbd29743a443c2 |
| theory/gap3-proof/posthoc_shared_a/shared_a.py | 2319878fc3c30ecd782a1370e9f273df0e5d19df2904d02d0eea8d3f99191430 |
| theory/gap3-proof/posthoc_W6001/check_W6001.py | d6376b90770fde45e476aa20b88ee5611b081cb46ef119f53af4fd8181f68b78 |
| theory/gap3-proof/referee2/r2_chartA.py | 8610f2d42cf010e5e4626373f5d29c4290f61cdbd16bf5dc7e6d0b0600b32054 |
| theory/gap3-proof/referee2/r2_reduced.py | ff97a61353e49a4c18a375b407e843c56bff4c8126966e9b447ce3108dac814d |
| theory/mirror-proof/check_mirror.py | 26209b0ab294fd99c3de37238fbe039e99d99af0e278dacaeb530dbbc1828d28 |
| theory/mirror-proof/check_conj_odd_invariant.py | 08ad886f520cb3a59f951e6eadecc25a21179c13935c493e62ea3c68129d262d |

Sealed bars and verdict scripts: theory/BAR-MIRROR.md (55ca781f...), theory/BAR-GAP3.md (58ae0071...),
theory/BAR-C3FIN.md (009eb4f0...), theory/BAR-COUNT56.md (496ac409...), with verdict_mirror.py, verdict_gap3.py,
verdict_c3fin.py, verdict_count56.py and the amendment files. The full list of files to ship is in README.md.

**Record notes (disclosed).** The C3FIN settle row carries two ledger warnings because c3fin_assemble.py and
run_c3fin_A_main.sh were re-pinned between the first pin and the run; the hashes above are the final pins and match
the shipped files. The 168-chart record is the six .prog files sing/c3finA2_{A,Ar}_6001_{0,1,2}_0_0_28.prog (28 chart
lines plus DONE each); the main log keeps only a tail. Amendments 2 and 3 of seal e65ab9a2c4 appear in the ledger but
not in the running log. Prediction P2 of e65ab9a2c4 was worded as a count of planes but scored on solutions (Section 5,
note to the d = 3 row). The COUNT56 settle row (seal eecb132a19) carries a ledger "STALE" warning: results_count56.json
names the instrument hash 73ce3087cd..., which is not a ledger-pinned hash, because count56_sing.py was recorded only in
count56/PINS.md before the run (no ledger pin). The G1 failure of the three-qubit sealed test (seal 02eaf74b49) was
announced before the main data: amendment 914ddeb60b discloses that development seed 999 already showed 24 + 24
isolated extra 4-planes per cut, so G1 was expected to FAIL. In the sealed SNAP test (seal 6f1bfb264d; the "ten real
snapshots" failure of Section 6) the search instrument v1 stalled on one seed and was replaced by v2 (certify first),
pinned under a new path, with controls and all search outputs rerun on v2 and the same seeds, effort and definitions;
no amendment was written, and the ledger settle row flags the swap.

---

## 10. How we would attack the next level

**The next open question: two qutrits.** Do time-blind single-site purities fix a split of C^3 (x) C^3 up to the twin?
The three-qubit route does not carry over: at a qutrit cut the stray slices of the purity quartic form a
positive-dimensional family, so the argument "a stray slice cannot move" fails there. What we would reuse: the mirror
W = conj(B) B^-1 (Section 3), the certified global search that found exactly the true split and the twin at two qubits
(check M5, probe/mirror/m5_search.py), the exact mod-p rank and standard-basis machinery of theory/gap3-proof/scripts/,
and the full-spectrum argument for two equal parts (Section 3.5) as a control. First test: a pre-registered certified
multistart search on fresh two-qutrit worlds asking whether any third split matches all the purities. It is running
now and will be reported whether its prediction holds or fails.

**Four qubits.** A cut of one qubit against three is a 2 x 8 cut, where the conjectured stray count is 2d(d-1) = 112;
a cut of two qubits against two is a 4 x 4 cut and needs a new trichotomy in place of Step 2. Reuse: Checks A and B,
the one-world-suffices Lemma SPEC and the mod-p transfer of Section 4.3. First test: the analogues of D1-D3 and the
stray count at one 2 x 8 cut of one Gaussian-integer world.

**The general count 2d(d-1).** Write out the d x d analogues of D1-D3, show that they hold at one certified W for each
d (by semicontinuity, as in Lemma SPEC, that would give the generic statement), and push the exact count to d = 7 and
8 (the formula predicts 84 and 112) with theory/gap3-proof/count56/count56_sing.py unchanged.

---

## 11. Open doors

- **Describe the exceptional three-qubit worlds.** Theorem C holds outside a set Z that comes from semicontinuity, not
  from equations. Which worlds are the exceptions, and can a rival split actually appear there? *Status:* open as far
  as our dated search found (2026-12-05; arXiv, Zenodo, INSPIRE citation trails). *Start here:* the checkable
  conditions (G1)-(G3) of Section 4.1 and the scripts deg_check.py, c3fin_A2.py, c3fin_Z.py in
  theory/gap3-proof/scripts/. *Ceiling:* explicit equations for Z, or a proof that twin-only holds for every admissible
  three-qubit world.
- **Two qutrits from purities alone.** Do the purities of time-blind snapshots fix a split of two three-level systems
  up to the twin? Here the stray slices move in families, so the three-qubit argument breaks. *Status:* in progress by
  us (December 2026). *Start here:* PAPER.md Section 6, item 3; theory/gap3-proof/DERIV-QUTRIT.md;
  probe/mirror/m5_search.py. *Ceiling:* a twin-only theorem at 3 x 3, or an explicit third split showing that purities
  are not enough there.
- **The stray count for every d.** The number of stray solutions at a 2 x d cut matches the intersection number
  2d(d-1) for d = 3, ..., 6; is it exactly that for every d and a generic mirror? *Status:* open as far as our dated
  search found (2026-12-05; arXiv, Zenodo, OEIS, keyword searches). *Start here:* the Proposition of Section 5,
  theory/gap3-proof/count56/count56_sing.py and theory/gap3-proof/referee/count2d.py. *Ceiling:* a proof that a generic
  symmetric W has exactly 2d(d-1) distinct stray solutions for every d.
- **Four or more qubits.** The sealed checks include four-qubit worlds, where the twin reproduces every time-blind
  reading as the theorem says; whether it is the only impostor there was never tested. *Status:* UNTESTED observation
  from this work (four-qubit worlds in check M1, Section 3.6). *Start here:* probe/mirror/run_mirror.py (system
  2x2x2x2) and the Section 4 pipeline. *Ceiling:* twin-only for generic worlds of any number of qubits.
- **Handedness as the carrier of the missing bit.** From three parties on, a single handed (conjugation-odd) invariant
  read at one instant already tells the true split from its twin (Section 3.2). Does a world that starts with real
  amplitudes grow such handedness at first order in time? *Status:* UNTESTED observation from this work (drafted as a
  prediction, not run). *Start here:* theory/mirror-proof/check_conj_odd_invariant.py, the degree-12 invariant and its
  exact witness. *Ceiling:* a formula for the first-order growth of the odd invariant in terms of (H, psi).

---

## References

- [CPR] J. Cotler, G. Penington, D. Ranard, "Locality from the spectrum", Commun. Math. Phys. 368, 1267 (2019);
  arXiv:1702.06142.
- [SFD] Soulas, Franzmann, Di Biagio, arXiv:2512.07468v2 (Thm 3.9, footnotes 3 and 7).
- [St1] O. C. Stoica, "3D-Space and the preferred basis cannot uniquely emerge from the quantum structure",
  Adv. Theor. Math. Phys. 26(10), 3895-3962 (2022), doi:10.4310/ATMP.2022.v26.n10.a12; arXiv:2102.08620v9 (Def. 5).
- [St2] O. C. Stoica, arXiv:2603.07674v1 (Sec. 3.3, 4.2 Remark 2, 5.2).
- [St3] O. C. Stoica, "Does the Hamiltonian determine the tensor product structure and the 3d space?",
  arXiv:2401.01793v3 (Thm 1).
- [GPP] S. R. Garcia, E. Prodan, M. Putinar, "Mathematical and physical aspects of complex symmetric operators",
  arXiv:1404.1304 (Ex. 2.18, Lemma 2.16). <!-- numcheck: ignore -->
- [RSSS] E. Rabinovici et al., "On Krylov complexity", arXiv:2407.03866 (eq. 2.40).
- [DG] N. Dym, S. J. Gortler, "Low dimensional invariant embeddings for universal geometric learning",
  arXiv:2205.02956 (Thm 1.7, Thm 3.3).
- [Fro2] A. Guterman, A. Yurkov, "Linear maps preserving the Cullis' determinant. I", arXiv:2512.13437, Thm 1.1
  (restatement of Frobenius 1897 on determinant preservers; the 1897 original was not consulted).
- [EL] L. Evans, C.-K. Lai, "Conjugate phase retrieval on C^M by real vectors", arXiv:1709.08836v4 (abstract,
  Thm 2.5).
- [MM] M. McKague, M. Mosca, "Generalized self-testing and the security of the 6-state protocol", arXiv:1006.0150
  (TQC 2010 proceedings).
- [ST24] M. Balanzo-Juando, A. Coladangelo, R. Augusiak, A. Acin, I. Supic, "All pure multipartite entangled states
  of qubits can be self-tested up to complex conjugation", arXiv:2412.13266.
- [CST25] R. Chen, L. Mancinska, J. Volcic, "Beyond real: Investigating the role of complex numbers in self-testing",
  arXiv:2512.07160v2.
- [MBC] T. D. Ellison, D. Lee, Z. Li, A. Moharramipour, Y. Panahi, B. Yoshida, "Many-body chirality of topological
  stabilizer states", arXiv:2606.20472.
- [Kr] B. Kraus, "Local unitary equivalence of multipartite pure states", arXiv:0909.5152; Phys. Rev. Lett. 104,
  020504 (2010).
- [Kr2] B. Kraus, "Local unitary equivalence and entanglement of multipartite pure states", arXiv:1005.5295 (Sec. V-VI).
- [Wa] X. Wang, "Maximal linear spaces contained in the base loci of pencils of quadrics", arXiv:1302.2385 (Sec. 1).
- [Re] M. Reid, "The complete intersection of two or more quadrics", PhD thesis, Cambridge, 1972. Not consulted;
  cited through [Wa], ref. [10], as a pointer only.
- [Og] D. Ogle, "Joint Locality and Restricted Access: Exact Certificates in a Four-Qubit Model", Zenodo,
  doi:10.5281/zenodo.24519101 (2026).
- [Ri] M. Riakhovskiy, "Non-interacting clocks do not remove the clock ambiguity in finite Page-Wootters models",
  Zenodo, doi:10.5281/zenodo.24421506 (2026).
- [Sing] W. Decker, G.-M. Greuel, G. Pfister, H. Schoenemann, Singular 4.4.1, a computer algebra system for
  polynomial computations.
- [MKJ1] Moki & Julio, "Local maxima of the moment-map norm on a unitary orbit: a root-block sign test, mutual
  information, and Klyachko's cubicles", Zenodo, doi:10.5281/zenodo.23275890 (all versions; v1.1.1:
  10.5281/zenodo.24318414).
- [MKJ2] Moki & Julio, "Certified optimisation of the minimum-interaction qubit peel of 'Wave packets from the
  spectrum'", Zenodo, doi:10.5281/zenodo.23293218.
