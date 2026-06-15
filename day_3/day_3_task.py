# Day 3 Tasks

# Problems:
# 1. Write a function that returns multiple values as a tuple; unpack them at the call
# site.


def comeback():
    x = 2
    y=3
    z=6
    return x,y,z


a, b, c = comeback()
print(a)
print(b)
print(c)

# 2. Write a function that defines a local variable with the same name as a global
# variable — predict and verify which one each scope sees.

x = "potato"


def scopetest():
    x = "lemon"
    return x


k = scopetest()
# x globally would give "potato", called by functiob gives "lemon"
print(k)
print(x)

# 3. Write a nested function that closes over a variable from the outer function and
# returns it.


def fun():
    l = 21

    def funny():
        nonlocal l
        l+=1
        return l

    return funny


g = fun()

print(g())
print(g())
print(g())

# Output Spec: A `.py` file with all three. At the top, write 3 comment lines predicting
# what each scope test will print before running.
