tasks = []

def load_tasks():
    try:
        with open("task.txt" , "r") as file : 
            for line in file:
                title , status = line.strip().split("|")
                tasks.append({
                    "title" : title,
                    "completed" : status == "True"
                })
    except FileNotFoundError:
        pass

def save_tasks():
    with open("tasks.txt" , "w") as file:
        for task in tasks:
            file.writes(f"{task['title']} | {task['completed']}\n")

def add_task():

    title = input("Enter task: ")
    task = {
        "title" : title,
        "completed" : False
    }

    tasks.append(task)
    print("Task Added!")
    

def view_tasks():

    if not tasks:
        print("No tasks available")
        return 
    
    for i, task in enumerate(tasks):
        status = "✅" if task["completed"] else "❌"
        print(f"{i+1}. {task['title']} [{status}]")
    

def mark_complete():

    view_tasks()

    try:
        indexes = input("Enter task numbers (space-separated) : ").split()

        for i in indexes:

            index = int(i) -1
            if 0 <= index < len(tasks):
                tasks[index]["completed"] = True
            else:

                print(f"❌ Task {i} not found")

        print("Selected tasks marked complete!")
    except:
        print("Invalid output")

    

def delete_task():
    view_tasks()

    try:
        index = int(input("Enter task number to delete: ")) -1
        tasks.pop(index)
        print("Task deleted!")
    except:
        print("Invalid input")


def menu():
    load_tasks()
    while True:

        print("\n1. Add task")
        print("\n2. view task")
        print("\n3. Mark task")
        print("\n4. Delete task")
        print("\n5.Exit")

        choice = input("\nEnter Choice : ")


        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_complete()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            save_tasks()
            print("Goodbye")
            break
        else:
            print("Invalid Choice")
             

menu()