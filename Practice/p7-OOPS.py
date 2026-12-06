class Student:
    def study(self,n_hours):
        print(f"Self is:{self}")
        print(f"students studies for {n_hours} hours")
    
    def sports(self,sp):
        print(f"the students plays {sp}")
s1=Student()
print(f"The object:{s1}")
s1.study(3)
s1.sports("cricket")
print("-------------------------------------------")
s2=Student()
print(f"The object:{s2}")
s2.study(2)
s2.sports("football")

