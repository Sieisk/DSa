# Experiment 9: Dynamic Array

class DynamicArray:
    def __init__(self):
        self.size = 0
        self.capacity = 1
        self.arr = [None] * self.capacity

    def append(self, value):
        if self.size == self.capacity:
            self.resize()

        self.arr[self.size] = value
        self.size += 1
        print("Size:", self.size, "Capacity:", self.capacity)

    def resize(self):
        self.capacity *= 2
        new_arr = [None] * self.capacity
        for i in range(self.size):
            new_arr[i] = self.arr[i]
        self.arr = new_arr

    def pop(self):
        if self.size == 0:
            return "Empty"
        self.size -= 1
        return self.arr[self.size]


da = DynamicArray()
for i in range(5):
    da.append(i)

print("Pop:", da.pop())