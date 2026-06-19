# Q4 – Longest consecutive sequence in O(n) time

def longest_consecutive(nums):
    """Return the length of the longest consecutive elements sequence.
    Uses a set for O(1) lookups. Only starts counting from the beginning
    of a sequence (where num - 1 is NOT in the set), ensuring each element
    is visited at most twice -> O(n) overall.
    """
    num_set = set(nums)
    longest = 0

    for num in num_set:
        # Only start counting if 'num' is the beginning of a sequence
        if num - 1 not in num_set:
            current = num
            streak = 1
            while current + 1 in num_set:
                current += 1
                streak += 1
            longest = max(longest, streak)

    return longest


if __name__ == "__main__":
    arr = [100, 4, 200, 1, 3, 2]
    print("Longest consecutive sequence:", longest_consecutive(arr))  # 4 (1,2,3,4)

    arr2 = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
    print("Longest consecutive sequence:", longest_consecutive(arr2))  # 9 (0-8)
