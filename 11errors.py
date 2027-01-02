try:
    a = int(input("enter a number: "))
    b = int(input("enter a number: "))
    result = a/b
except ValueError:
    print("Numbers only")
except ZeroDivisionError:
    print("cannot divide by zero")
else:
    print("result: ", result)
finally:
    print(" division check done")
def check_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    print("valid age", age)
try:
    check_age(20)
except ValueError as e:
    print("caught: ", e)


