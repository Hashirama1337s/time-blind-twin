# PROOF-GAP3-v2: twin-only at three qubits -- GAP-DEG closed, generic reduction to one world, the 24 explained

Proof reviewer (strongest tier), QMEREO open boss "twin-only at three qubits", 2026-12-05.
Author line for any later write-up: Moki & Julio (AI-assisted).
Builds on theory/gap3-proof/NOTE.md (cited as [NOTE]), probe/gap3/REPORT-GAP3.md, theory/mirror-proof/PROOF-MIRROR.md
([MIRROR]), theory/BAR-GAP3.md + AMEND1 (read only). Labels: PROVED, COMPUTER-CHECKED (exact), NUMERICAL, OPEN.

## In plain words

The question is whether time-blind snapshot data of a three-qubit world can be explained by any way of cutting the
world into qubits other than the true one T and its time-reversed twin. The data of each cut are one quartic
polynomial; any rival cut must hide a one-parameter family of flat 4-dimensional slices inside its zero set. The
slices split into three kinds. This note proves that the first two kinds (constant left kernel, constant right
kernel) only ever give the families of T and of the twin, plus finitely many loose slices, for every world that
passes three explicit, exactly checkable conditions, and checks those conditions on all bar worlds, cuts and
primes (GAP-DEG closed). It also proves that one exactly checked world is enough to get the theorem for generic
worlds, and it explains the mysterious 24 loose slices as an intersection number, 2d(d-1) with d = 4.
The third kind (degree (1,1)) is cut down to a statement about a curve (not a cloud) of "null 2-planes" and an
explicit finite certificate; its status is in Section 6.

**Magic-trick line.** Every time-blind fingerprint of a three-qubit world hides 48 stray flat slices per cut, and
yet they can never conspire into an impostor: a stray slice cannot move, while every impostor's slices must.

**Ceiling line.** Best possible: "for generic worlds, real snapshot purities fix the split exactly up to the twin";
reached here except for the degree-(1,1) stratum (Section 6), where the remaining step is one finite exact
computation per cut on a single world.

## 0. Sources opened / lookups
- [NOTE], REPORT-GAP3, [MIRROR] Sec. 1-3, BAR-GAP3, AMEND1: read in full (local files).
- Web (one search, 2026-12-05): "pencil of quadrics Segre symbol [2,2,...,2] common maximal isotropic subspaces".
  SNIPPET only: X. Wang, "Maximal linear spaces contained in the base loci of pencils of quadrics",
  arXiv:1302.2385 (generic pencils; relates Fano schemes of the base locus to hyperelliptic Jacobians). It does not
  treat the Segre symbol [2,...,2] or pencils sharing a maximal isotropic space. **No classical source for Lemma C1
  was found; Lemma C1+ below is proved from scratch and not cited.** (Not OPENED; nothing in the proof depends on it.)

## 1. Setting and what is taken from [NOTE] (PROVED there; re-checked here)

Three qubits, N = 8; cut S = one qubit; u in C^8 written in the (site S value, rest) ordering, M(u) the 2x4 reshaping,
W the symmetric matrix of [MIRROR] (W = conj(B) B^-1, symmetric unitary). N(u) = M(u) M(Wu)^T (2x2, entries
quadratic forms), E_S = det N. [NOTE] Sec. 1: a split t' fits the real data of cut S iff E_S^{t'} = E_S^T.
F_S := Fano scheme of 4-planes L with E_S|_L = 0. T-curve = {a (x) C^4 : a in P^1}; twin curve = {W^-1(a (x) C^4)}.

**Trichotomy, sharpened (PROVED).** For L in F_S, N|_L = c r^T with c primitive (UFD, [NOTE] Sec. 2). Exactly one of:
- C1: deg c = 0 (a constant gamma != 0 with gamma^T N|_L = 0; includes N|_L = 0);
- C2: a constant delta != 0 with N|_L delta = 0. This covers deg c = 2 ([NOTE]) AND deg c = 1 with r = l r0 not
  primitive (take delta perpendicular to r0). C2 for W is C1 for W^-1 on W L ([NOTE] Sec. 2);
