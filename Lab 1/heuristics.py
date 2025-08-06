def prim_mst_cost(graph, nodes):
    import heapq

    nodes = list(nodes)
    if not nodes:
        return 0

    visited = set()
    total = 0
    heap = []

    start = nodes[0]
    visited.add(start)

    for j in nodes:
        if j != start:
            heapq.heappush(heap, (graph[start][j], j))

    while heap:
        cost, city = heapq.heappop(heap)
        if city not in visited:
            visited.add(city)
            total += cost
            for j in nodes:
                if j not in visited:
                    heapq.heappush(heap, (graph[city][j], j))

    return total