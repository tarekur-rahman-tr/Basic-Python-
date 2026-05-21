student ={
    "name": "John Doe",
    "age": 21,
    "city": "New York"
}
print(type(student))
print(student["name"])  # Accessing value by key
print(student.get("age"))  # Another way to access value by key
student["age"] = 22  # Modifying value
student["major"] = "Computer Science"  # Adding new key-value pair
print("Updated student dictionary:", student)
