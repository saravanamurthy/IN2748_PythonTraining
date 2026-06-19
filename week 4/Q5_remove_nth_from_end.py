# Q5 – Remove Nth node from end using two‑pointer technique

def remove_nth_from_end(head, n):
    """Remove the *n*th node from the end of the list and return the new head.
    Uses a dummy node and two pointers spaced *n* nodes apart.
    Time Complexity: O(L) where L is the length of the list.
    Space Complexity: O(1).
    """
    dummy = Node(0, head)
    first = second = dummy
    # Advance first n+1 steps so that the gap between first and second is n nodes
    for _ in range(n + 1):
        if not first:
            return head  # n is larger than the list length
        first = first.next
    # Move both pointers until first reaches the end
    while first:
        first = first.next
        second = second.next
    # second.next is the node to remove
    second.next = second.next.next
    return dummy.next

# Helper node class (reuse the one from Q1)
class Node:
    def __init__(self, data, nxt=None):
        self.data = data
        self.next = nxt

def build_list(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head

def list_to_pylist(head):
    out = []
    while head:
        out.append(head.data)
        head = head.next
    return out

if __name__ == "__main__":
    lst = build_list([1, 2, 3, 4, 5])
    print("Original:", list_to_pylist(lst))
    # Remove 2nd from end (node with value 4)
    new_head = remove_nth_from_end(lst, 2)
    print("After removal:", list_to_pylist(new_head))

