graph = {
    'Bodega': {'A': 7, 'B': 9, 'C': 14},
    'A': {'B': 10, 'D': 15},
    'B': {'C': 2, 'D': 11},
    'C': {'E': 9},
    'D': {'E': 6},
    'E': {}
}

def dijkstra(graph, start):
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    visited = set()
    prev = {}

    while len(visited) < len(graph):
        current = min(
            (node for node in graph if node not in visited),
            key=lambda node: dist[node]
        )

        visited.add(current)

        for neighbor, weight in graph[current].items():
            new_distance = dist[current] + weight
            if new_distance < dist[neighbor]:
                dist[neighbor] = new_distance
                prev[neighbor] = current

    return dist, prev

def reconstruir_camino(prev, start, end):
    path = []
    current = end
    while current != start:
        path.insert(0, current)
        current = prev[current]
    path.insert(0, start)
    return path

dist, prev = dijkstra(graph, 'Bodega')

for tienda in ['A', 'B', 'C', 'D', 'E']:
    camino = reconstruir_camino(prev, 'Bodega', tienda)
    print(f"Ruta más corta a Tienda {tienda}: {' -> '.join(camino)} (Distancia: {dist[tienda]} km)")
