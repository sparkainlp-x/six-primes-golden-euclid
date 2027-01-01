<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration — frozen before run

Question: what in the "six primes {2,3,5,7,11,13} + golden ratio" post
survives checking against our membrane mechanisms, and what is fitting
capacity, unverified claim, or metaphor only?

Seed sets (fresh, disjoint): base 28101 / 28102. Repair (harder, same bars):
28201 / 28202 — larger N, wider fit targets, half the exponent-combination
budget, larger spacing n. Bars never moved after this file. Breaks kept.

Types: INV = construction invariant / exact arithmetic (quarantined from
evidence ranking), analytic = theorem/computation, toy = stochastic
classical toy, audit = verifiability of the claim as posted.

| # | Check | Type | Bar (pass) |
|---|-------|------|------------|
| C01 | Euclid on six primes: 30031 = 59 x 509, both outside the set | INV | exact |
| C02 | Fermat seed steps 1-3 reproduce the posted factorizations | INV | exact |
| C03 | Steps 2-3 are 3 (mod 4), forcing a prime factor 3 (mod 4) outside prior set | analytic | exact |
| C04 | 13-smooth coverage decays: prop(N) < 0.02 and < prop(1000)/5 | analytic | both |
| C05 | Six-prime wheel density 5760/30030 < 0.20 and >0.05 below {2,3,5} wheel | analytic | both |
| C06 | Wheel efficiency verdict: memory ratio >100x for density gain <0.10 (drop small-N) | analytic | both |
| C07 | Wheel prime PPV in (13,N] coprime to primorial > 0.35 | analytic | >0.35 |
| C08 | Anchor prime 2: removing it exactly doubles wheel candidate density | INV | ratio = 2 |
| C09 | Sign-flip mirror: primorial-1 = 30029 prime, outside; both signs force outside | analytic | exact |
| C10 | Fit capacity: random log targets, equal sampled exponent combos, six primes+phi median min log error < 0.01 | toy | <0.01 |
| C11 | Specificity: six primes+phi beats 7 random bases by >0.005 median log error, equal budget | toy | >0.005 |
| C12 | Specificity: six primes+phi beats shifted primes {17,19,23,29,31,37}+e by >0.005, equal budget | toy | >0.005 |
| C13 | Phi spacing: min gap of {k*phi mod 1} > median min gap of 20 random alphas | toy | > median |
| C14 | Learned spacing: best grid alpha min gap > 1.2 x phi min gap (phi not finite-n optimum) | toy | >1.2x |
| C15 | Variable geometry: expansion optimum r* moves with box, \|r*-phi\| > 0.05 | toy | >0.05 |
| C16 | Closure without inflow: six primes cover <0.001 of primes up to N | analytic | <0.001 |
| C17 | Carriers under heterogeneity: six-prime basis median fit error < 0.5 x single-prime {2} basis, equal combos | toy | <0.5x |
| C18 | Archive cost: iterated Euclid product+1 bit-length grows >1.8x per step | analytic | >1.8x |
| C19 | Atom claim verifiable from post (formula + data + held-out split present) | audit | present |
| C20 | Riemann-zero claim verifiable from post (code + data + independent check present) | audit | present |

Adversarial / null / equal-budget: C11 random bases, C12 shifted primes+e,
C17 single-carrier baseline, all at identical combination budgets and
identical target sets per seed. No bar moves in repair; repair only makes
regimes harder.
