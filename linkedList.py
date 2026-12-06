class Node:
    def __init__(self, task):
        self.task = task.copy()
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, task):
        newNode = Node(task)
        if self.head is None:
            self.head = newNode
        else:
            self.tail.next = newNode
            newNode.prev = self.tail
        self.tail = newNode

    def showHistory(self, reverse=False):
        if self.head is None:
            print('Task history is empty!')
            return

        if reverse:
            current = self.tail
        else:
            current = self.head

        while current is not None:
            print(f"ID: {current.task['id']} | Name: {current.task['name']} | Status: {current.task['status']}")
            if reverse:
                current = current.prev
            else:
                current = current.next
