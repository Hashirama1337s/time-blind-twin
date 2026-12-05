# REFEREE-GAP3-2 (hostile referee, round 2) on PROOF-GAP3-v3.md, 2026-12-05

## In plain words
The proof now closes. Every round-1 point was really fixed, and I found no mathematical gap. The four degenerate-curve
checks (Sec. 6) mean what v3 says: an empty answer on an explicit closed set, over a cover that misses nothing, and one
prime is enough. I rebuilt one Check-A chart from the definitions with a different method (shape basis plus a
univariate gcd, my own construction of M(K)). It agrees with the log: 48 points, all distinct, M(K) invertible at each
one. My own reducedness check (ii) on one case also passes. What is left is wording, two labels, and one disclosure.
I also found a sealed-wording issue in P2: the bar says "planes", but the code counted solutions.

## Verdicts
1. **Lemma C1+: CORRECT.** Lines 115-131 are unchanged, and the algebraically-closed hypothesis is now stated (l.103-104).
2. **Prop. T-section (new bound): CORRECT.** With 4 distinct eigenvalues, the T-invariant subspaces are the 16 spans of
   eigenvector subsets. A regular a with k_a zeros therefore carries 2^{k_a}-1 extra planes, and a non-regular a at
   most 15 (l.151-158).
3. **D1-D3 transfer: CORRECT WITH FIXES.** The DVR Z[i]_(pi), properness and "one prime" (l.172-185) are right.
   Fix: say that every random coefficient drawn mod p is lifted to an integer in [0, p-1], so the scheme is defined
   over the DVR. This covers a_0, b_0, the Pluecker form p, G_t and Psi_t. The char-0 argument only needs *some*
   hyperplane and *some* test vectors, so the lift costs nothing.
4. **Lemma SPEC + transfer: CORRECT WITH FIXES.** I checked (a)-(c) at l.216-237. The Nakayama step is valid:
   Tor_1(O_PhiT, k(W_0)) = 0 by flatness.
   Fix 1: Z_S is closed in P = Sym_8 ∩ GL_8, not in Sym_8(C), so Theorem C (l.405) should use its closure. That
   closure is still proper.
   Fix 2: (d) is now independently confirmed on one case (item 13). Update l.251-252 and Sec. 10 item 8.
5. **Curve trichotomy: CORRECT WITH FIXES.**
   - Case (A), closure-of-image argument (l.275-279): correct. M(K)-singularity does not depend on the chart, and G
     meets every hyperplane.
   - Case (B)(a), Lemma Z (l.285-293): correct.
   - Case (B)(b) (l.294-300): correct. I re-checked the cofactor argument at l.351-354.
   - Fix: "Exactly one of" (l.273) is false, because (A) and (A^r) can both hold. Write "at least one of". Coverage
     is all the proof needs.
6. **Sec. 6 "G2 certified": CORRECT WITH FIXES.**
   - The meaning holds. Check A says det M(K) is a unit of F_p[x]/SB in each chart, which is the same as an empty
     special fibre for X_A ∩ chart.
   - The cover is complete. The 28 standard charts cover G(2,8), so 28 x 3 cuts x {A, A^r} = 168 charts, and the 8
     Zset charts cover P^7.
   - One prime suffices, by 3.3(i), and 3.3(ii) for finiteness of Zset.
   - Record check: each of the six files sing/c3finA2_{A,Ar}_6001_{0,1,2}_0_0_28.prog holds 28 lines "NORM .. n 48
     defect 0" plus DONE. results_c3fin.json (sha 29308540046d) matches.
   - Fix (disclosure): c3fin_A_main.log keeps only `tail -4` per job, so it shows 3 of the 28 charts per run (for
     example "NORM 5_6 n 48 defect 0"). l.329 and REPORT-C3FIN must cite the .prog files as the 168-chart record.
   - Fix: v3 gives no hash for AMEND2 or AMEND3, and I found no LOG.md seal line for either. The AMEND3 sha256 prefix
     is 381eceb6ac. File times are consistent with sealing before the data (AMEND3 03:17, queue 03:33, log 07:03),
     but the seal line should be added.
7. **Theorem B: CORRECT** (as a reduction). It rests on [NOTE] Sec. 5 and [SNAP] Lemma 3, which are CITED and were
   not re-checked in this round.
8. **Theorem C: CORRECT WITH FIXES, unconditional as a computer-assisted theorem.**
   - Change the label to "PROVED (computer-assisted: trusts Singular std/kbase/reduce; 1 of 168 Check-A charts
     independently replicated)".
   - Note on the argument: SPEC only needs *some* W_0 in P. So Theorem C does not even depend on the cached W being
     the true W(6001).
9. **Corollary "world 6001 is twin-only": CORRECT WITH FIXES.** Unlike Theorem C, it does depend on
   sing/W_6001_1073741833.json being the mod-pi reduction of the exact W(6001). Neither my code nor the C3FIN code
   recomputes that file from (H, psi). Add a one-off check against a fresh `get_W` before publishing.
