def coloring(V: int, E: list[tuple[int, int, int]]) -> int:
    from lex_bfs import lex_bfs

    order = lex_bfs(V, E)

    G = [set() for _ in range(V + 1)]

    for (u, v, _) in E:
        G[u].add(v)
        G[v].add(u)


    vertices_before = set()
    colors = [0] * (V + 1)
    for v in order:
        vertices_before.add(v)
        colors[v] = min(set(range(1, V + 1)) - set(colors[u] for u in G[v] & vertices_before))
    
    return max(colors)

def main():
    from dimacs import loadWeightedGraph, readSolution
    from pathlib import Path

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "coloring" / "interval-rnd100"

    V, E = loadWeightedGraph(str(file))
    solution = int(readSolution(str(file)))

    ans = coloring(V, E)

    print(f"Found that the graph can be colored with {ans} colors which is {'correct' if ans == solution else f'incorrect (correct: {solution})'}")

if __name__ == "__main__":
    main()