
# Assignment 6: Extendible Hashing Implementation

class Bucket:

    def __init__(self, depth, size):
        self.depth = depth
        self.size = size
        self.items = {}

    def is_full(self):
        return len(self.items) >= self.size

    def insert(self, key, value):
        self.items[key] = value

    def delete(self, key):
        if key in self.items:
            del self.items[key]

    def search(self, key):
        return self.items.get(key, None)


class ExtendibleHashTable:

    def __init__(self, bucket_size=2):
        self.global_depth = 1
        self.bucket_size = bucket_size

        self.directory = [
            Bucket(self.global_depth, bucket_size)
            for _ in range(2)
        ]

    # Hash function
    def _hash(self, key):
        return hash(key) & ((1 << self.global_depth) - 1)

    # Insert key-value pair
    def insert(self, key, value):
        index = self._hash(key)
        bucket = self.directory[index]

        if key in bucket.items or not bucket.is_full():
            bucket.insert(key, value)
            print(f"Inserted ({key}, {value}) into bucket {index}")
            return

        print(f"Bucket {index} is full. Splitting...")
        self._split_bucket(index)
        self.insert(key, value)

    # Split a bucket
    def _split_bucket(self, index):
        old_bucket = self.directory[index]
        local_depth = old_bucket.depth

        old_bucket.depth += 1

        if old_bucket.depth > self.global_depth:
            self._double_directory()

        new_bucket = Bucket(
            old_bucket.depth, self.bucket_size
        )

        # Update directory entries
        for i in range(len(self.directory)):
            if (self.directory[i] is old_bucket
                    and ((i >> local_depth) & 1)):
                self.directory[i] = new_bucket

        # Rehash old bucket items
        old_items = list(old_bucket.items.items())
        old_bucket.items.clear()

        for k, v in old_items:
            self.insert(k, v)

    # Double directory size
    def _double_directory(self):
        print("Doubling directory size.")
        self.directory += self.directory
        self.global_depth += 1

    # Search for a key
    def search(self, key):
        index = self._hash(key)
        value = self.directory[index].search(key)

        if value is not None:
            print(f"Found key {key} with value {value} "
                  f"in bucket {index}")
        else:
            print(f"Key {key} not found.")

        return value

    # Delete a key
    def delete(self, key):
        index = self._hash(key)
        bucket = self.directory[index]

        if key in bucket.items:
            bucket.delete(key)
            print(f"Key {key} deleted from bucket {index}")
        else:
            print(f"Key {key} not found for deletion.")

    # Display hash table
    def display(self):
        seen = set()

        print("\nDirectory:")

        for i, bucket in enumerate(self.directory):
            if id(bucket) not in seen:
                seen.add(id(bucket))

                print(f"Bucket {i} (depth = {bucket.depth}): "
                      f"{bucket.items}")


# Example Usage
ht = ExtendibleHashTable(bucket_size=2)

ht.insert(1, "One")
ht.insert(2, "Two")
ht.insert(3, "Three")
ht.insert(4, "Four")
ht.insert(5, "Five")

ht.display()

ht.search(3)
ht.delete(3)
ht.search(3)

ht.display()
