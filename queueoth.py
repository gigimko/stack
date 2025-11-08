class Queue():
    def __init__(self, size):
        self.size = size
        self.queue = []
    def __str__(self):
        return str(self.queue);
    def enqueue(self, val):
        if len(self.queue) > self.size:
            raise ValueError("Queue exceeded size")
        self.queue.append(val)
    def dequeue(self):
        if len(self.queue) < 0:
            raise IndexError("Queue cannot be negative")
        self.queue.pop(0)
    def front(self):
        return self.queue[0]
    def rear(self):
        return self.queue[-1]
    def getQueue(self):
        return self.queue


thing = Queue(30)
print(thing)
thing.enqueue(328)
thing.enqueue(3328)
thing.enqueue(3258)
print(thing.front())
print(thing.rear())
thing.dequeue()
print(thing.front())
print(thing.rear())
print(thing)