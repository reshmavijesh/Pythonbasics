"""
x=int(input("Enter your age:"))
if x>=18:
    print("You are old enough to vote")
else:
    print("You are not old enough to vote")  #If else
"""
"""
#if elif
score = 75  # or

if score >= 90:
    print("Grade A")
elif score >= 80:
    print("Grade B")
elif score >= 70:
    print("Grade C")
elif score>= 60:
    print("Grade D")
elif score>= 50:
    print("Grade E")
else:
    print("Grade F")  """
"""

#Activity 1
a=int(input("Enter your number1:"))
b=int(input("Enter your number2:"))
c=input("What would you like to do")
if(c=='additon'):
    print(a+b)
elif(c=='subtraction'):
    print(a-b)
elif(c=='multiplication'):
    print(a*b)
elif(c=='division'):
    print(a/b)
else:
    print(a**b,"Exponentiation") """

#Question :write a python program that takes a student's mark as input and prints the grade

x=int(input("Enter student mark:"))
if x>=90:
    print("Grade A")
elif (x>= 75 and x<= 89):
    print("Grade B")
elif (x>=60 and x<= 74):
    print("Grade C")
elif (x>=50 and x<= 59):
    print("Grade D")
else:
    print("Grade F - Failed")