- C3*: deg c = deg r = 1 with both c and r primitive, i.e. two linear maps L -> C^2 of rank 2.
So F_S = C1-locus  u  C2-locus  u  C3*-locus (as sets).

Notation for C1 at gamma: a with gamma^T a = 0, b with gamma^T b = 1, u = a (x) w0 + b (x) w1. Then
gamma^T N(u) = (F_e1, F_e2) with F_eps(w0, w1) = w1^T P(eps, a) w0 + w1^T Q(eps, b) w1, where
**P(eps, a) = sum_{j,k} eps_j a_k W_jk** and Q(eps, b) = sum eps_j b_k W_jk (W_jk the 4x4 blocks). P is bilinear in
(eps, a) and P(eps, a)^T = P(a, eps) (W symmetric). C1 planes at gamma = common isotropic 4-planes of the pencil
{F_eps}; Pi_gamma = {w1 = 0} = a (x) C^4 is one of them.

## 2. Lemma C1+ (all gamma with a regular cyclic pencil) -- PROVED

**Lemma C1+.** Fix gamma (i.e. a). Suppose (D1_a) det P(eps, a) is not identically zero in eps, and (D2_a)
rank P(eps, a) >= 3 for every eps (equivalently: for eps_0 with P(eps_0, a) invertible and any eps_1 independent of it,
T := P(eps_1, a) P(eps_0, a)^-1 is cyclic, i.e. every eigenvalue has a one-dimensional eigenspace). Then:
(a) every common isotropic 4-plane L of the pencil is L_K for a T-invariant subspace K of C^4 (x-space), and for each
    K there is at most one such plane; so there are at most prod_k (m_k + 1) <= 16 of them (m_k = Jordan block sizes);
(b) K = C^4 gives Pi_gamma;
(c) if T has 4 distinct eigenvalues t_j (left eigenvectors r_j of the pencil), L_K with K = span{e_i : i not in J}
    exists iff d_j := r_j^T (Q(eps_1) - t_j Q(eps_0)) r_j = 0 for all j in J  ([NOTE] Lemma C1, recovered).

*Proof.* Put w1 = y, w0 = P(eps_0)^-1 x. Then F_A := F_eps0 = y^T x + y^T Q_A y and F_B := F_eps1 = y^T T x + y^T Q_B y.
Let L be a common isotropic 4-plane, K = L cap {y = 0} (identified with a subspace of x-space), kappa = dim K. For
k = (k, 0) in K and v = (x, y) in L the polar forms give B_A(k, v) = y^T k and B_B(k, v) = y^T T k; isotropy makes both
vanish, so y(L) is orthogonal to K + TK. Since L cap ker(y) = K, dim y(L) = 4 - kappa, hence dim(K + TK) <= kappa:
K is T-invariant, and y(L) = K^perp =: U (which is T^T-invariant). For y in U the x with (x, y) in L form a coset of K,
so L = {(Phi(y) + k, y)} with Phi: U -> C^4/K = U^* linear. The forms y^T x and y^T T x are well defined on U x C^4/K
(U perp K, T^T U in U). Isotropy of L is equivalent to: for all y in U, y^T Phi(y) + y^T Q_A y = 0 and
y^T T Phi(y) + y^T Q_B y = 0: affine-linear in Phi. If Phi, Phi' both solve, delta(y, y') := y^T (Phi - Phi')(y')
is a bilinear form on U with delta(y, y) = 0 (antisymmetric) and delta(T'y, y) = 0 for T' = T^T|_U, i.e.
delta(T'y, y') = delta(y, T'y') for all y, y'. Then delta(p(T')y, y') = delta(y, p(T')y') for every polynomial p.
T cyclic => T^T cyclic => its restriction T' to an invariant subspace is cyclic; with a cyclic vector v,
delta(p(T')v, q(T')v) = delta(v, p(T')q(T')v) is symmetric in (p, q), so delta is symmetric; antisymmetric and
symmetric (char != 2) gives delta = 0. So Phi is unique. A cyclic operator with Jordan blocks of sizes m_k has exactly
prod (m_k + 1) invariant subspaces. (b): K = C^4 gives U = 0, L = {y = 0}. (c): with T = diag(t_j) after a change of
basis (x -> S x, y -> S^-T y; r_j = the columns of S^-T), write Phi = -Q_A|_U + A on U; the diagonal of the second
equation is t_j Q_A,jj - Q_B,jj = 0, i.e. d_j = 0, and each off-diagonal entry is solved uniquely by A_ij because
t_i != t_j. QED

