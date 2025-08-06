import math
import random
from heuristics import compute_conflicts, random_state

def simulated_annealing(n=8, T=1000, cooling=0.99):
    current = random_state(n)
    current_conflicts = compute_conflicts(current)

    while T > 0.1 and current_conflicts > 0:
        col = random.randint(0, n - 1)
        new_row = random.randint(0, n - 1)
        while new_row == current[col]:
            new_row = random.randint(0, n - 1)

        neighbor = list(current)
        neighbor[col] = new_row
        neighbor_conflicts = compute_conflicts(neighbor)

        delta = neighbor_conflicts - current_conflicts

        if delta < 0 or random.random() < math.exp(-delta / T):
            current = neighbor
            current_conflicts = neighbor_conflicts

        T *= cooling

    return current if current_conflicts == 0 else None
