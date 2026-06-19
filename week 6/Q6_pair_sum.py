# Q6 – Find all unique pairs that sum to a target

def find_pairs(arr, target):
    """Return a list of unique pairs (a, b) where a + b == target and a <= b.
    Uses a set to track seen numbers and another set to avoid duplicate pairs.
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    seen = set()
    pairs = set()
    for num in arr:
        complement = target - num
        if complement in seen:
            pair = (min(num, complement), max(num, complement))
            pairs.add(pair)
        seen.add(num)
    return [list(p) for p in sorted(pairs)]


if __name__ == "__main__":
    arr = [1, 5, 7, -1, 5, 3, 3]
    target = 6
    print(f"Pairs summing to {target}:", find_pairs(arr, target))
    # Output: [[-1, 7], [1, 5], [3, 3]]

    arr2 = [2, 4, 3, 5, 7, 8, -1, 1]
    target2 = 7
    print(f"Pairs summing to {target2}:", find_pairs(arr2, target2))
    # Output: [[-1, 8], [2, 5], [3, 4]]
