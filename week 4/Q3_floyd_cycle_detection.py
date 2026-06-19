# Floyd's Cycle Detection (tortoise and hare)

def has_cycle(head):
    """Return True if linked list has a cycle, else False.
    Fast pointer moves 2 steps, slow moves 1 step. If they meet, a cycle exists.
    """
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False

# Explanation (as comments):
# The fast pointer moves 2 steps so it will eventually lap the slow pointer in a cycle.
# If there is no cycle, fast will reach the end (None) before they can meet.
