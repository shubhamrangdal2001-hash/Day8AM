"""
Q2 - Find Pairs with Target Sum
--------------------------------
Returns all pairs from a list whose sum equals the given target.
Two approaches: O(n²) with nested loops, O(n) with a set.
"""


# ── Approach 1: O(n²) using nested loops ─────────────────────
def find_pairs(numbers, target):
    pairs = []
    for i in range(len(numbers)):               # outer loop
        for j in range(i + 1, len(numbers)):    # inner loop — avoid duplicates
            if numbers[i] + numbers[j] == target:
                pairs.append((numbers[i], numbers[j]))
    return pairs


# ── Approach 2: O(n) using a set ─────────────────────────────
def find_pairs_optimized(numbers, target):
    seen  = set()    # tracks numbers we've already visited
    pairs = []

    for num in numbers:
        complement = target - num      # what do we need to make the sum?
        if complement in seen:         # found it — record the pair
            pairs.append((complement, num))
        seen.add(num)                  # store current number for future checks

    return pairs


# ── Demonstration ─────────────────────────────────────────────
if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 4, 5],       6),
        ([3, 1, 4, 2, 6],       7),
        ([0, -1, 2, -3, 1],    -2),
        ([5, 5, 3, 2, 1],      10),
    ]

    print("=" * 50)
    print("   Q2 — Find Pairs with Target Sum")
    print("=" * 50)

    for numbers, target in test_cases:
        r1 = find_pairs(numbers, target)
        r2 = find_pairs_optimized(numbers, target)
        print(f"\nInput  : {numbers}, target = {target}")
        print(f"O(n²)  : {r1}")
        print(f"O(n)   : {r2}")
