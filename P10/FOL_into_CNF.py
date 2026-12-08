
import re

def convert_cnf(s):

    s = re.sub(r'\s+', '', s)

    # Case 1: Implication Elimination
    m = re.fullmatch(r'([A-Za-z]\w*\(\w+\))->([A-Za-z]\w*\(\w+\))', s)
    if m:
        a, b = m.groups()
        return "~" + a + " | " + b

    # Case 2: De Morgan's Law
    m = re.fullmatch(r'~\(([A-Za-z]\w*\(\w+\))&([A-Za-z]\w*\(\w+)\)\)', s)
    if m:
        a, b = m.groups()
        return "~" + a + " | ~" + b

    # Case 3: Existential Quantifier and Skolemization
    m = re.fullmatch(
        r'forall([a-z])exists([a-z])([A-Za-z]\w*)\(\1,\2\)', s
    )
    if m:
        x, y, p = m.groups()
        return p + "(" + x + ", f(" + x + "))"

    # Case 4: Nested Quantifiers and Skolemization
    m = re.fullmatch(
        r'forall([a-z])\(([A-Za-z]\w*)\(\1\)->exists([a-z])'
        r'\(([A-Za-z]\w*)\(\3\)&([A-Za-z]\w*)\(\1,\3\)\)\)', s
    )
    if m:
        x, p, y, q, r = m.groups()
        return ("(~" + p + "(" + x + ") | " +
                q + "(f(" + x + "))) & (~" +
                p + "(" + x + ") | " +
                r + "(" + x + ", f(" + x + ")))")

    # Case 5: Biconditional Elimination
    m = re.fullmatch(
        r'([A-Za-z]\w*\(\w+\))<->([A-Za-z]\w*\(\w+\))', s
    )
    if m:
        a, b = m.groups()
        return "(~" + a + " | " + b + ") & (~" + b + " | " + a + ")"

    return "Expression not supported"


# Main program
expression = input("Enter first-order logic expression: ")

result = convert_cnf(expression)

print("CNF:", result)
