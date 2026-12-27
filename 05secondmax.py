num = [45,78,23,56,10]
largest = float("-inf")
second_largest = float("-inf")
smallest = num[0]
for x in num:
    if x > largest:
        second_largest = largest
        largest = x 
    elif x > second_largest and x != largest:
        second_largest = x 
    if x < smallest:
        smallest = x 
print("Largest Number: ",largest)
print("Smallest Number: ",smallest)
print("Second Largest: ",second_largest)