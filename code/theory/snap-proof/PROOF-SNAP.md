# PROOF-SNAP: a finite set of readings fixes the tensor-product structure

Proof reviewer, QMEREO lane SNAP, 2026-12-04. Author line for any later write-up: Moki & Julio (AI-assisted).
This reviewer did not open probe/ or BAR-SNAP.md and has not seen any compute reviewer's numbers.

## In plain words

Soulas, Franzmann and Di Biagio (SFD) showed something surprising. Give a quantum system an energy operator H and one
"generic" state psi, and you can tell which way the system splits into parts (its tensor-product structure, TPS)
without being told. You make many new states R(H)psi by applying polynomials of H, and then ask how entangled each one is.
Their recipe asks about infinitely many states, and they left open how few would do.

**The analogy.** Think of locating a hidden object by shining torches at it and reading how bright each shadow is. One
shadow tells you little. But the object has only D "knobs" (its position and orientation), so you might hope a handful
of torches is enough, as long as you don't line them up badly.

**What we prove.** That hope holds. The space of all TPSs of n qudits is a smooth compact shape of dimension
D = d^(2n) - n(d^2-1) - 1 (D = 9 for two qubits). Pick 2D+1 polynomials at random. Then for **every** (H, psi) of the
kind SFD allow, the entanglement purities of those 2D+1 states pick out the TPS among **all** TPSs, with probability 1.
If you only need to identify a typical TPS, D+1 random readings suffice. With fewer than D readings it can never work,
and with exactly D it can't work for every TPS. So the true count sits between D+1 and 2D+1 for "every TPS", and at D or
D+1 for "a typical TPS". An exact integer computation confirms that D readings already pin the TPS down locally, for two
qubits (D = 9), three qubits (D = 54) and two qutrits (D = 64).

**The surprise.** Stoica wrote that "infinitely many constraints" would still be needed. In the plain sense of counting
equations, that's false: a fixed finite number is enough. What survives of his point is real but different. A finite
list of numbers can still carry unlimited precision. The TPS this recipe picks rotates in time as psi evolves. And no
one has shown that a single finite list works for every H and psi at once (Section T3).

**Where we are.** T1 is proved for purities (and for entropies when every site is a qubit). For von Neumann entropy with
qudits d >= 3 it is proved conditional on one cited-but-unopened fact about tame (o-minimal) geometry (GAP-1).
T2 is proved, and its computational lemma has been discharged at three sizes. We also found an error in SFD's Lemma A.1
(the swap gate is a counterexample). It does not sink their Theorem 3.9, but it means "separating" needs the corrected
lemma proved here (Lemma 3).

**Why it matters.** It turns a "countably infinite" relational definition of subsystems into one that a laboratory could
in principle check with finitely many measurements. It also shows the count is set by the dimension of the space of
ways to split the system, which is a geometric quantity.

---

## 0. Sources opened (with locators)

- [SFD] Soulas, Franzmann, Di Biagio, arXiv:2512.07468v2, HTML read 2026-12-04 at https://arxiv.org/html/2512.07468v2.
  Used: Def. 2.1 (TPS = equivalence class of isomorphisms T: H -> (x)_i H_i, with T1 ~ T2 iff T1 T2^{-1} is a product
  of local unitaries combined with a permutation of factors); Def. 3.1, Ex. 3.2 eq. (8) (the kind K_HSF(sigma,Lambda),
  stated to be determined with a free U(H)-action); Def. 3.3 eq. (9); Cor. 3.7; Thm 3.9 (hypotheses: sigma
  non-degenerate, all lambda_i != 0); eqs. (18)-(19) (span of R(H)psi is all of H); eq. (20) (property P_L built from
  the von Neumann entropies s_{R,i}); the proof sentence that a pure tensor is characterised by all partial states
  having zero entropy; the countable (Q+iQ)[X] remark; Lemma A.1 (Appendix A); and the Sec. 3.3 sentence "the question of
  finding the minimal set of vectors able to determine a TPS is open."
- [DG] Dym, Gortler, "Low Dimensional Invariant Embeddings for Universal Geometric Learning", arXiv:2205.02956, HTML
  read 2026-12-04. Used: Def. 1.4, 1.5 (semi-algebraic sets and maps); Def. 1.6 (family of G-invariant semi-algebraic
  functions p: M x R^{D_w} -> R; separating; strongly separating; the remark that separation implies strong separation
  when p is polynomial in w); **Thm 1.7** (G acts on semi-algebraic M of dimension D_M; if p strongly separates orbits
  then for Lebesgue-a.e. (w_1..w_{2D_M+1}) the functions p(.,w_i) separate orbits); Lemma 1.8 and the proof of Thm 1.7
  (Sec. 1.3: the bad set B_m has dim <= m D_w - 1 when m >= 2 D_M + 1); Defs 3.1, 3.2 and **Thm 3.3** (generic
  separation with D_M + 1). The dimension used is the stratification dimension (Sec. 1.3).
