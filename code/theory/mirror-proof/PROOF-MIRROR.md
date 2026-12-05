# PROOF-MIRROR: the time-reversed twin of a quantum world's parts

Proof reviewer, QMEREO lane MIRROR, 2026-12-04. Author line for any later write-up: Moki & Julio (AI-assisted).
This reviewer did not open probe/mirror/ and has seen no number from the compute reviewer. Read: theory/BAR-MIRROR.md,
theory/snap-proof/PROOF-SNAP.md (cited as [SNAP]), probe/reviewerB_snap/REPORT-B.md.

## In plain words

**The question.** Give a quantum world an energy operator H and one state psi. Soulas, Franzmann and Di Biagio (SFD)
showed you can then work out how the world splits into parts, just from how entangled a list of test states is.
A blind reviewer found that if the test states are built with real numbers only, a second split fits every reading.

**The analogy.** Film a game of billiards and hand someone the reel with no label saying which end is the start. Every
single frame is a perfectly good photograph. What they cannot tell from frames alone is which way to run the film.
The second split is the same world with the film run backwards.

**Magic-trick line.** Every quantum world carries a hidden mirror, built from nothing but H and psi; hold the world's
parts up to it and you get a second set of parts that passes every entanglement test you can pose without saying
which way time runs.

**What is proved.**
- The mirror is one object: the unique "time-reversal" operation theta that commutes with H and leaves psi alone. The
  bar's matrix W is theta followed by ordinary complex conjugation. All five bar claims (a)-(d) follow in a few lines.
  Claim (e) needs one correction (below).
- The twin is trivial exactly when the world is time-reversal symmetric in a way that respects the parts: proved in
  both directions, with one amendment the brief did not have (a swap of equal-sized parts is also allowed).
- The twin is the only extra split. Proved for two qubits for every admissible (H, psi); proved for two equal parts of
  any size (one textbook citation not opened); proved for 4, 6, 8, ... qubits for generic (H, psi). For three qubits
  and for unequal parts (2x3) it is proved only locally (no nearby impostors, exact rank certificate); the global
  count there is a GAP.
- Counts for two qubits: 19 random real readings fix the split up to the twin, 10 do so for a typical split, and one
  fixed list of 35 readings works for every world at once.
- One bit removes the twin: which way time runs. Forward-time readings do it for generic worlds; anything that reads
  the same forwards and backwards never does.

**The surprise.** Claim (e) in the bar says the twin matches *every* quantity that ignores local changes of basis.
That is false from three parts up. There are entanglement quantities with a built-in handedness (we exhibit one for
three qubits with exact integers) and the twin flips their sign. The correct statement: the twin matches everything
that is blind to both local basis changes and complex conjugation, which includes every spectrum of every reduced
state, so every entropy.

**What is not known.** Whether the twin is the only extra split for three qubits, 2x3, and single-site purities
alone at larger sizes (GAP-T2). Whether the Carroll-Singh selection steps we did not check are mirror-blind (GAP-CS).

**Where we are, and prior art.** For Hamiltonian-only locality (Cotler, Penington, Ranard) this twin is already in
the literature: they count "transposition" as the same system. What is new here is its exact form once a state is
added (theta), the triviality criterion, the uniqueness counts, and the role of time's direction.

**Why it matters.** It says precisely what a relational definition of "parts" can and cannot see: everything except
one bit, and that bit is the direction of time (equivalently, which square root of -1 is i).

---

## 0. Sources opened (with locators)

- [SFD] arXiv:2512.07468v2, HTML fetched 2026-12-04. Thm 3.9 and its proof; the remark right after the proof that
  entropies for polynomials with rational real and imaginary coefficients, (Q+iQ)[X], already suffice; next paragraph:
  the minimal set of vectors is stated to be open. A text search of the page for "conjugat", "antiunit",
  "time-revers", "transpos" returns nothing relevant: SFD do not discuss the twin.
- [St] Stoica, arXiv:2603.07674v1, HTML fetched 2026-12-04. Sec. 3.3 (Thm 1 and Remark 1 on Cotler et al.); Sec. 4.2
  including Remark 2; Sec. 5.2 (Remark 3); Sec. 5.3. The one direct quotation in this file is in Section 7.
  A text search for "antiunit", "time-revers", "transpos", "complex conj" returns nothing: the twin is not there.
