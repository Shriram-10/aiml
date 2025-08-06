import heapq
from heuristics import prim_mst_cost


def a_star_tsp(graph, start):
    n = len(graph)
    
    class Node:
        def __init__(self, path, g):
            self.path = path  # list of cities visited
            self.g = g        # cost so far
            self.h = self.heuristic()
            self.f = self.g + self.h

        def heuristic(self):
            unvisited = set(range(n)) - set(self.path)
            if not unvisited:
                return graph[self.path[-1]][start]  # only return-to-start

            # Step 1: cost from current to nearest unvisited
            curr_city = self.path[-1]
            to_nearest = min(graph[curr_city][city] for city in unvisited)

            # Step 2: MST cost over unvisited cities
            mst_cost = prim_mst_cost(graph, unvisited)

            # Step 3: return-to-start cost from *some* unvisited city (underapprox)
            to_start = min(graph[city][start] for city in unvisited)

            return to_nearest + mst_cost + to_start


        def __lt__(self, other):  # for priority queue
            return self.f < other.f

    start_node = Node([start], 0)
    frontier = [start_node]

    while frontier:
        node = heapq.heappop(frontier)
        if len(node.path) == n:
            # complete path, return to start
            total_cost = node.g + graph[node.path[-1]][start]
            return node.path + [start], total_cost

        for city in range(n):
            if city not in node.path:
                new_path = node.path + [city]
                new_g = node.g + graph[node.path[-1]][city]
                heapq.heappush(frontier, Node(new_path, new_g))

    return None
