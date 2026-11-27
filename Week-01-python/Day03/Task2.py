# Write to a file

with open("sample.txt", "w") as file:
    file.write("Welcome to Python File Handling")
    file.write("\nThis is the second line.")

print("Data written successfully.")


# Read from a file

with open("sample.txt", "r") as file:
    content = file.read()

print("File Content:")
print(content)


# Append new data

with open("sample.txt", "a") as file:
    file.write("\nNew line added.")

print("Data appended successfully.")