- [CPR] Cotler, Penington, Ranard, arXiv:1702.06142 (PDF fetched 2026-12-04). Sec. 2: equivalence of TPSs with respect
  to H is defined up to local unitaries, permutations and transposition, with footnotes 3 and 4; Sec. 4 (the paragraph
  on duals) notes that without transposition every non-real-symmetric Hamiltonian would have a dual, its transpose.
- [CS] Carroll, Singh, arXiv:2005.12938 (PDF fetched 2026-12-04). Sec. III: linear entanglement entropy to order t^2,
  eq. (10); Sec. IV B: pointer entropy, eqs. (21)-(22); algorithm step 4, eq. (30): the Schwinger entropy is the larger
  of the two second time-derivatives at t = 0; step 5 minimises it.
- [SNAP] theory/snap-proof/PROOF-SNAP.md: Lemma 0 (Krylov matrix), Lemma 1 (model of TPS space, stabiliser = local
  unitaries), Lemma 3 (unitaries preserving product vectors), Lemma 4, Thm T1 (via Dym-Gortler Thm 1.7), Thm T2.
- NOT opened: a locator for "the singular locus of the variety of matrices of rank <= k is the variety of rank
  <= k-1" (or Frobenius 1897 / Dieudonne 1949 on determinant preservers). Used only for d >= 3 in Thm T2-B. **GAP-2
  (citation only).** [SNAP]'s GAP-0 (textbook citations for Dym-Gortler's ingredients) is inherited by the 19 and 10
  counts.

## 1. Setting

Hs = (x)_{i=1..n} C^{d_i}, N = prod d_i, n >= 2. C = complex conjugation in the product basis (antiunitary, C^2 = 1).
A_i = the site-i operator algebra. L = local unitaries (with a phase). A TPS is t = [V], V in U(N), with site algebras
V A_i V^dag ([SNAP] Sec. 1); the reference split T is [1]. "Admissible" (H, psi): H Hermitian with simple spectrum and
psi with nonzero overlap on every eigenvector, equivalently B = [psi, H psi, ..., H^{N-1} psi] invertible ([SNAP]
Lemma 0). The admissible set Adm is connected: its complement (degenerate H, or some overlap zero) has real
codimension >= 2.

An **antiunitary** K is antilinear with <Kx, Ky> = conj(<x, y>). A **local antiunitary** is K = l C with l in L
(equivalently a tensor product of single-site antiunitaries). For a split t with algebras {A_i^t} and an antiunitary K,
K(t) denotes the split with algebras K A_i^t K^{-1}; if t = [V] then K(t) = [K V C] (K V C is unitary and
K V A_i V^dag K^{-1} = (KVC) A_i (KVC)^dag because C A_i C = A_i).

## 2. T1: the Mirror Theorem

### Lemma M1 (the canonical time reversal of a world)
Let (H, psi) be admissible. There is exactly one antiunitary theta with theta H = H theta and theta psi = psi. It
satisfies:
1. theta^2 = 1.
2. theta is complex conjugation in the eigenbasis of H phased so that every <omega_j | psi> > 0.
3. theta (sum_k r_k H^k psi) = sum_k conj(r_k) H^k psi, i.e. theta = B C B^{-1} ("Krylov conjugation"). It is also
   conjugation in the Lanczos basis of (H, psi), in which H is a real symmetric tridiagonal matrix.
4. Fix(theta) = F := { R(H) psi : R a real polynomial } = B R^N, a real form of Hs (Hs = F + iF, real dimension N).
5. theta e^{-iHt} = e^{+iHt} theta, so theta psi(t) = psi(-t).
6. Covariance: theta_{U H U^dag, U psi} = U theta_{H,psi} U^dag for unitary U; and theta_{H, psi(s)} = e^{-iHs} theta e^{iHs}.

*Proof.* Existence: define theta by 2. With omega'_j = (c_j/|c_j|) omega_j, c_j = <omega_j|psi>, we get
psi = sum |c_j| omega'_j, so theta psi = psi, and theta H omega'_j = E_j omega'_j = H theta omega'_j with E_j real.
Uniqueness: an antiunitary commuting with a simple-spectrum H maps each eigenline to itself, theta omega_j =
e^{i a_j} omega_j. Then theta psi = sum conj(c_j) e^{i a_j} omega_j = psi forces e^{i a_j} = c_j/conj(c_j) (all
c_j != 0). 1 is clear from 2. For 3: an antilinear map commuting with H and fixing psi sends r_k H^k psi to
conj(r_k) H^k psi, and the Krylov vectors span. The Lanczos vectors are real-coefficient combinations of Krylov
vectors (the Gram matrix G = B^dag B has entries <psi|H^{j+k}|psi>, which are real), so they lie in Fix(theta), and
the matrix of H in an orthonormal theta-fixed basis is real symmetric. 4: by 3, v = B r is fixed iff r is real. 5:
antilinearity turns -i into +i. 6: both sides satisfy the defining properties. QED

