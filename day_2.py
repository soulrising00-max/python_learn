# Day 2
def function():
    value = 42

    def closure():
        print(f"The value is: {value}!")

    return closure


reveal_number = function()
reveal_number()


# *args
def calc(*args):
    return sum(args) / len(args)


# *args = tuple
print(calc(3, 4, 5, 6, 7, 8, 9, 10))


# **kwargs = dictionary
def report(**kwargs):
    print("Report:")
    for key, value in kwargs.items():
        print(f" - {key.capitalize()}: {value}")


report(name="Keyboard", price=19.99, quantity=5, category="PC Components")


# Both **kwargs and *
def doit(*args, **kwargs):
    print(args)
    print(kwargs)


doit(1, 2, 3, one=1, two=2, three=3)
