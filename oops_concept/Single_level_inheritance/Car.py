from oops_concept.Single_level_inheritance.Vehicle import Vehicle

class Car(Vehicle):
    def __init__(self,color,millage,model,year):
        super().__init__(model,year)
        self.color = color
        self.millage = millage
    def display(self): #method
        super().display()
        print(self.color)
        print(self.millage)
car1=Car("Red",2000,"BMW",2016)
car2=Car("White",3098,"Benz",2026)
car1.display()
car2.display()