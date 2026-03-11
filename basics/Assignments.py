#Assignent -1. Read 2 numbers from user and
# (a)perform basic calculator operations (+, -, *, /, %)
# and print results (b)print results of checking if first number is greater than second number,
# first number is lesser than second number.
"""
x=int(input("Enter your first number:"))
y=int(input("Enter your second number:"))
print("Addition = ",x+y)
print("Subtraction = ",x-y)
print("Multiplication = ",x*y)
print("Division = ",x/y)
print ("Modulo = ",x%y)
if(x>y):
    print ("First number is greater than the second number")
elif(x<y):
    print ("Second number is greater than the first number")
else :
    print ("First and second  number is equal") """
from basics.Tuples import my_list

#Assignment - 2 - Loop Control Statements
#1. Take user input numbers in a loop and stop when the user enters 0.
"""
while True:
    num=int(input("Enter the number:"))
    if num==0:
        print("existing the loop")
        break
    else :
        print("The number is",num) """

#2. Print all characters of a string except vowels.
"""
str="india is beautiful"
i=0
length=len(str)
while i<length:
    if (str[i]!="a" and str[i]!="e" and str[i]!="i" and str[i]!="o" and str[i]!="u"):
        print(str[i])
    i=i+1  """
#or
""" 
str = "india is beautiful"
i = 0
vowels = "aeiou" # You can put all of them here

while i < len(str):
    if str[i] not in vowels:
        print(str[i])
    i = i + 1 """

#3. Print numbers from 1 to 50: Skip multiples of 5 Stop if number becomes greater than 40
"""
for i in range(1,51):
    if (i >= 40):
        break
    if (i % 5 == 0):
            continue
    print(i)  """

#1. Print even numbers from 1 to 30 using for loop
# 2. Read a number from user until user enters N for the prompt "Do you want to continue? Y/N"
"""
for i in range(1,31):
    if (i % 2 == 0):
        print(i)

while True:
    num=int(input("Enter your number:"))
    print("You entered:", num)
    choice=input("Do you want to continue? Y/N ")
    if choice=="N":
        print("Exiting the program")
        break
"""
# String Handling
#1. Write a program to input a string and print its length 2. Read a message from user and Convert a string to:
#(a)Uppercase (b)Lowercase (c) Replace all spaces with underscores (_).
# (d) Find the first and last character of a string
"""
user_input=input("Enter your input: ")
print(user_input)
length=len(user_input)
print("Length of input is",length)
print("In uppercase- ",user_input.upper())
print("In lowercase- ",user_input.lower())
print(user_input.replace(" ","_"))
print("The first character of your string is ",user_input[0])
print("The last character of your string is ",user_input[-1])
"""



