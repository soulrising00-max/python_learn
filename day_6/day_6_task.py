# Day 6 Tasks
# Problems:
# 1. Build a small CLI calculator. Requirements:
# 2. Separate functions for add, subtract, multiply, divide.
# 3. A `calculate(op, a, b)` dispatcher function.
# 4. A `main()` function that calls everything. No globals. Clean input/output.
# Output Spec: Working calculator script. You typed every character. No copy-paste.


def main():
    def add(a, b):
        return a + b

    def sub(a, b):
        return a - b

    def mul(a, b):
        return a * b

    def div(a, b):
        return a / b

    oper = {"add": add, "sub": sub, "mul": mul, "div": div}

    def calculate(op, a, b):
        return oper[op](a, b)

    print(
        calculate(
            op=input("add/sub/mul/div only : "),
            a=int(input("first number : ")),
            b=int(input("second number : ")),
        )
    )

main()