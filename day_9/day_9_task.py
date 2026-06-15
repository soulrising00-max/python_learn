# Day 9 Tasks
# Problems:
# 1. Given a list of 5 hardcoded user dicts `{name, age, email}`, write a function that
# returns only users over age 25.
users = [
    {"name": "dora", "age": 25, "email": "dora@gmail.com"},
    {"name": "liya", "age": 15, "email": "liya@gmail.com"},
    {"name": "manu", "age": 35, "email": "manu@gmail.com"},
    {"name": "diya", "age": 17, "email": "diya@gmail.com"},
    {"name": "mary", "age": 75, "email": "mary@gmail.com"},
]


def user(age):
    users = []
    for ag in age:
        if ag["age"] >= 25:
            users.append(ag)
    return users


print(user(users))

# 2. Write a function that takes a dict and a key path like `["address","city"]` and
# safely returns the nested value or None.

data = {"address": {"city": "Kochi", "pincode": 682001}}

key_path = ["address", "city"]


def funny(data, key_path):
    current = data
    for path in key_path:
        if type(current) is not dict:
            current = None
            break
        current = current.get(path)

    return current


print(funny(data=data, key_path=key_path))

# Expected output: "Kochi", Input: key_path = ["address", "country"] -Expected output: None

# 3. Write a function that merges two dicts, with the second taking priority on
# conflicts.

dict1 = {"name": "Prince", "age": 23, "city": "Kochi"}

dict2 = {"age": 24, "email": "prince@test.com"}


def adder(d1, d2):
    dict3 = d1 | d2
    return dict3


print(adder(dict1, dict2))

# Expected output:
# {
#     "name": "Prince",
#     "age": 24,
#     "city": "Kochi",
#     "email": "prince@test.com"
# }

# Output Spec: All three working. The nested access function must not crash on missing
# keys.
