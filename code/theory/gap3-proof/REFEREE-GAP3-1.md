# REFEREE-GAP3-1 (hostile, AI model) on PROOF-GAP3-v2.md, 2026-12-05
(Saved by the lead from the referee's final message. Scratch: referee/count2d.py, ctrl_product.py, deg_ref_*.sing.)

## In plain words
New algebra sound: Lemma C1+, T-section, 24 = 2d(d-1), one-world-is-enough (SPEC) all correct with small wording fixes. The
D1-D3 exact checks do establish D1-D3 in char 0 (base ring is Z[i] localised at a prime above p, not Z_(p)). NOT proved: the
degree-(1,1) stratum (G2); Theorem C is conditional. Overstatements to strike listed below.

## Verdicts
1. Lemma C1+: CORRECT (needs algebraically closed field / F_p-bar). Possible classical credit: M. Reid 1972 thesis (NOT OPENED).
2. Prop T-section: CORRECT WITH FIXES. Bound "24 + 16 #{non-regular a}" is WRONG (regular a with k zeros gives 2^k - 1 planes);
   say finite or sum_a (2^{k_a} - 1) + 15 #{non-regular a}. D3 is open via flat projection; emptiness at fixed a0 is what's checked.
3. D1-D3 transfer: CORRECT WITH FIXES. Properness over the DVR valid; unit-ideal test covers F_p-bar points; charts cover.
   Fix: ring Z[i]_(pi), pi = (p, i - iota); W must be pi-integral (inv_mod_mat success ensures it); one prime suffices.
   Referee planted-failure control (product W = W_S x W_R mod 1073741833): D2 = 0, D3reg = 0, D3 = 0, D1 = 1 as predicted;
   random symmetric W all 1. Add to the record.
4. Lemma SPEC + transfer: CORRECT WITH FIXES. (a) argue g o W real-analytic, not identically zero, so zero set closed null;
   (b) note disjointness of the two curves follows from tangent dim 1; (c) Adm connectedness is cited from MIRROR (label it);
   (d) reduced_check scheme structure NOT CHECKED by referee.
5. Theorem B CORRECT WITH FIXES (G2 should read "C3*-locus finite"); Theorem C CORRECT AS CONDITIONAL. Strike "Z contains the
   D1-D3 failure loci"; define Z as union of Z_S plus G3 locus; say Z not explicit. Scope: single-qubit purities already cover
   all cuts for pure 3-qubit states. Rename Sec. 8 heading.
6. Curve trichotomy exhaustive: CORRECT. Sub-claims GAP: (A) "component of N2" needs N2 pure dim 1 (checked in one chart only);
   (B)(a) dim R(K) >= 5 unproved, B(K,v) undefined; (B)(b) is a dimension count, not proof; "807+ is a curve" overclaims.
7. The 24: CORRECT. Independent exact check (random symmetric W mod 32003): d = 2, 3, 4 give 4, 12, 24 (two seeds each).

## Publication grade
Ready after fixes: Lemma C1+, T-section, D1-D3 certificates, SPEC + transfer, 24 = 2d(d-1). Not ready: Sec. 6 (GAP-C3), hence
the headline "generic twin-only at three qubits" stays OPEN until G2 is certified at one world for all cuts.

## Blocking
1. G2 unproved. 2. Strike/fix the three overstatements. 3. Correct base ring; add planted-failure control.
Single next strike: Check A on all 28 K-charts (world 6001, cut 0), with (B)(a), (B)(b) certified or reduced to the same gcd.
