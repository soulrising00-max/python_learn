# Day 7 Tasks
# Problems:
# 1. Rewrite the Day 5 mastery test from memory with no reference to your previous
# solution.
# Output Spec: New clean file. Compare with Day 5. Every line matches in intent if not
# syntax.


# Write `filter_and_sum(numbers, threshold)` — filters out values below threshold, returns sum of the rest.
def filter_and_sum(numbers, threshold):
    return sum(filter(lambda x: x > threshold, numbers))


k = 2, 3, 4, 5, 6, 7, 8
print(filter_and_sum(k, 4))


# Write `apply_all(funcs, value)` — takes a list of functions and a value, applies each in sequence, returns final result.
def apply_all(funcs, value):
    for fun in funcs:
        value = fun(value)
    return value


d = [lambda x: x + 3, lambda x: x * 4, lambda x: x - 1]
print(apply_all(d, 3))


# Write `make_multiplier(n)` — returns a function that multiplies its argument by n.
def make_multiplier(n):
    def multiply(a):
        return a * n

    return multiply


d1 = make_multiplier(3)
print(d1(4))
