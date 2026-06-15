# Day 4 Tasks

# A function is a first-class object because
# - it can be passed as argument to another function.
# - it can be given to a variable
# - can be utilised inside lists or dicts


# Problems:
# 1. Write a function that accepts another function as an argument and calls it.


def multiply(p):
    return p * 15


def power(m, l):
    return m(l)


print(power(multiply, 6))

# 2. Write a function that *returns* a function.


def greet(name):
    def nam():
        return f"Hello, {name}"

    return nam


k = greet("buddy")
print(k())

# Output Spec: Working `.py` file. You can explain in a comment at the top: "A function
# is first-class because ___." Fill it in without looking anything up.
