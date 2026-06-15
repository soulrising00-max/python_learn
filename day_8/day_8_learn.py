# Day 8 Learn
# Topic: Lists: mutation, slicing, methods
# Study Task: Python docs — "List" data type section. 30 min.
k1 = [2, 3, 4, 5, 6,3, 7]
print(k1)

print(k1.index(3))
print(k1.index(3,2))
k1.append(k1[0])
print(k1)
k1.pop(0)
print(k1)
# append
k1.append(10)
print(k1)
# extend
k1.extend((8, 5, 6, 7))
print(k1)
# pop
k1.pop(-2)
print(k1)
# sort
k1.sort()
print(k1)
# reverse sort
k1.sort(reverse=True)
print(k1)
# copy
k2=k1.copy()
print(k2,k1)
p=print
fruits = ["orange", "apple", "pear", "banana", "kiwi", "apple", "banana"]
p("count(apple): ",fruits.count("apple"))

p(fruits.count("tangerine"))

p("index : ",fruits.index("banana"))

p("index(reverse): ",fruits.index("banana", 4))  # Find next banana starting at position 4
p(fruits)

fruits.reverse()
p(fruits)

fruits.append("grape")
p(fruits)

fruits.sort()
p(fruits)

fruits.pop()
p(fruits)
