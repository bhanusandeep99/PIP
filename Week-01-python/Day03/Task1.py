# Dictionary Example

student = {
    "Name": "Bhanu",
    "Age": 21,
    "Course": "Python"
}

# Display dictionary
print("Student Details:")
print(student)

# Access value using key
print("Name:", student["Name"])

# Add a new key-value pair
student["City"] = "Hyderabad"

# Update value
student["Age"] = 22

print("\nUpdated Dictionary:")
print(student)

# Display all keys
print("\nKeys:", student.keys())

# Display all values
print("Values:", student.values())

# Display key-value pairs
print("Items:", student.items())