import json
tasks = ["Study Python", "Push code", "Sleep early"]
with open("tasks.json","w") as f:
    json.dump(tasks,f ,indent =2 )
with open("tasks.json","r") as f:
        my_tasks = json.load(f)
print(my_tasks)
print(my_tasks[0])
