
# Writing data to the file
text = input("Enter text to write to the file: ")

with open("output.txt", "w") as file:
    file.write(text + "\n")

print("Data successfully written to output.txt.")

# Appending additional data
additional_text = input("\nEnter additional text to append: ")

with open("output.txt", "a") as file:
    file.write(additional_text + "\n")

print("Data successfully appended.")

# Reading final content
with open("output.txt", "r") as file:
    print("\nFinal content of output.txt:")
    print(file.read())
