# Q8 – Remove duplicates while preserving original order

def remove_duplicates_preserve_order(seq):
    """Return a new list with duplicates removed, keeping the first occurrence of each element.
    The algorithm runs in O(n) time using a set to track seen items.
    """
    seen = set()
    result = []
    for item in seq:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

# Example usage
if __name__ == "__main__":
    original = [3, 5, 2, 3, 7, 5, 2, 9]
    print(remove_duplicates_preserve_order(original))  # Output: [3, 5, 2, 7, 9]
