# Day 10 Tasks
# Problems:
# 1. Given two lists, find common elements using set operations (no loops).

list_a = [1, 2, 3, 4, 5]
list_b = [4, 5, 6, 7, 8]
list_a = set(list_a)
list_b = set(list_b)
list1 = list_a.intersection(list_b)
print(list1)

# 2. Find elements in list A not in list B.

list_c = [10, 20, 30, 40, 50]
list_d = [20, 40]
list_c = set(list_c)
list_d = set(list_d)
list2 = list_c.difference(list_d)
print(list2)

# 3. Write a function that deduplicates a list while preserving order (sets alone won't
# preserve order — solve it).
data = [1, 2, 1, 3, 2, 4, 3, 5]

def dedup(x):
    seen = set()
    added = []
    for i in x:
        if i not in seen:
            seen.add(i)
            added.append(i)
    return added
print(dedup(data))

# Output Spec: All three. The order-preserving dedup must be verifiably
# order-preserving.
