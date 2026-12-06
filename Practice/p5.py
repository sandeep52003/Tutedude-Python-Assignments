#regular Expression (RegEx)-re module
'''import re
message="The current Python Version is 3.13. other previous version are 3.12,3.11,3.10."'''
'''
#if Python is present in message
print("Python" in message)
print("13" in message)
print("14" in message)

print(message.find("3.13"))
print(message.find("Python"))



match_obj=re.search('13',message)
print(match_obj)

if re.search('13',message):
    print("found")
else:
    print("not found!")'''
''' 
match_object=re.search("[0-9][0-9]",message)
print(match_object)

match_object=re.search("[0-9][0-9][0-9]","House NUmber: 251/A")
print(match_object)

match_object=re.search("[0-9][.][0-9][0-9]",message)
print(match_object)'''
'''
pat=r"[A-Z][a-z][a-z]"
match=re.search(pat,s1)
print(match)
#/d matches numbers and \D match any non number
pat=r"[a-z][a-z][a-z]\D"
match1=re.search(pat,s1)
print(match1)
#\s matches space and \S non space
pat=r"[a-z][a-z][a-z]\s"
match1=re.search(pat,s1)
print(match1)
pat=r"[a-z][a-z][a-z]\S"
match1=re.search(pat,s1)
print(match1)
'''
import re
'''
message="The current Python Version is 3.13. other previous version are 3.12,3.11,3.10."

pat=r"[A-Z][a-z]{2,5}"
match=re.search(pat,message)
print(match)


pat=r"[A-Z][a-z]+"
match=re.search(pat,message)
print(match)

pat=r"[A-Z][a-z]?"
match=re.search(pat,message)
print(match)

pat=r"[A-Z][a-z]*"
match=re.search(pat,message)
print(match)
'''
#^ - caret
s1="Python is a programming language"
pat=r"^[a-z]{8}"
match=re.search(pat,s1)
print(match)