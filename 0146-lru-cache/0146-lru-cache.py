
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity):
        self.capacity = capacity
        self.map = {}

        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)

        self.head.next = self.tail
        self.tail.prev = self.head

    # Remove a node from its current position
    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    # Insert a node immediately after head
    def insert(self, node):
        node.next = self.head.next
        node.prev = self.head

        self.head.next.prev = node
        self.head.next = node

    def get(self, key):

        if key not in self.map:
            return -1

        node = self.map[key]

        self.remove(node)
        self.insert(node)

        return node.value

    def put(self, key, value):

        if key in self.map:
            node = self.map[key]

            self.remove(node)
            node.value = value
            self.insert(node)

        else:

            if len(self.map) == self.capacity:
                lru = self.tail.prev

                self.remove(lru)
                del self.map[lru.key]

            newnode = Node(key, value)

            self.insert(newnode)
            self.map[key] = newnode
