# BAR-C3FIN-AMEND1: operational definitions of Checks A, A^r, B(a), B(b) and of K1 (sealed before any P1/K1 data)

## In plain words
The sealed bar points to PROOF-GAP3-v2 for the four checks. That file gives Check A precisely, but for B(a) and B(b)
it gives only a dimension count (B(b)) or an unproved claim (B(a)'s "dim R(K) >= 5"); the referee flagged both
(REFEREE-GAP3-1). This amendment fixes exact, finite certificates that cover every curve of degree-(1,1) planes the
trichotomy allows, proves why they suffice, and says how K1 is built. Thresholds are unchanged: P1 still needs all
12 (cut, check) rows completed and empty.

## Notation (fixed)
Cut S, coordinates u = (x; y) (site S value 0 / 1), M(u) = [x^T; y^T], W_sr = W in that order (W^-1 for A^r).
N(u, v) = M(u) M(W v)^T (2 x 2), N(u) = N(u, u), **B(u, v) = N(u, v) + N(v, u)** (symmetric bilinear in (u, v), 2 x 2
valued; since W is symmetric). E = det N. R(z) = {v in C^8 : B(z, v) = 0} (4 linear equations; B(z, .) is the 4 x 8
matrix whose column m is the flattened B(z, e_m)). R(K) = cap_{k in K} R(k). N2 = {2-planes K : N|_K = 0}.
Prime: p1 = 1073741833 for every P1 row; p2 = 1073741857 is used for any non-empty answer (as sealed). Both are 1 mod 4;
all work is over Z[i] localised at pi = (p, i - iota), iota^2 = -1 mod p; W is pi-integral (exact inverse mod p exists).
Emptiness mod p transfers to Q(i)-bar: each certificate says a projective scheme over Z[i]_(pi) has empty special fibre.

## Lemma Z (PROVED here). Let a curve of degree-(1,1) planes L have BOTH kernels K_c, K_r fixed (case (B)). Take any
z != 0 in K_c cap K_r (non-zero by the trichotomy). Then N(z) = 0, every L of the curve lies in R(z), and dim R(z) >= 5.
Proof. On L, N = c r^T with c(z) = r(z) = 0, so N(z) = 0 and, for v in L and t in C, N(v + t z) = c(v) r(v)^T = N(v);
the t-coefficient is B(z, v) = 0. So L is inside R(z). If dim R(z) = 4 then L = R(z) for every L, so the curve is one
plane: contradiction. QED.

## Check A (and A^r with W^-1) -- the proof file's definition, fast instrument
A fixed random Pluecker form p (coefficients from default_rng([seed, cut, prime_index, 77]), the same in all charts),
D_K = {p(K) = 0}. In each of the 28 charts of G(2,8) (K = row span with identity on columns Jk; a, b normalised to 0 on
Jk), M(K) = the 12 x 12 coefficient matrix of the linear equations (ii) in (a, b):
Ba[2,.] = 0, Bb[1,.] = 0, Ba[1,.] = Bb[2,.] for Ba = B(k_i, a), Bb = B(k_i, b), i = 1, 2.
**Pass** iff in every chart the cokernel of M(K) over A = F_p[x]/(N2 equations + p(K)) is zero (Singular: vdim of the
standard basis of module(M(K)) + SB * F^12 equals 0). This is "M(K) is invertible at every point of N2 cap D_K", for
the whole slice whatever its dimension or multiplicities.
Why it covers every case-(A) curve, without assuming N2 is pure 1-dimensional: if K_c moves along a curve G inside N2,
then at a dense set of K in G the system (ii) has a solution with a, b independent mod K, so M(K) is singular on a
dense subset of G, hence on all of G (closed condition); G is a projective curve in the Pluecker space and meets D_K
(or lies in it); any such point lies in some chart and makes the cokernel non-zero there.

## Check B(a) (operational)
Zset = {z in P^7 : N(z) = 0, all 4 x 4 minors of B(z, .) vanish} (8 disjoint charts z_c = 1, z_i = 0 for i < c).
**Pass** iff Zset is finite (Krull dim <= 0 in every chart).
Why: in case (a) K_c = K_r = K, so by Lemma Z every z in P(K) (a projective line) lies in Zset.

## Check B(b) (operational)
**Pass** iff (i) Zset is finite, (ii) Zset has no point with rank B(z, .) <= 2 (ideal + 3 x 3 minors = (1) per chart),
and (iii) at every point of Zset, E is not identically zero on R(z): certified by
ideal(Zset chart) + E(v_1(z)) + E(v_2(z)) = (1), where v_t(z) = Psi_t s_t(z), s_t the signed 3 x 3 cofactor vector of
the 3 x 4 matrix G_t B(z, .) Psi_t (G_t 3 x 4, Psi_t 8 x 4 fixed random from default_rng([seed, cut, pi, 91])). By
Cramer v_t(z) lies in R(z) identically, so E(v_t(z)) != 0 exhibits a vector of R(z) where E does not vanish.
Why: in case (b) z spans K_c cap K_r; Lemma Z gives L inside R(z), dim R(z) >= 5, and by (ii) dim R(z) = 5. On R(z),
N(z + w) = N(w), so E|R(z) is the pull-back of a quartic form on R(z)/z = C^4, and every L/z is a hyperplane of R(z)/z
on which it vanishes. A non-zero quartic form has at most 4 pairwise non-proportional linear factors, so a curve of
distinct L forces E|R(z) = 0, which (iii) excludes.
This replaces the proof file's "expected-empty by a count (-1)" for locus (b) by a certificate for the case the
trichotomy actually needs (a curve with K_c cap K_r a line). The bare set of 3-planes U of type (b) is not decided.
(Disclosure: on dev world 6002 cut 0, Zset is NOT empty -- 24 points in chart 0, all in the T-cone and the twin cone,
rank exactly 3 -- which is why emptiness of Zset alone is not used.)

## K1 (planted-curve control), operational
Two invertible symmetric control W's (scripts/c3fin_K1.py, rng [4242, kind, pi], both primes), from the identity
N|_{C^2 (x) V} = b (W_vv b)^T whenever a vector w of V has beta(C^2 (x) w, C^2 (x) V) = 0 (beta(u, u') = u^T W u'):
- K1A (moving kernel): blocks W00 = W11 = W02 = W13 = 0, W01 antisymmetric, W03 = -W12; planted curve
  L(lam) = C^2 (x) span(e0 + lam e1, e2 + lam e3), K_c = K_r = C^2 (x) (e0 + lam e1) moves (case A).
- K1B (fixed kernel): W00 = W01 = W02 = 0; L(lam) = C^2 (x) span(e0, e1 + lam e2), K = C^2 (x) e0 fixed (case B(a)).
Both then conjugated by a random A (x) G. Exact verification that the curves are degree (1,1): det N|_L(lam) = 0 in
F_p[s, lam], and at lam = 3 both the row and the column coefficient matrices have rank 2 (neither C1 nor C2).
**K1 non-empty** iff Check A (same code, p1) on K1A is non-empty in at least one chart AND Check B(a) (same code, p1)
on K1B is non-empty. completed = both runs finished. A second-prime rerun is reported as well.

## Already run before this amendment (disclosed)
P2 and N1 (scripts/c3fin_count.py, pinned 08752dd26d before its run; untouched here). Dev/timing probes only on world
6002 cut 0 (Check A chart {0,1}: slice dim 0, vdim 48, cokernel 0, 50 s; Check Z: as above). The K1 construction was
verified (no check code run on it). No P1 data on world 6001.
