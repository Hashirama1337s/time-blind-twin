# PROOF-GAP3-v4: twin-only reconstruction of a three-qubit split from time-blind data

**Headline.** For almost every three-qubit Hamiltonian and state, time-blind (real-coefficient) snapshot purities
determine the qubit split up to its time-reversed twin and nothing else (computer-assisted proof, exact certificates on
one world).

Revision reviewer, QMEREO lab, 2026-12-05. Authors: Moki & Julio (AI-assisted).
Supersedes PROOF-GAP3-v3.md (kept unchanged). Applies REFEREE-GAP3-2.md items 3, 4, 5, 6, 8, 9, 10 and its prior-art
note (map in Section 11b); v3's answers to REFEREE-GAP3-1.md are kept (Section 11).
Input: the certified computation of BAR-C3FIN (seal e65ab9a2c4; amendment seals AMEND1 1abc8ee3cb, AMEND2 c19a7a1c51,
AMEND3 51e647eaba; lab seal ledger; verdict REPORT-C3FIN.md: P1 HOLDS 12/12, P2 HOLDS 5/5
(count of Prop-E solutions), N1 PASS, K1 PASS, CONTROLS PASS), plus two POST HOC record checks run by this reviewer
(posthoc_shared_a/, posthoc_W6001/; Sections 7 and 8).
Labels: **PROVED** (a written proof, here or in a cited lab file), **CERTIFIED** (an exact finite computation mod p
whose meaning is a unit-ideal or rank statement, transferred to characteristic 0 by Section 3.3), **CITED** (proved in
another lab file, not re-proved here), **NUMERICAL**, **CONJECTURED**, **NOT PROVED**.
Cited lab files: [NOTE] = theory/gap3-proof/NOTE.md; [MIRROR] = theory/mirror-proof/PROOF-MIRROR.md;
[SNAP] = the SNAP lemmas as used in [NOTE]; [v2] = PROOF-GAP3-v2.md; [AM1] = theory/BAR-C3FIN-AMEND1.md;
[AM2] = theory/gap3-proof/BAR-C3FIN-AMEND2.md; [AM3] = theory/gap3-proof/BAR-C3FIN-AMEND3.md; [REF1] = REFEREE-GAP3-1.md;
[REF2] = REFEREE-GAP3-2.md.

---

## In plain words

Take a world of three qubits. You can only take "time-blind" snapshots of it: pictures that cannot tell a film run
forward from the same film run backward. From each snapshot you record one number per qubit: how mixed that qubit is.

The question: do these numbers tell you how the world is cut into its three qubits?

They can never tell you everything. Every such world has a time-reversed twin. The twin cuts the world in a different
way, but gives exactly the same snapshot numbers. That was proved earlier (the Mirror theorem).

So the best you can hope for is: "the true cut, or its twin, and nothing else." This note proves exactly that, for
almost every three-qubit world.

An everyday picture: a sculpture and its mirror image cast the same shadows from every lamp. We prove that, for almost
every sculpture of this kind, no third sculpture casts those shadows.

How it works, in four steps.
1. Any rival cut would have to hide a whole one-parameter family of flat slices inside one fixed polynomial surface.
2. Slices come in three kinds. Two kinds are fully classified by a written proof plus exact certificates (D1-D3,
   Section 3): they give only the true family, the twin family, and a finite number of loose slices (24 solutions of
   each kind per cut at every tested world; we explain why 24).
3. The third kind is ruled out by four exact computer checks on one specific world. All twelve checks (four checks,
   three cuts) came out empty.
4. A general argument shows that one good world is enough: what holds there holds for almost every world.

**Magic-trick line.** The time-blind fingerprint of a three-qubit world hides 24 + 24 stray solutions per cut,
observed at every tested world, yet they can never team up into an impostor: a stray slice cannot move, and an
impostor's slices must.

**Ceiling line.** "Up to the twin" cannot be improved, because the twin always fits. What is still missing: the
exceptional worlds form a measure-zero set that we do not describe by equations; only one specific world (6001) is
proved twin-only by itself; and nothing here goes beyond three qubits.

---

## 0. Status in one table

| Statement | Status |
|---|---|
| Theorem C: generic three-qubit worlds are twin-only for real-snapshot single-qubit purities | **PROVED (computer-assisted: trusts Singular std/kbase/reduce; 1 of 168 Check-A charts independently replicated)** |
| Theorem B: twin-only for every world satisfying (G1), (G2) "C3*-locus finite", (G3) | **PROVED** |
| Corollary: world 6001 itself is twin-only | **PROVED** (CERTIFIED inputs; cached W(6001) checked against a fresh build, Sec. 7) |
| Lemma C1+, Prop. T-section (C1/C2 loci = T-/twin curve + finite set) | **PROVED** |
| Lemma SPEC (one world suffices) + char-p transfer | **PROVED** |
| Curve trichotomy for the C3* locus + Lemma Z | **PROVED** |
| (G2) at world 6001, cuts 0, 1, 2 | **CERTIFIED** (BAR-C3FIN P1, 12/12) |
| Intersection number 2d(d-1) | **PROVED** (a computation) |
| "#extra C1 solutions = 2d(d-1) for generic W" at d = 4 | **PROVED** under stated simplicity hypotheses; observed 24 everywhere |
| "solutions = distinct planes" (no shared a) on the N1 and P2 worlds | **POST HOC check** (Sec. 8): no shared a in 30/30 (world, prime, case) rows |
| Same for general d | **CONJECTURED** (evidence d = 3, 4 (d = 2 float only)) |

---

## 1. Setting and scope

**Worlds.** A three-qubit world is (H, psi) on C^8 = C^2 (x) C^2 (x) C^2, H Hermitian. It is *admissible* if H has
simple spectrum and psi has nonzero overlap with every eigenvector; equivalently B = [psi, H psi, ..., H^7 psi] is
invertible ([MIRROR] Sec. 1, citing [SNAP] Lemma 0). Adm denotes the admissible set, an open subset of a real vector
space. **Adm is connected** (CITED: [MIRROR] Sec. 1, "its complement has real codimension >= 2").

**The twin.** theta = B C B^-1 is the unique antiunitary with theta H = H theta, theta psi = psi; the twin split is
theta(T) (CITED: [MIRROR] Lemma M1, Theorem MIRROR). W := C theta = conj(B) B^-1 is a **symmetric unitary**, and
**every symmetric unitary arises from some admissible world** (CITED: [MIRROR] Theorem MIRROR (a)). W is a rational
function of the real coordinates of (H, psi) with denominator a power of det B, so W: Adm -> Sym_8(C) is real-analytic.

**Data.** F = {R(H) psi : R a real polynomial} (the real snapshots). For a split t' and a site i, the datum is the
purity Tr(rho_i^2) of qubit i of t' as a function of v in F.
*Scope note* ([REF1] item 5). For a pure state of three qubits the reduced state of the two-qubit block {j, k} has the
same nonzero spectrum as the reduced state of the remaining qubit i (Schmidt decomposition across the cut i | jk). So
the three single-qubit purities already contain the purities of **all** bipartite cuts; "single-qubit purities" loses
nothing for pure three-qubit states.

**Cuts and the quartic.** For a cut S (one qubit vs the other two), write u in C^8 in the (site S value, rest)
ordering, M(u) the 2x4 reshaping (rows x^T, y^T), W_sr the correspondingly permuted W (still symmetric),
N(u, v) = M(u) M(W v)^T (2x2), N(u) = N(u, u), and
  **B(u, v) = N(u, v) + N(v, u)** (symmetric bilinear, 2x2-valued; this is the polarisation of N, so N(u + v) =
  N(u) + B(u, v) + N(v)),
  E_S = det N (a quartic form on C^8).