- [St] Stoica, "Comment on 'On the emergence of preferred structures in quantum theory'...", arXiv:2603.07674v1, HTML
  read 2026-12-04. The sentence "we will still need infinitely many constraints to determine a unique TPS" sits, in the
  HTML I read, at the end of Sec. 4.1, where Sec. 4.2 begins (the brief places it in Sec. 4.2). The same section says the
  TPS is "determined by a finite number of parameters" and that almost all choices of the s-values give incompatible
  constraints. Sec. 5.2 (Remark 3 and the three options that follow) covers the time dependence of the TPS.

Not opened (so used only where marked GAP): o-minimal dimension theory (van den Dries, *Tame topology*), Wilkie's
o-minimality of R_exp, and Westwick's classical theorem on maps preserving decomposable tensors. Lemma 3 below replaces
Westwick with a self-contained proof.

## 1. Setting and notation

Fix n >= 2 and d >= 2, and let H_d^{(x)n} =: Hs, with N = d^n. Fix the reference factorisation of Hs.

- **L** = { c u_1 (x) ... (x) u_n : |c| = 1, u_i in U(d) } subset of U(N), the local unitary group. It is a closed
  subgroup with dim L = n(d^2-1) + 1.
- **Ordered TPS space** T := U(N)/L. The coset t = [W] is the TPS whose site-i observables are W (X (x) 1) W^dagger,
  equivalently the isomorphism W^dagger: Hs -> (C^d)^{(x)n}. Changing W to W l (l in L) changes this isomorphism by a
  local unitary, so cosets of L are exactly SFD's TPSs before quotienting by permutations.
- **SFD's TPS space** (Def. 2.1) is T/S_n, with S_n acting by [W] -> [W P_sigma] (P_sigma permutes the factors). This is
  well defined because P_sigma normalises L.
- **D := dim T = N^2 - n(d^2-1) - 1 = d^(2n) - n(d^2-1) - 1.** Examples: (n,d) = (2,2): D = 9; (3,2): D = 54;
  (2,3): D = 64. **[Lean candidate L1: the integer identities 16-6-1 = 9, 64-9-1 = 54, 81-16-1 = 64, and 2D+1 = 19, 109, 129.]**
- **Unnormalised purity** of site i of a vector v in TPS t = [W]:
  Q_i(t, v) := Tr[(Tr_{not i} W^dagger v v^dagger W)^2]. It is well defined on cosets, since a local unitary conjugates the
  reduced state, and it is homogeneous of degree 4 in v. The normalised purity is Q_i/||v||^4, and ||v|| does not depend
  on t. So unnormalised and normalised purities carry the same information about t.
- **Admissible pairs.** A := { (H, psi) : H Hermitian with non-degenerate spectrum, and <omega_j|psi> != 0 for every
  eigenvector omega_j }. This is exactly SFD's Thm 3.9 hypothesis (sigma non-degenerate, all lambda_i != 0).

### Lemma 0 (admissibility is a single polynomial condition; the R -> vector map)
Let Kr(H,psi) := [psi, H psi, ..., H^{N-1} psi] (an N x N matrix). Then (H,psi) in A iff det Kr(H,psi) != 0. For
(H,psi) in A, the map r = (r_0..r_{N-1}) |-> R(H)psi = Kr(H,psi) r, from C[X]_{<N} ~ C^N to Hs, is a linear bijection.
More generally, for any M >= N-1 the map C[X]_{<=M} -> Hs is a linear surjection.

*Proof.* In the eigenbasis, Kr = diag(c_j) V with c_j = <omega_j|psi> and V the Vandermonde matrix V_{jk} = omega_j^k.
So det Kr = (prod_j c_j) prod_{j<k}(omega_k - omega_j), which is nonzero iff all c_j != 0 and the spectrum is
non-degenerate. Surjectivity for M >= N-1 holds because C[X]_{<N} is a subspace. (This is SFD eqs. (18)-(19), made
explicit.) QED

Consequence: the complement of A is the zero set of the nonzero real polynomial |det Kr|^2 in (Re, Im)(H, psi). It is
closed and Lebesgue-null. Moreover the pullback, under a linear surjection, of a Lebesgue-null set is null. So "generic
vectors v_k" and "generic polynomials R_k" are interchangeable for each fixed (H,psi) in A.

