import json
import os
if os.path.exists("todo.json"):
    try:
        with open("todo.json","r") as f:
            tasks = json.load(f)
    except(json.JSONDecodeError,OSError):
        print("todo.json corrupt or empty, starting fresh")
        tasks = []
else:
    tasks = []
def save_tasks(tasks):
    try:
        with open("todo.json","w") as f:
            json.dump(tasks,f,indent=2)
    except OSError as e:
        print("could not save: ", e)
while True:
    print("1. add , 2. tasks , 3. Exit")
    choice = input("choose: ").strip()
    if choice == "1":
        task = input("task: ").strip()
        if not task:
            print("Task cannot be empty!")
            continue
        tasks.append(task)
        save_tasks(tasks)
        print("saved!")
    elif choice == "2":
        print(tasks)
    elif choice == "3":
        break
    else: 
        print("Invalid Choice ")
    