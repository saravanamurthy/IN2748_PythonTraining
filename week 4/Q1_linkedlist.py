# Q1 – Complete LinkedList class with basic operations and tests

class Node:
    """A node in a singly linked list."""
    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node

class LinkedList:
    """Singly linked list supporting append, prepend, delete_by_value, search, and print_list."""
    def __init__(self):
        self.head = None

    def append(self, value):
        """Add a node with *value* at the end of the list."""
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node

    def prepend(self, value):
        """Add a node with *value* at the beginning of the list."""
        self.head = Node(value, self.head)

    def delete_by_value(self, value):
        """Delete the first node whose data equals *value*.
        Returns ``True`` if a node was removed, ``False`` otherwise.
        """
        cur = self.head
        prev = None
        while cur:
            if cur.data == value:
                if prev:
                    prev.next = cur.next
                else:
                    self.head = cur.next
                return True
            prev, cur = cur, cur.next
        return False

    def search(self, value):
        """Return the node containing *value*, or ``None`` if not found."""
        cur = self.head
        while cur:
            if cur.data == value:
                return cur
            cur = cur.next
        return None

    def print_list(self):
        """Print the list contents in a readable ``1 -> 2 -> 3`` format."""
        elems = []
        cur = self.head
        while cur:
            elems.append(str(cur.data))
            cur = cur.next
        print(" -> ".join(elems) if elems else "Empty list")

# -------------------
# Simple test suite demonstrating each method
if __name__ == "__main__":
    ll = LinkedList()
    # Append
    ll.append(1)
    ll.append(2)
    ll.append(3)
    print("After appends:")
    ll.print_list()  # 1 -> 2 -> 3
    # Prepend
    ll.prepend(0)
    print("After prepend 0:")
    ll.print_list()  # 0 -> 1 -> 2 -> 3
    # Search
    node = ll.search(2)
    print("Search for 2:", "Found" if node else "Not found")
    # Delete by value
    ll.delete_by_value(1)
    print("After deleting value 1:")
    ll.print_list()  # 0 -> 2 -> 3
    # Delete head
    ll.delete_by_value(0)
    print("After deleting head (value 0):")
    ll.print_list()  # 2 -> 3
    # Delete non‑existent value
    removed = ll.delete_by_value(99)
    print("Attempt to delete 99 (should be False):", removed)
    # Final state
    print("Final list:")
    ll.print_list()
