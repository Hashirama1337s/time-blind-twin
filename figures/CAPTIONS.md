# Figure captions and sources

## In plain words
Both figures are drawn by `python figures/make_figures.py` from result files shipped under code/; no number is typed
into a plot by hand. Below, for each figure: the point it makes, the caption as printed, the alt text, and the file and
field behind every plotted series and every caption number.

## figures/stray_count.svg

- **Point.** Wherever the stray solutions were counted exactly, the count equals the proved intersection number 2d(d-1).
- **Caption.** Stray solutions per case at a 2 x d cut. Dashed line and hollow markers: the intersection number
  2d(d-1) (proved, counted with multiplicity under the hypotheses of Section 5). Filled markers: exact counts mod a
  prime, all runs agreeing: 12 at d = 3 (20 runs: 5 qubit-qutrit worlds x 2 primes x 2 cases), 24 at d = 4 (10 runs:
  5 three-qubit worlds x 2 cases), 40 at d = 5 and 60 at d = 6 (3 random worlds each). The d = 2 marker is the formula
  value only; no d = 2 run is shipped. The general-d count is a conjecture.
- **Alt text.** Line chart of stray-solution counts against d from 2 to 6; computed counts 12, 24, 40, 60 sit exactly on
  the dashed curve 2d(d-1).
- **Sources.**
  - d = 3: code/theory/gap3-proof/out_c3fin_P2.json, results[*].n_C1 and n_C2 (asserted done, simple_C1, simple_C2).
  - d = 4: code/theory/gap3-proof/out_c3fin_N1.json, results[*].n_C1 and n_C2 (asserted done, simple).
  - d = 5, 6: code/theory/gap3-proof/count56/results_count56.json, runs[*].count (asserted completed, reduced).
  - Dashed line: the formula 2d(d-1) of PAPER.md Section 5 (Proposition).
  - Caption numbers 12, 24, 40, 60 and run counts 20, 10, 3, 3: printed by make_figures.py (`stray_count:` line).

## figures/time_blind.svg

- **Point.** Readings of time-symmetric (real) snapshots are the same for the true split and its twin up to rounding
  noise, while one forward-in-time reading separates them.
- **Caption.** Sealed check M4 (Section 3.6): largest difference between the readings of the true split and of its twin,
  for 20 two-qubit and 20 qubit-qutrit worlds (log scale). Time-blind data: all differences at most 2.5e-14, rounding
  noise of double-precision arithmetic. Forward data: all at least 0.082.
- **Alt text.** Strip chart on a log scale: time-blind differences cluster near 1e-14, forward differences between about
  0.08 and 0.4.
- **Sources.** code/probe/mirror/results_mirror.json, M4.<system>[*].symmetric_max_diff (left column) and
  M4.<system>[*].forward_max_diff (right column), systems 2x2 and 2x3, seeds 8001-8020. Caption numbers: maximum of
  symmetric_max_diff (2.47e-14 rounded up, printed as 2.5e-14) and minimum of forward_max_diff (0.08210, printed
  rounded down to 0.082), printed by make_figures.py (`time_blind:` line).
