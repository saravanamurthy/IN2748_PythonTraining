# Q3: Most common character using Counter
from collections import Counter

def most_common_char(s: str):
    """Return the most common character in *s* and its count.
    If multiple characters have the same highest count, the one that appears
    first in the Counter order (i.e., the first encountered) is returned.
    """
    if not s:
        return None, 0
    counter = Counter(s)
    char, count = counter.most_common(1)[0]
    return char, count

# Example usage
if __name__ == "__main__":
    example = "abracadabra"
    ch, cnt = most_common_char(example)
    print(f"Most common character: '{ch}' occurs {cnt} times")
