# Use a minimizing heap for the priority queue
import heapq

def relax(u, v, weight, dist, parent):  # If path shorter from u, then update dist[v] and parent[v] to u path
    if dist[v] > dist[u] + weight:
        dist[v] = dist[u] + weight
        parent[v] = u
        return True

    return False


def dijkstra(graph, source):

    n = len(graph)

    # Initialize(G, s)
    dist = [float('inf')] * n
    parent = [None] * n

    dist[source] = 0

    # Create priority queue Q
    Q = [(0, source)]

    while Q:
        # Remove u with minimal dist(u) from Q
        current_dist, u = heapq.heappop(Q)

        # Ignore outdated entries that are not deleted after updating dist and parent
        if current_dist != dist[u]:
            continue

        # Scan all neighbors to see if there exists shorter path
        for v, weight in graph[u]:
            # Relax(u, v)
            if relax(u, v, weight, dist, parent):
                heapq.heappush(Q, (dist[v], v))

    return dist, parent



if __name__ == "__main__":

    # the input graph G = (V, E) is stored in an array of adjacency lists
    graph = [
        [(1, 6), (2, 1)],                                  # vertex a = 0
        [(0, 6), (3, 3), (4, 8)],                          # vertex b = 1
        [(0, 1), (4, 4), (6, 7)],                          # vertex c = 2
        [(1, 3), (4, 9), (5, 2)],                          # vertex d = 3
        [(1, 8), (2, 4), (3, 9), (5, 5), (7, 7)],          # vertex e = 4
        [(3, 2), (4, 5), (7, 0), (9, 5)],                  # vertex f = 5
        [(2, 7), (7, 0), (8, 2)],                          # vertex g = 6
        [(4, 7), (5, 0), (6, 0), (8, 4), (9, 9)],          # vertex h = 7
        [(6, 2), (7, 4), (9, 6)],                          # vertex i = 8
        [(5, 5), (7, 9), (8, 6)]                           # vertex j = 9
    ]


    dist, parent = dijkstra(graph, 0)

    print(dist)
    print(parent)