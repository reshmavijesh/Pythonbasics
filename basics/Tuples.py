#Tuple - It is an ordered,immutable(Unchangeable) collection of elements.
# They are similar to list in that they can store multiple items in a single variable and
# items are accessed by integer indices starting from 0.
# created by placing items inside parentheses () and separating them with commas.
# once a tuple is created its elements cannot be changed, added or removed.

"""
#creating empty tuple
empty_tuple = ()
print(empty_tuple) """

#tuple creation
""" 
my_tuple1 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10,-9,0.6)
my_tuple2 = ("Apple","Orange","Pineapple",123)
print(my_tuple1)
print(my_tuple2) """

# creating a tuple from a list
my_list=[1,2,3,4,5,6,7,8,9,10]
""" print(my_list)
new_tuple = tuple(my_list)
print(new_tuple) """

#repetitive tuple
rep_tuple = (5,)*10  #we need to add coma after the element(only for integers)
print(rep_tuple)
my_list1=["python",12,0.7,-3,"Hello"]
rep_tuple1 = ("python ")*5
print(rep_tuple1)
