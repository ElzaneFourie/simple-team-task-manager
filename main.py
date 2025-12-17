from abc import ABC, abstractmethod

# Observer Pattern
class Observer(ABC):
    @abstractmethod
    def update(self, task_type, new_status):
        pass

class User(Observer):
    def __init__(self, name):
        self.name = name

    #Notifies user when a task's status is updated
    def update(self, task_type, new_status):
        print(f"{self.name} has been notified: Task '{task_type}' status changed to '{new_status}'")

    #Notifies user when they are assigned a task
    def assignment_notification(self, task_type):
        print(f"{self.name} has been notified: Assigned to task '{task_type}'")

# Task Class
class Task:
    def __init__(self, task_type, user=None):
        #Initializes a task
        self.task_type = task_type
        self.status = "Not Started"
        self.observers = []
        self.user = user

    def attach(self, observer):
        #Attaches the user to the task
        self.observers.append(observer)
        self.user = observer
        observer.assignment_notification(self.task_type)

    def notify(self):
        #Notify users of the task's current status
        for observer in self.observers:
            observer.update(self.task_type, self.status)

    def change_status(self, new_status):
        #Change the task's status and calls notify
        self.status = new_status
        self.notify()

# Factory Method
class TaskFactory:
    @staticmethod
    #Creates a new task
    def create_task(task_type):
        return Task(task_type)

# Singleton Task Manager
class TaskManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(TaskManager, cls).__new__(cls)
            cls._instance.tasks = []
        return cls._instance

    def add_task(self, task, user):
        task.attach(user)
        self.tasks.append(task)

if __name__ == "__main__":
    manager = TaskManager()
    users = {}

    #Creates a console based menu to use the task manager
    while True:
        print("\n=== Task Manager === \n1. Add User \n2. Create Task \n3. Change Status \n4. View Tasks \n5. View Users \n6. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            name = input("Enter user name: ")
            users[name] = User(name)
            print(f"User '{name}' added.")

        elif choice == "2":
            task_type = input("Enter task type: ")
            user_name = input("Assign to user: ")
            if user_name in users:
                task = TaskFactory.create_task(task_type)
                manager.add_task(task, users[user_name])
            else:
                print("User not found.")

        elif choice == "3":
            task_type = input("Enter task type: ")
            new_status = input("Enter new status: ")
            for task in manager.tasks:
                if task.task_type == task_type:
                    task.change_status(new_status)
                    break
            else:
                print("Task not found.")

        elif choice == "4":
            for task in manager.tasks:
                if task.user:
                    assigned_user = task.user.name
                else:
                    assigned_user = "Unassigned"
                print(f"{task.task_type} ({assigned_user}) - Status: {task.status}")

        elif choice == "5":
            if users:
                print("Users:")
                for name in users:
                    print(f"- {name}")
            else:
                print("No users added yet.")

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid option. Try again.")
