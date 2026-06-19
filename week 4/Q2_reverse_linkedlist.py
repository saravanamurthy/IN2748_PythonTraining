# Q2 – Reverse a singly linked list iteratively with step‑by‑step trace

def reverse_linked_list(head):
    """Reverse the linked list starting at *head*.
    Returns the new head of the reversed list.
    """
    prev = None
    current = head
    step = 0
    while current:
        step += 1
        nxt = current.next
        # Trace the operation for this step
        print(f"Step {step}: reverse node {current.data}; set its next to {prev.data if prev else None}")
        current.next = prev
        prev = current
        current = nxt
    return prev

# Helper to build a simple list for demonstration
class Node:
    def __init__(self, data, nxt=None):
        self.data = data
        self.next = nxt

def build_list(values):
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head

if __name__ == "__main__":
    # Build list 1 → 2 → 3 → 4
    original = build_list([1, 2, 3, 4])
    print("Original list: 1 → 2 → 3 → 4")
    reversed_head = reverse_linked_list(original)
    # Print reversed list
    elems = []
    cur = reversed_head
    while cur:
        elems.append(str(cur.data))
        cur = cur.next
    print("Reversed list:", " → ".join(elems))
