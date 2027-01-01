<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v2 upgrade — frozen before run

20 checks U01-U20, fresh disjoint seeds 28301/28302, harder repair
28401/28402, same bars. Bars never moved, breaks kept/pinned.
INV/analytic quarantined from ranking. Classical toy / exact
arithmetic only, zero external replication.

U01 primorial+1 (first k primes, k=2..8) always has prime factor outside set.
U02 primorial-1 same.
U03 13-smooth coverage log-log slope < -0.5 over N=1e3..1e6.
U04 wheel ops model: 6-prime wheel beats 3-prime only above crossover N>1e5 (interior tradeoff).
U05 inflow admission rate lambda in grid: coverage-per-archive-bit optimum interior (not min/max lambda).
U06 phi min-gap ranks top-3 among {phi, sqrt2, e-2, silver-1, pi-3, sqrt3-1} at nsp.
U07 continued-fraction max partial quotient (first 8) negatively correlates with min-gap across alphas (r<0).
U08 learned alpha (fine grid) min-gap > 1.2 x phi.
U09 held-out null: six+phi held-out fit advantage over random bases < 0.005 log (specificity does not generalize).
U10 permutation-style null: advantage of six+phi within null spread (|adv| < 2 sd of random-base advantages).
U11 fit error scaling vs combos: log-log slope in [-0.35,-0.05] (~ -1/7 dimension law).
U12 wheel-as-predictor calibration: PPV in size bins monotone-ish, ECE < 0.15.
U13 abstention: restricting to candidates > N/2 raises covered PPV vs all candidates.
U14 two-futures: keeping inflow option EV > commit-closed EV when new-prime signal informative, and < when signal useless (conditional).
U15 anchor: removing prime 2 exactly doubles wheel density (INV).
U16 specialist residues: prime density across coprime residue classes mod 30030, max/min ratio < 1.5 at N.
U17 carrier heterogeneity: adding larger prime to wheel gains less density per memory than adding smaller (diminishing carriers).
U18 variable geometry: r* = sqrt(box) within 0.05 for boxes {2.25,4,9} (optimum moves, not phi).
U19 sign-flip: primorial-1 and +1 both composite-or-prime outside set for k=2..8 (mirror door exists both signs).
U20 audit: atom/Riemann claims still unverifiable as posted (expected FAIL, pinned).
