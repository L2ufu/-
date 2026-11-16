import json
import os
from datetime import datetime
import uuid
import pathlib

file_name = "task.json"

def load_task():
    if  not os.path.exists(file_name):
        return[]
    else:
        with open(file_name, "r", encoding = "utf-8") as file:
            return json.load(file)

def save_task(tasks):
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False)

def create_task(tasks, title, description, deadline, priority):
    if not tasks:
        new_id = 1
    else:
        new_id = max(t["id"] for t in tasks) + 1
    
    creat_at = datetime.now().strftime("%Y-%m-%d")

    new_task = {
        'id' : new_id,
        'title' : title,
        'description' : description,
        'creat_at' : creat_at,
        'deadline' : deadline,
        'priority' : priority,
        'status' : "Не выполнена"
    }
    tasks.append(new_task)
    save_task(tasks)
    return new_task

def delete_tasks(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_task(tasks)
            return True
    return False

def change_status(tasks, task_id, new_status):
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = new_status
            save_task(tasks)
            return True
    return False

def edit_tasks(tasks, task_id, new_title, new_description, new_deadline, new_priority):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = new_title
            task["description"] = new_description
            task["deadline"] = new_deadline
            task["priority"] = new_priority
            save_task(tasks)
            return True
    return False

def search_tasks(tasks, query):
    result = []
    for task in tasks:
        




