from menu import showMenu
from tasks import tasks, addTask, updateTask, removeTask, showTasks, findTask
from stack import push, undo, stack
from queue import Queue
from linkedList import DoublyLinkedList


def main():
    taskQueue = Queue()
    history = DoublyLinkedList()

    while True:
        showMenu()
        choice = input('Choose an option: ')

        try:
            if choice == '1':
                name = input('Task name: ')
                addTask(name)
                push(tasks[-1])

            elif choice == '2':
                taskID = int(input('Task ID: '))
                name = input('New task name: ')
                updateTask(taskID, name)

            elif choice == '3':
                taskID = int(input('Task ID: '))
                removeTask(taskID)
                taskQueue.remove(taskID)

            elif choice == '4':
                showTasks()

            elif choice == '5':
                taskID = int(input('Task ID: '))
                task = findTask(taskID)
                if task is None:
                    print('Task not found!')
                elif task['status'] == 'Completed':
                    print('Task is already completed!')
                else:
                    taskQueue.enqueue(task)

            elif choice == '6':
                task = taskQueue.dequeue()
                if task is not None:
                    task['status'] = 'Completed'
                    history.append(task)
                    print('Task completed!')

            elif choice == '7':
                if stack:
                    taskQueue.remove(stack[-1]['id'])
                undo(tasks)

            elif choice == '8':
                order = input('Newest first? (y/n): ')
                history.showHistory(order.lower() == 'y')

            elif choice == '9':
                taskQueue.showQueue()

            elif choice == '0':
                break

            else:
                print('Invalid option!')

        except ValueError:
            print('Please enter a valid task ID!')


if __name__ == '__main__':
    main()