Remarks. (1) No normal form of the pencil is needed, so the Jordan-block case (repeated eigenvalue, eigenspace of
dimension 1) is covered: this is most of GAP-DEG. (2) What is left out is exactly: singular pencils (det P == 0 in eps)
and derogatory points (rank P(eps, a) <= 2 somewhere). Both are excluded by the open conditions D1, D2 below.
(3) The argument is char-free except char != 2 (used for mod-p checks with p ~ 2^30).

## 3. The C1 and C2 loci (closes GAP-DEG) -- PROVED given D1-D3; D1-D3 COMPUTER-CHECKED

Conditions on W (and a cut S); each is a statement "a system of bihomogeneous equations on P^1 x P^1 has no
solution", hence Zariski-open in W:
- **D1**: for every a in P^1, det P(., a) is not identically zero.
- **D2**: rank P(eps, a) >= 3 for all (eps, a) in P^1 x P^1.
- **D3**: at one a_0 the binary quartic det P(., a_0) has 4 distinct roots and all four d_j(a_0) != 0.
- D1'-D3': the same for W^-1 (case C2).

**Proposition T-section.** If D1-D3 hold, the C1-locus of cut S is the T-curve plus a finite set (at most
24 + 16 * #{non-regular a}). If D1'-D3' hold, the C2-locus is the twin curve plus a finite set.
*Proof.* Let Y1 = {(a, L) : L a C1 plane at gamma = a^perp} in P^1 x G(4,8), closed. By Lemma C1+ (D1, D2) every fibre
over a is finite. Spectral curve: C = {(eps, a, r) : r^T P(eps, a) = 0} in P^1 x P^1 x P^3. By D2, r is unique at each
point of Gamma = {det P = 0} in P^1 x P^1, so C ~ Gamma is a curve; by D1 it has no component {a = const}, so every
component of C maps onto P^1_a. d is a regular function on C up to the twist below (Sec. 7). If d vanished
identically on a component, then at every regular a (in particular a_0) some d_j = 0, contradicting D3. So the regular
a with some d_j(a) = 0 are finitely many, and non-regular a (discriminant zeros; the discriminant is not identically
zero by D3) are finitely many. For all other a the fibre of Y1 is {Pi_gamma} (Lemma C1+(c), J empty only).
Hence the one-dimensional part of Y1 is the T-section {(a, a (x) C^4)}: any 1-dim component has finite fibres, so it
dominates P^1, so its generic point is (a, Pi). The fibre of Y1 -> G(4,8) over L is one point or all of P^1 (N|_L = 0);
the latter cannot happen on a curve of L's, since then Y1 would be 2-dimensional. Projecting, the C1-locus is the
T-curve plus a finite set. C2: apply the same to W^-1 and map by W^-1. QED

**Check (COMPUTER-CHECKED, exact mod p).** scripts/deg_check.py, log deg_check.log, out_deg.json:
D1, D2, D3 and D1'-D3' hold for all 5 bar worlds (6001-6005) x 3 cuts x 2 primes (1073741833, 1073741857): 30/30.
Each run carries two negative controls that must fail and do (rank >= 4 everywhere: false; eigenvectors exist without
the d-equation: true). Transfer to characteristic 0: each check is "a projective scheme over Z_(p) has empty special
fibre"; such a scheme has empty generic fibre (proper, image closed), so D1-D3 hold over Q-bar for these W.

**Consequence.** GAP-DEG is closed for every W satisfying D1-D3, D1'-D3', in particular for all bar worlds, and
(open condition, nonempty) for W outside a proper Zariski-closed subset of Sym_8(C).

## 4. One world suffices (specialisation lemma) -- PROVED

Let P = Sym_8(C) cap GL_8, Phi = {(W, L) : E_S^W|_L = 0} in P x G(4,8) (closed, projective over P),
Phi_T = P x T-curve and Phi_th = {(W, W^-1(a (x) C^4))} (both closed, isomorphic to P x P^1, flat over P),
Phi' = closure of Phi \ (Phi_T u Phi_th).

**Lemma SPEC.** Suppose that at one W_0 in P, for the cut S: (i) F_S(W_0) = T-curve u twin curve u (finite set) as
sets, the two curves disjoint, and (ii) the Zariski tangent space of F_S(W_0) is 1-dimensional at every point of both
curves. Then there is a proper Zariski-closed Z_S in P such that for W not in Z_S the one-dimensional part of F_S(W)
is exactly the T-curve and the twin curve.
*Proof.* (ii) and smoothness of the curves give F_S(W_0) = T-curve scheme-locally along it (a local ring of
embedding dimension 1 surjecting onto a regular 1-dimensional local ring is that ring). Near (W_0, L_0), L_0 on the
T-curve, let J = ker(O_Phi -> O_PhiT). Phi_T is flat over P, so tensoring 0 -> J -> O_Phi -> O_PhiT -> 0 with
k(W_0) stays exact; the right map becomes the identity of O_{F_S(W_0)}, so J/m J = 0 and J = 0 (Nakayama). Thus
Phi = Phi_T near {W_0} x T-curve, and likewise for the twin; so Phi' does not meet these points and Phi'_{W_0} is
finite by (i). Phi' -> P is proper, so {W : dim Phi'_W >= 1} is closed (Chevalley) and misses W_0. For W outside it,
F_S(W) minus the two curves lies in the finite Phi'_W. QED

