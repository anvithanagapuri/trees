class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size # the None value is saved with a len of size
        self.front = self.rear = -1 # front and rear values are initialized to -1

    def enqueue(self, data):
        if (self.rear + 1) % self.size == self.front: # check whether the queue is full
            print("Queue is Full")
        elif self.front == -1: # if queue is empty
            self.front = self.rear = 0 # update the rear and front values
            self.queue[self.rear] = data # insert the values in the queue
        else:
            self.rear = (self.rear + 1) % self.size # update the rear
            self.queue[self.rear] = data # insert the values in queue

    def dequeue(self):
        if self.front == -1:
            print("Queue is Empty")
        elif self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

    def display(self):
        if self.front == -1:
            print("Queue is Empty")
            return
        i = self.front
        while True:
            print(self.queue[i], end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.size
        print()
cq = CircularQueue(5)
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.display()
cq.dequeue()
cq.display()
