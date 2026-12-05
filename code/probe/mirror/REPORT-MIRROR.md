# REPORT-MIRROR (seal 0480214231; Amendment 682cea2eee), settled HOLDS 2026-12-04
(Saved by the lead from the compute reviewer's final message; reviewer writes refused.)

## In plain words
With snapshots built from real-coefficient polynomials of H applied to psi, a second split (the time-reversed twin) reproduces
every entanglement reading exactly, on five system shapes x 20 fresh worlds. The twin is certifiably a different split; it reads
forward-evolved states as the truth's run backwards; forward-only time data separate the two, time-symmetric data never do;
real (time-reversal symmetric) worlds have no twin; at two qubits a certified global search finds exactly truth + twin (20/20).

## Verdict (verbatim; re-run by lead, identical)
M1 HOLDS (20/20 x 5 systems); M2 HOLDS (20/20 x 5); M3 HOLDS (20/20 x 5); M4 HOLDS (2x2, 2x3: 20/20); M5 HOLDS (m=12 10/10;
m=15 10/10); M6 HOLDS (20/20 x 5); C1 C2 C3 PASS; CONTROLS PASS.

## Numbers
M1 max spectral diff 6e-15, unitarity <= 2.8e-15 (W two ways: spectral float and conj(B)B^-1 in arb; agree 1e-13 at D=16).
M2 certified distance from local x permutation x phase >= 0.281 (2x2), >= 0.417 others (bound: max over single-site Gell-Mann X of
||N(W X W^dag)||_F / (2||X||_F) in arb). M3 max 1.6e-14 (expm independent of W). M4 forward >= 0.082, symmetric <= 2.5e-14.
M5 all candidates Krawczyk-certified (radius 1e-30), truth-twin separation 1.61-3.44, both sweep arms found the twin independently;
completeness EMPIRICAL (8005: last new loop at start 448/1000 and 553/600; one arm on 8009 found 7 of 8 degree-9 solutions).
M6 W = I to 1e-52 (100/100). C1 min 1.4e-3; C2 min 5.6e-3; C3 10/10 at 260/60 digits.
Disclosure: M2 functional seen on sealed seeds 8001-8005 before pin (0.41-0.47); bar 1e-3, no effect on outcome.

## Descriptive (unsealed seeds 9001+)
(a) Twin distance linear in time-reversal breaking eps for small eps (slope ~2.8 at 2x2), saturates ~0.45-0.49 by eps ~0.1-0.3;
    random worlds are all saturated.
(b) 6-8 qubit chaotic chain, real product initial state: level-spacing ratio 0.64-0.65 (broken) vs 0.52 (control); half-chain
    S(t) vs S(-t) differ up to 0.32 (broken), 0 (control); twin's S(t) = truth's S(-t) to 1e-15; cos(Ht)psi readings identical.
(c) W symmetric, W conj(W) = I: A = W^-1 K is an antiunitary, A^2 = 1, commuting with H and fixing psi (matches PROOF-MIRROR M1).

## Veins (UNTESTED)
1. The twin can jump: distance ~ eps / min|c_j| (psi's eigen-components); barely occupied eigenstates govern it.
2. Symmetry can erase the twin: uniform chain, conj(H) = spatial reflection of H -> twin is a site permutation (no new split).
   Criterion: no local x permutation antiunitary fixes (H, psi) (= PROOF-MIRROR Theorem TRIVIAL (B)).
3. At D = 16 real-R snapshots are nearly parallel (spread 0.007-0.06): weak probe at larger sizes.
4. m = 9 solution counts are multiples of 4 (time-reversal pairing), as reviewer B saw.
Files: probe/mirror/ (mirrorlib.py, run_mirror.py, m5_search.py pinned; results_mirror.json; logs; out_*.json).