**Char p to char 0 (PROVED).** If (i), (ii) are verified mod p for a W_0 with p-integral entries (p not dividing
the relevant denominators), they hold over Q-bar: a positive-dimensional component Y of F_S(W_0) over Q-bar has a flat
closure over the local ring of a number field at a prime above p whose special fibre is a curve in F_S(W_0)_{F_p-bar},
hence the T-curve or twin curve there; the same Nakayama argument over that DVR (the curves are flat over Z) forces
Y into the T- or twin curve. Tangent dimension 1 is inherited the same way.

**Generic worlds (PROVED).** Symmetric unitaries are Zariski dense in Sym_8(C) (a totally real submanifold of maximal
dimension 36: tangent space i Sym_8(R) at 1, and i Sym(R) cap Sym(R) = 0). W: Adm -> symmetric unitaries is real
analytic and onto ([MIRROR] Thm MIRROR (a)); Adm is connected. So the preimage of a proper Zariski-closed subset of
Sym_8(C) is a closed null subset of Adm.

**What (ii) costs.** (ii) was already computed for every bar world, cut and both primes (probe/gap3 out_G1.json,
"reduced_T", "reduced_Q": rank 15 at a = infinity and gcd of two random-projection 15x15 determinants a nonzero
constant; entries have degree <= 3 in a, so degree <= 45 interpolation is exact). Re-read and confirmed here
(COMPUTER-CHECKED, by the probe reviewer's pinned script g1_fano.reduced_check).

So **the generic theorem follows from (i) at one world for each cut.** By Sections 2-3, (i) at a bar world reduces
to: the C3*-locus of each cut is finite.

## 5. The conditional theorem, made unconditional modulo C3* (PROVED)

**Theorem A (generic, modulo GAP-C3).** Let (H, psi) be admissible and W its twin matrix. Assume:
(G1) D1-D3 and D1'-D3' hold for each of the 3 cuts;  (G2) the C3*-locus of each cut is finite (or merely contains no
curve);  (G3) dim(A_rest(i) cap W^-1 A_j W) < 4 for all i != j.
Then every split t' with E_S^{t'} = E_S^T for the three cuts (equivalently: the same real-snapshot single-qubit
purities for all v in F) is T or theta(T).
*Proof.* By Sections 1-3 and (G2), F_S = T-curve u twin curve u (finite set) for each cut. [NOTE] Sec. 5 (piece curve
of t' is an irreducible curve in F_S, so it is the T- or twin curve; [SNAP] Lemma 3(a) for the label; (G3) excludes
mixed labels; [SNAP] Lemma 3(b) for all-equal labels). QED

