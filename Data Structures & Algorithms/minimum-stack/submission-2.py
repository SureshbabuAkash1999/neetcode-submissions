class MinStack:

    def __init__(self):
        self.stack = []
        self.min = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.min and self.min[-1]>=val:
            self.min.append(val)
        elif not self.min:
            self.min.append(val)
    def pop(self) -> None:
        if self.stack:
            a = self.stack.pop()
        if self.min and self.min[-1] == a:
            self.min.pop()
    def top(self) -> int:
        if self.stack:
            return self.stack[-1]
        else:
            return 0
    def getMin(self) -> int:
        if self.min:
            return self.min[-1]
        else:
            return 0
        
