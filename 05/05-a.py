
import heapq
import ast

def a_star(graph, heuristic, start, goal):

    if start not in graph:
        print("Invalid start node")
        return

    if goal not in graph:
        print("Goal node does not exist")
        return

    OPEN = []
    g = {node: float('inf') for node in graph}
    parent = {node: None for node in graph}
    visited = set()

    g[start] = 0
    heapq.heappush(OPEN, (heuristic[start], start))

    while OPEN:

        f, current = heapq.heappop(OPEN)

        if current in visited:
            continue

        if current == goal:

            path = []
            node = goal

            while node is not None:
                path.append(node)
                node = parent[node]

            path.reverse()

            print("Path:", " -> ".join(path))
            print("Total cost:", g[goal])
            return

        visited.add(current)

        for neighbour, cost in graph[current].items():

            tentative_g = g[current] + cost

            if tentative_g < g[neighbour]:

                g[neighbour] = tentative_g
                parent[neighbour] = current

                visited.discard(neighbour)

                f = g[neighbour] + heuristic[neighbour]

                heapq.heappush(OPEN, (f, neighbour))

    print("No path exists")


# Take graph as input
print("Enter graph:")
graph = ast.literal_eval(input())

# Take heuristic as input
print("Enter heuristic:")
heuristic = ast.literal_eval(input())

# Take start and goal as input
start = ast.literal_eval(input("Enter start: "))
goal = ast.literal_eval(input("Enter goal: "))

# Execute A*
print("\nA* Search Result:")
a_star(graph, heuristic, start, goal)


# {'A': {'B': 1, 'C': 2, 'H': 7}, 'B': {'D': 4, 'E': 6}, 'C': {'F': 3, 'G': 2}, 'D': {'E': 7}, 'E': {}, 'F': {'H': 1}, 'G': {'H': 2}, 'H': {}}
# {'A': 5, 'B': 3, 'C': 4, 'D': 2, 'E': 6, 'F': 3, 'G': 1, 'H': 0}


# input 6:
#     {'A': {'B': 2}, 'B': {'A': 2}, 'C': {}}
#     {'A': 2, 'B': 1, 'C': 0}
