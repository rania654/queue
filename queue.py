class queue:
    def __init__(self):
        self.max_size = 4
        self.items = []

    def enqueue(self,item):
        if len(self.items) == self.max_size:
            return print("Queue is full!! Can't add more!")
        else:
            self.items.append(item)
            print(f"This item got added: {item}")
    
    def dequeue(self):
        if len(self.items) == 0:
            return print("Queue is empty!! There's nothing to remove!")
        else:
            self.removed = self.items.pop(0)
        print(f"This item got removed: {self.removed}")
    
    def peek(self):
        self.look = self.items[0]
        return print(f"This is the first item in the queue: {self.look}")
    
    def size(self):
        print(f"The size of this queue right now is: {len(self.items)}")
    
q = queue()
q.dequeue()
q.enqueue("Asta")
q.enqueue("Yuno")
q.enqueue("Noelle")
q.size()
q.enqueue("Nacht")
q.dequeue()
q.enqueue("Liebe")
q.enqueue("Zora")
q.peek()
q.size()
    
