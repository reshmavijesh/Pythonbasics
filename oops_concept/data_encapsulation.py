#access modifier - public,private,protected

class Person:
    def __init__(self,name,age,password):
        self.name=name # name is public attribute.It can be accessed anywhere in the package/outside package as well
        self._age=age #protected attribute
        self.__password=password #private attribute
# private attribute - set() and get() methods set - updation get - retrieve
    def set_password(self,password):
        self.__password=password
    def get_password(self):
        return self.__password

person1=Person("Navami",6,"Navami@123")
#person1.name="Reshma"
print(person1.name)
print(person1._age)
person1.set_password("Navami@123")
print(person1.get_password())



