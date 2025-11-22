#!/usr/bin/env python3
"""
todo.py - Console To-Do List
Features:
 - Add task
 - List tasks
 - Mark task as done
 - Delete task
 - Save / Load tasks (JSON file)
 - Simple CLI menu
"""

import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)

def add_task(tasks, title, due=None):
    task = {
        "id": int(datetime.utcnow().timestamp() * 1000),
        "title": title,
        "created": datetime.utcnow().isoformat() + "Z",
        "due": due,
        "done": False
    }
    tasks.append(task)
    return task

def list_tasks(tasks, show_all=False):
    if not tasks:
        print("No tasks yet.")
        return
    for i, t in enumerate(tasks, 1):
        status = "✓" if t.get("done") else " "
        due = f" (due: {t['due']})" if t.get("due") else ""
        print(f"{i}. [{status}] {t['title']}{due}")

def mark_done(tasks, index):
    try:
        tasks[index]["done"] = True
        return True
    except IndexError:
        return False

def delete_task(tasks, index):
    try:
        tasks.pop(index)
        return True
    except IndexError:
        return False

def input_index(prompt, tasks):
    try:
        idx = int(input(prompt).strip()) - 1
        if 0 <= idx < len(tasks):
            return idx
    except Exception:
        pass
    return None

def main():
    tasks = load_tasks()
    while True:
        print("\nTo-Do List")
        print("1) List tasks")
        print("2) Add task")
        print("3) Mark task as done")
        print("4) Delete task")
        print("5) Save & Exit")
        print("6) Exit without saving")
        choice = input("Choose an option (1-6): ").strip()
        if choice == "1":
            list_tasks(tasks)
        elif choice == "2":
            title = input("Task title: ").strip()
            if not title:
                print("Task title cannot be empty.")
                continue
            due = input("Due date (optional, e.g. 2025-12-31): ").strip() or None
            add_task(tasks, title, due)
            print("Task added.")
        elif choice == "3":
            list_tasks(tasks)
            idx = input_index("Enter task number to mark done: ", tasks)
            if idx is None:
                print("Invalid index.")
            elif mark_done(tasks, idx):
                print("Task marked done.")
            else:
                print("Could not mark task.")
        elif choice == "4":
            list_tasks(tasks)
            idx = input_index("Enter task number to delete: ", tasks)
            if idx is None:
                print("Invalid index.")
            elif delete_task(tasks, idx):
                print("Task deleted.")
            else:
                print("Could not delete task.")
        elif choice == "5":
            save_tasks(tasks)
            print(f"Saved to {DATA_FILE}. Exiting.")
            break
        elif choice == "6":
            print("Exiting without saving.")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
