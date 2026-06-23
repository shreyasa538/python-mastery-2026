Tasks = []

def Add_Task():
    task = input("Enter Task to Add: ")
    Tasks.append(task)
    print("Task added successfully!")

def View_Tasks():
    if len(Tasks) == 0:
        print("No tasks available!")
    else:
        for i, task in enumerate(Tasks, start=1):
            print(f"{i}. {task}")

def Mark_Task():
    View_Tasks()

    task_no = int(input("Enter task number to mark: "))
    index = task_no - 1

    if 0 <= index < len(Tasks):
        Tasks[index] = Tasks[index] + " [✓] "
        print("Task marked successfully!")
    else:
        print("Invalid task number!")

def Save_Tasks():
    with open("tasks.txt", "w", encoding="utf-8") as file:
        for task in Tasks:
            file.write(task + "\n")

    print("Tasks saved to tasks.txt")

while True:
    print("\n===== TODO APP =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Complete")
    print("4. Save")
    print("5. Exit")

    option = int(input("Choose: "))

    if option == 1:
        Add_Task()

    elif option == 2:
        View_Tasks()

    elif option == 3:
        Mark_Task()

    elif option == 4:
        Save_Tasks()

    elif option == 5:
        print("Exiting Todo App...")
        break

    else:
        print("Invalid choice!")