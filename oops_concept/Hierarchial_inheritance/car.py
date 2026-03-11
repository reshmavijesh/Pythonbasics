from oops_concept.Hierarchial_inheritance.Vehicle import Vehicle


class Car(Vehicle):
    def vehicledetails(self):
       # super().vehicledetail() # overriding.to invoke parent class function we need to use super()
        print("Car is a four wheeler")

car1=Car()
car1.vehicledetails()
car1.vehiclefeatures()