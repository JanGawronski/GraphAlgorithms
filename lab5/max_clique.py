from lex_bfs import lex_bfs

def max_clique(V: int, E: list[tuple[int, int, int]]) -> int:
    order = lex_bfs(V, E)

    G = [set() for _ in range(V + 1)]

    for (u, v, _) in E:
        G[u].add(v)
        G[v].add(u)


    vertices_before = set()
    max_clique = 0
    for v in order:
        vertices_before.add(v)
        potential_clique = G[v] & vertices_before
        if all(G[u] >= (potential_clique - set([u])) for u in potential_clique):
            max_clique = max(max_clique, len(potential_clique) + 1)
    
    return max_clique

def main():
    from dimacs import loadWeightedGraph, readSolution
    from pathlib import Path

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "maxclique" / "clique200"

    V, E = loadWeightedGraph(str(file))
    solution = int(readSolution(str(file)))

    ans = max_clique(V, E)

    print(f"Found that the max clique has {ans} vertices which is {"correct" if ans == solution else f"incorrect (correct: {solution})"}")

if __name__ == "__main__":
    main()