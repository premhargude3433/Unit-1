
student = {
    "name": "Abhishek",
    "age": 18,
    "course": "CSE"
}

print (student)


print("Name:", student["name"])
print("Age:", student["age"])


student["age"] = 19                
student["college"] = "MIT ADT"     

print( student)


student.pop("course")             
print( student)


dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

dict1.update(dict2)

print( dict1)