class Employee:
    language="py" #This is an class attribute
    salary=1200000

    # def __init__(self): #dunder method which is automatically called
    #     print("I am creating an object")

    def __init__(self,name,salary,language):
        self.name=name
        self.salary=salary
        self.language=language

    def getInfo(self):
        print(f"The name is {self.name}. The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good Morning")
harry=Employee("Harry",1300000,"JavaScript")
print(harry.name,harry.salary,harry.language)
# harry.name="Harry" #This is an object/instance attribute

# rohan=Employee()

harry.getInfo()
harry.greet()
#Employee.getInfo(harry)
