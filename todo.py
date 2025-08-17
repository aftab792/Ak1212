# A simple command-line to-do list application.

import re

tasks = []

def add_task(task_name):
    """Adds a task to the to-do list."""
    tasks.append({"name": task_name, "completed": False})
    print(f"Task '{task_name}' added.")

def list_tasks():
    """Lists all tasks in the to-do list."""
    if not tasks:
        print("No tasks in the to-do list.")
        return
    print("\n--- To-Do List ---")
    for i, task in enumerate(tasks):
        status = "✓" if task["completed"] else "✗"
        print(f"{i + 1}. [{status}] {task['name']}")
    print("--------------------")

def mark_complete(task_number_str):
    """Marks a task as complete."""
    try:
        task_number = int(task_number_str)
        if 1 <= task_number <= len(tasks):
            if tasks[task_number - 1]["completed"]:
                print(f"Task {task_number} is already marked as complete.")
            else:
                tasks[task_number - 1]["completed"] = True
                print(f"Task {task_number} marked as complete.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")


def delete_task(task_number_str):
    """Deletes a task from the to-do list."""
    try:
        task_number = int(task_number_str)
        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            print(f"Task '{removed_task['name']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")


def search_tasks(keyword):
    """Searches for tasks containing a keyword."""
    found_tasks = [task for task in tasks if keyword.lower() in task['name'].lower()]

    if not found_tasks:
        print(f"No tasks found containing the keyword '{keyword}'.")
        return

    print(f"\n--- Search Results for '{keyword}' ---")
    for task in found_tasks:
        # Highlight the keyword (case-insensitive)
        highlighted_name = re.sub(f"({re.escape(keyword)})", r"\033[92m\1\033[0m", task['name'], flags=re.IGNORECASE)
        status = "✓" if task["completed"] else "✗"
        # To keep it simple, we don't show the index in search results
        print(f"  [{status}] {highlighted_name}")
    print("------------------------------------")


def main():
    """Main function to run the to-do list application."""
    print("Welcome to your to-do list!")
    while True:
        print("\nWhat would you like to do?")
        print("  1. Add a new task")
        print("  2. List all tasks")
        print("  3. Mark a task as complete")
        print("  4. Delete a task")
        print("  5. Search for a task")
        print("  6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            task_name = input("Enter the task name: ")
            if task_name:
                add_task(task_name)
            else:
                print("Task name cannot be empty.")
        elif choice == '2':
            list_tasks()
        elif choice == '3':
            task_number = input("Enter the task number to mark as complete: ")
            mark_complete(task_number)
        elif choice == '4':
            task_number = input("Enter the task number to delete: ")
            delete_task(task_number)
        elif choice == '5':
            keyword = input("Enter the keyword to search for: ")
            if keyword:
                search_tasks(keyword)
            else:
                print("Keyword cannot be empty.")
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
