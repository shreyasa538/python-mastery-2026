# Project 2: Simple Todo CLI (Functions + Lists)
# Add task
# View tasks
# Mark complete
# Save to tasks.txt using file handling


Tasks = []

def Add_Tasks(task):
    task = input("Enter Task to Add  "+ [ ])
    Tasks.append(task)
    print("Task added successfully!")

def View_task():
    for task in Tasks:
        print(Tasks)

    
print("===== TODO APP =====\n1. Add Task\n2. View Tasks\n3. Mark Complete\n4. Save\n5. Exit")

option = int(input("choose : "))

if option == 1:
    Add_Tasks()
elif option == 2:
    View_task()