#A set is a data type that consists of an unordered collection of unique items.
# Lists can include items (or elements) of any data type, including numbers, strings, lists etc.
# Heterogeneous unique elements are permitted.Sets are created using curly braces {}
# Frozen sets in python are immutable(Unchangeable) objects that only support methods and operators

#Empty set
"""
my_set={}
print(my_set) """
#creating a set
"""my_set={1,2,3}
print(my_set) """

#linking set and list
"""my_list=[11,2.3,"python"]
my_set.update(my_list)
print(my_set) """

#Linking tuple and list
"""my_tuple=("Python","Java","Ruby")
my_set.add(my_tuple)
print(my_set) """

#Sort
my_set2={34,9,100,45,87,0.6}
""" print(sorted(my_set2)) """

#Frozen set -- mutable to immutable
x=frozenset(my_set2)
print(x)
print(sorted(x)) #only we can sort we cannot add/remove values 


#clear function -clear() method in Python is used to remove all elements from a list,
# effectively making it an empty list.
"""my_set.clear()
print(my_set) """

