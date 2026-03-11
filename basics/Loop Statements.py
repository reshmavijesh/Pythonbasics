#for loop
"""for value in range(start, stop, step):
statements
start default value - 0
step default value - 1 (increment by 1) """


"""
for i in range(1, 5): # python interpreter will take start and stop parameters  
if we give only 2 values
    print(i) 

for i in range(5): # python interpreter will stop parameters  if we give only 1 values
    # and will take start default value
    print(i) 

for i in range(1,10,2): # increment by 2
    print(i) 
# to print each character in name one by one
name="Reshma"
for i in name :
    print(i) """

#while loop (Entry control loop)-
# repeatedly executes a block of code as long as a specified condition remains True
# To calculate the string and check if it is a vowel.
"""
str="my name is reshma"
i=0
count=0
length=len(str) #inbuild func to find the length of a string
print(length)
while i<length:
    if str[i]=="a" or str[i]=="e" or str[i]=="i" or str[i]=="o" or str[i]=="u":
        count=count+1
    i=i+1
print("Count of vowels in the string is " ,count) """

#While else

str="my name is reshma"
i=0
count=0
length=len(str) #inbuild func to find the length of a string
print("Length of string",length)
while i>length:
    if str[i]=="a" or str[i]=="e" or str[i]=="i" or str[i]=="o" or str[i]=="u":
        count=count+1
    i=i+1
else:
    print("No vowels found in the string ")
print("Count of vowels in the string is " ,count)
