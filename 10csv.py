import csv 
with open("tasks.csv","w" ,newline="") as f:
    writer =csv.writer(f)
    writer.writerow(["Tasks", "Row"])
    writer.writerow(["day 10 ","done"])
    writer.writerow(["json", "done"])
with open("tasks.csv","r") as f:
    reader = csv.reader(f)
    for task in reader:
        print(task)
