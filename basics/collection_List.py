#A collection is a container data structure that stores and organizes multiple items.
#created using square brackets []
# There are four primary built-in collection types: lists, tuples, dictionaries, and sets.

#List - unordered collection of elements  and we access the elements by its index value
"""
list1=["Hello",1,'g',0.3]
print(list1)

#repetitive list
rep_list=[5]*10 # 10 times [5,5,5,5,5,5,5,5,]
print(rep_list)

#Fetching elements from a list
print(list1[0])
print(list1[-3]) """
"""
#Insert to the list
list1.insert(1,"world")
print(list1)

#Append
list1.append("python") #by default the new value will be add to the end of the list
print(list1)  """

#index
""" print(list1.index("g")) """

#sort - only numeric values can be sorted
""" 
list2=[3,5.9,1,99,72,55,10,99]
list2.sort()  #sort in ascending
#print(list2)
list2.reverse() # first sort and use reverse function
print(list2)

#count - to find the number of occurrence
print(list2.count(99)) # output - 2 as the list has 99 2 times """

