"""Simple task manager application."""

import json
import os

DATA_FILE = "tasks.json"


def load_tasks():
    """Load tasks from JSON file."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(title, description=""):
    """Add a new task."""
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "done": False,
    }
    tasks.append(task)
    save_tasks(tasks)
    return task


def complete_task(task_id):
    """Mark a task as complete."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            return task
    return None


def delete_task(task_id):
    """Delete a task by ID."""
    tasks = load_tasks()
    tasks = [t for t in tasks if t["id"] != task_id]
    save_tasks(tasks)


def list_tasks():
    """List all tasks."""
    tasks = load_tasks()
    for task in tasks:
        status = "done" if task["done"] else "pending"
        print(f"[{task['id']}] ({status}) {task['title']}")
    return tasks


def main():
    """Entry point."""
    import sys

    if len(sys.argv) < 2:
        print("Usage: python app.py [add|list|complete|delete]")
        return

    command = sys.argv[1]

    if command == "add":
        title = sys.argv[2] if len(sys.argv) > 2 else "Untitled"
        desc = sys.argv[3] if len(sys.argv) > 3 else ""
        task = add_task(title, desc)
        print(f"Added task: {task['title']}")
    elif command == "list":
        list_tasks()
    elif command == "complete":
        task_id = int(sys.argv[2])
        result = complete_task(task_id)
        if result:
            print(f"Completed: {result['title']}")
        else:
            print("Task not found.")
    elif command == "delete":
        task_id = int(sys.argv[2])
        delete_task(task_id)
        print(f"Deleted task {task_id}")
    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
