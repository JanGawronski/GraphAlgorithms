from ford_fulkerson import Ford_Fulkerson

def solution(V: int, E: list[tuple[int, int, int]]) -> int:
    return min([Ford_Fulkerson(V, list(set(E) | {(v, u, w) for u, v, w in E}), u, v) for u in range(1, V) for v in range(u + 1, V + 1)])

def main():
    from dimacs import loadDirectedWeightedGraph, readSolution
    from pathlib import Path

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "connectivity" / "clique5"
    print(f"Correct answer: {readSolution(str(file))}")
    V, E = loadDirectedWeightedGraph(str(file))

    print(f"Got: {solution(V, E)}")


if __name__== "__main__":
    main()