10. **2d(d-1) labels: CORRECT WITH FIXES.**
    - I recomputed the coefficient of h1h2h3^{d-1}: -d + d + 2d(d-1) = 2d(d-1), and h3^d = 0 on P^{d-1}.
    - **P2 sealed wording.** BAR-C3FIN l.17 and l.21 say "distinct extra case-C1 4-planes = 12". v3 l.439-440
      concedes that the instrument counts *solutions*, and shared-a was never checked. So P2 HOLDS for the count of
      Prop-E solutions. "12 distinct planes" is NOT SHOWN. Label it that way in REPORT and v3, or run the cheap
      shared-a check.
    - The magic-trick line "48 stray flat slices per cut" (l.40) has the same problem. Say "24 + 24 stray solutions,
      observed at every tested world".
    - Plain words l.34 says "classified by hand". In fact it uses certified D1-D3.
11. **Round-1 table (Sec. 11): all items really fixed**, except 4(d), which this report now closes for one case.

## Independent re-implementation (folder referee2/, about 3 min compute in total, memcap 3 GB, peak 0.40 GB)
12. **Check A, world 6001, cut 0, chart {0,1}** (referee2/r2_chartA.py, log A_6001_c0_01.log). No lab script was
    imported. Equations come from the definitions, with my own variable order. I used std in dp, then FGLM to lex
    with a random separating form t.
    - Output: "DP dim 0 vdim 48"; "LEX vdim 48 shape_kbase 1"; "deg f 48 squarefree True"; "slice residual zero mod
      f: True"; "interp_verified True deg h 564 gcd(h mod f, f) degree 0"; "VERDICT PASS (M(K) invertible at all 48
      points)".
    - This matches the lab record "NORM 0_1 n 48 defect 0". New fact: this slice is reduced (48 distinct points).
    - Positive control on K1A2 (chart {0,1}): "vdim 116", the same as the lab's n = 116. The slice is not in shape
      position, so my instrument is INCONCLUSIVE there. A radical-based retry ran out of time at 300 s.
    - So my instrument's ability to see a failure is *not* demonstrated. The lab's own K1A2 run (defect 128) still
      stands.
13. **Reducedness (ii), world 6001, cut 0, T-curve, p1** (referee2/r2_reduced.py, log reduced_6001_c0_T.log). Unlike
    the lab code, this uses exact quartic coefficients, not sampling.
    - Output: "monomial evaluation matrix rank 35"; "control: T-curve direction Phi = I in kernel: True"; "rank at
      a = inf: 15"; two compressions "degree 30, verified on 14 extra points: True"; "gcd degree 0"; "VERDICT
      REDUCED".
    - Not covered: the twin curve, the other cuts, and p2.

## Prior art (headline: twin-only reconstruction of a three-qubit split from time-blind data)
- The MIRROR gate file does **not** list the four papers the brief names. Only 2412.13266 appears in the lab
  (reviewers/SCOUT-CHIRAL.md). I checked all four myself (abstract pages opened; quotes as returned by the page reader):
  - Evans-Lai 1709.08836 (ABSTRACT): "conjugate phase retrieval". This is recovery of a *vector* up to conjugacy and
    phase from real frames ("a generic real frame with at least 4M-6 measurements is conjugate phase retrievable").
    It is the closest analogy, not the statement: it covers vectors, not tensor splits.
  - McKague-Mosca 1006.0150 (ABSTRACT): self-testing "with complex amplitudes" via a conjugation family.
    Device-independent; no tensor split is reconstructed.
  - 2412.13266 (ABSTRACT): "All pure multipartite entangled states of qubits can be self-tested up to complex
    conjugation". This fixes *states* in a Bell scenario, not a split from (H, psi) purity data.
  - 2512.07160 (ABSTRACT): "complex self-testing is equivalent to uniqueness of the real parts of higher moments".
    Operator-algebraic; different object.
- Stoica 2401.01793 (SNIPPET, search result only): the Hamiltonian alone does not fix the split. No state, no twin.
- None of these proves the three-qubit statement. The gate's PARTIAL (SFD 2512.07468 footnote 7, CPR 1702.06142)
  covers the twin *existing*, not twin-*only*. Search floor: one web query plus four abstracts, not a full gate.
  Before release, cite Evans-Lai as an analogue.

## Publication grade: READY AFTER FIXES
Blocking items:
- (1) Fix the P2/"planes" wording, or run the shared-a check.
- (2) Make the 168-chart record cite the .prog files, and add the AMEND2/AMEND3 seal hashes.
- (3) Check the cached W(6001) against a fresh build (blocks the Corollary only).
- (4) Make the label and wording fixes in items 3, 4, 5, 8 and 10.

Strongest honest headline: *"For almost every three-qubit Hamiltonian and state, time-blind (real-coefficient)
snapshot purities determine the qubit split up to its time-reversed twin and nothing else (computer-assisted proof,
exact certificates on one world)."*

Single next strike: the shared-a check on the P2 and N1 worlds (minutes). Then a second independent Check-A chart for
A^r with a planted control my instrument can resolve (a reduced planted slice).
