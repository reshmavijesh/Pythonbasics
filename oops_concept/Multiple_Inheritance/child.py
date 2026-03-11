from oops_concept.Multiple_Inheritance.father import Father
from oops_concept.Multiple_Inheritance.mother import Mother


class Child(Father,Mother):
    def skills(self):
        super().skills()
        print("Child play")
child1=Child() #object created
child1.skills() #mother class method overridden as methods are same for father and mother class.if we gave mother,father then father method will be overridden
