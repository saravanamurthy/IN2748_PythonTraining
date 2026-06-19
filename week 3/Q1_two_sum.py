# Q1 – Two Sum

def two_sum(nums, target):
    """Return indices of the two numbers that add up to *target*.
    
    Uses a hash map to store each number and its index while iterating.
    Complexity:
    - **Time:** O(n) – single pass.
    - **Space:** O(n) – extra dictionary for seen values.
    """
    lookup = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in lookup:
            return [lookup[complement], i]
        lookup[num] = i
    raise ValueError("No two sum solution")

# Example usage
if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9
    print(two_sum(nums, target))  # Output: [0, 1]
