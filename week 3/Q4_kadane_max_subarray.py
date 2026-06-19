"""
Q4. Maximum Subarray Sum (Kadane's Algorithm)
Given an integer array, returns the sum of the contiguous subarray with the largest sum.
Time Complexity: O(n)
Space Complexity: O(1)
"""

def max_subarray_sum(nums):
    """Return the maximum sum of any contiguous subarray.
    Uses Kadane's algorithm.
    """
    if not nums:
        return 0
    current_max = global_max = nums[0]
    for num in nums[1:]:
        # Either extend the current subarray or start a new one at current element
        current_max = max(num, current_max + num)
        global_max = max(global_max, current_max)
    return global_max

# Example usage
if __name__ == "__main__":
    arr = [1, -2, 3, 4, -1, 2, 1, -5, 4]
    print("Maximum subarray sum:", max_subarray_sum(arr))
