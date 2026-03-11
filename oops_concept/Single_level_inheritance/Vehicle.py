class Vehicle:
    def __init__(self,model,year): #parameters model and year for the constructor
        self.model=model
        self.year = year
    def display(self): #method
        print(self.model)
        print(self.year)

