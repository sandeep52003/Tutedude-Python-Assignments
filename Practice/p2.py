'''def divide(num1,num2):
    """
    num1: A number to be divided(numerator)
    num2: A number to divide by num1(denominator)
    :return:Float
    """
    if num2==0:
        return "Error: Division by zero is not allowed."
    else:
        result=num1/num2
        return result
print(divide(10,4))'''
'''
def factorial(n):
    fact=1
    while n>1:
        fact*=n
        n-=1
    return fact

print(f"The factorial of 5 is: {factorial(5)}")
'''
'''def fac(num):
    if num==0 or num==1:
        return 1
    else:
        fact= num*fac(num-1)
        return fact
    
print(fac(5))
    '''
''' 
fun=lambda a,b : a+b
res=fun(2,3)
print(res)

'''
'''
import math
num=100
output=math.sqrt(num)
print(f"The square root of {num} is: {output}")

radius=5
area=math.pi*radius**2
print(f"The area of a circle with radius {radius} is: {area}")
print(f"The value of pi is: {math.pi}")'''
'''
from random import randint
value=randint(1,6)
print(f"The random number is: {value}")'''
'''
import datetime as dt
current_time=dt.datetime.now()
print(f"The current time is: {current_time}")'''

import p3
a=100
out=p3.square(a)
print(f"The square root of {a} is: {out}")