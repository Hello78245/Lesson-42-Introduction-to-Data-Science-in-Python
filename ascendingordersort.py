import numpy as np
data_type=[("Name",'S15'),('class',int),('height',float)]
student_details=[("James",5,48.5),("Sarah",6,22.5),("Paul",5,42.10),("Brobby",5,40.11)]
students=np.array(student_details,dtype=data_type)
print("Original array:")
print(students)
print("Sort By Height:")
print(np.sort(students,order="height"))