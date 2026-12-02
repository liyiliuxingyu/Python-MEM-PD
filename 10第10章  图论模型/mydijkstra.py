"""非负权邻接矩阵的 Dijkstra 算法。用 inf 表示没有边。"""

from math import inf


def shortest_paths(matrix, start):
    """返回各点的距离、前驱和按距离逐个确定的可达顶点。"""
    distances = [inf] * len(matrix)
    parents = [None] * len(matrix)
    distances[start] = 0
    pending = list(range(len(matrix)))
    order = []

    while pending:
        node = min(pending, key=distances.__getitem__)
        if distances[node] == inf:
            break
        pending.remove(node)
        order.append(node)
        for neighbor in pending:
            candidate = distances[node] + matrix[node][neighbor]
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                parents[neighbor] = node

    return distances, parents, order


def path_to(parents, target):
    path = []
    while target is not None:
        path.append(target)
        target = parents[target]
    return path[::-1]


def dijkstra(a, sb, db):
    """返回从 sb 到 db 的路径和距离。不可达时返回空路径和 inf。"""
    distances, parents, _ = shortest_paths(a, sb)
    path = path_to(parents, db) if distances[db] != inf else []
    return path, distances[db]


def Dijkstra_all_minpath(matrix, start):
    """打印从起点到其他可达顶点的最短路径，返回所有距离。"""
    distances, parents, order = shortest_paths(matrix, start)
    for node in order[1:]:
        route = "->".join(map(str, path_to(parents, node)))
        print(f"{node}: {route}")
    return distances


if __name__ == "__main__":
    a = [[0, 50, inf, 40, 25, 10], [50, 0, 15, 20, inf, 25],
         [inf, 15, 0, 10, 20, inf], [40, 20, 10, 0, 10, 25],
         [25, inf, 20, 10, 0, 55], [10, 25, inf, 25, 55, 0]]
    path, distance = dijkstra(a, 1, 3)
    print("最短路径为：", path, "最短距离为：", distance)
