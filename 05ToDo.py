tasks = []
while True:
    task = input("Enter a task ('or stop'): ")
    if task.lower() == "stop":
        break
    tasks.append(task)
for i in range (len(tasks)):
    print(i+1,tasks[i])
delete_num =int(input("Enter a Task number to delete Task?(Press 0 to skip): "))
if delete_num == 0:
    print("Delete Skipped")
elif 1 <= delete_num <= len(tasks):
    tasks.pop(delete_num - 1)
else:
    print("Invalid Input")
for i in range (len(tasks)):
    print(i+1,tasks[i])
edit_num = int(input("Edit which taslk number?(Press 0 to skip): "))
if edit_num == 0:
    print("edit skipped")
elif 1 <= edit_num <= len(tasks):
    edit_task = input("edit Task: ")
    tasks[edit_num - 1 ] = edit_task
else:
    print("Invalid Task Number")
print("Updated tasks")
for i in range (len(tasks)):
    print(i+1,tasks[i])
