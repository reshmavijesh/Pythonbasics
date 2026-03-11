#an iterator is an object that allows you to traverse a collection of data,
# such as a list, tuple, or string, one element at a time.
#Any object that implements the __iter__() and __next__() methods is an iterator.
#__iter__(): This method is called to initialize the iterator and must return the iterator object itself.
#__next__(): This method returns the next item in the sequence.When there are no more items, it must raise a StopIteration exception.
"""
list1=[1,2,3,4,5,6]
iterator=iter(list1)
print(next(iterator)) #output : 1
print(next(iterator)) #output : 2
print(next(iterator)) #output : 3
print(next(iterator)) #output : 4
print(next(iterator)) #output : 5
print(next(iterator)) #output : 6
print(next(iterator)) # output : Stop iteration error  --Calling next() again would raise a StopIteration error
"""
#Iteration using loop
list1=[1,2,3,4,5,6]
length=len(list1)
i=1
iterator=iter(list1)
while i<=length:
    print(next(iterator))
    i=i+1
