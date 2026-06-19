def length_of_longest_substring(s: str) -> int:
    """Return the length of the longest substring without repeating characters.
    Uses the sliding window technique with a dictionary to store the last index of each character.
    Time Complexity: O(n) where n = len(s)
    Space Complexity: O(min(m, n)) where m is the size of the character set.
    """
    char_index = {}
    left = 0
    max_len = 0
    for right, ch in enumerate(s):
        if ch in char_index and char_index[ch] >= left:
            left = char_index[ch] + 1
        char_index[ch] = right
        max_len = max(max_len, right - left + 1)
    return max_len

# Example usage
if __name__ == "__main__":
    example = "abcabcbb"
    print(f"Longest substring length in '{example}' is {length_of_longest_substring(example)}")
