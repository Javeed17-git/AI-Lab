
import re

def parse(s):
    s = s.strip()
    if '(' not in s:
        return s
    name, args = s.split('(', 1)
    args = args[:-1]
    parts = []
    depth = 0
    start = 0

    for i, c in enumerate(args):
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
        elif c == ',' and depth == 0:
            parts.append(args[start:i].strip())
            start = i + 1

    parts.append(args[start:].strip())
    return (name.strip(), [parse(x) for x in parts])


def is_var(x):
    return isinstance(x, str) and x[0].islower()


def apply(x, theta):
    if isinstance(x, str):
        while x in theta:
            x = theta[x]
        return x
    return (x[0], [apply(a, theta) for a in x[1]])


def occurs(v, x, theta):
    x = apply(x, theta)
    if x == v:
        return True
    if isinstance(x, tuple):
        return any(occurs(v, a, theta) for a in x[1])
    return False


def unify(x, y, theta):
    x = apply(x, theta)
    y = apply(y, theta)

    if x == y:
        return True

    if is_var(x):
        if occurs(x, y, theta):
            return False
        theta[x] = y
        return True

    if is_var(y):
        if occurs(y, x, theta):
            return False
        theta[y] = x
        return True

    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x[1]) != len(y[1]):
            return False

        for a, b in zip(x[1], y[1]):
            if not unify(a, b, theta):
                return False
        return True

    return False


# Main program
e1 = input("Enter first expression: ")
e2 = input("Enter second expression: ")

theta = {}

x = parse(e1)
y = parse(e2)

if unify(x, y, theta):
    print("MGU: theta =", theta)
    print("Result: Unification successful.")
else:
    print("Result: FAILURE")
