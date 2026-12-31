class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None

class MyHashMap:
    def __init__(self):
        self.size = 10000
        self.hash = [ListNode(-1, -1) for _ in range(self.size)]

    def put(self, key: int, value: int) -> None:
        lst = self.hash[key%self.size]
        
        while lst.next:
            if lst.key == key:
                lst.val = value
                return
            
            lst = lst.next
        
        if lst.key == key:
            lst.val = value
        else:
            lst.next = ListNode(key, value)

    def get(self, key: int) -> int:
        lst = self.hash[key%self.size]

        while lst:
            if lst.key == key:
                return lst.val
            
            lst = lst.next
        
        return -1

    def remove(self, key: int) -> None:
        lst = self.hash[key%self.size]

        while lst.next:
            if lst.next.key == key:
                lst.next = lst.next.next
                return
            
            lst = lst.next


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)