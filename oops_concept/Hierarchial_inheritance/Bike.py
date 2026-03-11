from oops_concept.Hierarchial_inheritance.Vehicle import Vehicle


class Bike(Vehicle):
    def vehicledetails(self):
        print(" Bike is a two-wheeler")

bike1=Bike()
bike1.vehicledetails()
bike1.vehiclefeatures() # overriding.to invoke parent class function we need to use super()
