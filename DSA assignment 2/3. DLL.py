class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DLL:
    def __init__(self):
        self.head = None

    def insert_begin(self, data):
        new = DNode(data)
        if self.head:
            self.head.prev = new
            new.next = self.head
        self.head = new

#  Key Points
# Each node → data + prev + next
# Easier deletion than SLL
# Bidirectional traversal