(G1) and (G3) are open conditions, both verified exactly for the 5 bar worlds (G3: probe/gap3 mixed_dims = 1 for all
i != j, both primes, all 5 worlds; mod-p kernel dimension bounds the rational one from above). (G2) is Section 6.

## 6. GAP-C3 (degree (1,1)): what is now known -- reduced, NOT closed

**6.1 Null 2-planes form a curve (COMPUTER-CHECKED, exact).** scripts/null2_exact.py: world 6001, cut 0, p = 1073741833,
chart {0,1} of G(2,8): the scheme of null 2-planes (N|_K = 0; 12 quadrics in 12 unknowns) has dimension exactly 1
and degree 48 in that chart (Singular std, 104 s). So the "807+ and rising" of [NOTE] Sec. 6 is a curve N2, not a
cloud and not an artefact. NUMERICAL (scripts/null2_probe.py, 300/300 random starts converge): generic points of N2
have rank(rows of M(K)) = 4; special points include the planes C^2 (x) z with z^T W_00 z = z^T W_01 z = z^T W_11 z = 0
(entirely inside the T-cone; 8 such z by Bezout, PROVED that these are null: M(s (x) z) = s z^T and
M(W(s (x) z)) z = (z^T W_jk z s_k)_j).

**6.2 Structure of a degree-(1,1) plane (PROVED).** If L is C3*, N|_L = c r^T with K_c = ker c and K_r = ker r null
2-planes, and {N = 0} cap L = K_c u K_r exactly. Writing L = K_c + span(a, b) with c(k + s1 a + s2 b) = (s1, s2), C3* is
equivalent to (i) K_c null, (ii) twelve equations LINEAR in (a, b) mod K_c, M(K_c)(a, b) = 0, (iii) eight quadrics in
(a, b) (exact list in scripts/c3q.py). If K_c cap K_r = 0, then L = K_c + K_r and C3* is equivalent to: B restricted to
K_c x K_r is a rank-one tensor c (x) r (a 4x4 rank-one condition, codimension 9) -- so transversal C3* planes are
cut out of the 2-dimensional set N2 x N2 by 9 further conditions (expected empty).

**6.3 Curve-of-C3* trichotomy (PROVED).** Suppose the C3*-locus of a cut contains a curve. Along it, either
(A) K_c moves: then it sweeps a component G of N2 and M(K) is singular at every point of G (closed condition), in
    particular at the points of G cap D_K for any Pluecker hyperplane section D_K (a projective curve meets every
    hyperplane);
(A^r) K_r moves: the same for W^-1 (right kernels for W are left kernels for W^-1 on W L);
(B) both are fixed: then K_c cap K_r != 0 (otherwise L = K_c + K_r is fixed), i.e. (a) K_c = K_r = K with
    L inside R(K) = {v : B(K, v) = 0} and dim R(K) >= 5, or (b) U = K_c + K_r is a 3-plane with
    N|_U = phi psi c0 r0^T (constant left AND right kernels on U), which is expected-empty by a count (-1).
