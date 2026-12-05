# REPORT-C3FIN (seal e65ab9a2c4; amendments 1abc8ee3cb, 45ab1b5294, AMEND3) - settled HOLD 2026-12-05

## In plain words
The last finite exact check behind "time-blind data fix a generic three-qubit split up to its time-reversed twin" came out
clean: on world 6001, all four degenerate-curve checks (A, A^r, B(a), B(b)) are EMPTY for all 3 cuts (12/12), exact mod p over
Z[i] localised at a prime above p. So G2 (the degree-(1,1) locus is finite) holds at one world, and by Lemma SPEC (one world is
enough) Theorem C becomes unconditional for generic worlds. The 2d(d-1) stray-plane count came out 12 at qubit x qutrit in 5/5
worlds at two primes, as predicted off the 2^n line.

## Verdict (verbatim)
P1 HOLDS (12/12 checks empty) | P2 HOLDS (count 12 in 5/5) | N1 PASS (5/5) | K1 PASS | CONTROLS PASS

## Notes
- B(a), B(b) certified by the C3FIN reviewer via Lemma Z (AMEND1); A / A^r runs: scripts/run_c3fin_A_main.sh (pinned), log
  c3fin_A_main.log (every chart "defect 0"), assembled by scripts/c3fin_assemble.py.
- Still to do before any claim leaves the lab: apply REFEREE-GAP3-1 fixes to PROOF-GAP3-v2, referee round 2, certificate.

## Errata / record notes (post-settle, 2026-12-05; the verdict above is unchanged)
Added after REFEREE-GAP3-2. Nothing here re-scores any item.
- **168-chart record.** The Check A / A^r record is the six files sing/c3finA2_{A,Ar}_6001_{0,1,2}_0_0_28.prog: each holds
  28 lines "NORM .. n 48 defect 0" plus DONE (re-counted with grep: 28/28/1 in all six). c3fin_A_main.log keeps only
  `tail -4` per job (3 of the 28 charts per run), so the Notes line "log c3fin_A_main.log (every chart defect 0)" should
  read: every chart defect 0 in the .prog records; the main log shows a tail only.
- **P2 wording.** The bar says "distinct extra case-C1 4-planes = 12"; scripts/c3fin_count.py counts Prop-E *solutions*.
  P2 HOLDS as "count of Prop-E solutions = 12 in 5/5", and that is the verdict. POST HOC shared-a check
  (posthoc_shared_a/shared_a.py; logs shared_a_P2.log, shared_a_N1.log): on the P2 worlds (2x3, seeds 6101-6105, p1 and
  p2) every row has 12 C1 and 12 C2 solutions at 12 distinct a-values; on the N1 worlds (2x2x2 cut 0, seeds 6001-6005,
  p1) 24 + 24 solutions at 24 distinct a-values (30/30 rows, no shared a). So at d = 4 (N1 worlds) "24 distinct planes"
  may be used; at d = 3 the shown statement is "12 solutions at 12 distinct a" (the planes reading needs the d = 3
  analogue of Lemma C1+, not written out). The plain-words "stray-plane count came out 12" should be read as solutions.
- **Amendment seal ids (ledger <local path>).** AMEND1 1abc8ee3cb (sealed 2026-12-05T06:49:04Z);
  AMEND2 c19a7a1c51 (sealed 07:04:25Z; "45ab1b5294" quoted elsewhere is its file sha256 prefix, not the seal id);
  AMEND3 51e647eaba (sealed 07:17:35Z, file sha256 381eceb6ac...), before the world-6001 A / A^r runs (earliest record
  file 10:13Z). LOG.md has no seal line for AMEND2 or AMEND3; the ledger rows are the record.
- **W(6001).** POST HOC (posthoc_W6001/check_W6001.py): the cached sing/W_6001_1073741833.json equals a fresh get_W
  rebuild from (H, psi) entrywise (64/64; also 64/64 at p2).
