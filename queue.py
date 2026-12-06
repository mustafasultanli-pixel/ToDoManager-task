class Node:
    def __init__(self, task):
        self.task = task
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, task):
        current = self.front
        while current is not None:
            if current.task['id'] == task['id']:
                print('Task is already in the queue!')
                return
            current = current.next

        newNode = Node(task)
        if self.rear is None:
            self.front = newNode
        else:
            self.rear.next = newNode
        self.rear = newNode
        print('Task added to queue!')

    def dequeue(self):
        if self.front is None:
            print('Queue is empty!')
            return None

        task = self.front.task
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return task

    def remove(self, taskID):
        current = self.front
        previous = None
        while current is not None:
            if current.task['id'] == taskID:
                if previous is None:
                    self.front = current.next
                else:
                    previous.next = current.next
                if current == self.rear:
                    self.rear = previous
                return
            previous = current
            current = current.next

    def showQueue(self):
        if self.front is None:
            print('Queue is empty!')
            return

        current = self.front
        while current is not None:
            print(f"ID: {current.task['id']} | Name: {current.task['name']}")
            current = current.next