So every admissible world has a time-reversal symmetry. It is usually not a local one.

### Theorem MIRROR (basis-independent)
Let (H, psi) be admissible, theta as in Lemma M1, t any split of Hs, and theta(t) its twin. Then:
- (i) For every vector v and every site subset S, the reduced state of v on S in the split theta(t) is the transpose
  (in suitable local bases) of the reduced state of theta v on S in t. So every quantity that is invariant under local
  unitaries and under complex conjugation, in particular the full spectrum of every reduced state, obeys
  f(theta(t), v) = f(t, theta v).
- (ii) For v in F (every real-R snapshot): f(theta(t), v) = f(t, v). The twin reproduces all real-R readings, for any
  number of readings, parties and dimensions.
- (iii) f(theta(t), psi(s)) = f(t, psi(-s)) for all s. The twin sees the entanglement history backwards.
- (iv) The worlds (H, psi, theta(t)) with clock s and (H, psi, t) with clock -s are isomorphic by the antiunitary
  theta. Also (H, psi, theta(t)) is unitarily isomorphic to (conj H, conj psi, t), conj taken in a product basis of t.
- (v) theta(theta(t)) = t.

The bar's objects, for t = T the reference split: **W = C theta**, i.e. W = conj(B) B^{-1}. Hence
- (a) W is unitary (a product of two antiunitaries). Moreover **W is symmetric: W^T = W** (from theta^2 = 1:
  C W C W = 1, so conj(W) = W^{-1} = W^dag), and every symmetric unitary arises from some admissible (H, psi).
- (b) W R(H) psi = C theta R(H) psi = conj(R(H) psi) for real R.
- (c) W H W^{-1} = C theta H theta C = C H C = conj(H).
- (d) W e^{-iHt} psi = C e^{+iHt} theta psi = conj(e^{+iHt} psi).
- T_W (algebras W^dag A_i W = theta C A_i C theta = theta A_i theta) is theta(T). Replacing C by any other local
  antiunitary l C replaces W by l W and leaves T_W unchanged; T_W does not depend on the choice of product basis.

*Proof.* (i) For a in A_S^t, the operator theta a theta lies in the S-algebra of theta(t), and
<v| theta a theta |v> = conj(<theta v| a |theta v>) = <theta v| a^dag |theta v> (antiunitarity, theta^2 = 1). The map
a -> theta a^dag theta is a linear anti-isomorphism of matrix algebras, so it carries the reduced density matrix of
theta v (split t) to the transpose of that of v (split theta(t)), up to a local unitary. Transposition preserves
spectra. (ii) theta v = v on F. (iii) Lemma M1.5. (iv) theta maps H to H, psi to psi, the algebras of t onto those of
theta(t), and e^{-iHs} to e^{+iHs}; for the second statement use the unitary l C theta with l C a local antiunitary of
t. (v) theta^2 = 1. (a)-(d) are displayed. QED

**Correction to bar claim (e).** "Every local-unitary-invariant quantity" is too strong for n >= 3. A polynomial
invariant I satisfies I(conj v) = conj(I(v)), so Im I is a local-unitary invariant that the twin *negates*.
Exact witness (theory/mirror-proof/check_conj_odd_invariant.py, three qubits, Gaussian-integer state, seed 9601,
degree 12: six copies of rho_23 contracted with the permutations (1,5,2,4,3,0) and (1,2,4,0,3,5)):
I(psi) = 2396731250 - 3566250 i, I(conj psi) = 2396731250 + 3566250 i. **[Lean candidate M-L1: this integer
identity, a sum of 4096 products.]** So that state is not local-unitary equivalent to its conjugate, and a reading of
Im I on real-R snapshots tells T from its twin. For two parties every local-unitary invariant is a function of the
Schmidt spectrum, so there (e) holds as written. Everything in the bar's fixed "Readings" (local spectra) is safe.

