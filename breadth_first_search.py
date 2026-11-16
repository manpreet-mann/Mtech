
# Breadth First Search (BFS)

from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque()

    visited.add(start)
    queue.append(start)

    while queue:
        vertex = queue.popleft()
        print(vertex, end=" ")

        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)


# Graph representation
# graph = {
#     'A': ['B', 'C'],
#     'B': ['D', 'E'],
#     'C': ['F'],
#     'D': [],
#     'E': ['F'],
#     'F': []
# }
n = int(input("Enter number of vertices: "))
graph = {}
# Take vertex names
for i in range(n):
    vertex = input("Enter vertex name: ")
    graph[vertex] = []
# Take number of edges
e = int(input("Enter number of edges: "))
# Take connections
for i in range(e):
    u, v = input("Enter edge (two vertices): ").split()

    graph[u].append(v)
    graph[v].append(u)

# Take starting vertex
start = input("E~nter starting vertex: ")

print("BFS Traversal:")
bfs(graph, start)
