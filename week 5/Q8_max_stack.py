# Q8 – MaxStack: push, pop, top, peekMax, popMax

class MaxStack:
    """
    Supports push, pop, top, peekMax, popMax.

    Approach: Two stacks – 'stack' for values and 'max_stack' for running maximums.
    - push, pop, top, peekMax are all O(1).
    - popMax is O(n) in the worst case because we must dig through the stack to
      find and remove the maximum element, then rebuild.

    Trade‑offs:
    - This simple two‑stack design gives O(1) for everything except popMax.
    - To make popMax O(log n) you would need a more complex structure such as a
      doubly linked list combined with a sorted container (e.g., a TreeMap / SortedList),
      but that adds significant implementation complexity.
    """
    def __init__(self):
        self.stack = []
        self.max_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        new_max = val if not self.max_stack else max(val, self.max_stack[-1])
        self.max_stack.append(new_max)

    def pop(self) -> int:
        self.max_stack.pop()
        return self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def peekMax(self) -> int:
        return self.max_stack[-1]

    def popMax(self) -> int:
        """Remove and return the maximum element. O(n) worst case."""
        max_val = self.peekMax()
        # Temporarily hold elements above the max
        temp = []
        while self.top() != max_val:
            temp.append(self.pop())
        # Remove the max element
        self.pop()
        # Push back the temporarily removed elements
        while temp:
            self.push(temp.pop())
        return max_val


if __name__ == "__main__":
    ms = MaxStack()
    ms.push(5)
    ms.push(1)
    ms.push(5)
    print("Top:", ms.top())           # 5
    print("PeekMax:", ms.peekMax())   # 5
    print("PopMax:", ms.popMax())     # 5
    print("Top:", ms.top())           # 1
    print("PeekMax:", ms.peekMax())   # 5
    print("Pop:", ms.pop())           # 1
    print("Top:", ms.top())           # 5
