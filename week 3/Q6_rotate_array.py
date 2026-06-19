# Q6 – Rotate array right by k positions (O(1) extra space)

def rotate_right(nums, k):
    """Rotate *nums* in place to the right by *k* steps.
    Uses the three‑step reversal algorithm:
    1. Reverse the whole list.
    2. Reverse the first *k* elements.
    3. Reverse the remaining *n‑k* elements.
    Time Complexity: O(n)
    Space Complexity: O(1) – operates in place.
    """
    n = len(nums)
    if n == 0:
        return nums
    k %= n  # handle k >= n
    # Helper to reverse a slice in‑place
    def reverse(start, end):
        while start < end:
            nums[start], nums[end] = nums[end], nums[start]
            start += 1
            end -= 1
    # Step 1: reverse entire list
    reverse(0, n - 1)
    # Step 2: reverse first k elements
    reverse(0, k - 1)
    # Step 3: reverse the rest
    reverse(k, n - 1)
    return nums

# Example usage
if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]
    print("Rotated:", rotate_right(arr, 2))  # → [4, 5, 1, 2, 3]
