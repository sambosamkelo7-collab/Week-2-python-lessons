# Simple To-Do List Program

tasks = []

def show_menu():
    print("\n===== TO-DO LIST MENU =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")
    print("===========================\n")

while True:
    show_menu()
    
    choice = input("Choose an option (1-4): ")

    # View tasks
    if choice == "1":
        if len(tasks) == 0:
            print("\nNo tasks found!")
        else:
            print("\nYour Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

    # Add a task
    elif choice == "2":
        new_task = input("Enter a new task: ")
        tasks.append(new_task)
        print(f"Task '{new_task}' added!")

    # Remove a task
    elif choice == "3":
        if len(tasks) == 0:
            print("\nNo tasks to remove!")
        else:
            print("\nWhich task do you want to remove?")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

            try:
                task_num = int(input("Enter task number: "))
                removed = tasks.pop(task_num - 1)
                print(f"Removed task: {removed}")
            except (ValueError, IndexError):
                print("Invalid selection!")

    # Exit
    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 4.")
