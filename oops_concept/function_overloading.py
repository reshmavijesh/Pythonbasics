class Greet :
    def greeting(self,name=None): #function with default value
        if name:
            print("Hello ",name)
        else:
            print("Hello ")
greet=Greet()
greet.greeting("Navami")