[NOTE] Sec. 1 (CITED): a split t' fits the real data of cut S iff E_S^{t'} = E_S^T.
F_S(W) := Fano scheme of 4-planes L in C^8 with E_S|_L = 0, inside G(4,8).
T-curve = {a (x) C^4 : a in P^1}; twin curve = {W^-1(a (x) C^4) : a in P^1}.

**Trichotomy of a slice (PROVED, [v2] Sec. 1).** For L in F_S, N|_L = c r^T with c, r linear maps L -> C^2 (UFD
argument, [NOTE] Sec. 2). At least one of the following holds (C1 and C2 can hold together, e.g. when N|_L = 0;
C3* excludes both):
- C1: a constant gamma != 0 with gamma^T N|_L = 0 (includes N|_L = 0);
- C2: a constant delta != 0 with N|_L delta = 0 (C2 for W is C1 for W^-1 on W L, since N_{W^-1}(W u) = N_W(u)^T);
- C3*: c and r both linear of rank 2 ("degree (1,1)").
The C1- and C2-loci are closed in F_S (projections of closed incidence sets along P^1), so the C3*-locus is open in
F_S, in particular constructible.

**Base field.** Sections 2-5 work over an algebraically closed field k of characteristic != 2 (C, Q(i)-bar or
F_p-bar). [REF1] item 1: Lemma C1+ needs k algebraically closed; this is now stated.

---

## 2. Lemma C1+ (PROVED)

Notation for C1 at gamma: a with gamma^T a = 0, b with gamma^T b = 1, u = a (x) w0 + b (x) w1. Then
gamma^T N(u) = (F_e1, F_e2), F_eps(w0, w1) = w1^T P(eps, a) w0 + w1^T Q(eps, b) w1, with
**P(eps, a) = sum_{j,k} eps_j a_k W_jk**, Q(eps, b) = sum_{j,k} eps_j b_k W_jk (W_jk the 4x4 blocks of W_sr).
C1 planes at gamma = common isotropic 4-planes of the pencil {F_eps}; Pi_gamma = {w1 = 0} = a (x) C^4 is one.

**Lemma C1+.** Fix a. Suppose (D1_a) det P(eps, a) is not identically zero in eps, and (D2_a) rank P(eps, a) >= 3
for every eps. Let eps_0 with P(eps_0, a) invertible, eps_1 independent of it, T := P(eps_1, a) P(eps_0, a)^-1 (cyclic:
every eigenvalue has a one-dimensional eigenspace). Then
(a) every common isotropic 4-plane is L_K for a T-invariant subspace K of C^4, with at most one plane per K; hence
    there are at most prod_k (m_k + 1) <= 16 of them (m_k = Jordan block sizes of T);
(b) K = C^4 gives Pi_gamma;
(c) if T has 4 distinct eigenvalues t_j with left eigenvectors r_j, the plane L_K for K = span{e_i : i not in J}
    exists iff d_j := r_j^T (Q(eps_1) - t_j Q(eps_0)) r_j = 0 for all j in J.

*Proof.* Unchanged from [v2] Sec. 2 (referee verdict: CORRECT). Put w1 = y, w0 = P(eps_0)^-1 x; then
F_A = y^T x + y^T Q_A y, F_B = y^T T x + y^T Q_B y. For a common isotropic L, K := L cap {y = 0}; the polar forms give
y(L) perpendicular to K + TK, and dim y(L) = 4 - dim K, so K is T-invariant and y(L) = K^perp =: U. Then
L = {(Phi(y) + k, y)} with Phi: U -> C^4/K, and isotropy is affine-linear in Phi; the difference delta of two solutions
is an antisymmetric form on U with delta(T'y, y') = delta(y, T'y') (T' = T^T|_U, cyclic), hence symmetric (via a cyclic
vector), hence zero (char != 2). A cyclic operator with Jordan blocks m_k has exactly prod (m_k + 1) invariant
subspaces. (b) is K = C^4. (c): diagonalise T; the diagonal of the second isotropy equation is t_j Q_A,jj - Q_B,jj = 0,
i.e. d_j = 0; off-diagonal entries are solved uniquely since t_i != t_j. QED

Possible classical credit: M. Reid's 1972 thesis on intersections of quadrics (suggested by [REF1]; NOT OPENED). No
source was found for the exact statement; the proof above is self-contained.

---

## 3. The C1 and C2 loci (PROVED given D1-D3; D1-D3 CERTIFIED for the bar worlds)

### 3.1 Conditions
Each is "a bihomogeneous system on P^1 x P^1 (or P^1 x P^1 x P^3) has no solution":
- **D1**: for every a in P^1, det P(., a) is not identically zero.
- **D2**: rank P(eps, a) >= 3 for all (eps, a) in P^1 x P^1.
- **D3**: at one a_0, the binary quartic det P(., a_0) has 4 distinct roots and all four d_j(a_0) != 0.
- D1'-D3': the same for W^-1 (case C2).
D1, D2 are closed-set-emptiness conditions on a proper family, hence Zariski-open in W. D3 is open as well: the set
of (W, a_0) where it holds is open, and its image under the flat projection to W-space is open ([REF1] item 2). What the
certificate checks is D3 at the fixed a_0 = (1, 2) with b_0 = (0, 1) (det[a_0 b_0] = 1).

### 3.2 Proposition T-section (bound corrected)
**Proposition.** If D1-D3 hold, the C1-locus of cut S is the T-curve plus a **finite** set; more precisely the number
of C1 planes other than the Pi_gamma is at most
  **sum over regular a of (2^{k_a} - 1)  +  15 * #{non-regular a}**,
where a is *regular* if det P(., a) has 4 distinct roots, and k_a is the number of j with d_j(a) = 0 at a regular a
(both sums are finite). If D1'-D3' hold, the C2-locus is the twin curve plus a finite set (same bound for W^-1).
[v2]'s bound "24 + 16 #{non-regular a}" was wrong ([REF1] item 2): a regular a with k_a zeros carries 2^{k_a} - 1
extra planes (every nonempty J inside the zero set), and a non-regular a carries at most 16 - 1 = 15 extra planes
(Lemma C1+(a), minus Pi_gamma).

*Proof.* Y1 = {(a, L) : L a C1 plane at gamma = a^perp} in P^1 x G(4,8) is closed. By D1, D2 and Lemma C1+ every fibre
over a is finite. Spectral curve C = {(eps, a, r) : r^T P(eps, a) = 0} in P^1 x P^1 x P^3: by D2, r is unique over
each point of Gamma = {det P = 0} in P^1 x P^1, so C is a curve isomorphic to Gamma; by D1 no component of C lies over
a single a, so every component dominates P^1_a. d (Section 7) is a section of a line bundle on C; if it vanished
identically on a component, every regular a (in particular a_0) would have some d_j = 0, contradicting D3. So the
regular a with k_a > 0 are finitely many; the non-regular a are the zeros of a discriminant that is not identically
zero (by D3), hence finitely many. At every other a the fibre of Y1 is {Pi_gamma} (Lemma C1+(c) with J empty). The
count follows from Lemma C1+ (a), (c). A one-dimensional component of Y1 has finite fibres over P^1_a, so it dominates
P^1_a and its generic point is (a, Pi_gamma): it is the T-section. The fibre of Y1 -> G(4,8) over L is one point or
all of P^1 (when N|_L = 0); the latter cannot occur along a curve of L's (Y1 would then be 2-dimensional). Projecting,
the C1-locus is the T-curve plus a finite set. For C2 apply the same to W^-1 and map by W^-1. QED

