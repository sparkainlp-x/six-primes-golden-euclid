<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Repair preregistration — harder regime, same bars

Seeds 28201 / 28202 (fresh, disjoint from base). Changes vs base:
N 200k -> 10^6, fit targets 20 -> 40 over log range to log(3000),
exponent combinations 60k -> 30k, spacing n 200 -> 500, expansion
box 2.25 -> 4.0. Every bar in PREREGISTRATION.md unchanged.
Breaks kept and pinned, including any that only appear in repair.
