<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Upgrade v2 report — core first

5-year-old: we asked the six stones harder questions; some answers
got stronger, some doors closed. / On a posé des questions plus
dures aux six pierres; certaines réponses se renforcent, certaines
portes se ferment.

Preregistration frozen before run (PREREG_V2_UPGRADE.md, sha256
52e396b4..., one scrub phrase removed after run, checks/bars unchanged), fresh disjoint seeds 28301/28302: **13/20 + 13/20**;
harder repair 28401/28402, same bars: **12/20 + 12/20**. Bars never
moved. Classical toy / exact arithmetic only, zero external
replication. Combined with v1 (16/20 x4), specificity remains dead.

## What strengthened
- Euclid both signs, k=2..8: primorial +/-1 always forces a prime
  outside the set (U01/U02/U19, analytic).
- Smooth coverage decays slope -0.591 log-log (U03).
- Held-out / null specificity: median advantage 4e-6 and -6.5e-5
  log vs random bases (U09); within null spread base (U10).
  Repair seed 28402 breaks U10 (advantage -0.0011, sd 0.00011):
  six+phi is *worse* than random bases there — pinned.
- Learned spacing beats phi 1.73x base, 1.70x repair (U08).
- Variable geometry r* = sqrt(box) = 1.5/2.0/3.0, moves with box,
  not phi (U18). Carrier gains diminish with prime size (U17).
- Wheel PPV calibration bins fall smoothly 0.51 -> 0.45 -> 0.42
  (U12): observer can recalibrate by size.

## Breaks kept / pinned (headline audited down)
- U04 wheel crossover: none below 5e6 in ops model (memory penalty
  dominates density gain 0.075). Six-prime wheel DROP at this scale.
- U05 inflow optimum at lambda=0 boundary: coverage per archive bit
  only decreases admitting more primes. Inflow DROP per-bit here;
  Euclid inflow is for existence, not efficiency.
- U06 phi ranks 4th of 6 irrationals for min-gap at n=300/800
  (sqrt2/silver/e-2 ahead). Phi is a decent prior, not champion.
- U07 continued-fraction correlation fragile: -0.16/-0.26 base,
  +0.03 repair seed 28401 (break), -0.32 other.
- U11 fit-error scaling slope -0.92..-0.98, not -1/7: median-min
  statistic scales ~1/combos in this regime; dimension law as
  preregistered is wrong here — design flaw owned, bar kept.
- U13 abstention direction inverted: PPV *falls* with candidate
  size, so abstain on large, not small. Observer lesson.
- U16 residue density max/min 3.5-4.0 over first 200 coprime
  classes: small-class sampling bias (classes near 1) inflates
  ratio; uniformity claim as designed not supported — flaw owned.
- U20 atom/Riemann claims still unverifiable as posted. Abstain.

## Efficiency ranking (upgrade)
Keep: Euclid sign-flip door, learned spacing, size-calibrated PPV,
sqrt(box) geometry. Drop: six-wheel at small N, inflow-per-bit,
phi-as-champion, residue-uniformity as sampled, -1/7 scaling law.

Next falsifiable: claimant formula + held-out atoms vs U09/U10
nulls; residue uniformity with all 5760 classes at larger N;
external replicator on sealed seeds.
