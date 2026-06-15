def total(*numbers):
    result = 0

    for i in numbers:
        result += i

    return result


print(total(2, 3, 4, 5, 5, 6, 7, 7))


def tot_names(*names):
    for name in names:
        print("hello", name)


tot_names("hari", "suku", "deli")


def details(**logs):
    d1 = logs
    print(d1)


details(name="prince", age=23, place="home")
