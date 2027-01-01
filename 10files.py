with open("myday.txt","w") as f:
    f.write("I Am Shubham Rathod\n")
    f.write("This is day 10 of leraning python")
with open("myday.txt","a") as f:
    f.write("\n2027 will be my year")
with open("myday.txt", "r") as f:
    text = f.read()
    print(text)