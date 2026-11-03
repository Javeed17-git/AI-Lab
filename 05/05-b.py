
def hill_climbing(graph, values, initial_state):

    # Check whether initial state exists
    if initial_state not in graph:
        print("Invalid initial state")
        return

    current = initial_state

    # Hill Climbing
    while graph[current]:

        best_neighbour = current

        # Find the neighbour with the highest value
        for neighbour in graph[current]:

            if values[neighbour] > values[best_neighbour]:
                best_neighbour = neighbour

        # Stop if no better neighbour exists
        if best_neighbour == current:
            break

        # Move to the best neighbour
        else:
            current = best_neighbour

    # Display final state and value
    print("Final state:", current)
    print("Final value:", values[current])


# Input graph
graph = eval(input("Enter graph: "))

# Input values
values = eval(input("Enter values: "))

# Input initial state
initial_state = input("Enter initial state: ").strip().strip("'\"")

# Execute Hill Climbing
print("\nHill Climbing Result:")
hill_climbing(graph, values, initial_state)