### Theorem TRIVIAL (when is there no twin?)
Let (H, psi) be admissible and t a split.
- (A) Labelled sites. theta(t) = t with every site matched to itself **iff** there is a local antiunitary K of t with
  K H K^{-1} = H and K psi = e^{ia} psi. In that case theta = e^{-ia} K, so theta itself is local.
- (B) SFD's sense (sites of equal dimension may be permuted). theta(t) = t **iff** there is an antiunitary
  K = (local antiunitary of t) o (permutation of equal-dimension sites) with K H K^{-1} = H and K psi = e^{ia} psi.
- (C) For n >= 2 the set of admissible (H, psi) with trivial twin, in sense (B), is closed and Lebesgue-null in Adm.

*Proof.* Take t = [1] by covariance. (A, <=) K' = e^{-ia} K is antiunitary, still local, commutes with H and fixes
psi; by uniqueness K' = theta. A local antiunitary l C maps each A_i onto itself. (A, =>) If theta A_i theta = A_i for
all i, the unitary V = C theta satisfies V A_i V^dag = C A_i C = A_i for all i, hence V in L ([SNAP] Lemma 1(b): a
*-automorphism of a full matrix algebra is inner; the argument does not use equal dimensions). So theta = C V is a
local antiunitary, and it commutes with H and fixes psi. (B) Same with V A_i V^dag = A_{sigma(i)}: then V P_sigma^{-1}
or its inverse normalises every A_i, so V in L P_sigma. (C) The condition is "W(H,psi) lies in the union of the
cosets L P_sigma", a closed real-analytic condition on the connected set Adm (W is a rational function of the real
coordinates). It fails somewhere: W ranges over all symmetric unitaries, and e.g. exp(i (pi/4) X(x)X(x)1) is a
symmetric unitary that is not a local unitary times a permutation. A real-analytic function on a connected open set
that is not identically zero has a null zero set. QED

Remarks.
1. The brief's wording (local K only) is correct for labelled sites and needs the permutation for SFD's unlabelled
   splits. Example: two qubits, K = C o SWAP. Then theta = C SWAP, W = SWAP, and the twin is the same split with the
   two sites exchanged (check B below: |W - SWAP| <= 8e-15).
2. A local antiunitary is a tensor product of site antiunitaries K_i, each squaring to +1 or -1 (the latter only for
   even d_i). So "real in a product basis" (bar M6, where W = 1 exactly) is not the only twin-free case: the two-qubit
   spin flip K = (sigma_y (x) sigma_y) C also qualifies (check B: W = sigma_y (x) sigma_y to 4e-13).
3. Check A (float64, 20 instances, sizes 2x2, 2x3, 2x2x2, 3x3, seeds 9101-9105): unitarity of W 6e-13; (b) 9e-14;
   (c) 1e-13; (d) 8e-14; theta^2 = 1 4e-13; theta equals the eigenbasis conjugation of Lemma M1.2 to 5e-13.

## 3. T2: is the twin the only ambiguity?

**Real data.** The readings on real-R snapshots are the readings on F. In an orthonormal theta-fixed basis F = R^N and
theta = conj, a split is t = [V] and its twin is [conj V].

### Proposition T2-0 (a fixed finite list, uniform in the world)
For site i, x -> Q_i(t, B x) (unnormalised purity, [SNAP] Sec. 1) is a real quartic form on R^N, for every t and every
admissible (H, psi). So any m = C(N+3, 4) real coefficient vectors r_1..r_m whose quartic Veronese matrix is
invertible (a condition on the list alone) carry exactly the same information as all real-R purity readings, for
every admissible (H, psi) and every t simultaneously. For two qubits m = 35. The same remark with complex
coefficients (forms of bidegree (2,2); m = (N(N+1)/2)^2, 100 for two qubits) answers [SNAP] Sec. 6 item 5: a single
finite list does work for all admissible (H, psi) at once. **[Lean candidate M-L2: C(7,4) = 35 and 10^2 = 100.]**

*Proof.* Q_i(t, v) is a Hermitian form in v (x) v; B x is real-linear in x; a quartic form is determined by its
values at a unisolvent set. For complex data, unisolvence for bidegree-(2,2) forms is preserved by the invertible
complex-linear map r -> B r, so one list serves every (H, psi). QED

### Theorem T2-A (two qubits: the twin is the only ambiguity, for every admissible world)
Let n = 2, d = 2, (H, psi) admissible, t and t' splits. If Q_1(t', v) = Q_1(t, v) for all v in F, then
t' is one of t, theta(t), each possibly with the two sites exchanged. In SFD's unlabelled sense: t' in {t, theta(t)}.

