# Q7 – LRU Cache with O(1) get and put

class DLLNode:
    """Node for a doubly linked list."""
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    """
    Least Recently Used (LRU) Cache.
    Combines a hash map (dict) with a doubly linked list.
    - dict maps key -> DLLNode for O(1) lookup.
    - Doubly linked list maintains access order (most recent at head, least recent at tail).
    - get and put are both O(1).
    """
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  # key -> DLLNode
        # Sentinel head and tail nodes simplify edge cases
        self.head = DLLNode()
        self.tail = DLLNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: DLLNode):
        """Remove a node from the linked list."""
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node: DLLNode):
        """Insert a node right after the head sentinel (most recently used)."""
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        """Return the value for *key* or -1 if not found. Marks as recently used."""
        if key in self.cache:
            node = self.cache[key]
            self._remove(node)
            self._add_to_front(node)
            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        """Insert or update *key*. Evicts the least recently used entry if at capacity."""
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self._remove(node)
            self._add_to_front(node)
        else:
            if len(self.cache) >= self.capacity:
                # Evict least recently used (node just before tail sentinel)
                lru = self.tail.prev
                self._remove(lru)
                del self.cache[lru.key]
            new_node = DLLNode(key, value)
            self.cache[key] = new_node
            self._add_to_front(new_node)


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    print("Get 1:", cache.get(1))     # 1
    cache.put(3, 3)                   # Evicts key 2
    print("Get 2:", cache.get(2))     # -1 (evicted)
    cache.put(4, 4)                   # Evicts key 1
    print("Get 1:", cache.get(1))     # -1 (evicted)
    print("Get 3:", cache.get(3))     # 3
    print("Get 4:", cache.get(4))     # 4
