from hill_climbing import hill_climbing
from sim_annealing import simulated_annealing

solution = hill_climbing()
if solution:
    print("Hill Climbing Solution:", solution)
else:
    print("No solution found.")

solution = simulated_annealing()
if solution:
    print("Simulated Annealing Solution:", solution)
else:
    print("No solution found.")
