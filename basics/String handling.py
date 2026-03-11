#String handling - It is the collection of or sequence of characters
#+ve indexing
#-ve indexing (right to left traverse)
#+ve - 0
#-ve - -1

#to traverse the string
"""
message="This is the first line"
print(message[5]) #output = i
print(message[-6]) #output =t
length=len(message)
for i in range(length):
    print(message[i]) """

#slicing
"""
message="This is the first line"
print(message[1:5])  #output - his
print(message[:5]) #output - This  
"""
#concatenation - to combine multiple strings
"""
greeting="Hello "+"World"
print(greeting)
print(type(greeting)) #to know the type of variable 
"""
#case changing method (Lower and upper)
""" message="This is the first line"
print(message.upper())
print(message.lower())
print(message.title()) # each word the first letter is capital
print(message.capitalize()) #only first letter of word is capital
"""
#searching
"""message="This is the first line"
print("This"in message) #output - True
print("Hello" in message) #output - False
"""
#Replacing
message="This is the first line"
msg=message.replace("This","That")
print(msg)

