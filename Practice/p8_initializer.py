# __init__() method
#this is an instance method
#is used to create and intitialize the attribute during the object creation

class Student:
    college_name="Daksha PU college"
    department=["Arts","Science","Commerce"]
    def __init__(self,name,roll,dpt):
        print(f"Calling the initializer for {self}!")
        self.name=name
        self.roll=roll
        self.dpt=dpt
    
    def study(self,n_hours):
        print(f"students studies for {n_hours} hours")
    
    def sports(self,sp):
        print(f"the students plays {sp}")
        
s1=Student("John",1001,"science")

s2=Student("sam",1002,"commerce")
print(s1.name,s1.roll,s1.dpt)
print(s2.name,s2.roll,s2.dpt)


s1.grade="B"
print(s1.__dict__)
print(s2.__dict__)
s3=Student("mark",1003,"science")
print(s3.__dict__)
help(Student)