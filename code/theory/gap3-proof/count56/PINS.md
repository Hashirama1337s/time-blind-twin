# PINS for BAR-COUNT56 (seal eecb132a19), written before the main run

In plain words: fingerprints of the exact code used, so the run can be checked later.

```
bb3468b3682757b37a91e6627a600c68a0fb4b05624c1256efd1ee740ed9b338 *../referee/count2d.py
73ce3087cd25d86068a029eeb004d244c48703384224f7aa6b4ee026e5b18927 *count56_sing.py
50ebd2d97e01de2604289f878c42fb0e6d3693b90595dbd23953c0e3edf2aeba *../../verdict_count56.py
496ac409da0340d211db1f77ddc6ca76d95af709bbce5138b8243bb9c267213e *../../BAR-COUNT56.md
```

Port cross-check (before main run, p = 32003): count2d.py (sympy) d=3 seeds 1,2 -> 12,12; d=4 seeds 1,2 -> 24,24.
count56_sing.py same seeds -> 12,12 / 24,24, all reduced (eliminant squarefree, degree = count).
Reducedness positive control (f -> f^2): d=3 count 24, d=4 count 48, eliminant NOT squarefree -> reduced=false (as it must).
