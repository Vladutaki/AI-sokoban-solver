import random
import math
import time
from sokoban.map import Map

# Simulated Annealing algorithm implementation
def simulated_annealing(start_state: Map, heuristic_function,
                        T_max=1000.0, T_min=0.01, alpha=0.995, max_steps=100000, timeout=300):
    # Initialize the search with the start state and heuristic function
    random.seed(0)

    start_time = time.time()

    # Initialize the current state and cost
    current_state = start_state.copy()
    current_cost = heuristic_function(current_state)

    # Initialize temperature and steps
    T = T_max
    steps = 0

    # Initialize the path
    path = [current_state.copy()]
    best_solution_path = None

    # Main loop of the simulated annealing algorithm
    while T > T_min and steps < max_steps:
        if time.time() - start_time > timeout:
            print("Timed out.")
            break

        # Check if the current state is the goal
        if current_state.is_solved():
            best_solution_path = list(path)
            break

        # Generate a random neighbour
        neighbours = current_state.get_neighbours()
        if not neighbours:
            break

        # Select a random neighbour and calculate its cost
        next_state = random.choice(neighbours)
        next_cost = heuristic_function(next_state)

        delta = next_cost - current_cost

        # If the next state is better, or if we accept a worse state based on temperature
        if delta < 0 or random.random() < math.exp(-delta / T):
            current_state = next_state
            current_cost = next_cost
            path.append(current_state.copy())

        # If the current state is not the goal, we can also add it to the path
        T *= alpha
        steps += 1

    # If we found a solution, return the path
    if best_solution_path is not None:
        return best_solution_path
    else:
        return None