class MinStack:

    def __init__(self):
        self.items = []
        self.min_val = float("inf")
        self.minimum = []

    def push(self, val: int) -> None:
        self.items.append(val)
        if val <= self.min_val:
            self.min_val = val
            self.minimum.append(val)

    def pop(self) -> None:
        p = self.items.pop()
        if p == self.min_val:
            mini = self.minimum.pop()
            if self.minimum:
                self.min_val = self.minimum[-1]
            else:
                self.min_val = float("inf")

    def top(self) -> int:
        return self.items[-1]

    def getMin(self) -> int:
        return self.min_val
