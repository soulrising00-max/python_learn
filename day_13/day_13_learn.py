# Day 13 Learn
# Topic: Built-ins: map, filter, zip, enumerate, sorted, next
# Study Task: Python docs — "Built-in Functions" (only the five above). 30 min.

iter=1,2,3,4,5
def enumerate(iter, start=0):
    n = start
    for elem in iter:
        yield n, elem
        n += 1

k = enumerate(iter)
print(next(k))
print(next(k))
for item in k:
    print(item)

# map
k1=map(lambda x: x + 3, iter)
for item in k1:
    print(item)
# Convert a list of temperatures from Celsius to kelvin
cel=28,27,23,25,30
k2=map(lambda x:x+273,cel)
for item in k2:
    print(item)
# Given ["1", "2", "3"], convert all elements to integers.
lis=["1", "2", "3"]
k3=map(lambda x:int(x), lis)
for item in k3:
    print(item)
lis1=["d1","d2","d3","d4","d5"]
k4=map(lambda x: x+".txt",lis1)
for item in k4:
    print(item)

# filter()
result = filter(lambda x: x % 2 == 0, iter)

print(list(result))
# Keep filenames ending with .csv.
lis2=["d6.xlsx","d7.csv","d8.xlsx","d9.txt","d10.csv"]
k5=filter(lambda x:".csv" in x,lis2)
for item in k5:
    print(item)

# zip
# Combine employee names with salaries.
lis3=[15000,18000,17000,32000,45000,100000]
lis4=["davy","kuly","beauty","sani","brooi"]
k6=zip(lis3,lis4)
for item in k6:
    print(item)

# Create a dictionary from two lists using zip.
k6 = dict(zip(lis3, lis4))
print(k6)

# enumerate
# Print numbered filenames.
files = ["a.txt", "b.txt"]
k7=enumerate(files)
print(type(k7))
for item in k7:
    print(item)

# Find the index of all negative numbers.
numbers = [5, -2, 8, -7, 10, -1]
k8 = enumerate(numbers)
for index, value in k8:
    if value<0:
        print(index)

# sorted
files = ["z.txt", "a.txt", "m.txt"]
k9=sorted(files)
print(k9)

api_times = [340, 120, 560, 90]
k10=sorted(api_times)
print(k10)

names = ["john", "al", "christopher", "amy"]
k11= sorted(names, key=len)
print(k11)

# Sort by the score (second value).
users = [("alice", 45), ("bob", 20), ("charlie", 90)]
k12=sorted(users,key=lambda x:x[1])
print(k12)


# next()
def squares():
    for i in range(1, 5):
        yield i * i


g = squares()
print(next(g))
print(next(g))
print(next(g))
