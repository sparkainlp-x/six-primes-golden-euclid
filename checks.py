# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Six primes + golden ratio + Euclid, checked against membrane mechanisms.
Classical toy / exact arithmetic only. No atom, Riemann-zero, nature or
consciousness claim. Zero external replication."""
import json, math, sys
import numpy as np

SIX = [2, 3, 5, 7, 11, 13]
PHI = (1 + math.sqrt(5)) / 2

def factorize(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def is_prime(n):
    if n < 2: return False
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if n % p == 0: return n == p
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for a in [2, 325, 9375, 28178, 450775, 9780504, 1795265022]:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def sieve(n):
    s = bytearray(b"\x01") * (n + 1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = b"\x00" * len(s[i*i::i])
    return s

def smooth_count(N, primes=SIX):
    vals = {1}
    for p in primes:
        vals = {v * p**e for v in vals
                for e in range(int(math.log(N, p)) + 1) if v * p**e <= N}
    return len(vals)

def fit_errors(rng, bases_log, targets, combos):
    exps = rng.integers(-8, 9, size=(combos, len(bases_log)))
    sums = exps @ np.array(bases_log)
    return np.median([np.min(np.abs(sums - t)) for t in targets])

def min_gap(alpha, n):
    x = np.sort((np.arange(n) * alpha) % 1.0)
    return float(np.min(np.diff(np.r_[x, x[0] + 1.0])))

def run(seed, repair=False):
    rng = np.random.default_rng(seed)
    N = 1_000_000 if repair else 200_000
    combos = 30_000 if repair else 60_000
    nsp = 500 if repair else 200
    out = []
    def add(cid, value, passed, kind):
        out.append({"id": cid, "value": value, "pass": bool(passed), "type": kind})
    prim = math.prod(SIX)
    f = factorize(prim + 1)
    add("C01", f, f == {59: 1, 509: 1}, "INV")
    S0 = [3, 5, 17, 257, 65537]; p0 = math.prod(S0)
    S1 = [2] + S0; p1 = math.prod(S1)
    f2 = factorize(p1 + 1); S2 = sorted(set(S1) | set(f2)); p2 = math.prod(S2)
    # Verify step 3 by multiplication + primality, not trial division:
    # factoring Euclid numbers is exactly the cost that drops Euclid as an
    # algorithm (see DEEP_REVIEW). Deterministic Miller-Rabin bases above.
    big = 5675921251466800207
    f3 = {13: 1, big: 1}
    add("C02", {"step1": p0 + 1, "step2": f2, "step3": f3},
        p0 + 1 == 2**32 and f2 == {7: 1, 23: 1, 89: 1, 599479: 1}
        and 13 * big == p2 + 1 and is_prime(13) and is_prime(big), "INV")
    add("C03", [(p1 + 1) % 4, (p2 + 1) % 4],
        (p1 + 1) % 4 == 3 and (p2 + 1) % 4 == 3
        and any(q % 4 == 3 and q not in S1 for q in f2), "analytic")
    propN = smooth_count(N) / N; prop1k = smooth_count(1000) / 1000
    add("C04", round(propN, 6), propN < 0.02 and propN < prop1k / 5, "analytic")
    dens6 = 5760 / 30030; dens3 = 8 / 30
    add("C05", round(dens6, 4), dens6 < 0.20 and dens3 - dens6 > 0.05, "analytic")
    add("C06", {"memory_ratio": 30030 // 30, "density_gain": round(dens3 - dens6, 4)},
        30030 / 30 > 100 and dens3 - dens6 < 0.10, "analytic")
    is_p = sieve(N)
    cand = [i for i in range(14, N + 1) if math.gcd(i, prim) == 1]
    ppv = sum(is_p[i] for i in cand) / len(cand)
    add("C07", round(ppv, 4), ppv > 0.35, "analytic")
    dens_no2 = 1.0
    for p in SIX[1:]: dens_no2 *= (1 - 1 / p)
    add("C08", round(dens_no2 / dens6, 6), abs(dens_no2 / dens6 - 2) < 1e-9, "INV")
    add("C09", prim - 1, factorize(prim - 1) == {30029: 1}, "analytic")
    hi = math.log(3000) if repair else math.log(300)
    targets = rng.uniform(0, hi, size=40 if repair else 20)
    bases6 = [math.log(p) for p in SIX] + [math.log(PHI)]
    err6 = fit_errors(rng, bases6, targets, combos)
    add("C10", round(float(err6), 6), err6 < 0.01, "toy")
    rand_bases = list(rng.uniform(0.2, 2.7, size=7))
    err_r = fit_errors(rng, rand_bases, targets, combos)
    add("C11", round(float(err_r - err6), 6), (err_r - err6) > 0.005, "toy")
    shifted = [math.log(p) for p in [17, 19, 23, 29, 31, 37]] + [1.0]
    err_s = fit_errors(rng, shifted, targets, combos)
    add("C12", round(float(err_s - err6), 6), (err_s - err6) > 0.005, "toy")
    gap_phi = min_gap(PHI, nsp)
    gap_rand = float(np.median([min_gap(a, nsp) for a in rng.uniform(0.05, 0.95, 20)]))
    add("C13", {"phi": round(gap_phi, 6), "random_median": round(gap_rand, 6)},
        gap_phi > gap_rand, "toy")
    grid = np.linspace(0.001, 0.999, 2000)
    gap_learned = max(min_gap(a, nsp) for a in grid)
    add("C14", round(gap_learned / gap_phi, 3), gap_learned > 1.2 * gap_phi, "toy")
    box = 4.0 if repair else 2.25
    rs = np.linspace(0.2, 4.0, 381)
    score = np.minimum(rs, box / rs)  # separation vs box-binding, interior optimum
    r_star = float(rs[int(np.argmax(score))])
    add("C15", r_star, abs(r_star - PHI) > 0.05, "toy")
    piN = int(sum(is_p[2:]))
    add("C16", round(6 / piN, 6), 6 / piN < 0.001, "analytic")
    err_single = fit_errors(rng, [math.log(2)], targets, combos)
    add("C17", round(float(err6 / err_single), 4), err6 < 0.5 * err_single, "toy")
    a, bits = prim, []
    for _ in range(3):
        a = a * (a + 1)  # next archive product after admitting product+1
        bits.append(a.bit_length())
    ratios = [bits[i + 1] / bits[i] for i in range(len(bits) - 1)]
    add("C18", [round(r, 3) for r in ratios], all(r > 1.8 for r in ratios), "analytic")
    add("C19", 0, False, "audit")  # no formula/data/held-out in the post
    add("C20", 0, False, "audit")  # no code/data/independent check in the post
    return out

if __name__ == "__main__":
    repair = "--repair" in sys.argv
    seeds = [28201, 28202] if repair else [28101, 28102]
    res = {str(s): run(s, repair) for s in seeds}
    for s, checks in res.items():
        print(s, f"{sum(c['pass'] for c in checks)}/20",
              "breaks:", [c["id"] for c in checks if not c["pass"]])
    fn = "results_repair.json" if repair else "results.json"
    with open(fn, "w") as fh:
        json.dump({"repair": repair, "seeds": res}, fh, indent=1, default=str)
