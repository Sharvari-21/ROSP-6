import json
import os

class ToDoList:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                return json.load(f)
        return []
    

    def save_tasks(self):
        with open(self.filename, "w") as f:
            json.dump(self.tasks, f, indent=4)

    def add_task(self, task):
        self.tasks.append({"task": task, "completed": False})
        self.save_tasks()
        print(f"✅ Task added: {task}")

    def view_tasks(self):
        if not self.tasks:
            print("📭 No tasks available.")
        else:
            for i, task in enumerate(self.tasks, 1):
                status = "✔" if task["completed"] else "❌"
                print(f"{i}. {task['task']} [{status}]")

    def complete_task(self, task_no):
        if 0 < task_no <= len(self.tasks):
            self.tasks[task_no-1]["completed"] = True
            self.save_tasks()
            print(f"✅ Task {task_no} marked as completed.")
        else:
            print("⚠ Invalid task number.")

    def delete_task(self, task_no):
        if 0 < task_no <= len(self.tasks):
            removed = self.tasks.pop(task_no-1)
            self.save_tasks()
            print(f"🗑 Task deleted: {removed['task']}")
        else:
            print("⚠ Invalid task number.")

def menu():
    todo = ToDoList()
    while True:
        print("\n===== To-Do List Menu =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            task = input("Enter task: ")
            todo.add_task(task)
        elif choice == "2":
            todo.view_tasks()
        elif choice == "3":
            todo.view_tasks()
            num = int(input("Enter task number to complete: "))
            todo.complete_task(num)
        elif choice == "4":
            todo.view_tasks()
            num = int(input("Enter task number to delete: "))
            todo.delete_task(num)
        elif choice == "5":
            print("👋 Exiting To-Do List. Goodbye!")
            break
        else:
            print("⚠ Invalid choice! Try again.")

if __name__ == "__main__":
    menu()
