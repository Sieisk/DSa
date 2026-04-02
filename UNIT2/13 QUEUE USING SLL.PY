# Experiment 13: Queue

class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, x):
        self.queue.append(x)

    def dequeue(self):
        if not self.queue:
            return "Empty"
        return self.queue.pop(0)

    def front(self):
        if not self.queue:
            return "Empty"
        return self.queue[0]


q = Queue()
q.enqueue(10)
q.enqueue(20)
print("Front:", q.front())
print("Removed:", q.dequeue())
print("Queue:", q.queue)