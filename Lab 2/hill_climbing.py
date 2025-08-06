from heuristics import compute_conflicts, random_state

def get_best_neighbor(state):
    n = len(state)
    best_state = list(state)
    min_conflicts = compute_conflicts(state)

    for col in range(n):
        original_row = state[col]
        for row in range(n):
            if row != original_row:
                neighbor = list(state)
                neighbor[col] = row
                conflicts = compute_conflicts(neighbor)
                if conflicts < min_conflicts:
                    best_state = neighbor
                    min_conflicts = conflicts

    return best_state, min_conflicts

def hill_climbing(n=8, max_restarts=100):
    for _ in range(max_restarts):
        state = random_state(n)
        while True:
            next_state, next_conflicts = get_best_neighbor(state)
            if compute_conflicts(state) <= next_conflicts:
                break
            state = next_state
        if compute_conflicts(state) == 0:
            return state
    return None
