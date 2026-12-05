# BAR-C3FIN-AMEND2: K1 moving-kernel world replaced (K1A -> K1A2), sealed before any Check A data on K1A2

## In plain words
AMEND1 built the moving-kernel control K1A. Its null-plane scheme turned out to have a component of dimension >= 2,
so the Pluecker slice in chart {0,1} is a curve (dim 1), and the Check A module step did not finish within the 330 s
probe cap (no result; process stopped; no K1A cokernel value exists). The N2 Groebner basis without the slice did not
finish in 270 s either. K1A is therefore withdrawn as INCOMPLETE (reported, not hidden).

## Change
K1A is replaced by K1A2 (scripts/c3fin_K1b.py, rng [4242, 2, pi]): w(lam) = e0 + lam e1 moving, v = e2 constant,
V(lam) = span(w(lam), e2); forced blocks W00 = W11 = 0, W01 antisymmetric, W02 = W12 = 0; all other blocks random;
random A (x) G conjugation. Invertible symmetric at both primes. Exact verification (same verifier as K1A):
det N|_L(lam) = 0 in F_p[s, lam] and row / column coefficient ranks 2 at lam = 3, both primes: the planted curve
L(lam) = C^2 (x) V(lam) is degree (1,1) with moving kernel K(lam) = C^2 (x) w(lam) (case A).
Slice probe only (no check data): chart {0,1}, dim 0, vdim 116, 35 s.

**K1 non-empty** iff Check A (scripts/c3fin_A.py, unchanged, p1) on K1A2 is non-empty in at least one chart AND
Check B(a) on K1B is non-empty (K1B: already run under AMEND1, Zset of dimension 1 at both primes). Everything else in
AMEND1 is unchanged.
