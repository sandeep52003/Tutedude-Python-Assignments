import pickle
students = {'Student1':{'roll':101,'name':'John','percentage':85,'sports':True},
            'Student2':{'roll':102,'name':'Alice','percentage':90.7,'sports':False},
            'Student3':{'roll':103,'name':'Bob','percentage':75.1,'sports':True}}

print(students)
print(type(students))

#serialization
with open("students.bin","bw") as fh:
    for student in students:
        pickle.dump(students[student],fh)
        
#deserialize
with open("students.bin","rb") as fh:
    while True:
        try:
            data=pickle.load(fh)
            if data['percentage']>=80:
                print(data['name'])
        except EOFError:
            print("done!")
            break


