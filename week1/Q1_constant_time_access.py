# Q1 – Constant‑time list access

def get_fifth_element(lst):
    """Return the 5th element (index 4) of a Python list.
    
    Accessing by index is O(1) – constant time.
    """
    if len(lst) < 5:
        raise IndexError("List must have at least 5 elements")
    return lst[4]
