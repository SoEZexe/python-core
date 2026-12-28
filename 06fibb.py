n = int(input("Enter Number of terms: "))
if n <=0:
    print("Invalid Number")
else:
    a = 0
    b = 1
    for i in range(n):
        print(a)
        next_num = a + b
        a = b
        b = next_num


