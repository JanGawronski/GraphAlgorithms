from lex_bfs import lex_bfs

def is_chordal(V: int, E: list[tuple[int, int, int]]) -> bool:
    order = lex_bfs(V, E)

    G = [set() for _ in range(V + 1)]

    for (u, v, _) in E:
        G[u].add(v)
        G[v].add(u)


    vertices_before = set()
    for v in order:
        vertices_before.add(v)
        potential_clique = G[v] & vertices_before
        if not all(G[u] >= (potential_clique - set([u])) for u in potential_clique):
            return False
    
    return True


def main():
    from dimacs import loadWeightedGraph, readSolution
    from pathlib import Path

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "chordal" / "clique200"

    V, E = loadWeightedGraph(str(file))
    solution = readSolution(str(file)) == "1"

    ans = is_chordal(V, E)

    print(f"Found that the graph is {"" if ans else "not "}chordal which is {"correct" if ans == solution else "incorrect"}")

if __name__ == "__main__":
    main()