## 2. A semi-algebraic model of the TPS space

Let (X_a)_{a=1}^{d^2-1} be a Hilbert-Schmidt-orthonormal basis of traceless Hermitian d x d matrices. For W in U(N) and
each site i, put Y_{i,a}(W) := W (X_a at site i, identity elsewhere) W^dagger. Then <Y_{i,a}, Y_{i,b}>_HS =
d^{n-1} delta_ab. Define the real-linear superoperator on Herm(N)

  Pi_i(W) := d^{-(n-1)} sum_a |Y_{i,a}(W)>> <<Y_{i,a}(W)|,

which is the HS-orthogonal projector onto W su(d)_i W^dagger. Set Phi(W) := (Pi_1(W), ..., Pi_n(W)).

### Lemma 1 (model)
(a) Phi is polynomial in (Re W, Im W) and constant on cosets W L.
(b) Phi(W) = Phi(W') iff W' in W L.
(c) T_mod := Phi(U(N)) is a compact semi-algebraic set. It is a single orbit of the compact group U(N) acting
polynomially (by Ad conjugation) on the target space, hence a smooth compact embedded submanifold of dimension D, and
Phi descends to a homeomorphism T -> T_mod. Its stratification dimension in the sense of [DG, Sec. 1.3] is D.
(d) For unit v, Tr rho_i^2 = 1/d + d^{n-1} <<vv^dagger| Pi_i(W) |vv^dagger>>. In general,
Q_i(t, v) = ||v||^4/d + d^{n-1} <<vv^dagger| Pi_i |vv^dagger>>. So Q_i is a polynomial function on T_mod x Hs.

*Proof.* (a) The entries are quadratic in W and W-bar. For l = c u_1(x)...(x)u_n, Y_{i,a}(Wl) = W (u_i X_a u_i^dagger at
i) W^dagger, and conjugation by u_i acts orthogonally on su(d), so the sum defining Pi_i is unchanged. (b) "If" is (a).
Conversely, let V := W'^dagger W. Equality of Phi means Ad_V maps each site algebra M_d(C)_i (spanned by 1 and su(d)_i)
onto itself. Then Ad_V restricted to M_d(C)_i is a *-automorphism of a full matrix algebra, hence inner: Ad_{u_i}.
The site algebras generate M_N(C), so Ad_V = Ad_{u_1(x)...(x)u_n} on all of M_N(C). Hence V = c u_1(x)...(x)u_n in L.
(c) The image of a real algebraic set under a polynomial map is semi-algebraic (Tarski-Seidenberg). Orbits of a compact
Lie group in a finite-dimensional representation are compact embedded submanifolds of dimension dim G - dim Stab. Here
Stab = L by (b), so the dimension is N^2 - dim L = D. A continuous bijection from a compact space to a Hausdorff space
is a homeomorphism. A smooth submanifold of dimension D, viewed as one stratum, has stratification dimension D.
(d) Write rho_i = 1/d + sum_a r_a X_a with r_a = Tr(rho_i X_a) = <v|Y_{i,a}|v> (for unit v). Then Tr rho_i^2 =
1/d + sum_a r_a^2 and <<P|Pi_i|P>> = d^{-(n-1)} sum_a <v|Y_{i,a}|v>^2. Scale by ||v||^4. QED
**[Lean candidate L2: the identity Tr rho^2 = 1/d + sum_a Tr(rho X_a)^2 for an HS-orthonormal traceless basis, at d = 2
(Pauli/sqrt2), as a polynomial identity over Q.]**

The ingredients cited without opening a source (Tarski-Seidenberg, orbits of compact groups, inner automorphisms of
M_d(C)) are textbook facts, but the citation discipline asks for a locator. **GAP-0 (citation only, not mathematics):**
open BCR *Real Algebraic Geometry* Thm 2.2.1 / Prop. 2.2.7 and a Lie-group text for the orbit statement before release.

## 3. Separation: the corrected Lemma A.1

**SFD's Lemma A.1 is false as stated.** As read, it says an operator A on H_1(x)...(x)H_n is a product of single-site
operators iff A maps pure tensors to pure tensors.
- Counterexample 1: for H_1 = H_2 = C^d, SWAP(a(x)b) = b(x)a is a pure tensor, but SWAP is not A_1(x)A_2. If it were,
  then SWAP(e_1(x)e_1) = e_1(x)e_1 forces A_1 e_1 || e_1, while SWAP(e_1(x)e_2) = e_2(x)e_1 forces A_1 e_1 || e_2.
- Counterexample 2 (non-invertible): A = |x_1(x)x_2><y| with y entangled sends every vector to a multiple of a pure
  tensor, but it is not a product operator.

Theorem 3.9 survives because SFD's Def. 2.1 quotients by permutations, and in the theorem the map U is unitary. But the
step "U is a product of local unitaries, so T = T'" needs the version below.

### Lemma 2 (subspaces of product vectors)
In C^a (x) C^b, let S be a linear subspace of dimension >= 2 all of whose vectors are product vectors. Then
S = x(x)B or S = A(x)y.

*Proof.* If x_1(x)y_1 and x_2(x)y_2 lie in S with x_1 not parallel to x_2 and y_1 not parallel to y_2, then their sum has
coefficient matrix x_1 y_1^T + x_2 y_2^T of rank 2, so it is not a product vector. Hence any two vectors in S share a
factor up to scale. Take independent u_1 = x_1(x)y_1 and u_2 = x_2(x)y_2 in S, and say x_1 || x_2 (so y_1 is not
parallel to y_2). For any nonzero u = x(x)y in S: if x were not parallel to x_1, then y || y_1 and y || y_2, which is a
contradiction. So S is contained in x_1 (x) C^b. The other case is symmetric. QED

### Lemma 3 (unitaries preserving product structure)
Let P_i be the set of vectors in (C^d)^{(x)n} that factor as (site i) (x) (rest), and P the set of fully product
vectors.
(a) n = 2: if V in U(d^2) satisfies V(P) = P, then V = c (u_1(x)u_2) or V = c (u_1(x)u_2) SWAP.
(b) n >= 3: if V in U(d^n) satisfies V(P_i) = P_i for every i, then V in L.

*Proof.* (a) Take a = b = d >= 2. Both V and V^{-1} preserve P, so V maps product-vector subspaces bijectively onto
product-vector subspaces, preserving inclusion and dimension, and hence maps maximal ones to maximal ones. By Lemma 2
the maximal ones are F_L = {x(x)C^d} and F_R = {C^d(x)y}. Two members of the same family meet in 0; a member of F_L and
a member of F_R meet in a line. Suppose V(L_x) is in F_R for some x. For x' not parallel to x, V(L_{x'}) meets V(L_x) in
0, so V(L_{x'}) is also in F_R. Hence V(F_L) is contained in F_R, and likewise V(F_R) is contained in F_L. (If some R_y
went to F_R, then every V(L_x), which lies in F_R and meets V(R_y) in a line, would equal V(R_y). That contradicts
injectivity.) Replacing V by SWAP V, we may assume V(F_L) = F_L and V(F_R) = F_R. Write V(x(x)C^d) = phi(x)(x)C^d and
V(C^d(x)y) = C^d(x)chi(y). Then V(x(x)y) lies in their intersection, which is C phi(x)(x)chi(y).
In bases e_i, f_j, write V(e_i(x)f_j) = c_ij a_i (x) b_j, with the a_i independent (injectivity). For x = sum x_i e_i,
V(x(x)f_j) = (sum_i x_i c_ij a_i) (x) b_j must be parallel to phi(x)(x)b_j for every j. So the injective linear maps
M_j: x |-> sum_i x_i c_ij a_i satisfy M_j x || M_k x for all x. Then M_j^{-1} M_k (on the span) has every vector as an
eigenvector, so it is scalar, and c_ik = lambda_jk c_ij. Hence c_ij = alpha_i beta_j, and V = A(x)B with
A e_i = alpha_i a_i and B f_j = beta_j b_j. Unitarity gives A^dagger A (x) B^dagger B = 1, so A and B are scalar
multiples of unitaries.
(b) Cut i | rest is C^d (x) C^{d^{n-1}} with d != d^{n-1}. For a != b the maximal families have different dimensions, so
V cannot exchange them, and the argument in (a), run without SWAP and using V(P_i) = P_i, gives V = A_i (x) B_i across
that cut. Take i = 1: V = A_1 (x) B_1 with B_1 on sites 2..n. For j >= 2 and w on sites 2..n, e(x)w is in P_j iff w is
product across j | (sites 2..n other than j). Since V(e(x)w) = A_1 e (x) B_1 w and V^{-1} has the same form, B_1
preserves each of these sets.
If n - 1 >= 3, induction gives B_1 local. If n = 3, (a) gives B_1 = b_2(x)b_3 or (b_2(x)b_3) SWAP_23. The swap is
excluded: take v = a (x) (an entangled vector on sites 1,3) in P_2. Then V v = A_1 SWAP_23 (...) is entangled across
sites 1,2, so it is not in P_2. QED

### Lemma 4 (separation)
Let t != t' in T.
(a) n >= 3: there exist v in Hs and i with Q_i(t,v) != Q_i(t',v).
(b) n = 2: Q_1 = Q_2 identically (Schmidt). There exists v with Q_1(t,v) != Q_1(t',v) iff t' != swap(t).
Moreover Q_1(swap t, v) = Q_1(t, v) for all v.

*Proof.* v is in P_i(t) iff Q_i(t,v) = ||v||^4 (the site-i reduced state is pure iff v factors as site i (x) rest).
With t = [W], P_i(t) = W P_i^ref. If all labelled purities agree, then P_i(t) = P_i(t') for every i, so
V := W'^dagger W preserves every P_i^ref. Lemma 3(b) gives V in L, so t = t'. For n = 2, P_1 = P_2 = P, and Lemma 3(a)
gives V in L or V in L·SWAP, i.e. t' in {t, swap t}. Conversely, swap only relabels the two sites, and Q_1 = Q_2. QED

This is the only part of SFD Thm 3.9 that we rely on, re-proved: the span statement (eqs. 18-19, our Lemma 0) and the
"zero entropy = pure tensor" characterisation, upgraded from "all sites pure" to labelled per-site purities, together with
Lemma 3 in place of Lemma A.1. Lemma 4 is exactly DG's "separating" hypothesis. In fact it is stronger than what SFD's
argument supplies, because it uses only the vanishing pattern of the purities.

## 4. T1: finiteness

Fix (H,psi) in A. For polynomials R_1..R_m in C[X]_{<=M} (with M >= N-1), define the **reading map**
F_R: T -> R^{m x n}, t |-> (Q_i(t, R_k(H)psi))_{k,i}. For n = 2 use only i = 1.

### Theorem T1 (purities; all d)
Let n >= 2, d >= 2, D = d^(2n) - n(d^2-1) - 1, and m >= 2D+1.
(i) **(All TPSs.)** For every (H,psi) in A there is a set E_full(H,psi) subset (C[X]_{<=M})^m of Lebesgue measure zero
such that for every (R_1..R_m) outside it:
  - n >= 3: F_R is injective on the ordered TPS space T. In particular it is injective on SFD's TPSs T/S_n.
  - n = 2: F_R(t) = F_R(t') iff t' in {t, swap t}, i.e. F_R is injective on SFD's TPSs.
  For n = 2 this uses m >= 2D+1 scalar readings (one purity per vector). For n >= 3 one can use 2D+1 scalar readings
  r_k = sum_i c_{k,i} Q_i(t, R_k(H)psi), with generic coefficients c_k in R^n.
(ii) **(Generic TPS.)** With m >= D+1, for every (H,psi) in A and (R_k) outside a null set E_gen(H,psi), there is a
semi-algebraic subset N_R of T (stable under swap for n = 2), with dim N_R < D, such that every t not in N_R is
determined: F_R(t) = F_R(t') implies t' = t (respectively t' in {t, swap t}).
(iii) The exceptional sets depend on (H,psi) only through its unitary orbit, i.e. through (sigma, Lambda).
(iv) **Relational form, matching SFD Def. 3.3.** For R outside E_full and readings q_{k,i} := Q_i(t_0, R_k(H_0)psi_0),
the property P_q(H,psi,t) := [ Q_i(t, R_k(H)psi) = q_{k,i} for all k,i ] determines the product kind
K_HSF(sigma,Lambda) x K_TPS in the sense of SFD Def. 3.3. This uses finitely many vectors in place of SFD's
countably many.

*Proof.* By Lemma 0, R |-> v = R(H)psi is a linear surjection, so it suffices to prove the statements for a.e. vector
tuple (v_1..v_m) in Hs^m ~ R^{2Nm}.
Take M = T_mod (Lemma 1), with D_M = D. Take G = {e} if n >= 3, and G = {e, swap} acting polynomially on T_mod (by
permuting Pi_1, Pi_2) if n = 2.
For n = 2, take the family p(t, v) = Q_1(t, v), with D_w = 2N. For n >= 3, take p(t, (v,c)) = sum_i c_i Q_i(t, v), with
D_w = 2N + n. By Lemma 1(d), p is polynomial on M x R^{D_w}, so it is semi-algebraic (DG Def. 1.5). It is G-invariant
(trivially for n >= 3; by Lemma 4(b) for n = 2). It separates G-orbits by Lemma 4 (for n >= 3, choose c = e_i). Since p
is polynomial in w, separation implies strong separation (DG remark after Def. 1.6). Directly: for x not ~ y,
w |-> p(x,w) - p(y,w) is a nonzero polynomial, whose zero set has dim <= D_w - 1.
DG Thm 1.7 then gives (i) for a.e. (w_1..w_{2D+1}). For n >= 3, Fubini gives that for a.e. (v_k), a.e. (c_k) works, and
then the full n-tuples Q_i(t,v_k) separate a fortiori. Extra readings (m > 2D+1) cannot destroy injectivity.
(ii) is DG Thm 3.3 with singular set empty: separation holds everywhere, so "strongly separates generically" holds with
N = empty, and dim(empty) < D.
(iii) Q_i(U t, U v) = Q_i(t, v) and R_k(U H U^dagger) U psi = U R_k(H) psi, so the reading maps for (H,psi) and
(UHU^dagger, U psi) differ by the homeomorphism t |-> Ut of T.
(iv) By (iii) the same R works on the whole orbit K_HSF(sigma,Lambda). SFD state that U(H) acts freely on it
(Ex. 3.2), so by SFD Cor. 3.7 it suffices that for each (H,psi) exactly one TPS satisfies P_q. Existence: the TPS
U t_0, where (H,psi) = U·(H_0,psi_0). Uniqueness: injectivity from (i). QED

**On "generic".** (H,psi): every admissible pair, where the non-admissible set is the zero set of one nonzero polynomial
(Lemma 0). R: outside a Lebesgue-null set. By the proof of DG Thm 1.7 (dim B_m <= m D_w - 1), the bad set is contained
in a semi-algebraic set of dimension < m D_w, so the good set contains an open dense set. TPS: "all TPSs" in (i); "all
outside a lower-dimensional semi-algebraic set depending on R" in (ii).

**Two qubits, explicitly.** D = 9: 19 random polynomials (degree <= 3) suffice for every TPS, and 10 suffice for a
generic TPS. By T2, at least 10 are needed for every TPS and at least 9 for local identifiability.

### Theorem T1-S (von Neumann entropies)
(a) **All sites qubits (d = 2, any n).** For a qubit state with normalised purity q in [1/2, 1], the larger eigenvalue
is lambda = (1 + sqrt(2q - 1))/2, and S = h(lambda) is a strictly decreasing bijection [1/2,1] -> [0, log 2]. So,
reading by reading, site entropies and site purities of the same vector determine each other, and T1 holds verbatim with
entropies. **[Lean candidate L3: strict antitonicity of q |-> h((1+sqrt(2q-1))/2) on [1/2,1].]**
(b) **Renyi-2, any d.** S_2 = -log(normalised purity) is a strictly monotone function of purity, so T1 holds verbatim for
Renyi-2 entanglement entropies.
(c) **Local spectra, any d.** The readings Tr rho_i^k (k = 2..d) are polynomial, and the family that includes them
still separates (the k = 2 terms alone already do). So T1 holds for full local spectra. Entropies are functions of
those spectra, but that is the wrong direction for a corollary.
(d) **von Neumann entropy with some d >= 3: conditional.** A single purity no longer fixes the entropy, and S is not
semi-algebraic, so DG Thm 1.7 does not apply as stated. What we can prove:
  - The entropy family is separating. This is SFD's argument: zero entropy at site i iff pure, then Lemma 4.
  - It is strongly separating. For t != t', the function f(v) = S_i(t,v) - S_i(t',v) is real-analytic on
    U = { v : both site-i reduced states have full rank }. U is the complement of a complex-algebraic proper subset of
    C^N (rank of a d x d^{n-1} coefficient matrix that is complex-linear in v), so U is connected, open and dense.
    If f were identically 0 on U, then by continuity f = 0 everywhere, contradicting separation. So the zero set of f has
    empty interior, and it has dim <= 2N - 1 as a definable set.
  - Everything is definable in the o-minimal structure R_exp (x log x is definable, and eigenvalues are semi-algebraic).
  **GAP-1:** the proof of DG Thm 1.7 uses only (1) Tarski-Seidenberg-type closure, (2) the fibre-dimension lemma
  (DG Lemma 1.8), and (3) "dim < l implies Lebesgue-null". All three hold for sets definable in an o-minimal expansion
  of the reals, so Thm 1.7, and hence T1 with 2D+1 entropy readings, should transfer. I have not opened van den Dries
  (Tame topology, Ch. 4) or Wilkie (1996), so this transfer is a GAP, not a theorem.
  **So what changes for d >= 3 is the proof route, not the conjectured count: unconditional with purities, conditional
  (GAP-1) with entropies.**

## 5. T2: lower bound and the Jacobian certificate

### Theorem T2 (dimension lower bounds; any continuous readings, purities or entropies)
Let F: T -> R^m be continuous and constant on the classes of SFD's TPS equivalence relevant to it (swap-invariant for
n = 2). Write T' = T for n >= 3 and T' = T/{swap} for n = 2. T' is a compact D-manifold, because swap acts freely:
W SWAP = W l would force SWAP in L, which Lemma 3(a)'s counterexample rules out.
(a) If F is injective on some nonempty open subset of T', then m >= D.
(b) If F is injective on all of T', then m >= D+1.

*Proof.* (a) If m < D, compose with R^m -> R^D (x |-> (x,0)). This gives an injective continuous map from an open
D-ball into R^D whose image lies in a proper subspace, so it has empty interior. Brouwer's invariance of domain says the
image is open, which is a contradiction. (b) If m = D, F(T') is open by invariance of domain (applied in charts) and
compact, hence closed. Being nonempty, it would be all of R^D, which is not compact. So m >= D+1, and m <= D is
impossible. QED

So for SFD's question: **the minimal number of scalar readings determining every TPS lies in [D+1, 2D+1]**, and for a
generic TPS it lies in {D, D+1}. Here a reading is one scalar; for n = 2 that is one vector.

### Lemma T2-J (one exact rational rank computation certifies the generic rank)
Let v_1..v_m be in Hs. Let J(v) be the real Jacobian, at the reference TPS t_0 = [1], of t |-> (Q_i(t, v_k))_{k,i}
(only i = 1 for n = 2), in the Cayley chart W = (1 - iK)(1 + iK)^{-1}, with K Hermitian (N^2 real coordinates). Then:
1. J(v)[(k,i), K] = 4i Tr(K [P_k, A_{k,i}]), with P_k = v_k v_k^dagger and A_{k,i} = rho_i(v_k) embedded at site i.
   Every entry of J is a real polynomial in (Re v, Im v) with integer coefficients.
2. rank J(v) <= D for all v, because Lie(L) = { sum_i local Hermitian } lies in the kernel (Q is L-invariant).
3. **(Semicontinuity certificate.)** If rank J(v*) >= r at one point v*, e.g. a Gaussian-integer point, then
   rank J(v) >= r for all v outside a proper real-algebraic subset of Hs^m, hence for Lebesgue-a.e. v.
   Moreover, for each such v, rank dF_R(t) >= r for all t outside a proper analytic, hence null, subset of T.
4. **(Modular shortcut.)** If v* has Gaussian-integer entries, J(v*) is an integer matrix and
   rank_Q J(v*) >= rank_{F_p} (J(v*) mod p) for any prime p. So rank_{F_p} = D certifies rank_Q = D.
5. If r = D and m·(readings per vector) = D, then for a.e. (R_k) the reading map is a local diffeomorphism near almost
   every t. So exactly D generic readings achieve local identifiability, and T2(a) is sharp.

*Proof.* 1: W^dagger v = v + 2iKv + O(K^2), so delta P = 2i[K,P] and delta Q_i = 2 Tr(A delta P) = 4i Tr(K [P,A]).
2: invariance. 3: some r x r minor is a nonzero polynomial in v (nonzero at v*). Its zero set is proper real-algebraic,
hence closed and null. Its complement is where rank >= r. For t = [W]: Q_i(Wt_0, v) = Q_i(t_0, W^dagger v), so
rank dF(t) = rank J(W^dagger v_1, ..., W^dagger v_m), which is real-analytic in W on the connected group U(N) and
nonzero at W = 1. 4: an r x r minor that is nonzero mod p is a nonzero integer. 5: the inverse function theorem on
T near t, together with item 3 (dim T = D). QED

**Discharge (exact, integer arithmetic, this reviewer).** Script:
`theory/snap-proof/jacobian_rank_check.py`, run as
`py -3.11 jacobian_rank_check.py n d nvec seed`, p = 2^61 - 1,
Gaussian-integer vectors with entries in [-3,3]:

| (n,d) | D | vectors | scalar readings | columns | rank mod p | certified |
|---|---|---|---|---|---|---|
| (2,2) | 9 | 9 | 9 | 16 | 9 | rank_Q = 9 = D |
| (2,2) | 9 | 12 | 12 | 16 | 9 | cap at D confirmed (positive control for item 2) |
| (2,2) | 9 | 8 | 8 | 16 | 8 | full row rank |
| (3,2) | 54 | 18 | 54 | 64 | 54 | rank_Q = 54 = D |
| (3,2) | 54 | 17 | 51 | 64 | 51 | full row rank |
| (2,3) | 64 | 64 | 64 | 81 | 64 | rank_Q = 64 = D |

So for these sizes, D scalar purity readings of generic vectors (equivalently generic R_k(H)psi, for any admissible
(H,psi)) are generically locally identifying. **[Lean candidate L4: rank of the explicit 9 x 16 integer matrix
from seed 1 is 9. This is a finite exact statement, and a 9 x 9 nonzero minor suffices.]** The seed-to-matrix step is
deterministic Python. Pinning the matrix in a file would make the Lean statement self-contained (not done).

## 6. T3: what survives of Stoica's "infinitely many constraints"

Being fair to [St]: in the HTML I read, the claim follows his own count that the TPS has finitely many parameters and
that the s-values are overdetermined. His sentence is about the *equations* "entropy of R(H)psi = s_{R,k}".

1. **Literal count: refuted.** By T1, 2D+1 equations (19 for two qubits) determine the TPS, for every admissible
   (H,psi), with the R_k chosen generically. Stoica's overdetermination point survives intact and becomes quantitative:
   the image F_R(T') is a D-dimensional compact set in R^{2D+1}, so Lebesgue-almost every assignment of values is
   inconsistent.
2. **Precision, not count.** Finitely many equations, but their right-hand sides are exact reals. A finite-precision
   version (readings known to +/- eps) determines the TPS only to within a neighbourhood, whose size is controlled by the
   smallest singular value of the reading map. That number is not bounded here. **OPEN.**
3. **Time.** Since e^{-iHt} commutes with H, psi(t) = E_t(H) psi for the interpolating polynomial E_t (Lemma 0), and by
   T1(iii) the TPS selected by fixed values q from (H, psi(t)) is e^{-iHt} t_0. A time-independent TPS therefore needs
   time-dependent values q(t): finitely many equations at each instant, but a continuum of them over all t. This is
   Stoica's Sec. 5.2 point, and our result does not touch it. (The covariance used here is proved: T1(iii).)
4. **Non-generic psi or H.** If (H,psi) is not in A, the Krylov space span{R(H)psi} = range Kr(H,psi) is proper. For
   psi an eigenvector it is one-dimensional, so even infinitely many readings fail to determine the TPS, as SFD note.
   This is "not determined at all", not "infinitely many needed". Whether some non-admissible pairs still determine the
   TPS with readings confined to the Krylov space is **OPEN (UNTESTED)**. DG does not apply verbatim, because the vector
   family no longer ranges over all of Hs, and separation would have to be re-proved on the subspace.
5. **Uniformity.** T1 lets the null set E_full depend on (sigma, Lambda). Whether a single finite list R_1..R_m works for
   all admissible (H,psi) simultaneously is **OPEN**. (Fubini only gives: for a.e. R-list, the set of bad (H,psi) is null.)
   This is the strongest sense in which "infinitely many" could still be defended, and I could neither prove nor refute
   it.
6. **Low-degree polynomials.** If deg R_k < N-1 is imposed, the vectors range over a proper subspace, and the same caveat
   as in item 4 applies. **OPEN.**

## 7. GAP and status ledger

- T1 (purities, all n >= 2, d >= 2, equal local dimensions): PROVED, modulo GAP-0 (textbook citations not yet opened:
  Tarski-Seidenberg, compact-group orbits, inner automorphisms).
- T1-S(a,b,c): PROVED (same GAP-0). T1-S(d) (von Neumann, some d >= 3): CONDITIONAL on GAP-1 (o-minimal transfer of DG
  Thm 1.7; sources not opened).
- Unequal local dimensions d_i: NOT COVERED. Lemma 3(b) uses d != d^{n-1}. A cut with d_i = prod_{j != i} d_j (e.g.
  4,2,2) needs the swap case of Lemma 3(a) re-examined. Lemma 2 and Lemma 3(a) hold for a != b without the swap.
- T2 (a), (b), Lemma T2-J: PROVED. Discharged at (2,2), (3,2), (2,3).
- SFD Lemma A.1: counterexample recorded (SWAP; rank-one). Their Thm 3.9 is unaffected, because Def. 2.1 includes
  permutations, but its proof should cite a corrected lemma.
- Lean candidates: L1 (dimension arithmetic), L2 (Bloch purity identity at d = 2), L3 (qubit entropy is monotone in
  purity), L4 (exact rank of the 9 x 16 two-qubit Jacobian).
- Gap between bounds: the minimum for all TPSs is in [D+1, 2D+1] and for a generic TPS in {D, D+1}. Pinning these is
  **OPEN**, and is the natural sealed test for a compute reviewer (e.g. a search for collisions of D+1 readings).
