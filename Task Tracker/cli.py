from datetime import datetime
from storage import load_task, save_task

task = load_task()
task_id = len(task) + 1


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def add_task():
    global task_id

    description = input("Enter Title: ")

    task[task_id] = {
        "id": task_id,
        "description": description,
        "status": "todo",
        "createdAt": now(),
        "updatedAt": now()
    }

    save_task(task)
    print(f"Task {task_id} added.")
    task_id += 1


def delete_task():
    try:
        tid = int(input("Enter task ID to delete: "))

        if tid in task:
            del task[tid]
            save_task(task)
            print("Task deleted.")
        else:
            print("Task not found")

    except:
        print("Invalid Input")


def mark_done():
    try:
        tid = int(input("Enter task ID to mark done: "))

        if tid in task:
            task[tid]["status"] = "done"
            task[tid]["updatedAt"] = now()

            save_task(task)
            print("Task marked done.")
        else:
            print("Task not found")

    except:
        print("Invalid Input")


def list_task():
    if not task:
        print("No Tasks Available.")
        return

    for tid, t in task.items():
        print(f"{tid} | {t['description']} | {t['status']}")


def menu():
    print("\n===================")
    print("1. Add Task")
    print("2. Delete Task")
    print("3. Mark Done Task")
    print("4. List All Task")


while True:
    menu()

    choice = input("Choose: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        delete_task()

    elif choice == "3":
        mark_done()

    elif choice == "4":
        list_task()