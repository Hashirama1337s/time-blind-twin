# BAR-MIRROR-AMEND1: operational definitions for BAR-MIRROR (seal 0480214231), written before any main-run data

## In plain words
The sealed bar fixes what is predicted and the thresholds. A few computational details were left open (how W is computed
in float, what "distance from a relabelling" is measured in, what "agree on the symmetric set" compares, what counts as
"local" in M6, what C3 "agrees" means). This file fixes them before the main run. No threshold, system, seed or
prediction changes. Written by the lead compute reviewer; the controls C1-C3 had not been run when it was written.

## Definitions (binding for the main run)
1. Instances. psi entries are Gaussian integers with both parts in [-9,9] (the bar fixes this range for H and R only).
   RNG: numpy default_rng([seed, system id 1..5, stream]); stream 0 world, 1 complex coefficients (C1), 2 second state
   psi' (C2), 3 real world (M6). Readings R_k, k = 1..30, degree <= D-1, all-zero draws redrawn. M5 uses the same 2x2
   world and its first m = 12 or 15 readings.
2. W is computed two independent ways and every M1/M3 number is the max over both:
   (a) float64 spectral formula W = conj(V) diag(conj(c)/c) V^dag (H = V diag V^dag, c = V^dag psi), the same matrix as
   conj(B) B^-1 but well conditioned at D = 16; (b) conj(B) B^-1 in ball arithmetic (python-flint acb, precision raised
   until every entry radius < 1e-40), midpoints used in float. unitary_err = max(float err of (a), certified upper bound of
   max|W^dag W - I| for (b)).
3. Readings: sorted eigenvalues of rho_A for every nonempty proper subset A of sites (the smaller side is diagonalised,
   zeros padded). max_spec_diff = max over A and eigenvalues of |difference|.
4. M2 distance = min over L in (local unitaries x subsystem permutations among equal dimensions x U(1)) of ||W - L||_op.
   Certified lower bound: max over X = I x..x g x..x I (g a generalised Gell-Mann matrix on one site) of
   ||N(W X W^dag)||_F / (2 ||X||_F), N = Frobenius-orthogonal projection away from span{I} + sum_j (traceless on site j),
   evaluated in ball arithmetic (lower endpoint). Valid because N kills L X L^dag and
   ||W X W^dag - L X L^dag||_F <= 2 ||W - L||_op ||X||_F.
5. M3 / M4 time evolution: psi(t) = expm(-i H t) psi (scipy, independent of the eigendecomposition used for W).
   M4 forward_max_diff = max over t_k = 0.37k, k = 1..12, of spec_diff(W psi(t_k), psi(t_k)).
   M4 symmetric_max_diff = max over k of spec_diff(W psi(t_k), psi(-t_k)) and spec_diff(W psi(-t_k), psi(t_k)), i.e. the
   twin's readings on the symmetric set reproduce the truth's readings on the same set, with t -> -t.
6. M6 is_local: ball W for the real world satisfies max|W - I| upper bound < 1e-20 AND the M2 functional's upper bound
   < 1e-20.
7. C1: max over k of spec_diff(R_k(H)psi, W R_k(H)psi), R_k Gaussian-integer coefficients. C2: W' = conj(B') B^-1 in
   ball arithmetic (B' Krylov matrix of psi'), applied to the real-R readings, output normalised.
8. C3 agree (seeds 8001, 8002 per system): W by mpmath LU at 260 digits, spectra by mpmath eighe at 60 digits; agree iff
   mp |W^dag W - I| < 1e-50 and mp max_spec_diff < 1e-50 (identity exact at 50 digits) and |W_float - W_mp| <= 1e-10 and
   float vs mp spectra <= 1e-10 and float max_spec_diff <= 1e-10.
9. M5 (method of blind reviewer B, code reused from probe/reviewerB_snap): class space SymU(4)/phase (classes = splits mod local
   unitaries + swap); arms: continuation sweeps of the m = 8 loops at two step sizes (h0 0.02 / 1000 starts, h0 0.01 /
   600 starts), f_9 crossings refined; LM multistart on all m equations (300 starts per m); closure under U -> conj(U) W.
   Each candidate is Krawczyk-certified (256-bit balls) on 9 equations, the other m - 9 equations evaluated on the box.
   n_classes = certified candidates with no equation excluding zero on the box. twin_found = the class of W is among them
   and a search arm (not only the closure) found it. Completeness of the loop sweep is empirical, not proved (as in reviewer B).
10. Instrument positive controls (not sealed, required to pass before GO): IC1 the M2 functional vanishes (< 1e-12) on
   phase x local x permutation; IC2 on W = L exp(i eps K), eps = 0.1, 0.01, 0.001, the bound is > 0 and <= ||W - L||_op;
   IC3 on non-sealed 2x2 seeds 1-5 the bound and reviewer B's class invariant 4 - |tr G| are both nonzero.

## Disclosure
While testing IC3 the lead reviewer ran the (corrected) M2 functional on sealed 2x2 seeds 8001-8005 and saw lower bounds
0.41-0.47 (reviewer B's invariant 2.0-3.4). IC3 was moved to non-sealed seeds. No other sealed
seed was computed before the pin.
