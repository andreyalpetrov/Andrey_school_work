"""
Задача: транспортная сеть из 10 городов (ориентированный граф).
Найти алгоритмом Дейкстры кратчайший маршрут между городами 1 и 10 и его длину.
"""

import heapq

# Рёбра графа (из рисунка): (откуда, куда, вес)
EDGES = [
    (1, 4, 2),
    (1, 3, 4),
    (1, 2, 3),
    (4, 5, 5),
    (4, 6, 2),
    (2, 6, 3),
    (3, 6, 6),
    (6, 5, 1),
    (5, 7, 6),
    (6, 7, 8),
    (6, 8, 7),
    (6, 9, 12),
    (9, 8, 6),
    (8, 10, 3),
    (7, 10, 4),
    (9, 10, 11),
]


def build_graph(edges):
    graph = {}
    for u, v, w in edges:
        graph.setdefault(u, []).append((v, w))
        graph.setdefault(v, [])
    return graph


def dijkstra(graph, start):
    INF = float('inf')
    dist = {node: INF for node in graph}
    prev = {node: None for node in graph}

    dist[start] = 0
    pq = [(0, start)]

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))

    return dist, prev


def restore_path(prev, start, finish):
    path = []
    cur = finish
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    return path if path and path[0] == start else []


def main():
    graph = build_graph(EDGES)
    dist, prev = dijkstra(graph, 1)

    print("Кратчайшие расстояния от города 1:")
    for node in sorted(dist):
        d = dist[node]
        print(f"  до {node}: {'inf' if d == float('inf') else d}")

    path = restore_path(prev, 1, 10)
    print("Маршрут:", " ".join(map(str, path)))
    print("Длина:", dist[10])


if __name__ == "__main__":
    main()