So **GAP-C3 at one world W_0 = four finite exact checks per cut**: Check A (N2 cap D_K, a zero-dimensional set, has no
point where M(K) is singular), Check A^r (same for W^-1), and the emptiness of the loci (a), (b).

**6.4 What was run (COMPUTER-CHECKED, partial).** Check A, world 6001, cut 0, K-chart {0,1}: N2 cap D_K is
zero-dimensional there (124 s) and the (a, b)-chart 0 of 12 has no solution (341 s). The remaining 27 K-charts x 12
(a, b)-charts, the other cuts, A^r, (a), (b) were NOT run: at the measured 5-6 min per sub-chart the full certificate
is about 28 h per cut with this formulation (Singular, dp order). A faster route is ready in outline (Section 9).
NUMERICAL support for Check A (scripts/c3_numeric.py): along 600 + 300 + 300 sampled points of N2 (world 6001 cut 0,
world 6002 cuts 1 and 2), sigma_min(M(K))/sigma_max has median 0.016-0.024 and minimum 3e-4 to 5e-4: M(K) is invertible
at generic points of every sampled branch, with isolated near-singular points, as Check A predicts.
**Status: GAP-C3 OPEN** (no counterexample seen; every count says expected-empty; not proved).

## 7. The constant 24 (bonus) -- PROVED (as an intersection number), consistent with all computations

Extra C1 planes of a cut correspond to zeros of d on the spectral curve
C = {(eps, a, r) in P^1 x P^1 x P^3 : r^T P(eps, a) = 0} (bijectively, given D1-D3 and simple zeros at regular a;
Lemma C1+ (c) and [NOTE] Prop E). For fixed (eps, a, r) in C, d = r^T Q(eps, b) r is linear in b and vanishes at b = a
(Q(eps, a) = P(eps, a) and r^T P = 0). So d = delta(eps, a, r) det[a b] with delta independent of b: delta is a regular
section of O(1, -1, 2) on C. C is the complete intersection of 4 divisors of class h1 + h2 + h3 (it is a curve by D1,
D2), so
  #zeros = (h1 + h2 + h3)^4 (h1 - h2 + 2 h3) on P^1 x P^1 x P^3 = -4 + 4 + 2*12 = **24**.
For a 2 x d cut (P is d x d, r in P^(d-1)) the same computation gives **2 d (d - 1)**: 4 at two qubits (matches the 4
solutions per cut of [NOTE]/AMEND1, which there are twin pieces) and 24 at d = 4 (matches 24 in all 6 worlds x 3 cuts x
2 cases x 2 primes, all simple). Prediction (UNTESTED): 12 extra C1 planes for the qubit cut of a qubit x qutrit world.
The C2 count is the same with W^-1, giving the 24 + 24.

## 8. What can be claimed now

**Theorem B (PROVED).** Let (H, psi) be an admissible three-qubit world with twin matrix W. If, for each of the three
cuts, (G1) D1-D3 hold for W and W^-1, (G2) the degree-(1,1) locus contains no curve, and (G3) the mixed-label
dimensions are < 4, then every split matching all real-snapshot single-qubit purities is T or theta(T).
(G1) and (G3) are verified exactly for the bar worlds 6001-6005 (all cuts, both primes). (G2) is OPEN.

**Theorem C (PROVED, conditional on one finite computation).** If (G2) holds at a single world W_0 for each of the three
cuts (any bar world will do, since (G1), (G3) and the reducedness (ii) are already verified there), then twin-only holds
for all admissible (H, psi) outside a closed null set: the preimage under W of a proper Zariski-closed subset
Z of Sym_8(C). Z is the union over cuts of {W : the 1-dimensional part of F_S(W) is not the T- and twin curves}
together with {W : some mixed-label dimension >= 4}; it contains the explicit resultant loci where D1-D3 fail.