*Proof.* In theta-fixed coordinates let A_t(z) = mat(V^dag z) (a 2x2 matrix, linear in z in C^4) and c_t(z) =
det A_t(z), a quadratic form of rank 4, hence irreducible. For real x, Q_1(t, x) = |x|^4 - 2 |c_t(x)|^2 and
|c_t(x)|^2 = c_t(x) c_t*(x), where c_t*(z) := conj(c_t(conj z)) is the quadratic form with conjugated coefficients.
Two real polynomials equal on R^4 are equal on C^4, so c_t' c_t'* = c_t c_t* in C[z]. Unique factorisation gives
c_t' = lambda c_t or c_t' = lambda c_t*. The zero set of c_t is the set P(t) of product vectors of t; the zero set of
c_t* is theta P(t) = P(theta(t)). So P(t') = P(t) or P(t') = P(theta(t)), and [SNAP] Lemma 3(a) finishes. QED

(Check E, float64, 5 instances: the identity Q = |x|^4 - 2 c c* holds to 6e-14, rank of the quadric is 4, and c is
not proportional to c* generically.)

**Counts for two qubits (D = 9).** Let G be the group generated by the site swap and the twin map t -> theta(t). It
acts on the model T_mod of [SNAP] Lemma 1 by real-linear maps, the family p(t, r) = Q_1(t, B r), r in R^4, is
polynomial, G-invariant (Theorem MIRROR) and separates G-orbits (Theorem T2-A). Dym-Gortler Thm 1.7 and Thm 3.3, used
exactly as in [SNAP] T1, give:
- **2D+1 = 19 generic real readings determine the split up to the twin, among all splits, for every admissible world.**
- D+1 = 10 generic real readings do so for all splits outside a lower-dimensional set (this matches blind reviewer B:
  exactly 2 classes at m = 10, a continuum at m = 8).
- At least D = 9 are needed ([SNAP] T2(a) applies unchanged), and 35 fixed readings always suffice (T2-0).
**[Lean candidate M-L3: 2*9+1 = 19.]**

### Theorem T2-B (two equal parts of any size, spectra as readings)
Let n = 2, d_1 = d_2 = d, (H, psi) admissible. If det rho_1(t', v) = det rho_1(t, v) for all v in F (in particular if
the full local spectra agree), then t' in {t, theta(t)} up to exchanging the two sites.

*Proof.* As above with p_t(z) = det mat(V^dag z), an irreducible form of degree d: det rho_1 = p_t p_t* on F, so
p_t' is proportional to p_t or to p_t*. In the first case the unitary Phi = V'^dag V maps the variety of singular
d x d matrices onto itself, hence maps its iterated singular loci onto themselves; these are the varieties of rank
<= k (**GAP-2**, citation not opened; for d = 2 nothing is needed), down to rank <= 1, the product vectors. [SNAP]
Lemma 3(a) gives Phi in L or L SWAP. The second case gives the same for theta(t). QED

### Theorem T2-C (2k qubits, k >= 2, generic worlds)
Let Hs be n = 2k >= 4 qubits. There is a closed null set of admissible (H, psi) outside which the following holds
for the reference split T: if t' has the same determinant of the reduced state on S as T, for every v in F and every
S with |S| = k, then t' in {T, theta(T)} up to a permutation of sites. (Depends on T2-B at d = 2^k, so on GAP-2.)

