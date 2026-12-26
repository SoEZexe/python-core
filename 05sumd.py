num= abs(int(input("Enter a number: ")))
total = 0 
while num > 0:
    a  = num % 10
    total = total + a 
    num = num // 10
print(total)


