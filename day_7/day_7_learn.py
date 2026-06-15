# Day 7 Learn
# Topic: Review and gap close
# Study Task: Reread your own code from Days 1–6. Note every line you cannot explain. 30
# min.



#revision only 
# Write a function `greet(name, greeting="Hello")` and call it 3 ways: positional only, keyword only, mixed.
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}"

print(greet("prince","bro"))
print(greet(greeting="hi",name="sol"))
print(greet(name="bol"))
# Write a function that takes `*args` and returns their sum.
def add(*args):
    return sum(args)
print(add(2,3,4,5,5,6,7))
# Write a function that takes `**kwargs` and prints each key-value pair.
def give(**kwargs):
    return kwargs
print(give(added=3,given=4))