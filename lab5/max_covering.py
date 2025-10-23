def max_covering(V: int, E: list[tuple[int, int, int]]) -> int:
    from lex_bfs import lex_bfs

    order = lex_bfs(V, E)

    G = [set() for _ in range(V + 1)]

    for (u, v, _) in E:
        G[u].add(v)
        G[v].add(u)


    independent = set()

    for v in reversed(order):
        if independent.isdisjoint(G[v]):
            independent.add(v)
    
    return V - len(independent) + 1


def main():
    from dimacs import loadWeightedGraph, readSolution
    from pathlib import Path

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "vcover" / "clique200"

    V, E = loadWeightedGraph(str(file))
    solution = int(readSolution(str(file)))

    ans = max_covering(V, E)

    print(f"Found that the max covering has {ans} vertices which is {'correct' if ans == solution else f'incorrect (correct: {solution})'}")

if __name__ == "__main__":
    main()