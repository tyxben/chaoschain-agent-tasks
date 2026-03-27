import threading

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def insert_at_head(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node
    
    def remove_node(self, node):
        prev = node.prev
        next_node = node.next
        prev.next = next_node
        next_node.prev = prev

    def move_to_head(self, node):
        self.remove_node(node)
        self.insert_at_head(node)
    
    def pop_tail(self):
        res = self.tail.prev
        self.remove_node(res)
        return res

class LRUCache:
    def __init__(self, max_capacity=128):
        self.capacity = max_capacity
        self.cache = {}
        self.linked_list = DoublyLinkedList()
        self.lock = threading.Lock()

    def get(self, key: str):
        with self.lock:
            node = self.cache.get(key, None)
            if not node:
                return None
            self.linked_list.move_to_head(node)
            return node.value

    def put(self, key: str, value: any):
        with self.lock:
            node = self.cache.get(key)

            if node:
                node.value = value
                self.linked_list.move_to_head(node)
            else:
                new_node = Node(key, value)
                self.cache[key] = new_node
                self.linked_list.insert_at_head(new_node)

                if len(self.cache) > self.capacity:
                    tail = self.linked_list.pop_tail()
                    del self.cache[tail.key]
                    
    def __iter__(self):
        current = self.linked_list.head.next
        while current != self.linked_list.tail:
            yield (current.key, current.value)
            current = current.next