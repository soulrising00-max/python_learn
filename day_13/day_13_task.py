# Day 13 Tasks
# Problems:
# 1. Use `enumerate` to print each item in a list with its 1-based index.

files = ["api.py", "db.py", "main.py"]
for i,j in enumerate(files,start=1):
    print(i,j)

# 2. Use `zip` to combine two lists into a list of tuples, then convert to a dict.


names = ["Alice", "Bob", "Charlie"]
scores = [90, 85, 95]
k1=dict(zip(names,scores))
print(k1)

# 3. Use `sorted` with a custom key function to sort a list of user dicts by age.
users = [
    {"name": "Alice", "age": 32},
    {"name": "Bob", "age": 24},
    {"name": "Charlie", "age": 28},
]
k2=sorted(users,key=lambda x:x["age"])
print(k2)

# Output Spec: One file. No manual index tracking. No manual pairing with loops.
