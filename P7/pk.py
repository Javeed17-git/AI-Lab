
from itertools import product

def check_entailment(KB, query, symbols):

    for values in product([True, False], repeat=len(symbols)):

        assignment = dict(zip(symbols, values))

        kb_true = all(eval(expr, {}, assignment) for expr in KB)

        if kb_true:
            query_true = eval(query, {}, assignment)

            if not query_true:
                print("\nNOT ENTAILED")
                print("Counterexample:", assignment)
                return

    print("\nENTAILED")


# Taking input
n = int(input("Enter number of KB statements: "))

KB = []
for i in range(n):
    KB.append(input("Enter KB statement: "))

symbols = input("Enter propositional symbols separated by space: ").split()

query = input("Enter query: ")

# Check entailment
check_entailment(KB, query, symbols)

