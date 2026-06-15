def greet(name, greeting="Hello"):
    print(greeting, name)


# calling fucntion with position only
greet("hari", "hii")

# calling function with keyword only
greet(greeting="dear", name="rose")

# calling with mixed
greet("manu", greeting="hey")


# using *args
def summed(*nums):
    n = 0
    for num in nums:
        n += num
    return n


print(summed(2, 3, 4, 5, 6, 7, 8, 8))


# using **kwargs
def give(**words):
    print(words)


give(name="lovely", age=35, place="home")

# using *args and **kwargs
def addup(*numes,**details):
    j=0
    for i in numes:
        j+=i
    print(j,"=",details)

addup(45,55,65,nam="buger",price=100,calorie=300)
