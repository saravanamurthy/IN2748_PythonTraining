# Q5 – Top K frequent elements using bucket sort (O(n))

def top_k_frequent(nums, k):
    """Return the k most frequent elements using a bucket sort approach.

    Why this is O(n):
    1. Count frequencies with a dict           -> O(n)
    2. Create buckets indexed by frequency      -> O(n) to populate
    3. Collect elements from highest bucket down -> O(n) in total

    No heap is used, so we avoid O(n log k). The bucket array has length n+1,
    and each element is placed in exactly one bucket, giving O(n) overall.
    """
    from collections import Counter

    freq = Counter(nums)

    # Bucket sort: index = frequency, value = list of elements with that frequency
    # Maximum possible frequency is len(nums)
    buckets = [[] for _ in range(len(nums) + 1)]
    for num, count in freq.items():
        buckets[count].append(num)

    # Collect top k from highest frequency bucket downward
    result = []
    for i in range(len(buckets) - 1, 0, -1):
        for num in buckets[i]:
            result.append(num)
            if len(result) == k:
                return result
    return result


if __name__ == "__main__":
    nums = [1, 1, 1, 2, 2, 3]
    print("Top 2 frequent:", top_k_frequent(nums, 2))  # [1, 2]

    nums2 = [4, 4, 4, 6, 6, 6, 6, 2, 2, 1]
    print("Top 3 frequent:", top_k_frequent(nums2, 3))  # [6, 4, 2]
