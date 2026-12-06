import re

'''
s1="Python is a programming language"
pat= r"[a-z]{8}"
match= re.search(pat,s1)
print(match)


#^-caret
pat= r"^[a-z]{8}"
match= re.search(pat,s1)
print(match)

#$-dollar-end of the string
pat=r"[a-z]{8}$"
match= re.search(pat,s1)
print(match)

#group- () +|(or)
emails="abc_123@example.com random words and characters. x1y2z3.abc.edu"
pat=r"(com|edu)"
match= re.search(pat,emails)
print(match)
'''
'''
#match()
s1="We are learning regex in Python"
pat=r"[a-z]{3}"
match= re.search(pat,s1)
print(match)

phone="John-1122345456,Carol-2345687653,Mark-9876543223,alice-87658"
pat=r"[0-9]{10}"
match= re.search(pat,phone)
print(match)
#findall()
pat=r"[0-9]+"
match= re.findall(pat,phone)
print(match)
'''
