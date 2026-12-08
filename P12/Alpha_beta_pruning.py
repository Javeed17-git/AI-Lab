
import ast

def alpha_beta(node, alpha, beta, maximizing, pruned):

    if not isinstance(node, list):
        return node

    if maximizing:
        value = float('-inf')

        for i, child in enumerate(node):
            value = max(value, alpha_beta(child, alpha, beta, False, pruned))
            alpha = max(alpha, value)

            if alpha >= beta:
                pruned.extend(node[i+1:])
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):
            value = min(value, alpha_beta(child, alpha, beta, True, pruned))
            beta = min(beta, value)

            if beta <= alpha:
                pruned.extend(node[i+1:])
                break

        return value


# Main program
tree = ast.literal_eval(input("Enter game tree: "))

pruned = []

result = alpha_beta(tree, float('-inf'), float('inf'), True, pruned)

print("Optimal value:", result)

if pruned:
    print("Pruned branches:", pruned)
else:
    print("Pruned branches: None")
