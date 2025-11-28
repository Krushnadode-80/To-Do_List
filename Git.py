# Simple To-Do List Application

tasks = []  # store all tasks in a list


def show_menu():
    print("\nTO-DO LIST APP")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Clear All Tasks")
    print("5. Exit")
    print("==\n")


def add_task():
    task = input("Enter task: ")
    if task.strip():
        tasks.append(task)
        print("Task added!")
    else:
        print("Task cannot be empty.")


def view_tasks():
    if not tasks:
        print("No tasks found.")
        return

    print("\nYour Tasks:")
    for idx, task in enumerate(tasks, start=1):
        print(f"{idx}. {task}")


def remove_task():
    if not tasks:
        print("No tasks to remove.")
        return

    view_tasks()
    try:
        num = int(input("Enter task number to remove: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"Removed: {removed}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def clear_tasks():
    tasks.clear()
    print("All tasks cleared!")


def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            clear_tasks()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
