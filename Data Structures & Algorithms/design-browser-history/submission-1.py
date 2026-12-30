class ListNode:
    def __init__(self, val = 0, next = None, prev = None):
        self.val = val
        self.next = next
        self.prev = prev

class BrowserHistory:

    def __init__(self, homepage: str):
        self.current = ListNode(homepage)

    def visit(self, url: str) -> None:
        visitURL = ListNode(url)
        self.current.next = visitURL
        visitURL.prev = self.current
        
        self.current = visitURL
        

    def back(self, steps: int) -> str:
        count = 0
        
        while count < steps and self.current.prev != None:
            self.current = self.current.prev
            count += 1

        return self.current.val

    def forward(self, steps: int) -> str:
        count = 0
        
        while count < steps and self.current.next != None:
            self.current = self.current.next
            count += 1

        return self.current.val

# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)