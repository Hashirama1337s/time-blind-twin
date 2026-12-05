# NOTE GAP3: linear spaces in the complexified purity quartics, and what they say about a third split

Lead reviewer, sealed test GAP3 (seal 02eaf74b49, AMEND1 914ddeb60b), 2026-12-04. Author line for any later write-up:
Moki & Julio (AI-assisted). Status labels: PROVED, COMPUTED (exact mod p / certified), GAP (not proved).

## In plain words
At two qubits, time-blind data pin a world's split down to itself or its time-reversed twin. The referee's suggested
route to the same answer at three qubits was: the data of each cut are one quartic polynomial, every split that fits
must hide its "product pieces" (4-dimensional flat slices) inside the zero set of that quartic, so list all such flat
slices; if only the two families of T and of its twin are there, we are done.
We found that the quartic hides MORE flat slices than that: 24 + 24 isolated ones per cut, in every world tried,
proved exactly and certified with interval arithmetic. They are not pieces of T or of the twin. So the route, as
stated, cannot close the question. But these extra slices are isolated points, and a split's pieces always come in a
one-parameter family (one slice for each state of the cut-off qubit), so isolated slices cannot belong to any split.
The question therefore becomes: are the only one-parameter families of slices the two we know? We prove a large part
of that (everything of "constant-kernel" type at regular parameters) and isolate exactly what is left (GAP-C3, GAP-DEG).

## 1. The data quartic (PROVED)
Three qubits (or 2 x d in general), cut S | S^c with S one qubit. For v in F = {R(H) psi : R real} we have
conj(v) = W v (W = conj(B) B^-1, PROOF-MIRROR (b)). For a qubit S, Tr rho_S^2 = |v|^4 - 2 det rho_S and
rho_S = M_S(v) M_S(v)^dag, M_S(v) the 2 x (N/2) reshaping. On F, M_S(v)^dag = M_S(Wv)^T, so the real data of the cut
are exactly the polynomial
      E_S(u) = det( M_S(u) M_S(Wu)^T )     (u in C^N),
