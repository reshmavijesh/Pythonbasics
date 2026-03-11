class Student:
    school_name="XYZ" #class/global variable
    def __init__(self,name,age): #self is a keyword that is used to point a specific object
        print("This is a constructor")
        self.name=name #instance/local variable
        self.age=age  #instance/local variable
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("School Name:",Student.school_name)
#object creation
student1=Student("Reshma",18)
student1.display() #constructor is invoked automatically when an object is created
student2=Student("Navami",20)
student2.display()