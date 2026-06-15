# Day 9 Learn
# Topic: Dicts: CRUD operations and nested access
# Study Task: Python docs — "Mapping Types — dict". 30 min.

d1 = {200: "OK", 404: "Not Found"}
print(d1[200])

# Increment product stock:
# inventory["apple"] += 5
inventory = {"apple": 5}
print(inventory["apple"])
inventory["apple"] += 5
print(inventory["apple"])


request = {"user": "prince", "token": "abc123"}
print("token" in request)

# Count missing required fields
required = ["name", "email", "password"]

data = {"name": "Prince", "email": "a@gmail.com"}
n = 0
for req in required:
    if req not in data:
        n += 1
    else:
        pass
print(n)
# Reject duplicate usernames
users = {"john": 1, "alice": 2}

new_username = "john"
if new_username not in users:
    users[new_username] = 3
    print(users.keys())
elif new_username in users:
    print("user already exists")
# if checking guest
data = {}
if data.get("username") == None:
    print("guest")
# print using items
print(users.items())
del users["alice"]
print(users.items())
