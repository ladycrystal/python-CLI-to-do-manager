#!/usr/bin/env python3

from asyncio import tasks
from asyncio import tasks
import json
import sys
from pathlib import Path

TASK_FILE= Path("data/tasks.json")
    
#check if the task file exists and load it
def load_tasks():
    if not TASK_FILE.exists():
        return []

    try:
        with open(TASK_FILE, "r") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except json.JSONDecodeError:
        # If the file is corrupted or partially written, recover gracefully.
        return []
  
  #save the tasks to the task file  
def save_tasks(tasks):
    with open(TASK_FILE, "w") as f: 
        json.dump(tasks, f, indent=4)
  
  #add a new task to the task list      
def add_task(description):
    tasks = load_tasks()
   
    tasks.append({
        "task": description,
        "completed": False
    })
    
    save_tasks(tasks)
    
    print(f"Added task: {description}")
    
    #list all tasks in the task list
def list_tasks():
    tasks = load_tasks()
    
    if not tasks:
        print("No tasks yet.")
        return
    for i, task in enumerate(tasks, start=1):
        status = "✓" if task["completed"] else "✗"
        print(f"{i}. {status} {task['task']}")
        
        #mark a task as done based on the task id    
def mark_done(task_id):
    tasks = load_tasks()
    
    if 1 <= task_id <= len(tasks):
        tasks[task_id - 1]["completed"] = True
        save_tasks(tasks)
        print(f"Task marked as done: {tasks[task_id - 1]['task']}")
    else:
        print("Invalid task ID.")
        
#delete a task
def delete_task(task_id):
    tasks = load_tasks()
    
    if 1 <= task_id <= len(tasks):
        removed_task = tasks.pop(task_id -1)
        save_tasks(tasks)
        print(f"Deleted task: {removed_task['task']}")  
        
        #main function to handle command line arguments
def main():
    if len(sys.argv)<2:
        print("Usage: todo.py [add|list|done|delete] [task description or task ID]")
        return
    
    command = sys.argv[1]
    
    if command == "add":
        description = " ".join(sys.argv[2:])
        add_task(description)
        
    elif command == "list":
        list_tasks()
    
    elif command == "done":
        mark_done(int(sys.argv[2]))
        
    elif command == "delete":
        delete_task(int(sys.argv[2]))
    else:
        print("Unknown command.") 
        

if __name__ == "__main__":    
    main()