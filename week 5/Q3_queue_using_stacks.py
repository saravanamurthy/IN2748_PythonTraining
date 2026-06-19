# Q3 – Queue implemented using two stacks

class QueueWithStacks:
    """
    Implements a FIFO queue using two LIFO stacks.
    - 'in_stack' receives all enqueue operations.
    - 'out_stack' serves all dequeue operations.
    When out_stack is empty and a dequeue is requested, all elements from
    in_stack are moved (reversed) into out_stack.

    Amortized time complexity of dequeue: O(1).
    Each element is moved from in_stack to out_stack at most once, so over
    n operations the total cost is O(n), giving O(1) amortized per dequeue.
    """
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def enqueue(self, val):
        self.in_stack.append(val)

    def dequeue(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
        if not self.out_stack:
            raise IndexError("dequeue from empty queue")
        return self.out_stack.pop()

    def peek(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
        if not self.out_stack:
            raise IndexError("peek from empty queue")
        return self.out_stack[-1]

    def is_empty(self):
        return not self.in_stack and not self.out_stack


if __name__ == "__main__":
    q = QueueWithStacks()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    print("Dequeue:", q.dequeue())  # 1
    print("Peek:", q.peek())       # 2
    q.enqueue(4)
    print("Dequeue:", q.dequeue())  # 2
    print("Dequeue:", q.dequeue())  # 3
    print("Dequeue:", q.dequeue())  # 4
