# Time-blind data cannot see past a quantum split's mirror image

**Data built from real numbers only recover a quantum system's split into parts up to exactly one mirror image, the twin, which we build explicitly; we prove nothing else is missed for every admissible two-qubit world and almost every three-qubit world.**

![The quantum mirror twin: Real-number data cannot tell a split quantum world from its mirror twin. Only one twin, two qubits, and almost all 3-qubit worlds.](brand/header.svg)

[![DOI 10.5281/zenodo.24868500](brand/doi.svg)](https://doi.org/10.5281/zenodo.24868500) ![Licence: text and data CC BY 4.0, code MIT](brand/licence.svg) [![Moki & Julio lab map](brand/lab.svg)](https://github.com/Hashirama1337s)

Moki & Julio · 2026 · version 1.0 (released 2026-12-05)

**Read** [PAPER.md](PAPER.md) · **PDF** [paper.pdf](paper.pdf) · **DOI** [10.5281/zenodo.24868500](https://doi.org/10.5281/zenodo.24868500)

## At a glance

| | |
|---|---|
| **What we found** | Data built from real numbers only recover a quantum system's split into parts up to exactly one mirror image, which we build explicitly. |
| **How sure we are** | Proved for every two-qubit world where the mirror is defined, and for almost every three-qubit world. Not yet reviewed by a human expert. |
| **Still open** | The exceptional three-qubit worlds, and parts with three levels each. |

## In plain words

**The question.** A quantum world is an energy rule and a state, and nothing in the pair says where one part ends and the next begins. Others showed that the split can be recovered from the right data. If your measurements cannot tell forwards from backwards in time, how much of the split can you still recover?

**The analogy.** Imagine a film of a dance with no label saying which way to run it. You can work out who the dancers are and who partners whom. But you can never settle which way the film runs, because the backwards film is an equally good dance.

**The surprise.** We did not set out to find the twin. A sealed test predicted a single answer, and it failed in all 20 cases. Every one kept a second candidate, and that candidate was the twin.

**What nobody knew.** That a mirror image always fits was already known. As far as our dated search found, nobody had shown that it is the *only* thing such data miss for a split into parts.

**Where we are.** Proved for two qubits and for almost all three-qubit worlds. The three-qubit step relies on algebra software, and 1 of its 168 checks was repeated independently. Of five sealed tests, three held and two failed.

**Why it matters.** For two qubits, and almost always for three, it says exactly what this kind of data can see: everything except the direction of time. One extra bit settles it.

**Magic-trick line.** A quantum world carries a hidden mirror twin, and for two qubits nothing else can fool time-blind data.

**Ceiling line.** With time-blind data you cannot do better than "up to the twin", because the twin always fits.

<details>
<summary><b>The longer story: credits, exact numbers and every miss</b></summary>

**The question.** A quantum world is just an energy rule H and a state psi, and nothing in that pair says where one
"part" (a qubit, a particle) ends and the next begins. Soulas, Franzmann and Di Biagio showed that the split into
parts can be recovered from data built from H and psi. We ask: if every measurement you make is *time-blind* (built
from real numbers only, so it cannot tell the film of the world run forwards from the same film run backwards), how
much of the split can you still recover?

**The analogy.** Imagine you are handed a film of a dance with no label saying which way to run it. Forwards or
backwards, you can still work out who the dancers are and who partners whom, except for one thing you can never
settle: the backwards film is an equally good dance. Time-blind data are that unlabelled film. Every quantum world
carries a hidden *twin*, the same world with its film reversed, and time-blind data can never tell the true split from
the twin's. Where the picture breaks: in a real film the dancers stay the same people either way; in a quantum world
the reversed film usually draws the borders between the parts differently, so the twin is a genuinely different split
(Theorem 2 says exactly when it is not).

**The surprise.** We did not set out to find the twin. A sealed test predicted that ten real snapshots pin down a
two-qubit split uniquely, and it FAILED in all 20 cases: every one kept a second candidate, which turned out to be the
twin. That failure is how the mirror was found. Its exact recipe is a single matrix, W = conj(B) B^-1, built from H and
psi alone (B has columns psi, H psi, H^2 psi, ...).

**What nobody knew.** That a mirror-image (transposed) theory always reproduces the predictions was already known, and
so is the principle that real-number statistics cannot see the square root of -1. What we add is the explicit twin
built from H and psi, and the statement that it is the *only* thing time-blind data miss. As far as our search of
arXiv, Zenodo and INSPIRE citation trails up to early December 2026 found, this is the first such "twin-only" theorem
for a split into parts; that search is a floor, not a proof of absence.

**Where we are.** PROVED: the twin is the only impostor for every two-qubit world where the mirror is defined, and for
almost every three-qubit world. There the equations throw up 24 + 24 stray candidates per cut that can never team up
into a third split. The three-qubit step rests on exact algebra software (Singular), and 1 of its 168 chart checks
was replicated independently. The number of stray candidates at a 2 x d cut is PROVED to be 2d(d-1) counted with
multiplicity, under stated hypotheses; that it is exactly that for a generic world is CONJECTURED, with exact counts for
d = 3 to 6. Of five sealed tests, three held and two FAILED, none void. The first failure found the twin; the second
predicted no stray candidates beyond the true and twin families at three qubits, and every world, cut and prime showed
24 + 24.

**Why it matters.** It answers exactly what a definition of "parts" built from H and psi can see when it is fed
time-blind data: everything up to one exchange, and that exchange is time reversal. One extra bit removes the twin:
which way the film runs (equivalently, which square root of -1 is called i). It is the counterpart, for splits into
parts, of the "up to a mirror image" clause already known when quantum states are pinned down from statistics alone.

**Magic-trick line.** Every quantum world carries a mirror built from its own energy and state; the three-qubit
fingerprint hides 24 + 24 stray slices per cut, yet they can never team up into a third impostor.

**Ceiling line.** "Up to the twin" is the best possible: the twin always fits. Open: an explicit description of the
exceptional three-qubit worlds, a proof for qutrit cuts, and the stray count 2d(d-1) for general d.

</details>

If you want to build on this, start from code/ with `python theory/gap3-proof/referee/count2d.py 3,4`, which
reproduces the stray counts 12 and 24; the next counts, d = 7 and 8 (the formula predicts 84 and 112), are the next step
named under "How we would attack the next level" below.

## What is proved

| result | status |
|---|---|
| Lemma 1 / Theorem 1 (Mirror): unique antiunitary theta fixing (H, psi); W = C theta = conj(B) B^-1 symmetric unitary; twin reproduces every conjugation-even reading of real snapshots and reads history backwards | PROVED |
| Theorem 2: twin trivial iff a local (x site-permutation) antiunitary fixes (H, psi); trivial worlds are null | PROVED |
| Theorem 3: time-blind conjugation-even data never remove the twin; one forward reading generically does | PROVED |
| Theorem 4: two qubits, every admissible world, twin-only (19 generic readings, citing [DG] / 35 fixed readings) | PROVED |
| Theorem C: generic three-qubit worlds are twin-only for real-snapshot single-qubit purities | PROVED (computer-assisted: trusts Singular std/kbase/reduce; 1 of 168 Check-A charts independently replicated) |
| Theorem B and Corollary: twin-only under checkable conditions (G1)-(G3); world 6001 twin-only | PROVED (CERTIFIED inputs) |
| Intersection number 2d(d-1) for stray solutions at a 2 x d cut (with multiplicity, under stated hypotheses) | PROVED; generic count CONJECTURED (exact evidence d = 3..6) |

Every sealed test, failures included:

![Scorecard: of five sealed tests, three held and two failed, with none void](SCORECARD.svg)

## Figures

![Stray-solution counts 12, 24, 40, 60 at d = 3 to 6 lie on the proved curve 2d(d-1)](figures/stray_count.svg)

*Stray solutions per case at a 2 x d cut. Dashed line and hollow markers: the intersection number 2d(d-1) (proved, with
multiplicity, under the hypotheses of PAPER.md Section 5). Filled markers: exact counts mod a prime, every run agreeing:
12 at d = 3 (20 runs), 24 at d = 4 (10 runs), 40 at d = 5 and 60 at d = 6 (3 runs each). The d = 2 marker is the formula
value only. Sources: figures/CAPTIONS.md.*

![Time-blind differences between the true split and its twin sit near 1e-14; forward differences are at least 0.082](figures/time_blind.svg)

*Sealed check M4: largest difference between the readings of the true split and of its twin, 20 two-qubit and 20
qubit-qutrit worlds, log scale. Time-blind data: at most 2.5e-14 (rounding noise). Forward data: at least 0.082.*

## What is in this folder

- PAPER.md, README.md: the paper and this file. paper.pdf: the same paper typeset (16 pages), made from PAPER.md by
  tools/make_pdf.py (Markdown and KaTeX printed to PDF in a headless browser; text unchanged).
- brand/: the three badges at the top of this file (DOI, licence, lab map).
- SCORECARD.md, SCORECARD.svg: every sealed test the paper relies on, with its verdict, written from the seal ledger.
- figures/: make_figures.py (draws both figures from shipped result files), the SVGs and CAPTIONS.md.
- tools/: check_pins.py (checks every pin and MANIFEST.sha256), make_manifest.py, canon.py (compares a re-run log or
  JSON with the shipped one, ignoring run times and folder names), pathpatch.py (unused here: path_patch.json is
  empty), pins.json (49 pins: the shipped sha256 and, for scrubbed files, the ledger pin of the lab original).
- lean/TwinWitness.lean: six short Lean 4 theorems that check arithmetic and algebra identities only (the Theorem 3(iii)
  witness value 24, the combination 2d(d-1) and its values 4..60, the counts 19, 10 and 35). Lean does not check
  Theorem C, any other theorem, or the general-d count (PAPER.md Section 9). Build files: lean/lean-toolchain,
  lean/lakefile.toml, lean/lake-manifest.json (Mathlib revision 9d581dfff2e41de989072ea63abf3daf69311520).
- PATCHES.md: what scrub.py changed, and why nothing is redacted. MANIFEST.sha256: sha256 of every file.
- LICENSE (CC BY 4.0, text and figures), LICENSE-CODE (MIT, code/, tools/, lean/, figures/make_figures.py, scrub.py),
  CITATION.cff, .zenodo.json, ENV.txt.
- HASHES.md: for every shipped file, the pinned sha256 of the lab original (from the seal ledger or PAPER.md
  Section 9), the sha256 of the original at staging, and the sha256 of the release copy; plus the sha256 of scrub.py.
- LEDGER-EXCERPT.md: the seal, amendment, pin, go and settle rows, with timestamps, for every seal the paper cites
  (0480214231 + 682cea2eee MIRROR; 02eaf74b49 + 914ddeb60b GAP3; 6f1bfb264d SNAP; e65ab9a2c4 + 1abc8ee3cb,
  c19a7a1c51, 51e647eaba C3FIN; eecb132a19 COUNT56).
- scrub.py: the deterministic transformer that made the release copies from the lab originals (repository-relative
  paths, configurable Singular call, neutral role words; nothing else). scrub_manifest.json lists its output hashes.
- code/: the repository tree. Every path below is relative to code/.
  - theory/mirror-proof/, theory/snap-proof/, theory/gap3-proof/: proofs, referee reports, reports, certificates
    (theory/gap3-proof/PROOF-GAP3-v4.md, with the earlier versions PROOF-GAP3-v2.md and -v3.md that it cites).
  - theory/BAR-*.md, theory/gap3-proof/BAR-C3FIN-AMEND{2,3}.md, theory/verdict_*.py: sealed bars, amendments, verdicts.
  - probe/mirror/, probe/reviewerB_snap/: the MIRROR sealed test and the independent two-qubit search it imports.
  - probe/gap3/: the three-qubit sealed test (G1-G3).
  - theory/gap3-proof/scripts/, sing/: the C3FIN certificates and their records (the six 168-chart .prog files,
    Zset records, K1 control records, cached W(6001) at both primes).
  - theory/gap3-proof/referee/, referee2/, posthoc_shared_a/, posthoc_W6001/, count56/: referee re-implementations and
    controls, POST HOC checks, counts at d = 5, 6.

Not shipped: lab-internal running logs, the seal ledger itself (its relevant rows are in LEDGER-EXCERPT.md), briefs,
development scratch.

## Environment

Versions that ran the scripts: Python 3.11.9 (64-bit), numpy 2.4.4, scipy 1.17.1, mpmath 1.3.0, python-flint 0.9.0,
sympy 1.14.0 (referee/count2d.py only);
Singular 4.4.1 (x86_64-Linux build 44105, FLINT 3.6.0), run under WSL Ubuntu.

    pip install numpy==2.4.4 scipy==1.17.1 mpmath==1.3.0 python-flint==0.9.0 sympy==1.14.0
    pip install matplotlib==3.11.0   # figures only

Singular is called through the environment variable SINGULAR_CMD (default `Singular`). On Linux or macOS put
Singular on PATH. On Windows with Singular inside WSL use for example `SINGULAR_CMD="wsl -d Ubuntu -- Singular"`
(paths are translated with wslpath; the memory cap runs inside WSL).

## How to check

First, from the repository root: `python tools/check_pins.py` (expect "check_pins: ALL MATCH") and
`python figures/make_figures.py` (redraws both figures). Then run every command below from code/. Commands marked (rerun) rewrite the shipped output next to them; compare with the copy
in this release (or with the lab record named). Times are on a desktop PC.

**MIRROR (Section 3)**
1. Verdict on the sealed results: `python theory/verdict_mirror.py probe/mirror/results_mirror.json`
   (expect M1-M6 HOLDS, C1-C3 PASS, CONTROLS PASS; under a second).
2. (rerun) Sealed runs, seeds 8001-8020: `python probe/mirror/run_mirror.py --controls`, then `--main`; M5:
   `python probe/mirror/m5_search.py 8001,8002,8003,8004,8005 out_m5_a.json` and
   `python probe/mirror/m5_search.py 8006,8007,8008,8009,8010 out_m5_b.json` (the lab ran M5 in these two halves); then
   `python probe/mirror/run_mirror.py --assemble`. The instrument hashes recorded inside the outputs are those of the
   files that ran: the release copies give the release hashes listed in HASHES.md, not the pinned ones.
3. Proof checks: `cd theory/mirror-proof && python check_mirror.py` (sections A, B, C, E; witness "dQ/dt at 0 =
   (24, 0)"; about 1 s) and `python check_conj_odd_invariant.py` (expect I(psi) = 2396731250 - 3566250 i and its
   conjugate for conj(psi)).

**Three qubits (Section 4)**; all need Singular.

4. D1-D3 and D1'-D3' (G1), worlds 6001-6005, cuts 0-2, both primes:
   `python theory/gap3-proof/scripts/deg_check.py 6001,6002,6003,6004,6005 0,1,2` (rerun; out_deg.json: 30/30 rows; all 240 D-flags = 1, all 120 negative-control flags = 0).
   Planted-failure control: `python theory/gap3-proof/referee/ctrl_product.py` (product W: D2 = D3 = 0, D1 = 1;
   random W: all 1; record referee/ctrl_product.log).
5. Tangent dimension (SPEC (ii)) and mixed labels (G3): `python probe/gap3/g1_fano.py G1` (rerun; out_G1.json).
6. Check A / A^r, world 6001, 168 charts: `bash theory/gap3-proof/scripts/run_c3fin_A_main.sh`, or one job at a time
   `python theory/gap3-proof/scripts/c3fin_A2.py 6001 <cut 0|1|2> 0 <A|Ar> 0 28`. Compare with
   theory/gap3-proof/sing/c3finA2_{A,Ar}_6001_{0,1,2}_0_0_28.prog: 28 lines "NORM .. n 48 defect 0" plus DONE each.
   One chart only (about 30 s): `python theory/gap3-proof/scripts/c3fin_A2.py 6001 0 0 A 0 1`, which writes
   sing/c3finA2_A_6001_0_0_0_1.prog with the line "NORM 0_1 n 48 defect 0".
7. Zset, Check B(a) and B(b): `python theory/gap3-proof/scripts/c3fin_Z.py 6001 <cut> 0 W` for cuts 0-2 (main);
   cross-checks `python theory/gap3-proof/scripts/c3fin_Z.py 6001 <cut> 1 W` and
   `python theory/gap3-proof/scripts/c3fin_Z.py 6001 <cut> 0 Winv`. Compare with sing/c3finZ_{W,Winv}_6001_<cut>_<pi>.prog
   (chart 0 "dim 0 vdim 24", charts 1-7 unit; rank and E tests unit).
8. K1 planted-curve controls: `python theory/gap3-proof/scripts/c3fin_K1.py` (writes sing/K1A.json, sing/K1B.json),
   `python theory/gap3-proof/scripts/c3fin_K1b.py` (writes sing/K1A2.json), then
   `python theory/gap3-proof/scripts/c3fin_A2.py 4242 0 <pi 0|1> A 0 1 --wfile theory/gap3-proof/sing/K1A2.json`
   (expect defect 128) and `python theory/gap3-proof/scripts/c3fin_Z.py 4242 0 <pi 0|1> W --wfile theory/gap3-proof/sing/K1B.json`
   (expect a positive-dimensional Zset). Records: sing/c3finA2K1K1A2_*.prog, sing/c3finZK1_*.prog.
9. Counts (P2, N1): `python theory/gap3-proof/scripts/c3fin_count.py 2x3 0 6101,6102,6103,6104,6105 0,1 theory/gap3-proof/out_c3fin_P2.json`
   (12 Proposition-E solutions per case, 5/5, both primes) and
   `python theory/gap3-proof/scripts/c3fin_count.py 2x2x2 0 6001,6002,6003,6004,6005 0 theory/gap3-proof/out_c3fin_N1.json`
   (24 + 24 at p1); shared-a check (POST HOC):
   `python theory/gap3-proof/posthoc_shared_a/shared_a.py 2x3 0 6101,6102,6103,6104,6105 0,1 theory/gap3-proof/posthoc_shared_a/out_shared_a_P2.json`
   (12 solutions at 12 distinct a-values in every row).
10. Assemble and score C3FIN: `python theory/gap3-proof/scripts/c3fin_assemble.py`, then
    `python theory/verdict_c3fin.py theory/gap3-proof/results_c3fin.json` (P1 HOLDS 12/12, N1 PASS, K1 PASS).
11. W(6001) record check (POST HOC): `python theory/gap3-proof/posthoc_W6001/check_W6001.py`
    (64/64 entries, "EXACT MATCH" at both primes).
12. Independent re-implementation of chart {0,1}, cut 0:
    `python theory/gap3-proof/referee2/r2_chartA.py theory/gap3-proof/sing/W_6001_1073741833.json - 6001 0 0 0 1 A_6001_c0_01`
    ("VERDICT PASS", 48 points) and the reducedness case `python theory/gap3-proof/referee2/r2_reduced.py`.
13. GAP3 sealed verdict: `python theory/verdict_gap3.py probe/gap3/results_gap3.json` (G1 FAILED 0/5 as recorded;
    G2, G3 HOLD).

**Stray counts (Section 5)**

14. Reference count (sympy, slow beyond d = 4): `python theory/gap3-proof/referee/count2d.py 3,4` (12 and 24).
15. COUNT56 (p = 32003): `python theory/gap3-proof/count56/count56_sing.py 5 <seed> 32003` for seeds 2, 3, 4 (count 40,
    reduced) and `python theory/gap3-proof/count56/count56_sing.py 6 <seed> 32003` for seeds 1, 2, 3 (count 60, reduced);
    controls `count56_sing.py 4 9 32003 planted` (empty) and `count56_sing.py 3 1 32003 squared` (reported non-reduced).
    Score: `python theory/verdict_count56.py theory/gap3-proof/count56/results_count56.json` (P1, P2 HOLD).

## How we would attack the next level

**The next open question: two qutrits.** Do time-blind single-site purities fix a split of C^3 (x) C^3 up to the twin?
The three-qubit route does not carry over: at a qutrit cut the stray slices of the purity quartic form a
positive-dimensional family, so the argument "a stray slice cannot move" fails there. What we would reuse: the mirror
W = conj(B) B^-1 (Section 3), the certified global search that found exactly the true split and the twin at two qubits
(check M5, probe/mirror/m5_search.py), the exact mod-p rank and standard-basis machinery of theory/gap3-proof/scripts/,
and the full-spectrum argument for two equal parts (Section 3.5) as a control. First test: a pre-registered certified
multistart search on fresh two-qutrit worlds asking whether any third split matches all the purities. It is running
now and will be reported whether its prediction holds or fails.

**Four qubits.** A cut of one qubit against three is a 2 x 8 cut, where the conjectured stray count is 2d(d-1) = 112;
a cut of two qubits against two is a 4 x 4 cut and needs a new trichotomy in place of Step 2. Reuse: Checks A and B,
the one-world-suffices Lemma SPEC and the mod-p transfer of Section 4.3. First test: the analogues of D1-D3 and the
stray count at one 2 x 8 cut of one Gaussian-integer world.

**The general count 2d(d-1).** Write out the d x d analogues of D1-D3, show that they hold at one certified W for each
d (by semicontinuity, as in Lemma SPEC, that would give the generic statement), and push the exact count to d = 7 and
8 (the formula predicts 84 and 112) with theory/gap3-proof/count56/count56_sing.py unchanged.

## Open doors

- **Describe the exceptional three-qubit worlds.** Theorem C holds outside a set Z that comes from semicontinuity, not
  from equations. Which worlds are the exceptions, and can a rival split actually appear there? *Status:* open as far
  as our dated search found (2026-12-05; arXiv, Zenodo, INSPIRE citation trails). *Start here:* the checkable
  conditions (G1)-(G3) of Section 4.1 and the scripts deg_check.py, c3fin_A2.py, c3fin_Z.py in
  theory/gap3-proof/scripts/. *Ceiling:* explicit equations for Z, or a proof that twin-only holds for every admissible
  three-qubit world.
- **Two qutrits from purities alone.** Do the purities of time-blind snapshots fix a split of two three-level systems
  up to the twin? Here the stray slices move in families, so the three-qubit argument breaks. *Status:* in progress by
  us (December 2026). *Start here:* PAPER.md Section 6, item 3; theory/gap3-proof/DERIV-QUTRIT.md;
  probe/mirror/m5_search.py. *Ceiling:* a twin-only theorem at 3 x 3, or an explicit third split showing that purities
  are not enough there.
- **The stray count for every d.** The number of stray solutions at a 2 x d cut matches the intersection number
  2d(d-1) for d = 3, ..., 6; is it exactly that for every d and a generic mirror? *Status:* open as far as our dated
  search found (2026-12-05; arXiv, Zenodo, OEIS, keyword searches). *Start here:* the Proposition of Section 5,
  theory/gap3-proof/count56/count56_sing.py and theory/gap3-proof/referee/count2d.py. *Ceiling:* a proof that a generic
  symmetric W has exactly 2d(d-1) distinct stray solutions for every d.
- **Four or more qubits.** The sealed checks include four-qubit worlds, where the twin reproduces every time-blind
  reading as the theorem says; whether it is the only impostor there was never tested. *Status:* UNTESTED observation
  from this work (four-qubit worlds in check M1, Section 3.6). *Start here:* probe/mirror/run_mirror.py (system
  2x2x2x2) and the Section 4 pipeline. *Ceiling:* twin-only for generic worlds of any number of qubits.
- **Handedness as the carrier of the missing bit.** From three parties on, a single handed (conjugation-odd) invariant
  read at one instant already tells the true split from its twin (Section 3.2). Does a world that starts with real
  amplitudes grow such handedness at first order in time? *Status:* UNTESTED observation from this work (drafted as a
  prediction, not run). *Start here:* theory/mirror-proof/check_conj_odd_invariant.py, the degree-12 invariant and its
  exact witness. *Ceiling:* a formula for the first-order growth of the odd invariant in terms of (H, psi).

## How to cite

Moki & Julio (2026). Time-blind data cannot see past a quantum split's mirror image: the hidden mirror
W = conj(B)B^-1 and twin-only at two and three qubits. Version 1.0. DOI: [10.5281/zenodo.24868500](https://doi.org/10.5281/zenodo.24868500) (all versions; v1.0 is 10.5281/zenodo.24868502). See CITATION.cff.

## License

Text and figures: CC BY 4.0 (LICENSE). Code: MIT (LICENSE-CODE).

## Related projects

- [moment-map-local-maxima](https://github.com/Hashirama1337s/moment-map-local-maxima): an exact test for the stable ways of splitting a quantum system into parts
- [certified-qubit-peel](https://github.com/Hashirama1337s/certified-qubit-peel): a published qubit-building search, checked against certified best splits
- All projects: [the Moki & Julio lab map](https://github.com/Hashirama1337s)

---

*Prepared with AI assistance; what was checked, and by what, is stated above.*
