# Data hiding - Data abstraction means showing only the essential features and hiding the complex internal details.
#We need to use a module called abc (Abstract Base Classes).
# from abc ,import ABC class, abstractmethod
#Your parent class must inherit from the ABC class.Use @abstractmethod for any function we need to
# force the child class to implement.
from abc import ABC, abstractmethod


class Animal(ABC):
    @abstractmethod #without body/functionality
    def sound(self):
        pass
    def eat(self):
        print("Animal eats")
class Dog(Animal): #we cannot create an object for abstract class
    def sound(self):
        print("Dog eats")
dog1=Dog()
dog1.sound()
dog1.eat()