# Day 5 Tasks
# Problems:
# From scratch, no help:
# 1. Write `filter_and_sum(numbers, threshold)` — filters out values below threshold,
# returns sum of the rest.


def filter_and_sum(numbers,threshold):
    num=filter(lambda x: threshold<x,numbers)
    return sum(num)
tes=[2,3,4,5,6,7]
print(filter_and_sum(tes,5))


# 2. Write `apply_all(funcs, value)` — takes a list of functions and a value, applies
# each in sequence, returns final result.

def apply_all(funcs,value):
    for fun in funcs:
        value=fun(value)
    return value

print(apply_all(funcs = [lambda x: x + 2, lambda x: x * 3, lambda x: x - 5],value = 4))

# 3. Write `make_multiplier(n)` — returns a function that multiplies its argument by n.

def make_multiplier(n):
    def multiply(k):
        s= k*n
        return s
    return multiply


times3 = make_multiplier(3)
print(times3(5))

# Output Spec: All three work correctly. You can explain every line if asked. If you
# cannot write any one of them without help, Day 5 repeats tomorrow.
