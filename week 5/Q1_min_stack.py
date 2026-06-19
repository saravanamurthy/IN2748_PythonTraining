# Q1 – MinStack: push, pop, top, getMin all in O(1)

class MinStack:
    """
    Approach: Use two stacks in parallel.
    - 'stack' stores the actual values.
    - 'min_stack' stores the running minimum at each level.
    Every push appends the new minimum (min of current value vs. previous min).
    Every pop removes from both stacks in sync.
    This guarantees O(1) for all four operations.
    """
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        new_min = val if not self.min_stack else min(val, self.min_stack[-1])
        self.min_stack.append(new_min)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


if __name__ == "__main__":
    ms = MinStack()
    ms.push(5)
    ms.push(3)
    ms.push(7)
    ms.push(2)
    print("Top:", ms.top())                # 2
    print("Min:", ms.getMin())             # 2
    ms.pop()
    print("Min after pop:", ms.getMin())   # 3
    ms.pop()
    print("Min after pop:", ms.getMin())   # 3
