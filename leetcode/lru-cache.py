class Dll_Node:
    
    def __init__(self, key, value, prev=None, nxt=None):
        self.key = key
        self.value = value
        self.prev = prev
        self.nxt = nxt

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hashmap = {}

        self.leastNode = Dll_Node(0, 0)
        self.mostNode = Dll_Node(0, 0)

        self.leastNode.nxt = self.mostNode
        self.mostNode.prev = self.leastNode
        

    def get(self, key: int) -> int:
        # print(self.hashmap)

        if key not in self.hashmap:
            # print("helo")
            return -1
        
        value = self.hashmap[key].value
        self.remove(key)
        self.insert(key, value)

        return value

    def put(self, key: int, value: int) -> None:
        if key in self.hashmap:
            self.remove(key)          

        self.insert(key, value)
        
        if len(self.hashmap) > self.capacity:
            last_node = self.leastNode.nxt.key
            self.remove(last_node)

    def insert(self, key, value):
        node = Dll_Node(key, value)
        prevNode = self.mostNode.prev

        prevNode.nxt, node.prev = node, prevNode
        self.mostNode.prev, node.nxt = node, self.mostNode

        self.hashmap[key] = node

    def remove(self, key):
        dead_node = self.hashmap[key]

        dead_node.prev.nxt = dead_node.nxt
        dead_node.nxt.prev = dead_node.prev

        del self.hashmap[key]


        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)