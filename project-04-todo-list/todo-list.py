import json
import os

FILENAME = "tasks.json"

def load_tasks(filename):
    if not os.path.exists(filename):
        return []
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

def save_tasks(tasks, filename):
    with open(filename, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks, title):
    tasks.append({"title": title, "done": False})

def complete_task(tasks, number):
    if 1 <= number <= len(tasks):
        tasks[number - 1]["done"] = True
        return True
    return False

def delete_task(tasks, number):
    if 1 <= number <= len(tasks):
        tasks.pop(number - 1)
        return True
    return False

def show_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks yet.")
        return
    for i in range(len(tasks)):
        if tasks[i]["done"]:
            mark = "[x]"
        else:
            mark = "[ ]"
        print(str(i + 1) + ". " + mark + " " + tasks[i]["title"])

def get_task_number():
    text = input("Task number: ")
    if text.isdigit():
        return int(text)
    return 0

def main():
    tasks = load_tasks(FILENAME)

    while True:
        print("")
        print("1. Show tasks")
        print("2. Add a task")
        print("3. Mark a task as done")
        print("4. Delete a task")
        print("5. Quit")
        choice = input("Choose 1 to 5: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            title = input("Task: ").strip()
            if title == "":
                print("A task cannot be empty.")
            else:
                add_task(tasks, title)
                save_tasks(tasks, FILENAME)
                print("Task added.")
        elif choice == "3":
            show_tasks(tasks)
            if complete_task(tasks, get_task_number()):
                save_tasks(tasks, FILENAME)
                print("Task marked as done.")
            else:
                print("That task number does not exist.")
        elif choice == "4":
            show_tasks(tasks)
            if delete_task(tasks, get_task_number()):
                save_tasks(tasks, FILENAME)
                print("Task deleted.")
            else:
                print("That task number does not exist.")
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()