import math
from heuristics import prim_mst_cost

def rbfs_tsp(graph, start):
    n = len(graph)

    class Node:
        def __init__(self, path, g):
            self.path = path
            self.g = g
            self.h = self.heuristic()
            self.f = max(self.g + self.h, float('-inf'))

        def heuristic(self):
            unvisited = set(range(n)) - set(self.path)
            if not unvisited:
                return graph[self.path[-1]][start]

            curr_city = self.path[-1]
            to_nearest = min(graph[curr_city][city] for city in unvisited)
            mst_cost = prim_mst_cost(graph, unvisited)
            to_start = min(graph[city][start] for city in unvisited)

            return to_nearest + mst_cost + to_start

    def rbfs(node, f_limit):
        if len(node.path) == n:
            return node.path + [start], node.g + graph[node.path[-1]][start], True

        successors = []
        for city in range(n):
            if city not in node.path:
                new_path = node.path + [city]
                new_g = node.g + graph[node.path[-1]][city]
                child = Node(new_path, new_g)
                successors.append(child)

        if not successors:
            return None, math.inf, False

        for s in successors:
            s.f = max(s.f, node.f)

        while successors:
            successors.sort(key=lambda x: x.f)
            best = successors[0]
            if best.f > f_limit:
                return None, best.f, False
            alternative = successors[1].f if len(successors) > 1 else math.inf
            result, best.f, found = rbfs(best, min(f_limit, alternative))
            if found:
                return result, best.f, True

        return None, math.inf, False

    root = Node([start], 0)
    result, _, found = rbfs(root, math.inf)
    return (result,_) if found else None
