# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import math, sys
sys.path.insert(0, ".")
from checks import factorize, is_prime, smooth_count, SIX

def test_euclid_six():
    assert factorize(math.prod(SIX) + 1) == {59: 1, 509: 1}
    assert factorize(math.prod(SIX) - 1) == {30029: 1}

def test_fermat_seed():
    assert math.prod([3, 5, 17, 257, 65537]) + 1 == 2**32
    assert is_prime(5675921251466800207)

def test_smooth_decay():
    assert smooth_count(100000) / 100000 < smooth_count(1000) / 1000 / 5

if __name__ == "__main__":
    test_euclid_six(); test_fermat_seed(); test_smooth_decay()
    print("tests ok")
