# Day 12 Tasks
# Problems:
# 1. Rewrite 3 explicit for-loops as list comprehensions (filter, transform, nested).
# a)Filter: Keep only even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
print(numbers)
result=[]
for num in numbers:
    if num%2==0:
        result.append(num)
print(result)

numbers=[num for num in numbers if num%2==0]
print(numbers)

# b)Transform: Convert milliseconds to seconds.
response_times = [100, 200, 300, 400]
print(response_times)
response=[]
for res in response_times:
    response.append(res/1000)
print(response)
response_times=[ x/1000 for x in response_times]
print(response_times)

# c)Nested Loop
# Generate all service-environment combinations.

services = ["api", "db"]
environments = ["dev", "prod"]
service_env=[]
for i in services:
    for j in environments:
        service_env.append(f"{i}-{j}")
print(service_env)
services=[f"{a}-{b}" for a in services for b in environments ]
print(services)
# 2. Write a list comprehension that builds a dict from two lists (use `zip`).

usernames = ["alice", "bob", "charlie"]
user_ids = [101, 102, 103]

z=zip(usernames,user_ids)
print(dict(z))

usernames=dict(zip(usernames,user_ids))
print(usernames)

# 3. Write a generator expression that lazily yields squares of even numbers up to 100 —
# verify it doesn't compute eagerly.

# Create a generator that yields squares of even numbers only
gen=(i*i for i in range(101) if i%2==0)
print(next(gen))

# Output Spec: All three in one file, original loop version and comprehension version
# side by side.
