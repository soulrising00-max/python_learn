# Day 8 Tasks
# Problems:
# 1. Write a function that takes a list and returns every other element using slicing.


def take(brac):
    return brac[0::2]


l1 = [1, 2, 3, 4, 5, 6, 1, 4, 7, 3, 7]
l2 = ["banana", "banana", "apple", "kiwi", "orange", "kiwi", "peer"]
print(l1)
print(l2)
print(take(l1))
print(take(l2))


# 2. Write a function that removes all duplicates from a list without using `set()`.
def rem_dup(sq):
    s = []
    for i in sq:
        if i not in s:
            s.append(i)
    return s


print(rem_dup(l1))
print(rem_dup(l2))

# 3. Write a function that rotates a list left by n positions.


def lefty(li, n):
    l1 = li[0:n]
    l2 = li[n:]
    return l2 + l1


print(lefty(l1, 2))
print(lefty(l2, 3))


# Output Spec: All three functions in one file, each tested with at least two different
# inputs.
