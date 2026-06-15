# Day 1
def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    return a / b


def mod(a, b):
    return a % b


a = 15
b = 3

k = add(a, b)
l = sub(a, b)
z = mul(a, b)
x = div(a, b)
c = mod(a, b)
print(f"a + b = {k}")
print(f"a - b = {l}")
print(f"a * b = {z}")
print(f"a / b = {x}")
print(f"a % b = {c}")