because two polynomials agreeing on the totally real N-dimensional F agree on C^N (F + iF = C^N). A split t' = [V']
fits the data iff E_S^{t'} = E_S^{T}, where E_S^{t'}(u) = det(M_S(V'^dag u) M_S(V'^T W u)^T).
By Cauchy-Binet E_S(u) = sum over 2x2 minors mu of mu(M_S(u)) mu(M_S(Wu)) (the referee's form).

Pieces. The T-piece Pi_alpha = alpha (x) C^{N/2} (alpha in C^2) lies in {E_S = 0} (M_S(u) has rank 1 there); the twin
pieces W^-1 Pi_alpha too (M_S(Wu) rank 1). If t' fits, its pieces V'(alpha (x) C^{N/2}) lie in {E_S = 0}.

## 2. Trichotomy (PROVED)
Let L be a 4-plane (three qubits; N/2-plane in general) with E_S|_L = 0. Then the 2x2 matrix N(u) = M_S(u)M_S(Wu)^T
restricted to L (polynomial entries of degree 2 in coordinates s of L) has det = 0 in C[s], a UFD. Take c = a
primitive generator of the column space over C(s); every column is a polynomial multiple of c (Gauss), so
N|_L = c r^T with polynomial c, r and deg c + deg r = 2, or N|_L = 0. Three cases:
- C1: deg c = 0. A constant gamma != 0 has gamma^T N|_L = 0.
- C3: deg c = deg r = 1.
- C2: deg c = 2, i.e. a constant delta with N|_L delta = 0. Since E_S(u) = det(M_S(u') M_S(W^-1 u')^T) with u' = Wu
  (det of a transpose), C2 for W is C1 for W^-1 on the plane W L.
(N|_L = 0 is contained in C1.)

## 3. Case C1: two quadrics through a T-piece (PROVED)
Fix gamma, pick a, b in C^2 with gamma^T a = 0, gamma^T b = 1, and write u = a (x) w0 + b (x) w1 (w0, w1 in C^{N/2}).
Then gamma^T M_S(u) = w1^T and the rows of M_S(Wu) are (P_j w0 + Q_j w1)^T, P_j = (e_j^T (x) 1) W (a (x) 1),
Q_j = (e_j^T (x) 1) W (b (x) 1). So C1 for this gamma means: L is totally isotropic for the two quadrics
      F_j(u) = w1^T P_j w0 + w1^T Q_j w1,   j = 0, 1,
and both contain the T-piece Pi_gamma = {w1 = 0}.

**Proposition E (extra planes).** Let (s:t) in P^1 and r in C^{N/2}, r != 0, satisfy
      r^T (s P_0 - t P_1) = 0,    r^T (s Q_0 - t Q_1) r = 0,    (P_0^T r, P_1^T r) != (0, 0).
Then there are rho != 0 and (l_0, l_1) != 0 with P_j^T r = l_j rho, and (r^T Q_0 r, r^T Q_1 r) = mu (l_0, l_1) for some
mu; pick m with rho . m = -mu. The 4-plane (in general an N/2-plane)
      L = { a (x) (k + nu m) + b (x) (nu r) :  rho . k = 0,  nu in C }
lies in {E_S = 0}, and is not a T-piece.
*Proof.* s P_0^T r = t P_1^T r gives the proportionality with (s:t) = (l_1 : l_0); the second equation then gives
l_1 sigma_0 = l_0 sigma_1 for sigma_j = r^T Q_j r, i.e. sigma proportional to l. On L,
F_j = nu r^T P_j (k + nu m) + nu^2 r^T Q_j r = nu l_j (rho . k) + nu^2 (l_j rho . m + mu l_j) = 0. Hence gamma^T N|_L = 0
and det N|_L = 0. L meets Pi_gamma in the 3-dimensional a (x) rho^perp and differs from it (r != 0); a T-piece other
than Pi_gamma meets Pi_gamma only in 0. QED

**Lemma C1 (complete list at regular gamma).** Call gamma regular if P_1 is invertible and P_1^-1 P_0 has N/2 distinct
eigenvalues t_j (left eigenvectors r_j, right s_j, r_j^T P_1 s_i = delta_ij). Put d_j = r_j^T (Q_0 - t_j Q_1) r_j.
Then the common isotropic N/2-planes of F_0, F_1 are exactly the planes L_J (J any subset of indices with d_j = 0 for
all j in J): L_empty = Pi_gamma, and L_{j} is the plane of Proposition E.
*Proof.* Substitute w1 = R y, w0 = S x + M y with R^T P_1 S = 1, R^T P_0 S = T = diag(t_j). Choosing M (its symmetric
part kills sym(R^T P_1 M + R^T Q_1 R); its antisymmetric part kills the off-diagonal of the F_0 term, possible because
the t_j are distinct) gives F_1 = sum x_j y_j, F_0 = sum (t_j x_j y_j + d_j y_j^2). Let K = L cap {y = 0}, kappa =
dim K. Polarising at k in K: y(L) is orthogonal to K and to T K, and dim y(L) = N/2 - kappa, so K + TK = K: K is
T-invariant, K = span{e_i : i in I}, y(L) = C^J with J the complement. Then L = K + {x_J = Phi y_J}; F_1 = 0 forces
Phi antisymmetric, F_0 = 0 forces sym(T Phi) + D_J = 0, whose diagonal says d_j = 0 (j in J) and whose off-diagonal
(t_i - t_j) Phi_ij = 0 says Phi = 0. QED

So at regular gamma the C1 planes are finitely many, and an extra one exists exactly where some d_j(gamma) vanishes:
one equation on the one-dimensional gamma-line, so generically finitely many, and generically some. That is the
system solved in probe/gap3/g1_witness.py.

## 4. What was computed (COMPUTED)
See the GAP3 report for the per-world numbers (results in probe/gap3/out_G1.json). In every bar world and cut:
n_C1 = 24 and n_C2 = 24 extra planes (simple points, both primes), E_S vanishes on each (exact reduction), none is a
T-piece or twin piece (exact ideal test), one per cut Krawczyk-certified over C (radius <= 1e-30). The T and twin
families are reduced components (Zariski tangent space of the Fano scheme 1-dimensional at every member, chart-free
exact rank test). At two qubits the same system gives 4 solutions per cut, all twin pieces (so nothing extra; T2-A).
Mixed labels: dim(A_rest(i) cap W^-1 A_j W) = 1 (only the identity) for all i != j, all 5 worlds, both primes.
POST HOC (float, descriptive): at 18 extra planes (worlds 6001, 6003, 6005) the first-order deformation map of the
full Fano scheme has kernel exactly 16 (= the trivial deformations), so each extra plane is an isolated, reduced
point of the full Fano scheme, not a point on a hidden curve.

## 5. Why isolated planes do not make a third split (PROVED)
If t' = [V'] fits, its cut-S pieces V'(alpha (x) C^4), alpha in P^1, form an irreducible curve (a copy of P^1, injective
in alpha) inside the Fano scheme F_S of 4-planes in {E_S = 0}. So only the one-dimensional components of F_S matter.

