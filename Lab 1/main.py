from tsp_astar import a_star_tsp
from tsp_rbfs import rbfs_tsp

graph = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

start_city = 0
path, cost = a_star_tsp(graph, start_city)

print("Via A* algorithm :")
print("Path:", path)
print("Cost:", cost)

start_city = 0

path1,cost1 = rbfs_tsp(graph, start_city)
print("Via RBFS algorithm :")
print("Path:", path1)
print("Cost:", cost1)
