# Name: Animesh Bhawnani
# Roll Number: RU-25-10194
# Unit: 2 | Question: 2.3 - Fault-Tolerant Scientific Calculator and Logger

import math

class NegativeSqrtError(Exception):
    pass

def number():
    x = float(input("Enter a number: "))
    if not math.isfinite(x):
        raise ValueError("Enter a finite number.")
    return x

def calculate(op, a, b=None):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b
    if op == "^": return math.pow(a, b)
    if op == "log": return math.log10(a)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError
        return math.sqrt(a)

    angle = math.radians(a)
    if op == "sin": return math.sin(angle)
    if op == "cos": return math.cos(angle)
    if op == "tan":
        if a % 180 == 90:
            raise ValueError("Tangent is undefined at this angle.")
        return math.tan(angle)
    raise ValueError("Unknown operation.")

history = []
print("Use degrees for angles and base 10 for log.")
while True:
    op = input("\n+ - * / ^ sqrt log sin cos tan history exit\nChoice: ").strip().lower()
    if op == "exit":
        break
    if op == "history":
        print("\n".join(history) or "No valid calculations yet.")
        continue

    status = "Failed"
    try:
        if op not in "+ - * / ^ sqrt log sin cos tan".split():
            raise ValueError("Unknown operation.")
        a = number()
        if op in "+-*/^":
            b = number()
            expression = f"{a:g} {op} {b:g}"
            result = calculate(op, a, b)
        else:
            result = calculate(op, a)
            expression = f"{op}({a:g})"
        if not math.isfinite(result):
            raise OverflowError
    except NegativeSqrtError:
        print("Square root needs a non-negative number.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except OverflowError:
        print("Result is too large.")
    except ValueError as error:
        print("Invalid input:", error)
    else:
        entry = f"{expression} = {result:.12g}"
        print(entry)
        history.append(entry)
        status = "Success"
    finally:
        print(f"Audit: {status} | Valid calculations: {len(history)}")
