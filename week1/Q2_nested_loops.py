# Q2 – Nested Loops Example

"""Implementation of the nested‑loop function from the theory question.

The function prints the sum of i and j for each pair (i, j) where both range from 0 to n‑1.
Its time complexity is O(n²).
"""

def mystery(n: int) -> None:
    for i in range(n):
        for j in range(n):
            print(i + j)
