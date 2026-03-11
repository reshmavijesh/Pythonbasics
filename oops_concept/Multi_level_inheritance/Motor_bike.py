from oops_concept.Multi_level_inheritance.Bike import Bike

class MotorBike(Bike):
    def __init__(self,color,brand, model, year):
        super().__init__(brand,model,year)
        self.color = color
    def display(self):
        super().display()
        print(self.color)
motorbike1=MotorBike("Blue","Hero","Model-X",2020)
motorbike1.display()
