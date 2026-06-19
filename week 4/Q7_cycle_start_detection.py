# Q7 – Detect start node of a cycle in a singly linked list
# Uses Floyd's Tortoise and Hare algorithm.
# Explanation of the math is in comments.

class Node:
    def __init__(self, data, nxt=None):
        self.data = data
        self.next = nxt

def detect_cycle_start(head):
    """
    Returns the node where the cycle begins, or None if no cycle.
    """
    # First phase: find meeting point
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            break
    else:
        return None  # No cycle

    # Second phase: move one pointer to head, keep other at meeting point.
    # They will meet at the cycle start because the distance from head to start
    # equals the distance from meeting point to start.
    slow = head
    while slow is not fast:
        slow = slow.next
        fast = fast.next
    return slow
