#List
#1. Create a list of 5 elements and (a) print all elements. (b) Access the first and last elements of a list.
# (c) Insert a value "Hi" to the index value of 3

user_list = ["Python", 3.7, 'world', 5, 100]
print("Full List:", user_list)
print("First element: ",user_list[0])
print("Last element: ",user_list[-1])
user_list.insert(3,"Hi")
print("New List: ",user_list)