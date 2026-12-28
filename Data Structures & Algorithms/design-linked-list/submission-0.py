class ListNode:
    def __init__(self, val = 0, next = None, prev = None):
        self.val = val
        self.next = next
        self.prev = prev

class MyLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def get(self, index: int) -> int:
        count = 0
        node = self.head
        if index < 0 or index >= self.size:
            return -1
        while count < self.size:
            if count == index:
                value = node.val
                return value
            node = node.next
            count += 1

    def addAtHead(self, val: int) -> None:
        curNode = self.head
        newNode = ListNode(val)
        if self.size >= 1:
            self.head = newNode
            newNode.next = curNode
            curNode.prev = newNode
        else:
            self.head = newNode
            self.tail = newNode
            
        self.size += 1

    def addAtTail(self, val: int) -> None:
        newNode = ListNode(val)
        if self.size == 0:
            self.head = newNode
            self.tail = newNode
        else:
            curNode = self.tail
            curNode.next = newNode
            newNode.prev = curNode
            self.tail = newNode
        self.size += 1
        
    def addAtIndex(self, index: int, val: int) -> None:
        count = 0
        curNode = self.head

        if index > self.size:
            return

        if index == 0:
            self.addAtHead(val)
            return

        if index == self.size:
            self.addAtTail(val)
            return

        while count < self.size:
            if count == index:
                newNode = ListNode(val)
                newNode.next = curNode
                prevNode = curNode.prev
                curNode.prev = newNode
                prevNode.next = newNode
                newNode.prev = prevNode
                self.size += 1
                return
            curNode = curNode.next
            count += 1 

    def deleteAtIndex(self, index: int) -> None:
        curNode = self.head
        count = 0
        if index >= self.size:
            return
        
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size -= 1
            return
            
        while count < self.size:
            if count == index:
                prevNode = curNode.prev
                nextNode = curNode.next
                if prevNode is None:
                    nextNode.prev = None
                    self.head = nextNode
                    self.size -= 1
                    return
                elif nextNode is None:
                    prevNode.next = None
                    self.tail = prevNode
                    self.size -= 1
                    return
                else:
                    prevNode.next = nextNode
                    nextNode.prev = prevNode
                    self.size -= 1
                    return
            
            curNode = curNode.next
            count += 1
        
# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)