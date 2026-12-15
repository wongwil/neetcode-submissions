class Node:
    def __init__(self, key, value):
        self.value = value
        self.key = key
        self.next = None
        self.prev = None
        self.count = 1

class DoublyLinkedList:
    def __init__(self):
        self.left = Node(0,0)
        
        self.right = Node(0,0)

        self.left.next = self.right
        self.right.prev = self.left
        self.size = 0

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1

    def addRight(self, node):
        self.right.prev.next = node
        node.prev = self.right.prev

        self.right.prev = node
        
        node.next = self.right
        self.size += 1

    def popLeft(self):
        if self.size == 0:
            return

        toRemove = self.left.next
        self.remove(toRemove)
        return toRemove


class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.keyToNode = {}
        self.countToList = defaultdict(DoublyLinkedList)
        self.lfu = 0
        self.count = 0

    def get(self, key: int) -> int:
        if key not in self.keyToNode:
            return -1

        self.increaseCounter(key)

        return self.keyToNode[key].value
        
    def increaseCounter(self, key):
        node = self.keyToNode[key]
        self.countToList[node.count].remove(node)

        if self.lfu == node.count and self.countToList[node.count].size == 0:
            self.lfu += 1

        node.count += 1
        self.countToList[node.count].addRight(node)

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return
        # case 1: key exists already
        if key in self.keyToNode:
            self.increaseCounter(key)
            self.keyToNode[key].value = value
        else: 
            # case 2: key does not exist
            
            # case 2.1 list is full. remove lfu.
            if self.count == self.capacity:
                toRemove = self.countToList[self.lfu].popLeft()  
                self.keyToNode.pop(toRemove.key)
                self.count -= 1

            # create a new node
            node = Node(key, value)
            self.keyToNode[key] = node
            self.countToList[node.count].addRight(node)
            self.count += 1
            self.lfu = 1
        
            



        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)