
try:
    with open("sample.txt", "r") as file:
        print("Reading file content:")

        line1 = file.readline()
        line2 = file.readline()

        print("Line 1:", line1.strip())
        print("Line 2:", line2.strip())

except FileNotFoundError as Error:
    print("Error: The file 'sample.txt' does not exist.")