*Proof.* By T2-B applied to each cut S | S^c, the unordered pair {A'_S, A'_{S^c}} equals {A_S, A_{S^c}} ("label T")
or {W^dag A_S W, W^dag A_{S^c} W} ("label theta"). If all labels are T, each site algebra of t' is an intersection of
one member from each pair, has dimension 4, and so is a site algebra of T; t' is T up to a permutation. All labels
theta: same for theta(T). Mixed labels: pick S with label T and S' (not S, not S^c) with label theta, and put
a = |S n S'|, 1 <= a <= k-1. A split t' would force either dim(A_S n W^dag A_{S'} W) >= 4^a, or both
dim(A_S n W^dag A_{S'} W) >= 4^{k-a} and dim(A_S n W^dag A_{S'^c} W) >= 4^a. These are closed algebraic conditions on
the symmetric unitary W. They fail at W_0 = exp(i (pi/4) X^{(x)n}): conjugation by W_0 fixes a Pauli string that
commutes with X^{(x)n} and multiplies the others by X^{(x)n} (full support, and S u S' is not everything), so the
intersection is spanned by the Pauli strings on S n S' with an even number of Y, Z letters: dimension 4^a / 2, and
likewise 4^{k-a}/2. Neither alternative holds. W_0 is attained by an admissible pair, W is real-analytic on the
connected set Adm, so the bad set is a proper analytic subset: closed and null. QED
**[Lean candidate M-L4: the number of Pauli strings on a sites with an even number of letters from {Y, Z} is 4^a/2.]**

### Proposition T2-D (no nearby impostors: exact rank certificate)
Let J be the Jacobian at the reference split of the purity readings of m real-R snapshots ([SNAP] Lemma T2-J). Its
entries are integer polynomials in the real coordinates of (H, psi, r). Exact computation with Gaussian-integer
(H, psi) and integer real coefficients (theory/mirror-proof/check_mirror.py D, seed 9501, p = 2^61 - 1):

| system | D | real-coefficient vectors | scalar readings | rank mod p |
|---|---|---|---|---|
| 2x2 | 9 | 9 | 9 | 9 |
| 2x2 (control, seed 9502) | 9 | 12 | 12 | 9 (capped at D) |
| 2x2x2 | 54 | 18 | 54 | 54 |
| 3x3 | 64 | 64 | 64 | 64 |

So rank_Q J = D at these points, hence for almost every (H, psi, r) ([SNAP] T2-J items 3-4). **For 2x2, 2x2x2 and
3x3, D generic real purity readings pin the split locally: the set of splits matching the real data is discrete near
T, and by compactness and semi-algebraicity generically finite.** The twin is one of its points.
**[Lean candidate M-L5: rank 9 of the explicit 9 x 16 integer matrix, seed 9501.]**

### GAP-T2 (what is not proved)
- Three qubits; unequal parts (2x3); any system when the only readings are single-site purities and n >= 3 or d >= 3:
  "exactly two" is NOT proved. Proved there: the twin exists, and the ambiguity is locally (generically finitely)
  rigid where T2-D was run. 2x3 was not run in T2-D.
- No obstruction was found. A concrete route: after complexification the data are the quartics
  E_i(z) = mu_i(V^dag z) . mu_i(V^T z) (mu_i = the 2x2 minors across the cut i | rest). The complex hypersurface
  E_i = 0 contains the two families of linear spaces a (x) C^{N/d} coming from t and from theta(t). Showing these are
  its only linear subspaces of that dimension would give the theorem. UNTESTED.
- The "2D+1 real readings up to the twin" count is proved for two qubits only. For the other proved cases (T2-B,
  T2-C) the same Dym-Gortler step goes through once determinant readings replace purities; I did not write it out.
  **GAP-T2-count.**

## 4. T3: the arrow of time

### Theorem ARROW
Let (H, psi) be admissible, T a split, psi(s) = e^{-iHs} psi, and f any reading invariant under local unitaries and
conjugation.
- (i) f(theta(T), psi(s)) = f(T, psi(-s)) for every s.
- (ii) **Time-blind data never remove the twin.** F is the real span of the time-symmetric states cos(Hs) psi =
  (psi(s) + psi(-s))/2 and sin(Hs) psi = (psi(-s) - psi(s))/(2i). All readings on F agree for T and theta(T). More
  generally a data set that is unchanged when every s is replaced by -s (for instance the unordered pairs
  {f(psi(s_k)), f(psi(-s_k))}) is identical for T and theta(T).
- (iii) **Forward data generically remove it.** Let Delta(s) = Q_1(T, psi(s)) - Q_1(T, psi(-s)). Outside a closed null
  set of admissible (H, psi): Delta is not identically zero, so its zeros are isolated, and one forward reading at
  any time s > 0 off a discrete set already separates T from theta(T). For each fixed s_0 != 0, Delta(s_0) != 0
  outside a closed null set of (H, psi).
- (iv) **One bit.** In every case where Section 3 proves "twin only", the real data plus the sign of one odd quantity
  (for instance the sign of dQ_1/ds at s = 0, generically nonzero) determine T. Conversely the real data leave that
  sign free. So the information missing from time-blind entanglement data is exactly one bit, the orientation of
  time; equivalently the choice between i and -i relative to the real form F, since theta is conjugation across F.

*Proof.* (i) is MIRROR(iii). (ii) cos(Hs) and sin(Hs) are real power series in H, so these vectors lie in F; their
derivatives at s = 0 give all H^k psi, so they span F. Then MIRROR(ii) and (i). (iii) Q_1(T, psi(s)) is real-analytic
in s and Delta'(0) = 2 dQ_1/ds(0), a polynomial in the real coordinates of (H, psi). It is not the zero polynomial:
for psi = a|00..0> + b|110..0> with a, b real, dQ_1/ds(0) = 4ab(a^2 - b^2) Im<00..0|H|110..0>, which is 24 at
a = 2, b = 1, matrix element i (rho_1 = diag(a^2, b^2), and the rate of change of its first entry is
2ab Im<00..0|H|110..0>). **[Lean candidate M-L6: this value 24; exact check in check_mirror.py C.]** A nonzero
polynomial is nonzero off a closed null set. For fixed s_0: (H, psi) -> Delta_{H,psi}(s_0) is real-analytic on the
connected set Adm; if Delta_{H*,psi*} is not identically zero, choose c with Delta_{H*,psi*}(c s_0) != 0; then
(cH*, psi*) is an admissible point where the function is nonzero. (iv) By (i) the odd quantity has opposite signs in
T and theta(T), and the real data fix the pair {T, theta(T)}. QED

(Float check: a random two-qubit instance, seed 9301, has Q(+0.37) - Q(-0.37) = +0.059.)

**Honest boundary of (iv).** For n >= 3 the direction of time is not the only carrier of that bit: a handed invariant
such as Im I of Section 2, read at a single instant, also fixes it. Both need to know which root of -1 is i.

### Remark for the arrow-of-time reader (Carroll's themes), without overclaiming
- psi itself lies in F, so T and its twin assign the *same* entanglement to the present state. They differ about
  which half of the history is the future.
- If entanglement is at a minimum at s = 0 (a "low-entropy moment"), it grows away from s = 0 in both splits. The
  twin does not reverse a thermodynamic arrow anchored at that moment; it exchanges the two (generically unequal)
  branches of the history. If the low-entropy moment sits at s_0 != 0 for T, it sits at -s_0 for the twin.
- What the theorem says is narrow: relational entanglement data fix the parts up to this exchange, and a
  time-orientation fixes the rest. It is a finite-dimensional statement about one (H, psi). It does not derive an
  arrow of time, says nothing about why the past was low-entropy, and does not touch CPT.

## 5. T5: where else

### Proposition T5-CPR (the twin is CPR's transposition; locality cannot see it) PROVED, and KNOWN in that setting
For any antiunitary theta' commuting with H (the theta of any psi; they form one orbit under the torus of unitaries
commuting with H), W' = C theta' satisfies W' H W'^dag = conj(H) = H^T. So H written in the twin split is the
transpose of H written in T: same support of every term, same interaction graph, same k-locality, same spectrum. Any
criterion that depends only on the locality structure of H in a split cannot separate T from the twin. The twin is
equivalent to T in CPR's sense by definition: their equivalence relation includes transposition ([CPR] Sec. 2 and
footnotes 3-4), and their Sec. 4 remarks that otherwise every non-real-symmetric Hamiltonian would have its
transpose as a dual. So for Hamiltonian-only locality **the twin is prior art**. What the state adds: psi picks one
representative theta out of the torus orbit, which makes the twin a single split rather than a torus class.
The H-only twin is trivial iff H^T = l H l^dag for some l in L (times a permutation); Theorem TRIVIAL with psi dropped.

### Proposition T5-CS (Carroll-Singh) PARTLY PROVED
For a bipartition and any product state phi, the linear entanglement entropy of e^{-iHs} phi in the twin split equals
that of e^{+iHs} (theta' phi) in T, and likewise the pointer entropy with the observable O replaced by
theta' O theta'. Their second derivatives at s = 0 are even in s, so the quantity in [CS] eq. (30) takes the same
value on (T, phi, O) and on (twin, theta' phi, theta' O theta'). **GAP-CS:** I did not check that [CS]'s choice of
candidate pointer observables and states (their algorithm steps 1-3) is carried into itself by theta'. If it is,
their minimisation cannot separate a split from its twin. Since their input is H alone, the relevant statement is
the torus-class one of T5-CPR.

## 6. Fairness to SFD

Theorem 3.9 of [SFD] stands: with complex coefficients the readings cover all of Hs, not just F, and for generic
worlds the twin fails them (ARROW(iii), and bar control C1). Their countable version uses (Q+iQ)[X]; the "i" is
doing real work there. Had they written Q[X], the theorem would be false by exactly the twin.

## 7. T4: fairness to Stoica

- Stoica's Remark 2 (Sec. 4.2 of [St]) builds the eigenbasis with positive overlaps on psi and observes that
  "H and |psi> determine a unique basis of H" ([St] Sec. 4.2, Remark 2; symbols transliterated). That basis is
  exactly the one in which our theta is complex conjugation (Lemma M1.2). He had the mirror's frame in hand. He does
  not take the conjugation, and the twin appears nowhere in his text.
- His non-uniqueness theorem (Sec. 3.3, Thm 1) is about constructions from H alone and rests on the continuous
  symmetry group of H. That is a different, continuous ambiguity, and psi removes it, as he himself grants in Sec. 4.
- A precise statement in the spirit of his horn that IS true: *if the constraints are restricted to
  real-coefficient polynomials, or to any time-blind data, SFD's construction does not single out one split; it
  leaves exactly two (where Section 3 proves it), exchanged by time reversal.* This is a discrete, two-element
  non-uniqueness, not the exponential family he describes, and it disappears with the complex coefficients SFD
  actually use. So the twin does not vindicate his claim as written. It does support a weaker moral close to his
  Sec. 5.2: what is needed beyond (H, psi) and time-blind relational data is a fact about time.
- His remark (Sec. 3.3, Remark 1) that CPR's result concerns the form of H rather than a unique split is consistent
  with T5-CPR.

## 8. Status ledger

| item | status |
|---|---|
| Lemma M1, Theorem MIRROR, bar claims (a)-(d), W = C theta, W symmetric | PROVED |
| Bar claim (e) | PROVED for conjugation-even readings (all reduced spectra); FALSE as worded for n >= 3 (exact witness) |
| Theorem TRIVIAL (A), (B), (C) | PROVED (uses [SNAP] Lemma 1(b)) |
| T2-0 uniform finite list (35 real / 100 complex for two qubits) | PROVED |
| T2-A two qubits, every admissible world; counts 19 / 10 / >= 9 | PROVED (19 and 10 inherit [SNAP] GAP-0) |
| T2-B d x d with spectra | PROVED for d = 2; d >= 3 modulo GAP-2 (citation) |
| T2-C 2k qubits, generic worlds, balanced-cut spectra | PROVED modulo GAP-2 |
| T2-D local rigidity from real data, 2x2, 2x2x2, 3x3 | PROVED (exact rank mod p) |
| Three qubits, 2x3, purities only at larger size: "exactly two" | **GAP-T2** |
| 2D+1 count beyond two qubits | **GAP-T2-count** |
| Theorem ARROW (i)-(iv) | PROVED ((iv) wherever "twin only" is proved) |
| T5-CPR | PROVED; KNOWN in CPR (transposition) |
| T5-CS | second-order quantities PROVED mirror-even; selection steps **GAP-CS** |

Lean candidates: M-L1 (handed invariant, exact integers), M-L2 (35 and 100), M-L3 (19), M-L4 (Pauli count 4^a/2),
M-L5 (rank 9 of a 9 x 16 integer matrix), M-L6 (the value 24). Also the algebraic identity behind (a): if G = B^dag B
is real then (conj(B) B^{-1})^dag (conj(B) B^{-1}) = 1; at N = 2 this is a polynomial identity over Q.

Scripts (this reviewer, seeds 9101-9601, all under memcap, each under one second to a few seconds):
theory/mirror-proof/check_mirror.py (sections A, B, C, E; D with arguments n d) and
theory/mirror-proof/check_conj_odd_invariant.py.

UNTESTED curiosities for the lead:
1. W is always a symmetric unitary, and reviewer B's two-qubit classes were also symmetric unitaries (Cartan AI). The twin
   map may be the Cartan involution of U(N)/O(N) in disguise.
2. For n >= 3 a handed entanglement invariant fixes the time-orientation bit at a single instant. Whether "handedness
   of entanglement" and "direction of time" are interchangeable resources in general is open.
3. The bar's M6 covers only real worlds; spin-flip-symmetric worlds and C.SWAP worlds are also twin-free and are not
   real in any product basis (Theorem TRIVIAL, remarks 1-2).
