import json
import os
if os.path.exists("todo.json"):
    with open("todo.json","r") as f:
        tasks = json.load(f)
else:
    tasks = []
def save_tasks(tasks):
    with open("todo.json","w") as f:
        json.dump(tasks,f,indent=2)
while True:
    print("1. add , 2. tasks , 3. Exit")
    choice = input("choose: ")
    if choice == "1":
        task = input("task: ")
        tasks.append(task)
        save_tasks(tasks)
        print("saved!")
    elif choice == "2":
        print(tasks)
    elif choice == "3":
        break
    else: 
        print("Invalid Choice ")