### 3.3 Base ring and transfer to characteristic 0 (corrected, [REF1] item 3)
The bar worlds have Gaussian-integer (H, psi) (BAR-GAP3 generator; probe/gap3/gap3lib.py `world` builds the exact
Krylov matrix B with entries in Z[i]). So W = conj(B) B^-1 has entries in Q(i). For a prime p = 1 mod 4 choose iota
with iota^2 = -1 mod p and let **pi = (p, i - iota)**, a prime of Z[i] with residue field F_p; the base ring is the DVR
**Z[i]_(pi)**. W is **pi-integral** whenever det B is a pi-unit, which the code guarantees: `inv_mod_mat` either
inverts B mod pi or raises (it succeeded for every world used). Both primes used, p1 = 1073741833 and
p2 = 1073741857, are 1 mod 4.
**Transfer principle (PROVED).** Let X be a projective scheme over Z[i]_(pi). (i) If the special fibre X_{F_p-bar} is
empty, then X -> Spec Z[i]_(pi) has closed image not containing the closed point, so the image is empty and
X_{Q(i)-bar} (hence X_C) is empty. (ii) If the special fibre has dimension <= 0, so does the generic fibre: an
irreducible component of positive dimension of the generic fibre has a flat closure over the DVR, proper, whose special
fibre is nonempty of the same dimension. A unit-ideal answer in every affine chart of a chart cover is emptiness of the
special fibre (the charts cover the F_p-bar points). **One prime suffices** for each certificate; the second prime is
a replication only.
**Lift of the random coefficients ([REF2] item 3).** Every coefficient that the certificates draw at random mod p is
an integer in [0, p-1] (numpy `integers(1, p)` in the code) and is read as that integer in Z, hence in Z[i]_(pi).
This covers the fixed a_0 = (1, 2), b_0 = (0, 1) of D3, the Pluecker form p of Check A (default_rng([seed, cut,
prime_index, 77])), and G_t, Psi_t of Check B(b) (default_rng([seed, cut, pi, 91])). So each scheme above is defined
over the DVR, and 3.3(i)-(ii) apply to it. The characteristic-0 arguments only need *some* hyperplane D_K and *some*
test vectors v_t, so fixing these lifts costs nothing.

### 3.4 Certificate D1-D3 (CERTIFIED)
scripts/deg_check.py (hash 9ef8e042fa), log deg_check.log, out_deg.json: for each (world, cut, prime) Singular decides,
in every affine chart of P^1 x P^1 (resp. charts of r in P^3), whether the ideal of the failure locus is (1):
D2 = 3x3 minors of P; D1 = the 5 eps-coefficients of det P; D3regular = det P(., a_0) and its two partials; D3 = the
system r^T P(eps, a_0) = 0, r^T Q(eps, b_0) r = 0. Result: **all of D1, D2, D3regular, D3 and D1'-D3' hold for worlds
6001-6005 x cuts 0, 1, 2 x primes p1, p2 (30/30 rows)**. By 3.3, D1-D3, D1'-D3' hold over C for these W.
Built-in negative controls (must print 0, did in all 30 rows): "rank P >= 4 everywhere" (false) and "eigenvectors exist
without the d-equation" (the system without r^T Q r = 0 is solvable).
**Planted-failure control** ([REF1] item 3, added to the record): referee/ctrl_product.py (hash 43c11eea89) runs the
same Singular script on a product W = W_S (x) W_R mod p1, for which P(eps, a) = (eps^T W_S a) W_R has rank 0 on a curve.
Predicted and observed (rerun 2026-12-05 by this reviewer, log referee/ctrl_product.log, < 1 min): **D2 = 0, D3regular = 0,
D3 = 0, D1 = 1** (for W and W^-1), while a random symmetric W mod p1 gives all four = 1. So the instrument does report
failures when they are planted.

**Consequence (PROVED).** For every W satisfying D1-D3, D1'-D3' for a cut S (in particular all bar worlds, all cuts),
the C1- and C2-loci of F_S(W) are the T-curve and the twin curve plus finitely many planes.

---

## 4. One world suffices (Lemma SPEC) (PROVED; fixes (a)-(d) of [REF1] item 4)

Let P = Sym_8(C) cap GL_8, Phi = {(W, L) : E_S^W|_L = 0} in P x G(4,8) (closed, projective over P),
Phi_T = P x T-curve, Phi_th = {(W, W^-1(a (x) C^4))} (both closed, isomorphic to P x P^1, flat over P),
Phi' = closure of Phi \ (Phi_T u Phi_th).

**Lemma SPEC.** Suppose at one W_0 in P, for the cut S: (i) F_S(W_0) = T-curve u twin curve u (finite set) as sets,
and (ii) the Zariski tangent space of F_S(W_0) is 1-dimensional at every point of both curves. Then there is a proper
Zariski-closed Z_S in P (closed in P = Sym_8 cap GL_8, not in Sym_8(C)) such that for W not in Z_S the one-dimensional part of F_S(W) is exactly T-curve u twin curve.

*Proof.* At a point of either curve, (ii) says the local ring of F_S(W_0) has embedding dimension 1 and dimension >= 1,
so it is a regular local ring of dimension 1, in particular a domain. **Fix (b):** hence only one irreducible component
of F_S(W_0) passes through each such point, so the T-curve and the twin curve are either disjoint or equal (they are
not a hypothesis of the lemma; the argument below runs pointwise on each curve in either case). The local ring then
equals the local ring of the curve through the point (a surjection of 1-dimensional regular local rings is an
isomorphism). Near (W_0, L_0), L_0 on the T-curve, let J = ker(O_Phi -> O_PhiT). Phi_T is flat over P, so tensoring
0 -> J -> O_Phi -> O_PhiT -> 0 with k(W_0) stays exact; the right map becomes the identity, so J / m J = 0 and J = 0
(Nakayama). Thus Phi = Phi_T near {W_0} x T-curve, and likewise for the twin. So Phi' misses these points and
Phi'_{W_0} is finite by (i). Phi' -> P is proper, so {W : dim Phi'_W >= 1} is closed (upper semicontinuity of fibre
dimension, Chevalley) and misses W_0; call it Z_S. QED
*Note ([REF2] item 8).* SPEC needs only **some** W_0 in P at which (i) and (ii) hold. Theorem C therefore does not
depend on the cached W being the true W(6001); only the Corollary for world 6001 itself does (checked in Section 7).

**Char p to char 0 (PROVED).** If (i), (ii) hold over F_p-bar for W_0 mod pi (W_0 pi-integral), they hold over
Q(i)-bar and C: in this note we do not even need this general form, because every certificate behind (i) is transferred
individually by 3.3, and (ii) is a rank condition on a family over P^1, transferred by 3.3(i) (see 4.1).

**Generic worlds (PROVED; fix (a)).** Let Z be a proper Zariski-closed subset of Sym_8(C) and g a polynomial with
g = 0 on Z and g(W_0) != 0. Symmetric unitaries are Zariski dense in Sym_8(C) (a totally real submanifold of maximal
real dimension 36: tangent space i Sym_8(R) at 1, and i Sym_8(R) cap Sym_8(R) = 0), so g is not identically zero on
them; W: Adm -> symmetric unitaries is onto (CITED [MIRROR] Thm MIRROR (a)), so **g o W is a real-analytic function on
Adm that is not identically zero**. Adm is connected (**fix (c)**: CITED, [MIRROR] Sec. 1). The zero set of a
non-zero real-analytic function on a connected open set is closed and Lebesgue-null; W^-1(Z) is closed and contained
in it, hence closed and null.

