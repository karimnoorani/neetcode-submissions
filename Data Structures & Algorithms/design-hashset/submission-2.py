class ListNode:
    def __init__(self, key):
        self.key = key
        self.next = None

class MyHashSet:
    def __init__(self):
        self.hash = [ListNode(-1) for _ in range(10**4)]

    def add(self, key: int) -> None:
        lst = self.hash[key%(10**4)]

        while lst.next is not None:
            if lst.key == key:
                return
            lst = lst.next
        
        if lst.key != key:
            lst.next = ListNode(key)

    def remove(self, key: int) -> None:
        lst = self.hash[key%(10**4)]

        while lst.next is not None and lst.next.key != key:
            lst = lst.next
        
        if lst.next:
            lst.next = lst.next.next
        

    def contains(self, key: int) -> bool:
        lst = self.hash[key%(10**4)]

        while lst:
            if lst.key == key:
                return True
            
            lst = lst.next
        
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)