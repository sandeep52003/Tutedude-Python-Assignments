'''class Welcome:
    @classmethod
    def greet(cls):
        print(cls)
        print("Hello")
        
w1=Welcome()
w1.greet()
print(Welcome)'''


class Student:
    college_name="Daksha PU college"
    department=["Arts","Science","Commerce"]
    
    def __init__(self,name,roll):
        print(f"Calling the initializer for {self}!")
        self.name=name
        self.roll=roll
        
      
    
    def study(self,n_hours):
        print(f"students studies for {n_hours} hours")
    
    def sports(self,sp):
        print(f"the students plays {sp}")
    
    @classmethod
    def greet(cls):
        print(f"welcome to {cls.college_name}")    
        
    @classmethod
    def get_departments(cls):
        print(f"Departments in {cls.college_name} are:")
        for department in cls.department:
            print(department)
        
    @staticmethod
    def greet1():
        print("welcome")
s1=Student("John",1001,)
s1.study(3)
s1.greet1()
s1.sports("football")
s1.get_departments()