**Theorem (conditional).** Suppose that for each cut S the one-dimensional part of F_S consists of the T-family and
the twin family, and that the mixed-label dimensions dim(A_rest(i) cap W^-1 A_j W) are < 4 for i != j. Then every
split fitting the real data of the three cuts is T or theta(T).
*Proof.* The cut-S piece curve of t' equals the T-curve or the twin curve, so P_S(t') = P_S(T) or P_S(theta T), where
P_S = set of vectors product across S. A unitary preserving the 2x4 rank-one locus maps the alpha-family to itself
(the other family has dimension 2) and is then a local unitary for the cut (the argument of [SNAP] Lemma 3(a)); so
A'_S = A_S (label T) or A'_S = W^-1 A_S W (label theta). Mixed labels i (T), j (theta) would need W^-1 A_j W inside
the commutant of A_i, i.e. dim(A_rest(i) cap W^-1 A_j W) = 4: excluded. All labels T gives t' = T ([SNAP] Lemma 3(b));
all theta gives theta(T). QED

## 6. What is left (GAP)
- **GAP-DEG.** C1 (and C2) at non-regular gamma: P_1 singular or a repeated eigenvalue. These are finitely many gamma
  (generically), but at such a gamma a degenerate pencil could carry a positive-dimensional family of isotropic
  planes. Not analysed.
- **GAP-C3.** deg c = deg r = 1. Then K_c = ker c and K_r = ker r are 2-planes on which N = 0 identically ("null
  2-planes"); a count on G(2,8) gives 12 equations in 12 unknowns, so null 2-planes were expected finite, and a C3
  plane must contain two of them. UNTESTED float probe (dev world 999, cut 0, 1500 Newton starts): 807 distinct null
  2-planes and still rising, some with singular Jacobian, so the null 2-planes are NOT a small finite set (probably a
  positive-dimensional variety). The C3 case needs a different argument. Open.
- Closing both would prove: for generic three-qubit worlds, real (time-blind) single-qubit purities fix the split
  exactly up to the twin. The same scheme (trichotomy + pencil normal form) works for any 2 x d cut.

## 7. Where else (UNTESTED)
- The count 24 per case per cut (and 4 at two qubits) looks like an enumerative invariant of the pencil family
  gamma -> (F_0, F_1): the number of zeros of the d_j on the spectral curve {det(P_0(gamma) - t P_1(gamma)) = 0}.
  Same 24 in all 6 worlds, 3 cuts, 2 cases, 2 primes. No closed form attempted (UNTESTED).
- Lemma C1 is a classification of common maximal isotropic subspaces for pencils of Segre symbol [2,2,...,2]
  (all quadrics containing a fixed maximal isotropic space). Likely classical (Segre / Weierstrass normal forms); not
  checked against the literature.
