"""import random

print(random.randint(1, 100))"""

'''
def san(name):
    print(f"good morning, {name}!")
    print("its a beautiful day!")
    
san("Alice")
san("Bob")
san("Charlie")
'''
'''
def even_odd(num):
    if num % 2 == 0:
        print("even number")
    else:
        print("odd number")

result=even_odd(5)
print(result)'''
'''
def arthematic(num1, num2):
    add=num1 + num2
    sub=num1 - num2
    mul=num1 * num2
    div=num1 / num2
    return add, sub, mul, div

val_1=int(input("Enter the first number: "))
val_2=int(input("Enter the second number: "))

res1, res2, res3, res4 = arthematic(val_1, val_2)
print("The sum of", val_1, "and", val_2, "is:", res1)
print("The difference of", val_1, "and", val_2, "is:", res2)
print("The product of", val_1, "and", val_2, "is:", res3)
print("The quotient of", val_1, "and", val_2, "is:", res4)'''
'''
def add(a,b):
    return a+b

#postional argument
result = add(5, 10)
print("The sum of 5 and 10 is:", result)

#Default argument
def add(a,b=10):
    return a+b

result=add(10)
print(result)'''
'''
#default argument
def add(a,b,c=10):
    print(f"a: {a}, b: {b}, c: {c}")
    return a+b+c

result=add(5,20,30)
print(result)'''
'''
def stud(sid,name,*marks):
    percent=sum(marks)/len(marks)
    print(f"{name} with student id {sid} has percentage: {percent}%")
    
stud(101,"Alice",80,90,85)
stud(102,"Bob",75,80,70,90)
stud(103,"Charlie",95,85,90,80,75)'''

def stud(sid,name,*marks):
    if len(marks) == 0:
        print(f"{name} with student id {sid} has no marks available.")
    else:
        percent=sum(marks)/len(marks)
        print(f"{name} with student id {sid} has percentage: {percent}%")
        
stud(101,"Alice",80,90,85)
stud(102,"Bob",75,80,70,90)
stud(103,"Charlie")