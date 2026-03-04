"""
Q3 - Debug & Fix is_prime
--------------------------
Original function had a performance bug: range(2, n) is O(n).
Fix: only check up to sqrt(n), which is O(sqrt(n)).
"""

import math
import time


# ── Original (buggy) version ──────────────────────────────────
def is_prime_buggy(n):
    if n < 2:
        return False
    for i in range(2, n):       # Bug: checks ALL numbers up to n-1 — very slow
        if n % i == 0:
            return False
    return True


# ── Fixed version ─────────────────────────────────────────────
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):   # Fix: only up to sqrt(n)
        if n % i == 0:
            return False
    return True


# ── Demonstration ─────────────────────────────────────────────
if __name__ == "__main__":
    test_values = [1, 2, 3, 4, 17, 18, 97, 100, 999983]

    print("=" * 50)
    print("   Q3 — is_prime Correctness Check")
    print("=" * 50)
    print(f"\n{'n':<10} {'is_prime'}")
    print("-" * 22)
    for n in test_values:
        print(f"{n:<10} {is_prime(n)}")

    # ── Speed comparison ──────────────────────────────────────
    big = 999983
    print(f"\n{'=' * 50}")
    print(f"   Performance on n = {big}")
    print("=" * 50)

    start = time.perf_counter()
    is_prime_buggy(big)
    t1 = time.perf_counter() - start

    start = time.perf_counter()
    is_prime(big)
    t2 = time.perf_counter() - start

    print(f"\nOriginal (O(n))    : {t1:.6f} sec")
    print(f"Fixed    (O(√n))   : {t2:.6f} sec")
    print(f"Speedup            : ~{t1 / t2:.0f}x faster")
