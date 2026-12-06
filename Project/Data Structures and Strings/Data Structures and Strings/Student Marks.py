students = {'alice':85,
            'bob':92,
            'sam':69}
name=str(input("enter the student's name:"))

if name in students:
    print("Marks:", students[name])
else:
    print("Student not found!")