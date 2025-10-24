import networkx as nx

def is_planar(E: list[tuple[int, int, int]]) -> bool:
    graph = nx.Graph()
    graph.add_edges_from([(u, v) for u, v, _ in E])

    is_planar, _ = nx.check_planarity(graph)
    return is_planar

def main():
    from dimacs import loadWeightedGraph, readSolution
    from pathlib import Path

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "planarity" / "clique200"

    _, E = loadWeightedGraph(str(file))
    solution = int(readSolution(str(file)))

    ans = is_planar(E)

    print(f"Found that graph is {"not " if ans else ""}planar which is {"correct" if ans == solution else f"incorrect"}")

if __name__ == "__main__":
    main()