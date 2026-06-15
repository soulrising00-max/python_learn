# Day 14 Learn
# Topic: Execution, Scope & Logic
# Study Task: Real Python — "Python Scope & the LEGB Rule"
# (https://realpython.com/python-scope-legb-rule/) and "Defining Your Own Python
# Function" (https://realpython.com/defining-your-own-python-function/)

# Given a global variable x = 10 and a function that defines a local x = 20, predict and return the value of x seen inside the function.
# Input
# x = 10 (global), local x = 20 inside function
# Expected Output
# 20
x = 10


def loc():
    x = 20
    return x


print(x)
k = loc()
print(k)
