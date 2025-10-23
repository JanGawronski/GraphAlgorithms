from queue import PriorityQueue

def solution(E: list[tuple[int, int, int]], s: int, t: int) -> int | None:
    graph = {}

    for u, v, w in E:
        graph[u] = graph.get(u, []) + [(v, w)]
        graph[v] = graph.get(v, []) + [(u, w)]
        
    distance = {s: float('inf')}
    visited  = set([s])

    Q = PriorityQueue()
    
    Q.put((-distance[s], s))

    while not Q.empty():
        _, v = Q.get()

        if v == t:
            return distance[t]
    
        for neighbour, weight in graph[v]:
            if neighbour not in visited or distance[neighbour] < min(distance[v], weight):
                visited.add(neighbour)
                distance[neighbour] = min(distance[v], weight)
                Q.put((-distance[neighbour], neighbour))

def main():
    from dimacs import loadWeightedGraph, readSolution
    from pathlib import Path

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "clique5"
    _, E = loadWeightedGraph(str(file))
    s = 1
    t = 2
    print(E)

    print(readSolution(file))
    print(solution(E, s, t))


if __name__ == "__main__":
    main()