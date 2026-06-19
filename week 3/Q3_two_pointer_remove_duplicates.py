# Q3 – Two‑pointer technique

def remove_duplicates_sorted(arr):
    """Remove duplicates from a sorted list *arr* in‑place.
    Returns the new length after removing duplicates.
    
    Technique: two‑pointer (slow‑fast). `i` points to the last unique element,
    `j` scans ahead. When a new value is found, advance `i` and copy the value.
    
    Time Complexity: O(n)
    Space Complexity: O(1) – modifies the list in place.
    """
    if not arr:
        return 0
    i = 0
    for j in range(1, len(arr)):
        if arr[j] != arr[i]:
            i += 1
            arr[i] = arr[j]
    # The list up to index i (inclusive) now contains unique elements.
    return i + 1

# Explanation of the two‑pointer technique (plain text)
# ------------------------------------------------------
# The two‑pointer technique uses two indices that move through the data structure
# at different speeds or with different roles. It is especially handy for sorted
# arrays, linked lists, or strings where you need to compare pairs of elements
# without nested loops. In the above function, `i` lags behind `j`; `i` only
# advances when a new distinct element is encountered, effectively filtering out
# duplicates while keeping the operation in O(1) extra space.

if __name__ == "__main__":
    data = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    new_len = remove_duplicates_sorted(data)
    print(f"New length: {new_len}, array: {data[:new_len]}")
