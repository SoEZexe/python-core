python_class = ["amit","neha","rahul","amit","sreya"]
ml_class = [ "neha", "karan", "sagar","priya","karan"]
py_set = set(python_class)
ml_set = set(ml_class)
print("Python students: ",py_set)
print("ML students: ", ml_set)
b = ml_set
a = py_set
print("union: ",a | b)
print("Common: ",a &b)
print("Only python students: ", a-b)
print("Only ML students: ", b-a)
course_info = ("Python","Machine Learning")
c1,c2 = course_info
print("Course 1: ",c1)
print("Course 2: ",c2)
