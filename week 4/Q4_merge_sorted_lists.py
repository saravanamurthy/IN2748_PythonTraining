# Q4 – Merge two sorted linked lists

def merge_two_sorted_lists(l1, l2):
    """Merge two sorted singly linked lists and return the head of the merged list.
    Time Complexity: O(m + n) where m and n are lengths of the two lists.
    Space Complexity: O(1) – reuses existing nodes.
    """
    dummy = Node(0)  # temporary starter node
    tail = dummy
    while l1 and l2:
        if l1.data <= l2.data:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    # Attach the remaining part
    tail.next = l1 if l1 else l2
    return dummy.next

# Simple Node class for demonstration (reuse the one from Q1)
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
    a = build_list([1, 3, 5])
    b = build_list([2, 4, 6])
    merged = merge_two_sorted_lists(a, b)
    print("Merged list:", list_to_pylist(merged))
