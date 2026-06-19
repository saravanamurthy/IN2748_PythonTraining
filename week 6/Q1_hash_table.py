# Q1 – Hash Table from scratch with separate chaining

class HashTable:
    """
    Custom hash table using separate chaining (each bucket is a list of [key, value] pairs).
    Supports put, get, delete, and automatic resize when load factor exceeds 0.75.
    """
    def __init__(self, initial_capacity=8):
        self.capacity = initial_capacity
        self.size = 0
        self.buckets = [[] for _ in range(self.capacity)]

    def _hash(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        """Insert or update a key‑value pair."""
        idx = self._hash(key)
        for pair in self.buckets[idx]:
            if pair[0] == key:
                pair[1] = value
                return
        self.buckets[idx].append([key, value])
        self.size += 1
        # Resize if load factor > 0.75
        if self.size / self.capacity > 0.75:
            self._resize()

    def get(self, key, default=None):
        """Return the value for *key*, or *default* if not found."""
        idx = self._hash(key)
        for pair in self.buckets[idx]:
            if pair[0] == key:
                return pair[1]
        return default

    def delete(self, key):
        """Remove the entry for *key*. Returns True if removed, False otherwise."""
        idx = self._hash(key)
        bucket = self.buckets[idx]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(i)
                self.size -= 1
                return True
        return False

    def _resize(self):
        """Double the capacity and rehash all entries."""
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)

    def __repr__(self):
        items = []
        for bucket in self.buckets:
            for key, value in bucket:
                items.append(f"{key!r}: {value!r}")
        return '{' + ', '.join(items) + '}'


if __name__ == "__main__":
    ht = HashTable()
    # Insert 20+ entries
    for i in range(25):
        ht.put(f"key_{i}", i * 10)
    print("Size:", ht.size)
    print("Capacity:", ht.capacity)
    print("Get key_5:", ht.get("key_5"))      # 50
    print("Get key_20:", ht.get("key_20"))    # 200
    ht.delete("key_10")
    print("After deleting key_10:", ht.get("key_10"))  # None
    print("Get missing:", ht.get("missing", "NOT FOUND"))
    print("\nAll entries:", ht)
