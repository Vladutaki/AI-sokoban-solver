import time
from sokoban.map import Map

# IDA* algorithm implementation
def ida_star(start_state: Map, heuristic_function):
    # Search function for IDA*
    def search(path, visited_set, g, bound):
        if time.time() - start_time > 300:
            return "TIMEOUT"

        # Calculate the cost of the current path
        node = path[-1]
        f = g + heuristic_function(node)

        # If the cost exceeds the bound, return the cost
        if f > bound:
            return f

        # If the node is the goal, return "FOUND"
        if node.is_solved():
            return "FOUND"

        # Initialize the minimum bound to infinity
        min_bound = float('inf')

        # Iterate through the neighbors of the current node
        for neighbor in sorted(node.get_neighbours(), key=heuristic_function):
            if time.time() - start_time > 300:
                return "TIMEOUT"

            neighbor_str = str(neighbor)

            # Check if the neighbor has already been visited
            if neighbor_str not in visited_set:
                path.append(neighbor)
                visited_set.add(neighbor_str)
                temp = search(path, visited_set, g + 1, bound)
                if temp == "FOUND":
                    return "FOUND"
                if temp == "TIMEOUT":
                    return "TIMEOUT"
                if temp < min_bound:
                    min_bound = temp
                path.pop()
                visited_set.remove(neighbor_str)

        return min_bound

    # Initialize the search with the start state and heuristic function
    start_time = time.time()
    bound = heuristic_function(start_state)
    path = [start_state]
    visited_set = {str(start_state)}

    # Start the IDA* search loop
    while True:
        t = search(path, visited_set, 0, bound)
        if t == "FOUND":
            end_time = time.time()
            return path
        if t == "TIMEOUT":
            return None
        if t == float('inf'):
            print("No solution")
            return None
        bound = t
