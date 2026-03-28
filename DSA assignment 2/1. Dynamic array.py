# 1. Dynamic Array (Append + Resize + Pop)
# Concept
# Dynamic array automatically resizes when full
# Uses doubling strategy → amortized O(1)
# 🔹 Python Code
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

    def resize(self):
        self.capacity *= 2
        new_arr = [None] * self.capacity
        for i in range(self.size):
            new_arr[i] = self.arr[i]
        self.arr = new_arr

    def pop(self):
        if self.size == 0:
            return "Underflow"
        val = self.arr[self.size - 1]
        self.size -= 1
        return val
#Complexity
# Append → Amortized O(1)
# Resize → O(n) (rare)
# Pop → O(1)