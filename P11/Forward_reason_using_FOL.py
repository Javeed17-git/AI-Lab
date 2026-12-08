
import re

def parse(s):
    name, args = s.strip().split('(', 1)
    return name.strip(), [x.strip() for x in args[:-1].split(',')]


def is_var(x):
    return x.islower()


def unify(a, b, theta):
    if is_var(a):
        if a in theta:
            return unify(theta[a], b, theta)
        theta[a] = b
        return True

    if is_var(b):
        if b in theta:
            return unify(a, theta[b], theta)
        theta[b] = a
        return True

    return a == b


def match(premises, facts, theta=None):
    if theta is None:
        theta = {}

    if not premises:
        return [theta]

    results = []

    for fact in facts:
        current = theta.copy()
        p = premises[0]

        if p[0] == fact[0] and len(p[1]) == len(fact[1]):
            valid = True

            for a, b in zip(p[1], fact[1]):
                if not unify(a, b, current):
                    valid = False
                    break

            if valid:
                results.extend(
                    match(premises[1:], facts, current)
                )

    return results


def apply(atom, theta):
    return (atom[0], [theta.get(x, x) for x in atom[1]])


def display(atom):
    return atom[0] + "(" + ", ".join(atom[1]) + ")"


def forward_chain(facts, rules, query):

    known = [parse(f) for f in facts]
    query = parse(query)
    derived = []

    if query in known:
        print("PROVED")
        print("Query already present as a fact.")
        return

    while True:
        new_added = False

        for premises, conclusion in rules:
            substitutions = match(premises, known)

            for theta in substitutions:
                new_fact = apply(conclusion, theta)

                if new_fact not in known:
                    known.append(new_fact)
                    derived.append(new_fact)
                    new_added = True

        if query in known:
            print("PROVED")
            print("Derived facts:")

            for fact in derived:
                print(display(fact))

            return

        if not new_added:
            break

    print("NOT PROVED")

    if derived:
        print("Derived facts:")
        for fact in derived:
            print(display(fact))


# Main program
n = int(input("Enter number of facts: "))
facts = []

for i in range(n):
    facts.append(input("Enter fact: "))

r = int(input("Enter number of rules: "))
rules = []

for i in range(r):
    rule = input("Enter rule (premises -> conclusion): ")
    left, right = rule.split("->")

    premises = [parse(x) for x in left.split("&")]
    conclusion = parse(right)

    rules.append((premises, conclusion))

query = input("Enter query: ")

forward_chain(facts, rules, query)
