# BAR-C3FIN-AMEND3: Check A / A^r decided by the norm test (scripts/c3fin_A2.py), sealed before any Check A data

## In plain words
AMEND1's Check A decides "M(K) invertible at every point of N2 cap D_K" by a module Groebner basis. That is fast when
the answer is yes (13 s on a dev chart) but did not finish in about 7 minutes on the planted control K1A2, where the
answer is no (the run was stopped by the probe cap; no value exists). The same question is now decided by an
equivalent, faster linear-algebra test, so that the control and the main run use the same code.

## Change (definition of the question unchanged; instrument changed)
Per chart, with SB the standard basis of (N2 equations + p(K)) as in AMEND1 (same Pluecker form, same M(K)):
- slice empty in the chart: the chart passes;
- slice zero-dimensional, n = vdim: with the monomial basis of A = F_p[x]/SB and multiplication matrices X_i, form
  BIG = M0 (x) I_n + sum_i M_i (x) X_i (12n x 12n), M(K) = M0 + sum x_i M_i. The chart passes iff rank BIG = 12n mod p.
  Reason: the X_i commute, so det BIG = det of multiplication by det M(K) on A = prod_P det M(K)(P)^mult(P);
- slice positive-dimensional: the chart is POSDIM and NOT completed by this instrument (the row is incomplete).
A Check A / A^r row is completed iff all 28 charts report NORM, and empty iff every defect is 0.
Dev agreement (world 6002 cut 0, chart {0,1}): module cokernel 0 and norm defect 0 (n = 48), 34 s per chart.
K1: "Check A on K1A2 non-empty" now means some chart of c3fin_A2.py reports defect > 0 (AMEND2 otherwise unchanged).
No Check A / A^r data on world 6001 exists before this seal.