### 4.1 Hypothesis (ii) at world 6001 (CERTIFIED; fix (d))
probe/gap3/out_G1.json, keys "reduced_T", "reduced_Q", computed by g1_fano.reduced_check (BAR-GAP3 run, pinned
g1_fano 236148b5) for all 5 bar worlds x 3 cuts x 2 primes (30 rows each for T and twin; every row "reduced": true).
What it computes: the Fano tangent space at a (x) C^4 (resp. W^-1(a (x) C^4)) is the kernel of a linear map whose
matrix entries are polynomials of degree <= 3 in the parameter a. It (1) checks rank 15 (= 16 - 1) at a = infinity;
(2) forms two random 15x15 projections of the tangent matrix, interpolates their determinants in a (degree <= 45,
exact, verified on 5 extra points), checks both polynomials are nonzero and that their gcd is a nonzero constant. If
the rank dropped below 15 at some a in F_p-bar, every 15x15 minor, in particular both projections, would vanish there,
contradicting gcd = 1. **Soundness direction** (read from the code by this reviewer): the tangent equations are sampled at
40 random points of L; sampling can only lose equations, so the sampled rank is a lower bound for the true rank, and the
true rank is <= 15 because the curve itself is tangent; so sampled rank 15 is a valid certificate of tangent dimension
exactly 1. Transfer: {a in P^1 : rank <= 14} is a closed subscheme of P^1 over Z[i]_(pi) with empty special fibre;
3.3(i) gives tangent dimension 1 along both curves over C.
**Independent confirmation on one case ([REF2] item 13).** The round-2 referee re-implemented (ii) for world 6001,
cut 0, T-curve, p1 (referee2/r2_reduced.py, log referee2/reduced_6001_c0_T.log), with exact quartic coefficients
instead of sampling: monomial evaluation matrix rank 35; control (T-curve direction Phi = I in the kernel) true; rank
15 at a = infinity; two compressions of degree 30, each verified on 14 extra points; gcd degree 0; "VERDICT REDUCED".
Not covered by that replication: the twin curve, cuts 1 and 2, and p2 (those rest on the probe-reviewer computation).

So: **the generic theorem follows from (i) at one world for each cut**; by Section 3, (i) at world 6001 reduces to
"the C3*-locus of each cut is finite".

---

## 5. The C3* locus: structure, curve trichotomy, Lemma Z (PROVED)

### 5.1 Structure of a C3* plane ([v2] Sec. 6.2, PROVED)
If L is C3*, N|_L = c r^T with K_c = ker c, K_r = ker r null 2-planes (N|_K = 0), and {N = 0} cap L = K_c u K_r.
Write L = K_c + span(a, b) with c(k + s1 a + s2 b) = (s1, s2). Comparing the part of N(k + s1 a + s2 b) bilinear in
(k, s) with c r^T gives, for every k in K_c,
  **(ii)  B(k, a)[row 2] = 0,  B(k, b)[row 1] = 0,  B(k, a)[row 1] = B(k, b)[row 2].**
