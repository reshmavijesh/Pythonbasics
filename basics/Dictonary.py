#Dictionaries are used to store data values in key:value pairs.
# A dictionary is a collection which is ordered, changeable and do not allow duplicates.
"""
# Using curly braces
person = {"name": "Alice", "age": 30}

# Using the dict() constructor
person_dict_func = dict(name="Alice", age=30)

# Creating an empty dictionary
empty_dict = {}  """

dict_1={1:"Apple",2:"Orange",3:"Cherry"}
#print(dict_1)
"""
# to access the key value
print (dict_1.get(2)) # get is an inbuild method used to get a value from a dictionary associated with the key
#or
print(dict_1[3]) """

#dict function to create dictionary
dict_2=dict(A="Parrot",B="Cuckoo",C="Pigeon")
 #print (dict_2)

#Updation
""" dict_2['C']="Crow"
print(dict_2) """

#Remove
del dict_2['C']
print(dict_2)

