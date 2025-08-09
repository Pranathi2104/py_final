class Employee:
    language="py" #This is an class attribute
    salary=1200000

harry=Employee()
harry.name="Harry" #This is an object/instance attribute
print(harry.name,harry.language,harry.salary)

rohan=Employee()
rohan.name="Rowdy Rohan"
print(rohan.name,rohan.language,rohan.salary)

#Here name is object/instance attribute and salary and language are class attributes
#as they directly belong to the class