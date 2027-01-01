<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Ablations / nulls (equal budget throughout)

- Random 7 bases vs six primes+phi: advantage -0.00019..+0.00040 log
  (bar 0.005) — specificity ablated away. C11.
- Shifted primes {17..37}+e: same story. C12.
- Single carrier {2}: median error 300-600x worse on heterogeneous
  targets — carrier count matters, carrier identity does not here. C17.
- Random alphas vs phi spacing: phi wins, fragile at n=500 seed 28202. C13.
- Learned alpha vs phi: learned wins 1.61-1.69x. C14.
- Wheel {2,3,5} vs six-prime wheel: 1001x memory for 0.075 density. C06.
- Removing anchor prime 2: candidates exactly double. C08.
