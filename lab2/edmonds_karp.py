from queue import Queue

def Edmonds_Karp(V: int, E: list[tuple[int, int, int]], s: int, t: int) -> int:
    max_flow = 0

    G = [{} for _ in range(V + 1)]

    for u, v, w in E:
        G[u][v] = w


    while True:
        Q = Queue()
        Q.put((s, None))
        visited = set()
        parent = {}

        while not Q.empty():
            v, p = Q.get()
            visited.add(v)
            parent[v] = p
            if v == t:
                break
            for neighbour, flow in G[v].items():
                    if neighbour not in visited and flow > 0:
                        Q.put((neighbour, v))


        if t not in visited:
            break
        
        min_flow = float("inf")
        v = t
        while v != s:
            min_flow = min(min_flow, G[parent[v]][v])
            v = parent[v]


        v = t
        while v != s:
            G[parent[v]][v] -= min_flow
            G[v][parent[v]] = G[v][parent[v]] + min_flow if parent[v] in G[v] else min_flow
            v = parent[v]

        max_flow += min_flow

    return max_flow        

def main():
    from dimacs import loadDirectedWeightedGraph, readSolution
    from pathlib import Path

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "flow" / "clique5"
    print(f"Correct answer: {readSolution(str(file))}")
    V, E = loadDirectedWeightedGraph(str(file))

    print(f"Got: {Edmonds_Karp(V, E, 1, V)}")


if __name__== "__main__":
    main()