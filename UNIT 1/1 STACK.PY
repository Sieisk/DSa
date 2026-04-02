# Experiment 1: Stack ADT

class Stack:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        if self.is_empty():
            return "Underflow"
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return "Empty"
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


# Demo
s = Stack()
s.push(10)
s.push(20)
print("Top:", s.peek())
print("Popped:", s.pop())
print("Stack size:", s.size())