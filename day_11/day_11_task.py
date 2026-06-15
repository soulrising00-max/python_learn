# Day 11 Tasks
# Problems:
# 1. Write a function returning 3 values as a tuple; unpack at the call site into named
# variables.


def unpack(x, y, z):
    return (x, y, z)

name = "Prince"
age = 23
city = "Kochi"
print(unpack(name,age,city))
a, b, c = unpack(name, age, city)
print(a,b,c)
# 2. Use a tuple as a dict key — write a function that maps `(row, col)` pairs to
# values.

grid = {(0, 0): "Start", (0, 1): "API", (1, 0): "DB"}

row = 0
col = 1
def maps(row,col,grid):
    return grid.get((row,col))

print(maps(row,col,grid))  

# 3. Write a comment explaining in your own words: when is a tuple correct and a list
# wrong?
#tuple is correct when one wants the variable to be immutable. tuple prevents accidentaly changing values.
#list can be used where the values need to be updated constantly.

# Output Spec: Working file plus your written explanation. No looking up the answer for
# the explanation.
