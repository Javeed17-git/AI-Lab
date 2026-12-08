
def resolve(c1, c2):
    resolvents = set()

    for l in c1:
        opposite = l[1:] if l.startswith("~") else "~" + l

        if opposite in c2:
            r = (c1 - {l}) | (c2 - {opposite})

            if not any(("~" + x if not x.startswith("~") else x[1:]) in r for x in r):
                resolvents.add(frozenset(r))

    return resolvents


def resolution_prove(kb, query):
    clauses = set()

    for clause in kb:
        if "->" in clause:
            p, q = clause.split("->")
            clauses.add(frozenset({"~" + p.strip(), q.strip()}))
        else:
            clauses.add(frozenset(x.strip() for x in clause.split("|")))

    negated_query = "~" + query if not query.startswith("~") else query[1:]
    clauses.add(frozenset({negated_query}))

    while True:
        new_clauses = set()
        clause_list = list(clauses)

        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):
                resolvents = resolve(clause_list[i], clause_list[j])

                for r in resolvents:
                    if len(r) == 0:
                        return "PROVED"

                    if r not in clauses:
                        new_clauses.add(r)

        if not new_clauses:
            return "NOT PROVED"

        clauses.update(new_clauses)


# Main Program
n = int(input("Enter number of KB statements: "))

kb = []
for i in range(n):
    kb.append(input("Enter statement: "))

query = input("Enter query: ")

print("Result:", resolution_prove(kb, query))