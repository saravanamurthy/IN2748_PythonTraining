# Q4 – Intersection of user ID lists

def intersect_ids(list_a, list_b):
    """Return a list of IDs that appear in both input lists.
    The most efficient approach is to convert one list to a set for O(1) look‑ups,
    then iterate over the other list, yielding the intersection in O(n + m) time.
    """
    set_a = set(list_a)
    return [item for item in list_b if item in set_a]

# Example usage
if __name__ == "__main__":
    ids_a = [101, 202, 303, 404]
    ids_b = [303, 404, 505]
    print(intersect_ids(ids_a, ids_b))  # Output: [303, 404]
