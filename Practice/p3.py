def add(num1, num2):
    return num1 + num2
def square(num):
    return num ** 0.5
print(f"__name__ value in p3.py: {__name__}")
if __name__ == "__main__":
    a = 10
    b = 20
    result = add(a, b)
    print(f"The sum of {a} and {b} is: {result}")