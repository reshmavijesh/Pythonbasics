from oops_concept.Multi_level_inheritance.vehicle import Vehicle

class Bike(Vehicle):
    def __init__(self,brand,model,year):
        super().__init__(model,year)
        self.brand = brand
    def display(self):
        super().display()
        print(self.brand)
        print(self.model)
        print(self.year)
bike1=Bike("Blue","Model-X",2020)


