"""def add(a,b):
    print(a+b)
add(5,8)
add(3,4) """

#returning a value from a function
"""
def addition(a,b):
    return a+b
result=addition(5,8)
print(result) """
"""
#to return multiple values
num1=int(input("enter first number1 :"))
num2=int(input("enter second number2 :"))
def calc():
    return num1+num2,num1-num2,num1*num2,num1/num2
result1,result2,result3,result4=calc()
print(result1,result2,result3,result4) """

#Variable length function
"""
def findmax(*args): # *args arguments
    return max(args) # to find the maximum value of given data
maximum=findmax(3,6,8)
print(maximum) """

#anonymous function

add=lambda a,b: a+b #only 1 expression(eg:a+b) can be given but arguments (a,b,c etc can be given)
print(add(5,8))