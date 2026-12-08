
# Assignment 5: Hash Table Using Chaining

class HashTable:

    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    # Hash Function (Division Method)
    def hash_function(self, key):
        return key % self.size

    # Insert a key-value pair
    def insert(self, key, value):
        index = self.hash_function(key)

        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value
                print(f"Updated key {key} with value {value}")
                return

        self.table[index].append([key, value])
        print(f"Inserted key {key} with value {value}")

    # Search for a key
    def search(self, key):
        index = self.hash_function(key)

        for pair in self.table[index]:
            if pair[0] == key:
                return pair[1]

        return None

    # Delete a key
    def delete(self, key):
        index = self.hash_function(key)

        for i, pair in enumerate(self.table[index]):
            if pair[0] == key:
                del self.table[index][i]
                print(f"Deleted key {key}")
                return

        print(f"Key {key} not found for deletion.")

    # Display hash table
    def display(self):
        print("\nHash Table:")

        for i, bucket in enumerate(self.table):
            print(f"Index {i}: {bucket}")


# Example Usage
ht = HashTable()

ht.insert(15, "apple")
ht.insert(25, "banana")
ht.insert(35, "cherry")

print("Search 25:", ht.search(25))

ht.delete(25)

print("Search 25 after deletion:", ht.search(25))

ht.display()
