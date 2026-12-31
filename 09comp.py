nums = [1, 2, 3, 4, 5]
doubled = [ n * 2 for n in nums]
print(doubled)
words = ["python", "code", "hi"]
length = [len(word) for word in words]
print(length)
number = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
top_5 = [ n for n in number if n > 5]
print(top_5)
word = ["hi", "python", "go", "code", "a"]
top_2 = [t for t in word if len(t)>2]
print(top_2)
nums_dup = [1, 1, 2, 3, 3, 4]
unique_double = {n + n for n in nums_dup}
print(unique_double)
nums_sq = [1, 2, 3, 4]
squares_dict = {n: n*n for n in nums_sq}
print(squares_dict)
square = lambda a: a*a
print(square(7))
multiply = lambda a,b : a*b
print(multiply(6,7))
names = ["alexander", "bob", "charlie", "al"]
print(sorted(names,key=len))
scores = [("A", 50), ("B", 20), ("C", 80)]
print(sorted(scores,key=lambda x:x[1],reverse = True) )