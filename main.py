## Creatin an To - Do App using python in which user can:

# Add the task and set the time and date for it
# Task Description
# View all the tasks
# Mark task as complete
# Delete a task

# Login with username and password and these usernames and passwords are stored in a json file in json format
# STARTING BUILDING...........


import json
import os
import uuid

USERS_FILE = "users.json"
TASKS_FILE = "tasks.json"

def load_users(filename=USERS_FILE):
    """Load users from JSON file."""
    if not os.path.exists(filename):
        return {}
    with open(filename, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_users(users, filename=USERS_FILE):
    """Save users to JSON file."""
    with open(filename, "w") as f:
        json.dump(users, f, indent=2)

def user_exists(username, users):
    """Check if a user exists."""
    return username in users

def add_user(username, password, users):
    """Add a new user."""
    users[username] = {"password": password}
    save_users(users)

def remove_user(username, users):
    """Remove a user."""
    if user_exists(username, users):
        del users[username]
        save_users(users)

def authenticate_user(username, password, users):
    """Authenticate a user."""
    return users.get(username, {}).get("password") == password

def get_all_users(users):
    """Get all usernames."""
    return list(users.keys())

def load_tasks(filename=TASKS_FILE):
    """Load all tasks from JSON file."""
    if not os.path.exists(filename):
        return {}
    with open(filename, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_tasks(tasks, filename=TASKS_FILE):
    """Save all tasks to JSON file."""
    with open(filename, "w") as f:
        json.dump(tasks, f, indent=2)

def get_user_tasks(username, tasks):
    """Get all tasks for a user."""
    return tasks.get(username, [])

def add_task(username, task, tasks):
    """Add a task for a user."""
    task["id"] = str(uuid.uuid4())
    tasks.setdefault(username, []).append(task)
    save_tasks(tasks)

def remove_task(username, task_id, tasks):
    """Remove a task by ID for a user."""
    user_tasks = tasks.get(username, [])
    tasks[username] = [t for t in user_tasks if t.get("id") != task_id]
    save_tasks(tasks)

def mark_task_complete(username, task_id, tasks):
    """Mark a user's task as complete."""
    for task in tasks.get(username, []):
        if task.get("id") == task_id:
            task["completed"] = True
            break
    save_tasks(tasks)

def get_task_by_id(username, task_id, tasks):
    """Get a user's task by ID."""
    for task in tasks.get(username, []):
        if task.get("id") == task_id:
            return task
    return None


def main():
    users = load_users()
    tasks = load_tasks()

    while True:
        print("\n1. Login")
        print("2. Register")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            username = input("Username: ")
            password = input("Password: ")
            if authenticate_user(username, password, users):
                print(f"Welcome {username}!")
                user_menu(username, users, tasks)
            else:
                print("Invalid credentials.")

        elif choice == "2":
            username = input("Choose a username: ")
            password = input("Choose a password: ")
            if user_exists(username, users):
                print("User already exists.")
            else:
                add_user(username, password, users)
                print("User registered successfully.")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


def user_menu(username, users, tasks):
    while True:
        print(f"\nUser Menu - {username}")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Mark Task Complete")
        print("5. Logout")
        choice = input("Choose an option: ")

        if choice == "1":
            user_tasks = get_user_tasks(username, tasks)
            if user_tasks:
                for task in user_tasks:
                    status = "✓" if task.get("completed") else "✗"
                    print(f"[{status}] {task.get('title')} (ID: {task.get('id')})")
            else:
                print("No tasks found.")

        elif choice == "2":
            title = input("Task title: ")
            description = input("Task description: ")
            add_task(username, {"title": title, "description": description, "completed": False}, tasks)
            print("Task added.")

        elif choice == "3":
            task_id = input("Task ID to remove: ")
            remove_task(username, task_id, tasks)
            print("Task removed.")

        elif choice == "4":
            task_id = input("Task ID to mark complete: ")
            mark_task_complete(username, task_id, tasks)
            print("Task marked complete.")

        elif choice == "5":
            print("Logging out...")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
