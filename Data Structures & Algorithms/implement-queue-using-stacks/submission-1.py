class MyQueue:

    def __init__(self):
        self.stack = []
        self.stackCopy = []

    def push(self, x: int) -> None:
        self.stackCopy = []

        while self.stack:
            self.stackCopy.append(self.stack.pop())

        self.stackCopy.append(x)

        self.stack = []
        while self.stackCopy:
            self.stack.append(self.stackCopy.pop())

    def pop(self) -> int:
        return self.stack.pop()

    def peek(self) -> int:
        return self.stack[-1]

    def empty(self) -> bool:
        return len(self.stack) == 0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()