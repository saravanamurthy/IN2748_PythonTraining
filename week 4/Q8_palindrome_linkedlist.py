# Q8 – Palindrome check for a singly linked list (O(n) time, O(1) extra space)

class Node:
    def __init__(self, data, nxt=None):
        self.data = data
        self.next = nxt

def is_palindrome(head):
    """Return True if the linked list reads the same forwards and backwards.
    Uses O(1) extra space by reversing the second half in‑place.
    """
    if not head or not head.next:
        return True

    # 1️⃣ Find the middle (slow will point to middle or left‑middle for even length)
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # 2️⃣ Reverse the second half starting at slow.next
    prev = None
    cur = slow.next
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    # Now 'prev' is head of reversed second half

    # 3️⃣ Compare the first half and reversed second half
    left, right = head, prev
    palindrome = True
    while right:
        if left.data != right.data:
            palindrome = False
            break
        left = left.next
        right = right.next

    # 4️⃣ Restore the original list order by reversing the second half again
    cur = prev
    prev = None
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    slow.next = prev  # re‑attach restored second half

    return palindrome

# Helper utilities for quick testing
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
    lst1 = build_list([1, 2, 3, 2, 1])
    lst2 = build_list([1, 2, 3, 4, 5])
    print("Palindrome?", is_palindrome(lst1))  # True
    print("Palindrome?", is_palindrome(lst2))  # False
    # Verify list structure is unchanged
    print("List1 after check:", list_to_pylist(lst1))
    print("List2 after check:", list_to_pylist(lst2))
