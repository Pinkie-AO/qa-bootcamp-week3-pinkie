# A dictionary stores information using key-value pairs.

user = {
    "name": "Pinkie",
    "role": "QA Tester",
    "experience": "Beginner"
}

# Access a value using its key
print(user["name"])

# Use get() to safely access a key
print(user.get("role"))

# Try to access a key that does not exist
print(user.get("email"))

# Add a new key-value pair
user["location"] = "Kenya"

print(user)
