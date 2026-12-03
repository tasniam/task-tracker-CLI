
import sys
import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"


# Get the current date and time
def get_time():
    return datetime.now().astimezone().isoformat(timespec="seconds")


# Load tasks from JSON file
def load_tasks():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            json.dump([], file)

    try:
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            raise ValueError("Invalid tasks file format.")

        return tasks

    except (json.JSONDecodeError, ValueError):
        print("Error: tasks.json contains invalid data.")
        sys.exit(1)


# Save tasks to JSON file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Find a task using its ID
def find_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task

    return None


# Add a new task
def add_task(tasks, description):
    if not description.strip():
        print("Error: Task description cannot be empty.")
        return

    if tasks:
        new_id = max(task["id"] for task in tasks) + 1
    else:
        new_id = 1

    current_time = get_time()

    task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": current_time,
        "updatedAt": current_time
    }

    tasks.append(task)
    save_tasks(tasks)

    print(f"Task added successfully (ID: {new_id})")


# Update an existing task
def update_task(tasks, task_id, new_description):
    task = find_task(tasks, task_id)

    if task is None:
        print("Error: Task not found.")
        return

    if not new_description.strip():
        print("Error: Description cannot be empty.")
        return

    task["description"] = new_description
    task["updatedAt"] = get_time()

    save_tasks(tasks)

    print("Task updated successfully.")


# Delete a task
def delete_task(tasks, task_id):
    task = find_task(tasks, task_id)

    if task is None:
        print("Error: Task not found.")
        return

    tasks.remove(task)
    save_tasks(tasks)

    print("Task deleted successfully.")


# Change task status
def mark_task(tasks, task_id, status):
    task = find_task(tasks, task_id)

    if task is None:
        print("Error: Task not found.")
        return

    task["status"] = status
    task["updatedAt"] = get_time()

    save_tasks(tasks)

    print(f"Task marked as {status}.")


# Display tasks
def list_tasks(tasks, status=None):
    filtered_tasks = tasks

    if status is not None:
        filtered_tasks = [
            task for task in tasks
            if task["status"] == status
        ]

    if not filtered_tasks:
        print("No tasks found.")
        return

    for task in filtered_tasks:
        print("--------------------------------")
        print(f"ID: {task['id']}")
        print(f"Description: {task['description']}")
        print(f"Status: {task['status']}")
        print(f"Created: {task['createdAt']}")
        print(f"Updated: {task['updatedAt']}")

    print("--------------------------------")


# Main program
def main():
    args = sys.argv[1:]

    if not args:
        print("Usage: python task_cli.py <command> [arguments]")
        return

    command = args[0]
    tasks = load_tasks()

    if command == "add":
        if len(args) < 2:
            print("Usage: add <description>")
        else:
            add_task(tasks, " ".join(args[1:]))

    elif command == "update":
        if len(args) < 3:
            print("Usage: update <id> <description>")
        else:
            try:
                task_id = int(args[1])
                update_task(tasks, task_id, " ".join(args[2:]))
            except ValueError:
                print("Error: ID must be a number.")

    elif command == "delete":
        if len(args) != 2:
            print("Usage: delete <id>")
        else:
            try:
                delete_task(tasks, int(args[1]))
            except ValueError:
                print("Error: ID must be a number.")

    elif command == "mark-in-progress":
        if len(args) != 2:
            print("Usage: mark-in-progress <id>")
        else:
            try:
                mark_task(tasks, int(args[1]), "in-progress")
            except ValueError:
                print("Error: ID must be a number.")

    elif command == "mark-done":
        if len(args) != 2:
            print("Usage: mark-done <id>")
        else:
            try:
                mark_task(tasks, int(args[1]), "done")
            except ValueError:
                print("Error: ID must be a number.")

    elif command == "list":
        if len(args) == 1:
            list_tasks(tasks)

        elif len(args) == 2:
            status = args[1]

            if status in ["done", "todo", "in-progress"]:
                list_tasks(tasks, status)
            else:
                print("Error: Invalid status.")

        else:
            print("Usage: list [done|todo|in-progress]")

    else:
        print("Error: Unknown command.")


if __name__ == "__main__":
    main()