These are linear in (a, b), unchanged by adding vectors of K_c to a or b (B(k, k') = 0 on a null plane), and for a
basis k_1, k_2 of K_c they are 12 equations in (a, b) mod K_c (12 unknowns after normalisation). Their 12x12
coefficient matrix is **M(K)**. A C3* plane with left kernel K gives a nonzero solution (a, b independent mod K), so
**M(K_c) is singular**.

### 5.2 Curve trichotomy (PROVED; sub-claims repaired)
Suppose the C3*-locus of a cut contains an irreducible curve Gamma (locally closed). On a dense open subset of Gamma,
L -> K_c(L) and L -> K_r(L) are algebraic maps to G(2,8) (kernels of the rank-2 linear maps c, r, defined by rank
conditions on N|_L). At least one of the following holds ((A) and (A^r) can hold together; the proof needs only that
the cases cover every curve):
- **(A) K_c is non-constant.** Let G be the closure of its image: an irreducible projective curve inside N2 = {K :
  N|_K = 0} (N2 is closed). M(K) is singular at every K of the image (5.1), hence on all of G (closed condition).
  *No purity of N2 is needed* ([REF1] item 6(A)): G is a curve inside N2, whatever the dimension of the rest of N2.
  A projective curve meets every hyperplane of the Pluecker space, so G meets D_K = {p(K) = 0} for any Pluecker linear
  form p: **there is K in N2 cap D_K with M(K) singular.**
- **(A^r) K_r is non-constant.** Since N_{W^-1}(W u) = N_W(u)^T, right kernels for W are left kernels for W^-1 on W L,
  and W L is C3* for W^-1. Apply (A) to W^-1.
- **(B) both are constant.** Then K_c cap K_r != 0 (otherwise L = K_c + K_r would be constant along Gamma). Two
  sub-cases: (a) K_c = K_r = K; (b) K_c cap K_r is a line.

**Lemma Z (PROVED; from [AM1], with B(u, v) defined in Section 1).** In case (B), let z != 0 lie in K_c cap K_r. Then
N(z) = 0, every L of Gamma lies in R(z) := {v : B(z, v) = 0}, and dim R(z) >= 5.
*Proof.* On L, N = c r^T with c(z) = r(z) = 0. So N(z) = 0, and for v in L, t in k: N(v + t z) = c(v) r(v)^T = N(v);
the coefficient of t is B(z, v) = 0. So L is inside R(z), which is cut out by the 4 linear forms B(z, .) (a 4x8
matrix). If dim R(z) = 4 then L = R(z) for every L of Gamma, so Gamma is one point: contradiction. QED

Define **Zset = {z in P^7 : N(z) = 0 and all 4x4 minors of B(z, .) vanish}** (= {N(z) = 0, dim R(z) >= 5}).
- **Case (B)(a)** ([REF1] item 6(B)(a), now via Lemma Z): every z in P(K), a projective line, is in Zset. So **if Zset
  is finite, case (a) is impossible.** (The old claim "dim R(K) >= 5" with undefined B(K, v) is withdrawn.)
- **Case (B)(b)** ([REF1] item 6(B)(b): now certified, not counted). Let z span K_c cap K_r (fixed along Gamma).
  Lemma Z gives dim R(z) >= 5. If moreover rank B(z, .) >= 3, then dim R(z) = 5. On R(z), N(z + w) = N(z) + B(z, w) +
  N(w) = N(w), and z is in R(z) (B(z, z) = 2 N(z) = 0), so E|_{R(z)} is the pull-back of a quartic form q on
  R(z)/z = k^4. Each L of Gamma contains z (z in K_c), so L/z is a hyperplane of k^4 on which q vanishes, i.e. a
  linear factor of q. A nonzero quartic has at most 4 pairwise non-proportional linear factors, and Gamma has infinitely
  many distinct L, so q = 0, i.e. E|_{R(z)} = 0. **So case (b) is impossible if: Zset is finite, no point of Zset has
  rank B(z, .) <= 2, and at no point of Zset does E vanish identically on R(z).**
The v2 dimension count "(b) is expected-empty (-1)" is withdrawn as an argument. The bare set of 3-planes of type (b)
is not decided and is not needed.

### 5.3 The four checks (definitions as sealed in [AM1], [AM3])
For one W and one cut, with a fixed Pluecker form p (coefficients from default_rng([seed, cut, prime_index, 77]), all
nonzero, same in all charts):
- **Check A**: no K in N2 cap D_K has M(K) singular. Computed in the 28 standard charts of G(2,8) (K = row span of a
  2x8 matrix with identity on columns Jk; a, b normalised to 0 on Jk).
- **Check A^r**: Check A for W^-1.
- **Check B(a)**: Zset finite (8 charts z_c = 1, z_i = 0 for i < c, covering P^7).
- **Check B(b)**: B(a), plus (ii') Zset + (3x3 minors of B(z, .)) = (1) in every chart, plus (iii') at every point
  of Zset some explicit vector of R(z) has E != 0 (Section 6.2).
**Lemma (PROVED, 5.2).** If Checks A, A^r, B(a), B(b) hold for (W, S) over an algebraically closed field of
characteristic != 2, the C3*-locus of F_S(W) contains no curve; being constructible, it is finite.

---

## 6. G2 certified: the C3FIN computation

**What was computed.** World 6001 (BAR-GAP3 generator), cuts S = 0, 1, 2, prime p1 = 1073741833 over Z[i]_(pi)
(Section 3.3); W mod pi from `get_W_cached` (sing/W_6001_1073741833.json), W_sr permuted per cut, W^-1 by exact
inversion mod p. Sealed bar theory/BAR-C3FIN.md (seal e65ab9a2c4) with AMEND1 (1abc8ee3cb: operational definitions,
Lemma Z), AMEND2 (seal c19a7a1c51, sealed 2026-12-05T07:04:25Z, file sha256 45ab1b5294...: control K1A replaced by
K1A2), AMEND3 (seal 51e647eaba, sealed 2026-12-05T07:17:35Z, file sha256 381eceb6ac...: instrument for A/A^r changed
to the norm test), all read from the lab seal ledger and all sealed before any P1 data on
world 6001 (AMEND3 before the A/A^r runs: the earliest world-6001 Check-A file, sing/c3finA2_A_6001_0_0_0_28_c0_1.sing, is
dated 10:13Z, about three hours after the AMEND3 seal). Note: earlier lab
files quote "45ab1b5294" as AMEND2's id; that is the file sha256 prefix, the ledger seal id is c19a7a1c51. LOG.md has
no seal line for AMEND2 or AMEND3 (disclosed; the ledger rows are the record). Assembled by scripts/c3fin_assemble.py (003f8fa637) into results_c3fin.json
(2930854004), scored by theory/verdict_c3fin.py: **P1 HOLDS (12/12 rows completed and empty)**.

### 6.1 Checks A and A^r (norm test, [AM3])
Instrument scripts/c3fin_A2.py (efa78c1e69), reusing the chart construction of scripts/c3fin_A.py (703b23769a),
driver scripts/run_c3fin_A_main.sh, log c3fin_A_main.log.
**168-chart record ([REF2] item 6):** the six files sing/c3finA2_{A,Ar}_6001_{0,1,2}_0_0_28.prog. Each holds 28 lines
"NORM .. n 48 defect 0" (one per chart) plus DONE; re-counted by this reviewer with grep (28/28/1 in all six files).
c3fin_A_main.log keeps only `tail -4` per job, so it shows 3 of the 28 charts per run (for example "NORM 5_6 n 48
defect 0"); it is not the chart record.
Per chart: Singular computes the standard basis SB of the slice ideal I = (N|_K = 0: 12 quadrics; p(K)) in the 12
chart variables. In **every one of the 168 charts (28 charts x 3 cuts x {A, A^r})** the slice was zero-dimensional
with **n = vdim = 48**; no chart was empty, none positive-dimensional. With the monomial basis of A = F_p[x]/SB and the
(commuting, checked) multiplication matrices X_i, the 12n x 12n matrix BIG = M0 (x) I_n + sum_i M_i (x) X_i
(M(K) = M0 + sum x_i M_i) represents M(K) acting on A^12; its determinant over F_p is the norm N_{A/F_p}(det M(K)) =
prod over points P of det M(K)(P)^{mult P}. **Rank BIG = 12n mod p in all 168 charts (defect 0)**, i.e. det M(K) is a
unit of A, i.e. **M(K) is invertible at every F_p-bar point of N2 cap D_K**. Times: 13.0-23.6 s (six .prog records) Singular plus
about 1 s rank per chart (from the log); peak memory 0.42 GB.
*Meaning in scheme language:* X_A = {K in G(2,8) : N|_K = 0, p(K) = 0, M(K) singular} (a closed subscheme; in each
chart det M(K) = 0) is projective over Z[i]_(pi) with empty special fibre, hence empty over C (3.3(i)).

### 6.2 Checks B(a) and B(b) (Zset, [AM1])
Instrument scripts/c3fin_Z.py (f2381c59bd), log c3fin_Z_main.log, records sing/c3finZ_W_6001_{0,1,2}_0.prog.
Ideal per chart: the 4 quadrics N(z) and the 70 maximal minors of B(z, .) (74 generators), plus the chart equations.
Results, **identical for cuts 0, 1, 2**: charts 1-7 give the unit ideal (Zset empty there); chart 0 (z_1 = 1) gives a
**zero-dimensional** ideal with vdim 24 (Zset is a finite nonempty set, at most 24 points; [AM1] disclosed the same
shape on dev world 6002, where the points lie in the T- and twin cones). So **B(a) holds**. In chart 0:
- (ii') std(Zset + 3x3 minors of B(z, .)) = (1): no point of Zset has rank B(z, .) <= 2;
- (iii') for two fixed random pairs (G_t 3x4, Psi_t 8x4, from default_rng([seed, cut, pi, 91])), s_t(z) = signed
  3x3 cofactor vector of G_t B(z, .) Psi_t and v_t(z) = Psi_t s_t(z); the ideal Zset + E(v_1(z)) + E(v_2(z)) is (1)
  ("EUNITALL 0 one 1"; each try separately is also (1), and v_t(z) vanishes nowhere on Zset, "VZERO vdim 0").
  Why v_t(z) lies in R(z) at every point of Zset: there rank B(z, .) <= 3, so ker(B(z, .) Psi_t) != 0 and is contained
  in ker(G_t B(z, .) Psi_t); if the latter has rank 3 its kernel is one-dimensional and spanned by s_t(z), so
  B(z, v_t(z)) = 0; if it has rank < 3 then s_t(z) = 0 and E(v_t) = 0, which the unit-ideal answer excludes. Hence
  at every point of Zset some vector of R(z) has E != 0, i.e. E|_{R(z)} is not identically zero.
So **B(b) holds**. Times about 1-7 s per cut.
Cross-checks (c3fin_Z_cross.log, not required by the bar): the same Zset shape (chart 0: dim 0, vdim 24; RANK2 and
EUNITALL unit) for W at p2 and for W^-1 at p1, all three cuts.
*Meaning:* Zset is a projective scheme over Z[i]_(pi) whose special fibre is finite, so its generic fibre is finite
(3.3(ii)); the loci "Zset and rank <= 2" and "Zset and E(v_1) = E(v_2) = 0" have empty special fibre, hence are empty
over C (3.3(i)). (Over C, R(z) at a point z of Zset is computed by the same polynomial formulas, so (iii') holds there
too.)

### 6.3 Controls (the checks can see a curve)
- **K1 (planted curves, [AM1]/[AM2], both primes):** K1A2 (scripts/c3fin_K1b.py) has a planted curve of C3* planes
  L(lam) = C^2 (x) span(e0 + lam e1, e2) with moving kernel (case A), verified exactly (det N|_L(lam) = 0 in F_p[s, lam],
  row/column coefficient ranks 2 at lam = 3). Check A, chart {0,1}: n = 116, **defect 128** at both primes (non-empty, as
  required). K1B has a planted fixed-kernel curve (case B(a)); Zset chart 0 has **dimension 1** at both primes
  (non-empty). The earlier control K1A was withdrawn as INCOMPLETE (its slice was a curve; [AM2]).
- **Dev agreement ([AM3]):** world 6002 cut 0, chart {0,1}: old module-cokernel instrument 0, norm defect 0 (n = 48).
- N1 (count instrument reproduces 24 on worlds 6001-6005) and P2: Section 8.

### 6.4 What is computed vs what is proved
COMPUTED (exact, mod pi, one prime p1 for the 12 P1 rows): the 168 chart ranks and the 24 Zset chart ideals above.
PROVED: the meaning of each answer (unit ideal / full rank = emptiness of an explicit closed subscheme of a projective
scheme over Z[i]_(pi)); the transfer to C (3.3); that the four checks exclude every curve of C3* planes (5.2-5.3).
TRUSTED: correctness of Singular's std/vdim/kbase/reduce and of the numpy rank mod p on these inputs. One of the 168
Check-A charts has been independently replicated ([REF2] item 12: world 6001, cut 0, chart {0,1}; own equations,
std in dp then FGLM to lex; "DP dim 0 vdim 48", "deg f 48 squarefree True", "VERDICT PASS (M(K) invertible at all 48
points)"; the slice is also reduced). That replication's own positive control (K1A2) was INCONCLUSIVE (slice not in
shape position), so the second instrument's power to see a failure is not demonstrated; the lab pipeline's planted
controls (K1A2 defect 128, K1B, product W) show it reports non-empty answers when it should.

**Conclusion (PROVED from the certificates).** For W = W(6001) and each cut S = 0, 1, 2, over C: the C3*-locus of
F_S(W) is finite, i.e. **(G2) holds at world 6001**.

---

## 7. Main results

Genericity conditions for a world with twin matrix W, for each of the three cuts S:
- **(G1)** D1-D3 hold for W and for W^-1 (Section 3.1).
- **(G2) "C3*-locus finite"**: the degree-(1,1) locus of F_S(W) is finite (renamed from v2's "(G2)" wording, [REF1]
  item 5). (Not to be confused with BAR-GAP3's G2, the rank-54 local check.)
- **(G3)** dim(A_rest(i) cap W^-1 A_j W) < 4 for all i != j (mixed labels; [NOTE] Sec. 5).

**Theorem B (PROVED).** Let (H, psi) be an admissible three-qubit world with twin matrix W satisfying (G1), (G2), (G3).
Then every split t' whose real-snapshot single-qubit purities equal those of T (for every site and every v in F) is
T or theta(T).
*Proof.* By Section 3 and (G1), the C1- and C2-loci of F_S are the T- and twin curves plus finite sets; by (G2), the
C3*-locus is finite; so F_S = T-curve u twin curve u (finite set) for each cut. [NOTE] Sec. 5 (CITED): the piece curve
of t' for cut S is an irreducible curve in F_S, so it is the T-curve or the twin curve; [SNAP] Lemma 3(a) fixes the
label of each cut, (G3) excludes mixed labels, and [SNAP] Lemma 3(b) handles all-equal labels. QED

**Corollary (PROVED; CERTIFIED inputs).** World 6001 is twin-only: (G1) by 3.4, (G2) by Section 6, (G3) by
probe/gap3 out_G1.json "mixed_dims" = 1 for all i != j at both primes (a mod-pi kernel dimension bounds the
characteristic-0 one from above, [v2] Sec. 5). Worlds 6002-6005 satisfy (G1) and (G3) but (G2) was not computed there.
**Record check for the Corollary ([REF2] item 9; POST HOC, posthoc_W6001/check_W6001.py, log check_W6001.log).** The
C3FIN Check-A/A^r runs read W(6001) from the cache sing/W_6001_1073741833.json. This reviewer rebuilt W from (H, psi) with
the lab's get_W (scripts/c3lib.py: gap3lib `world` exact Krylov matrix B over Z[i], then W = conj(B) B^-1 mod pi; the
cache is not read) and compared entrywise: **EXACT MATCH, 64/64 entries, 0 mismatches** at p1 (cache sha256 prefix
7600edbffa); the p2 cache sing/W_6001_1073741857.json also matches 64/64 (23048cb15d). The fresh W is symmetric. So
the certificates of Section 6 are about the mod-pi reduction of the exact W(6001), and the Corollary stands. (The
C3FIN count runs and deg_check build W fresh and do not use the cache.)

**Theorem C (PROVED (computer-assisted: trusts Singular std/kbase/reduce; 1 of 168 Check-A charts independently
replicated)).** There is a proper Zariski-closed subset Z of Sym_8(C) such that for every
admissible three-qubit world (H, psi) with W = conj(B) B^-1 not in Z, every split t' of C^8 into three qubits whose
real-snapshot single-qubit purities agree with those of T (for each site, as functions of v in F) is T or theta(T).
The set of admissible worlds where this can fail, W^-1(Z), is closed and Lebesgue-null in Adm.
Here **Z = cl(Z_0) u cl(Z_1) u cl(Z_2) u Z_mix**, where Z_S = {W in P : the one-dimensional part of F_S(W) is not
exactly the T-curve and the twin curve} is closed in P = Sym_8 cap GL_8 by Lemma SPEC, cl(Z_S) is its Zariski closure
in Sym_8(C) ([REF2] item 4; cl(Z_S) is contained in Z_S u {det = 0}, still proper), and Z_mix = {W : some mixed-label dimension >= 4} (closed, a rank condition).
**Z is not explicit**: Lemma SPEC gives Z_S as a closed set via properness and semicontinuity, not by equations.
Explicitly checkable sufficient condition at a given world: (G1), (G2), (G3) (Theorem B).
*Proof.* cl(Z_S) is proper: it lies in Z_S u {det W = 0}, a closed set missing W(6001), because at W_0 = W(6001), (i) of Lemma SPEC holds over C (Section 3 for C1/C2, Section 6 for C3*) and
(ii) holds (4.1); so W(6001) is not in Z_S. (By the note after Lemma SPEC any W_0 in P with (i), (ii) would do; the
record check above confirms that the computed W_0 is W(6001).) Z_mix is proper: W(6001) is not in it (Corollary). So Z is a proper closed
subset (a finite union of proper closed subsets of the irreducible Sym_8(C)). An admissible world has W in P (W is unitary), and for W not in Z, the argument of
Theorem B applies with "F_S = T u twin u finite" replaced by "the one-dimensional part of F_S is T u twin", which is all
[NOTE] Sec. 5 uses (a piece curve is a curve). Nullness: Section 4, "Generic worlds". QED
Struck from v2 ([REF1] item 5): "Z contains the explicit resultant loci where D1-D3 fail". This is not claimed; the
D1-D3 failure loci are neither shown to lie in Z nor needed.

---

## 8. The count 2d(d-1)

**Intersection number (PROVED).** Extra C1 solutions of a 2 x d cut are the solutions (gamma, (s:t), r) of the Prop E
system r^T P(eps, a) = 0, r^T Q(eps, b) r = 0, (r^T P_0, r^T P_1) != 0 ([NOTE] Prop E). On the spectral curve
C = {(eps, a, r) in P^1 x P^1 x P^(d-1) : r^T P(eps, a) = 0}, d = r^T Q(eps, b) r is linear in b and vanishes at b = a,
so d = delta(eps, a, r) det[a b] with delta a section of O(1, -1, 2) on C. If C is a complete intersection curve (d
divisors of class h1 + h2 + h3) and delta vanishes identically on no component,
  #zeros of delta (with multiplicity) = (h1 + h2 + h3)^d (h1 - h2 + 2 h3) on P^1 x P^1 x P^(d-1)
  = d - d + 2 d(d-1) = **2 d (d-1)**  (coefficient of h1 h2 h3^(d-1)).
d = 2: 4; d = 3: 12; d = 4: 24. [REF1] item 7 re-derived 4, 12, 24 independently (random symmetric W mod 32003, two
seeds each; referee/count2d.py).

**At three qubits (d = 4): PROVED under hypotheses.** For W with D1, D2 (C is a complete intersection curve), D3 (delta
not identically zero on a component), all zeros of delta simple and lying over regular a, and no zero removed by the
saturation (r^T P_0, r^T P_1) != 0, the number of distinct Prop E solutions is exactly 24 per case (C1, C2). Each
solution gives the plane L_{{j}} of Lemma C1+(c). The number of distinct extra *planes* is 24 + sum over a of
(2^{k_a} - 1 - k_a): equal to 24 iff no two solutions share the same a. The sealed instrument counts solutions; the
shared-a condition is checked POST HOC below.
**Evidence (CERTIFIED counts, scripts/c3fin_count.py 08752dd26d, pinned before its run):** 2x2x2 cut 0 of worlds
6001-6005 at p1: 24 C1 and 24 C2 solutions, all simple (N1 control, 5/5); BAR-GAP3 G1: 24 + 24 for all 5 bar worlds x 3
cuts x 2 primes plus the dev world, all simple; 2x3 qubit cut of worlds 6101-6105: **12 C1 and 12 C2, all simple, at
both primes, 5/5** (P2, the sealed prediction off the 2^n line).
P2 was sealed in the words "distinct extra case-C1 4-planes = 12" but scored on solutions, so **P2 HOLDS as "count
of Prop-E solutions = 12"**; that verdict is not changed by anything below.
**Shared-a check (POST HOC; posthoc_shared_a/shared_a.py, logs shared_a_P2.log, shared_a_N1.log; outputs
out_shared_a_{P2,N1}.json).** Same chart ideals as scripts/c3fin_count.py (Singular code for Is copied unchanged);
per gamma-chart, (t, r) are eliminated to a polynomial in g whose roots are the a-values, and the number of distinct
a-values is the degree of the squarefree part of the product over sub-charts (in the chart gamma = (0, 1), a is fixed,
so two solutions there would share it). Results:
- P2 worlds (2x3, qubit cut, seeds 6101-6105, p1 and p2): C1 and C2 each **12 solutions at 12 distinct a**, 20/20
  rows, all simple, no solution in the fixed-a chart;
- N1 worlds (2x2x2, cut 0, seeds 6001-6005, p1): C1 and C2 each **24 solutions at 24 distinct a**, 10/10 rows.
So **no two Prop-E solutions share an a** on these worlds (mod p, which bounds the characteristic-0 situation: two
characteristic-0 solutions with the same a would reduce to two with the same a, and simple points correspond). With
distinct a, each a carries 2^1 - 1 = 1 extra plane, and planes at distinct a are distinct (Prop. T-section proof: a
plane in the fibre over two a has N|_L = 0 and then lies over every a, which finiteness excludes). Hence at d = 4,
worlds 6001-6005 cut 0: **24 distinct extra C1 planes and 24 distinct extra C2 planes** (given D1-D3, certified there).
At d = 3 the same reading ("12 distinct planes" on the P2 worlds) uses the d = 3 analogue of Lemma C1+ and of the
T-section fibre statement, which is not written out here; what is shown there is "12 solutions at 12 distinct a".
Limits: no planted shared-a control was run (the instrument's only built-in sanity is that the squarefree degree of
the product squared equals that of the product, SQOK, true in every row); cuts 1, 2 and the other G1 worlds were not
checked.
**General d: CONJECTURED** that for generic W the Prop E count is 2d(d-1). The intersection number is proved for all d;
the d x d analogues of D1-D3 (that C is a complete-intersection curve and delta is nonzero on each component) are not
written out or checked except through the counts at d = 2, 3.

---

## 9. What each computation certifies

| Computation | Files | Exact statement computed | What it certifies (after 3.3) |
|---|---|---|---|
| D1-D3, D1'-D3' | scripts/deg_check.py, deg_check.log, out_deg.json | unit ideal in every chart, worlds 6001-6005, cuts 0-2, p1 and p2 (30/30) | (G1) for all 5 bar worlds over C |
| Planted-failure control | referee/ctrl_product.py, referee/ctrl_product.log | product W: D2 = D3reg = D3 = 0, D1 = 1; random W: all 1 | the D-instrument reports planted failures |
| Reducedness (ii) | probe/gap3/g1_fano.py reduced_check, out_G1.json | rank 15 at infinity, two nonzero degree-45 determinant polynomials with gcd 1, 5 worlds x 3 cuts x 2 primes, T and twin | tangent dim 1 along T- and twin curves (SPEC (ii)) |
| Mixed labels | probe/gap3 out_G1.json "mixed_dims" | intersection dims = 1 for all i != j, 5 worlds, 2 primes | (G3) for all 5 bar worlds |
| Check A, A^r | scripts/c3fin_A2.py; record sing/c3finA2_{A,Ar}_6001_{0,1,2}_0_0_28.prog (c3fin_A_main.log keeps tail -4 only) | 168 charts: slice dim 0, n = 48, rank BIG = 12n (defect 0), p1 | no curve of C3* planes with a moving kernel (cases A, A^r), world 6001, cuts 0-2 |
| Check B(a), B(b) | scripts/c3fin_Z.py, c3fin_Z_main.log | Zset: 7 charts unit, chart 0 dim 0 vdim 24; rank<=2 locus unit; E-test unit; p1 | no curve of C3* planes with fixed kernels (case B), world 6001, cuts 0-2 |
| Zset cross-check | c3fin_Z_cross.log | same shape for W at p2, W^-1 at p1 | replication only |
| K1 controls | scripts/c3fin_K1b.py, c3fin_K1B*.log, sing/c3finA2K1K1A2_*.prog | K1A2 Check A defect 128; K1B Zset dim 1; both primes | the C3FIN checks see planted curves |
| Counts N1, P2 | scripts/c3fin_count.py, c3fin_N1.log, c3fin_P2.log, out_c3fin_*.json | 24 (2x2x2, 5/5), 12 (2x3, 5/5, two primes), all simple | evidence for 2d(d-1) at d = 4, 3 (count of solutions) |
| Shared-a (POST HOC) | posthoc_shared_a/shared_a.py, shared_a_{P2,N1}.log, out_shared_a_*.json | distinct a-values = number of solutions in 30/30 rows | "solutions = distinct planes" on the N1 worlds (d = 4); "distinct a" on the P2 worlds |
| W(6001) record (POST HOC) | posthoc_W6001/check_W6001.py, check_W6001.log, out_W6001.json | fresh get_W vs cached W: 64/64 equal at p1 and p2 | the Section 6 certificates are about W(6001) (Corollary) |
| Referee re-implementations | referee2/r2_chartA.py, A_6001_c0_01.log; referee2/r2_reduced.py, reduced_6001_c0_T.log | Check A chart {0,1} cut 0: 48 distinct points, M(K) invertible at all; reducedness T-curve cut 0 p1: REDUCED | independent replication of 1 of 168 charts and of one SPEC (ii) case |
| null2_exact (history) | scripts/null2_exact.py | N2 for world 6001 cut 0 in chart {0,1}: dim 1, degree 48 | one chart only; no longer used in the proof |
| NUMERICAL (history) | scripts/c3_numeric.py, null2_probe.py | sigma_min(M(K)) along sampled N2 points | none (support only) |

---

## 10. Not proved

1. **Z is not explicit.** No equations for the exceptional set; no criterion beyond Theorem B for a given world.
2. **Individual worlds other than 6001.** Worlds 6002-6005 lack a (G2) certificate; no world is proved twin-only by
   Theorem B except 6001.
3. **Beyond three qubits / other dimensions.** Nothing here covers n >= 4 qubits or mixed local dimensions; twin-only
   at qubit x qutrit remains empirical (BAR-GAP3 global search, 5 worlds).
4. **2d(d-1) for general d** (CONJECTURED). "24 extra planes" (not only solutions) is shown POST HOC for cut 0 of
   worlds 6001-6005 only; "12 distinct planes" at 2x3 is NOT SHOWN as a planes statement (shown: 12 solutions at 12
   distinct a; the d = 3 analogue of Lemma C1+ is not written out). P2 is a statement about solutions.
5. **Check A/A^r at a second prime** was not run (not needed: one prime suffices by 3.3; the bar required a second
   prime only for non-empty answers).
6. **N2 pure of dimension 1** is not established (checked in one chart of one cut of one world); it is no longer used.
   The "807+ null planes" observation (seed 999) is **not** explained here; v2's "807+ is a curve" is withdrawn.
7. **The bare locus of type-(b) 3-planes** is not decided (not needed: Lemma Z handles curves).
8. **Reducedness (ii)** is independently confirmed on one case only (world 6001, cut 0, T-curve, p1; [REF2] item 13);
   the twin curve, cuts 1-2 and p2 rest on the probe-reviewer computation.
9. **Software trust.** The certificates trust Singular (std/kbase/reduce) and numpy. 1 of 168 Check-A charts is
   independently replicated; Checks B(a), B(b) and the other 167 charts are not. The replication's own positive
   control was inconclusive. Positive controls (K1A2, K1B, product W) show the lab pipeline reports failures it should.
10. **Classical credit for Lemma C1+** unknown (Reid 1972 NOT OPENED).
11. **Referee round 2** (on v3) is done: READY AFTER FIXES ([REF2]); this file applies the fixes. No referee has read
    v4 itself.
12. **Prior art** rests on one web query plus four abstracts ([REF2]); no full prior-art gate has been run on the
    headline.

---

## 11. Response to REFEREE-GAP3-1 (point by point)

| Referee point | Fix in v3 |
|---|---|
| 1. Lemma C1+ needs algebraically closed field | Stated in Sec. 1 "Base field" and Sec. 2; Reid credit noted (not opened) |
| 2. T-section bound wrong; D3 openness | Bound replaced by "finite; <= sum_a (2^{k_a} - 1) + 15 #{non-regular a}" (3.2); D3 openness via flat projection, certificate checks fixed a_0 (3.1) |
| 3. Base ring; pi-integrality; one prime; planted control | Base ring Z[i]_(pi), pi = (p, i - iota); W pi-integral via inv_mod_mat; one prime suffices (3.3); product-W control rerun and recorded (3.4, referee/ctrl_product.log) |
| 4(a). g o W real-analytic, not identically zero | Sec. 4 "Generic worlds" |
| 4(b). disjointness from tangent dim 1 | Sec. 4 proof (regular local ring is a domain; disjoint or equal; not a hypothesis) |
| 4(c). Adm connectedness cited | Labelled CITED [MIRROR] Sec. 1 (Sec. 1 and 4) |
| 4(d). reduced_check not checked by referee | Stated; soundness direction checked by reading the code (4.1); listed in Sec. 10 |
| 5. G2 rename; strike "Z contains D1-D3 loci"; define Z; Z not explicit; scope; Sec. 8 heading | (G2) = "C3*-locus finite" (Sec. 7); struck; Z = Z_0 u Z_1 u Z_2 u Z_mix, not explicit (Theorem C); scope note (Sec. 1); section renamed "Main results" |
| 6(A). N2 pure dimension 1 | Avoided: G = closure of the image of K_c, a curve inside N2 (5.2) |
| 6(B)(a). dim R(K) >= 5 unproved, B undefined | B(u, v) defined (Sec. 1); replaced by Lemma Z + Zset finite (5.2) |
| 6(B)(b). count, not proof | Replaced by the certified Zset tests (ii'), (iii') with proof (5.2, 6.2) |
| 6. "807+ is a curve" overclaims | Dropped (Sec. 9 table, Sec. 10 item 6) |
| 7. The 24 | Kept; referee's independent 4/12/24 recorded; hypotheses for "count = 24" made explicit, including the shared-a caveat (Sec. 8) |
| Blocking 1: G2 unproved | Certified at world 6001, all cuts (Sec. 6) |

---

## 11a. Related work (from [REF2]; abstracts opened by the referee, not by this reviewer)

None of the following proves the three-qubit statement; all are cited as analogues or neighbours.
- **Evans-Lai, arXiv:1709.08836** (ABSTRACT): "conjugate phase retrieval": recovery of a *vector* up to conjugacy and
  phase from real frames. The closest analogue (our result is recovery up to the conjugation twin), but it concerns
  vectors, not tensor splits.
- **McKague-Mosca, arXiv:1006.0150** (ABSTRACT): device-independent self-testing with complex amplitudes, via a
  conjugation family; no tensor split is reconstructed.
- **arXiv:2412.13266** (ABSTRACT): all pure multipartite entangled qubit states can be self-tested up to complex
  conjugation. This fixes *states* in a Bell scenario, not a split from (H, psi) purity data.
- **arXiv:2512.07160** (ABSTRACT): complex self-testing is equivalent to uniqueness of the real parts of higher
  moments. Operator-algebraic; a different object.
- Stoica, arXiv:2401.01793 (SNIPPET only): the Hamiltonian alone does not fix the split (no state, no twin).
- The MIRROR gate's PARTIAL items (SFD 2512.07468 footnote 7, CPR 1702.06142) cover the twin *existing*, not twin-*only*.

## 11b. Response to REFEREE-GAP3-2 (point by point)

| Referee item | Fix in v4 |
|---|---|
| 3. Lift random coefficients to [0, p-1] | Sec. 3.3 "Lift of the random coefficients" (a_0, b_0, p, G_t, Psi_t) |
| 4. Z_S closed in P, use closure; (d) confirmed on one case | Lemma SPEC statement; Theorem C uses cl(Z_S); Sec. 4.1 and Sec. 10 item 8 |
| 5. "Exactly one of" false | Sec. 5.2: "at least one of" |
| 6. .prog files are the 168-chart record; AMEND2/3 seal ids | Sec. 6.1 (28/28/DONE re-counted in all six files) and Sec. 6 header (ledger ids, with the 45ab1b5294 = file-sha note) |
| 8. Theorem C label; SPEC needs only some W_0 | Label changed (Sec. 0, Sec. 7); note after Lemma SPEC; 6.4 TRUSTED paragraph |
| 9. Cached W(6001) vs fresh get_W | Sec. 7: EXACT MATCH 64/64 at p1 and p2 (POST HOC record check) |
| 10. P2 wording; magic-trick line; "classified by hand" | Sec. 8 (P2 = count of solutions; POST HOC shared-a: no shared a, 30/30); magic-trick line "24 + 24 stray solutions"; plain words now say "written proof plus exact certificates (D1-D3)" |
| Prior art | Sec. 11a (Evans-Lai as analogue; the four papers as described) |
| Headline | Title and opening line |

## 12. History (brief)
v2 Sec. 9 routes 1-8 are unchanged history: direct classification of C3 (too heavy), quadratic reformulation (too
slow), hyperplane-section certificates (the route that became Check A; the module-cokernel instrument of
scripts/c3fin_A.py was replaced by the norm test of [AM3] after it stalled on the positive control), tangent arguments
(work for C1/C2 only), bypass via local rank 54 (cannot see far impostors), singular-locus idea (UNTESTED, not
needed now), specialisation (became Lemma SPEC), classical pencils (no source found).

## 13. Files
- This file: theory/gap3-proof/PROOF-GAP3-v4.md (v3 kept unchanged).
- New POST HOC files: theory/gap3-proof/posthoc_shared_a/ (shared_a.py, sha_*.sing, shared_a_{P2,N1}.log,
  out_shared_a_{P2,N1}.json) and theory/gap3-proof/posthoc_W6001/ (check_W6001.py, check_W6001.log, out_W6001.json).
- REPORT-C3FIN.md gained an appended "Errata / record notes (post-settle)" section; its verdict text is unchanged.
- Sealed BAR / AMEND / verdict files not edited.
Hashes above are sha256 prefixes of the files as they stand on 2026-12-05.
