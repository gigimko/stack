class Stack():
    def __init__(self, size):
        self.size = size
        self.stack = []
    def push(self, val):
        if len(self.stack) > self.size:
            raise ValueError("Stack exceeded size")
        self.stack.append(val)
    def pop(self):
        if len(self.stack) < 0:
            raise IndexError("Stack cannot be negative")
        self.stack.pop(-1)
    def top(self):
        return self.stack[-1]

mystack = Stack(4)
mystack.push(3)
mystack.push(33)
mystack.push(32)
print(mystack.top())
mystack.pop()
print(mystack.top())