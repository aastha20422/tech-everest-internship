# 📝 Simple To-Do Manager

# Load tasks from file
def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        return []  # If file not found, start with empty list

# Save tasks to file
def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

# Display all tasks
def show_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            print(str(i) + ". " + task)
    print()


tasks = load_tasks()  # Load existing tasks

# Main program loop
while True:
    print("1. Add Task")
    print("2. Remove Task")
    print("3. Update Task")
    print("4. View Tasks")
    print("5. Save & Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter new task: ")
        tasks.append(task)
        print("Task added!\n")

    elif choice == "2":
        show_tasks(tasks)
        num = int(input("Enter task number to remove: ")) - 1
        if 0 <= num < len(tasks):
            tasks.pop(num)
            print("Task removed!\n")
        else:
            print("Invalid task number!\n")

    elif choice == "3":
        show_tasks(tasks)
        num = int(input("Enter task number to update: ")) - 1
        if 0 <= num < len(tasks):
            new_task = input("Enter updated task: ")
            tasks[num] = new_task
            print("Task updated!\n")
        else:
            print("Invalid task number!\n")

    elif choice == "4":
        show_tasks(tasks)

    elif choice == "5":
        save_tasks(tasks)
        print("Tasks saved. Goodbye!")
        break

    else:
        print("Invalid choice!\n")
