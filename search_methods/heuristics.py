import sokoban.map as Map

# Heuristic function for the IDA* algorithm
def Manhattan(state: Map):
    total_distance = 0
    for box in state.boxes.values():
        min_distance = min(
            abs(box.x - tx) + abs(box.y - ty)
            for tx, ty in state.targets
        )
        total_distance += min_distance
    return total_distance