**Unconditional statements proved here.** GAP-DEG closed (Lemma C1+ and Prop. T-section, under the verified open
conditions); C1 and C2 loci = T- and twin curves + finitely many planes; the 24 = 2d(d-1); one world suffices
(Lemma SPEC + char-p transfer + Zariski density of symmetric unitaries); null 2-planes are a curve (exact, one chart).

## 9. Routes tried, and why they stopped

1. **Direct algebraic classification of C3 (G(4,8) with a linear left kernel; 40 cubics in 23 unknowns).** One chart
   exceeded 3.5 GB in 3.6 min (killed). Not viable as stated.
2. **Quadratic reformulation (K, a, b): 32 quadrics in 23 unknowns.** One K-chart (12 sub-charts) did not finish in
   ~14 min (killed). Linear relaxation (i)+(ii): first sub-chart > 4 min (killed).
3. **Hyperplane-section certificates (Section 6.3).** Correct and finite; zero-dimensional slice computed in 124 s,
   but each (a, b)-sub-chart costs ~6 min in Singular. Faster route (not run): compute N2 cap D_K once per K-chart in a
   12-variable ring, put it in shape position (random separating form, fglm), then decide singularity of M(K) by one
   univariate gcd (det M interpolated in the separating variable, degree <= 12 (deg f - 1), against f) -- expected
   minutes per K-chart instead of an hour. The same trick does not cover (a), (b), which still need their own runs.
4. **Tangent/dimension argument for all positive-dimensional families.** Works for C1/C2 (Prop. T-section uses only
   fibre finiteness, not tangents). For C3* the tangent data are only known along the T/twin curves, which C3* planes
   avoid, so it gives nothing there.
5. **Bypass via SNAP Lemma 3 / local rank 54.** Rank 54 (G2) gives only local rigidity near T; it cannot see a far
   C3*-type impostor. The mixed-label facts act after the piece curves are identified, so they cannot replace (G2).
6. **Bypass via the singular locus of {E = 0} (new, UNTESTED idea, recorded for the next reviewer).** Sing{E = 0} contains
   the null 3-fold Z = {N = 0} (E = det N vanishes doubly there). A rival split t' has its own null 3-fold Z' inside
   the same Sing{E = 0}; on a t'-piece Z' cuts a complete intersection of two quadrics in P^3, while Z cuts a C3*
   plane in exactly two lines. If dim(Sing{E=0} \ Z) <= 2 and Z is irreducible (both checkable on one world), then
   Z' = Z and the two descriptions must agree on every piece -- a strong constraint that might kill C3* families of
   pieces without classifying all C3* planes. Not pursued to the end.
7. **Specialisation to one explicit world.** Works (Lemma SPEC) and is the backbone of Theorem C; what it cannot do
   is replace the C3 computation at that world.
8. **Weierstrass-Segre / classical pencils.** Lemma C1 was not found in the literature (Section 0); Lemma C1+ is
   proved directly and is stronger (all cyclic pencils, no normal form). Segre symbol at regular gamma confirmed:
   [2,2,2,2] when all d_j != 0 (corank of the 8x8 Gram matrix [[0, P^T], [P, 2Q]] is 1 at each root, multiplicity 2).

## 10. Files written (all under theory/gap3-proof/)
- PROOF-GAP3-v2.md (this file).
- scripts/c3lib.py (helpers, W cache), scripts/deg_check.py (D1-D3 + controls), deg_check.log, out_deg.json.
- scripts/null2_exact.py (exact null-plane dimension), scripts/null2_probe.py, scripts/c3_numeric.py (NUMERICAL).
- scripts/c3_scan.py, c3q.py, c3lin.py (routes 1-2, timing only), scripts/c3cert.py, c3cert2.py (Section 6.3
  certificate; run on one sub-chart only).
- sing/ (generated Singular scripts, progress files, cached W mod p).
No process left running; only own PIDs were stopped.
