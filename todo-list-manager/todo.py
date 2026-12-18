# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
# To-Do List Manager - add, view, complete and delete tasks (saved in a file)

import json
import os

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def show_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    for i, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{i}. [{mark}] {task['title']}  ({task['priority']} priority)")


def main():
    tasks = load_tasks()
    while True:
        print("\n--- To-Do List Manager ---")
        print("1. Add task")
        print("2. View tasks")
        print("3. Mark task done")
        print("4. Delete task")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            priority = input("Priority (high/medium/low): ").strip().lower() or "medium"
            if title:
                tasks.append({"title": title, "priority": priority, "done": False})
                save_tasks(tasks)
                print("Task added.")
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            show_tasks(tasks)
            try:
                number = int(input("Task number to mark done: "))
                tasks[number - 1]["done"] = True
                save_tasks(tasks)
                print("Task marked done.")
            except (ValueError, IndexError):
                print("Invalid task number.")
        elif choice == "4":
            show_tasks(tasks)
            try:
                number = int(input("Task number to delete: "))
                removed = tasks.pop(number - 1)
                save_tasks(tasks)
                print(f"Deleted: {removed['title']}")
            except (ValueError, IndexError):
                print("Invalid task number.")
        elif choice == "5":
            print("Allah Hafiz!")
            break
        else:
            print("Please choose 1 to 5.")


if __name__ == "__main__":
    main()
