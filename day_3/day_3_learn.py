# Day 3 Learn
# Topic: Return values and scope
# Study Task: Python docs — "Scopes and Namespaces". 30 min.
t = (10, 20, 30)

a, _, c = t
print(a)
print(c)


def greeting(word):
    def greet(name):
        return f"{word},{name}"

    return greet


b = greeting("hello")

print(b("prince"))


def count():
    c = 0

    def added():
        nonlocal c
        c += 1
        return c

    return added


k = count()

print(k())
print(k())
print(k())
print(k())


# Write a function that accepts a log prefix (like "ERROR" or "INFO") and returns another function that logs messages using that prefix.
def logger(error):
    def log(error_reason):
        x = error + ":" + error_reason
        return x

    return log


error_log = logger("ERROR")
print(error_log(" db failed"))


# Write a function that creates a request counter. Each time the returned function is called, it should increase and return the count.
def cou():
    i = 0

    def coun():
        nonlocal i
        i += 1
        return i

    return coun


reques = cou()

print(reques())
print(reques())
print(reques())


# Write a function that accepts a user role (admin, editor, etc.) and returns another function that checks whether a requested action is allowed.
def userrole(typ):
    def action():
        if typ == "admin":
            return "allowed"
        elif typ == "editor":
            return "part allowed"
        elif typ == "guest":
            return "Denied"
        else:
            pass

    return action


gm = userrole(input())
print(gm())


# Write a function that accepts a maximum retry count and returns another function that simulates retry attempts.


def tried():
    n = 0

    def retry(s):
        nonlocal n
        n += 1
        return n

    return retry


f = tried()
print(f(1))
print(f(2))
# Write a function that accepts a tax or discount percentage and returns another function that applies it to prices.


# Build a function create_user_session() that:

# stores a private request counter using a closure
# increments it every API call
# also increments a global application-wide counter
# calculates temporary request cost locally
s=0
def create_user_session():
    n=0
    s = 0
    def user_api(dil):
        nonlocal n
        n+=1
        global s
        s+=1
        req_cost=dil
        return n,s,dil
    return user_api

fr=create_user_session()
print(fr(23))
print(fr(5))
print(fr(6))
print(fr(8))
