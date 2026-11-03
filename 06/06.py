
import random
import math

def objective(x):
    return (x - 3) ** 2

def generate_neighbour(current_state):
    return current_state + random.uniform(-1, 1)

def simulated_annealing(initial_state, initial_temperature,
                        cooling_rate, minimum_temperature,
                        maximum_iterations, random_seed):

    random.seed(random_seed)

    current_state = initial_state
    current_cost = objective(current_state)

    best_state = current_state
    best_cost = current_cost

    temperature = initial_temperature

    for iteration in range(maximum_iterations):

        if temperature <= minimum_temperature:
            break

        candidate_state = generate_neighbour(current_state)
        candidate_cost = objective(candidate_state)

        delta = candidate_cost - current_cost

        if delta < 0:
            accepted = True
        else:
            probability = math.exp(-delta / temperature)
            accepted = random.random() < probability

        if accepted:
            current_state = candidate_state
            current_cost = candidate_cost

            if current_cost < best_cost:
                best_state = current_state
                best_cost = current_cost

        temperature *= cooling_rate

    return best_state, best_cost


# Input in labelled format
initial_state = float(input("Initial State: "))
initial_temperature = float(input("Initial Temperature: "))
cooling_rate = float(input("Cooling Rate: "))
minimum_temperature = float(input("Minimum Temperature: "))
maximum_iterations = int(input("Maximum Iterations: "))
random_seed = int(input("Random Seed: "))

# Execute algorithm
best_state, best_cost = simulated_annealing(
    initial_state,
    initial_temperature,
    cooling_rate,
    minimum_temperature,
    maximum_iterations,
    random_seed
)

print("\nSimulated Annealing Result:")
print("Best State (x): {:.6f}".format(best_state))
print("Minimum Function Value: {:.8f}".format(best_cost))