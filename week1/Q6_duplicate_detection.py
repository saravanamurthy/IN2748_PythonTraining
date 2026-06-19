# Q6 – O(n) Duplicate Detection

def has_duplicate(arr: list) -> bool:
    """Return ``True`` if *arr* contains any duplicate elements.
    
    Uses a ``set`` for O(1) average‑time membership checks, achieving O(n) overall.
    """
    seen = set()
    for item in arr:
        if item in seen:
            return True
        seen.add(item)
    return False
