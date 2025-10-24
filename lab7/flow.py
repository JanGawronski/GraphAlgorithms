import networkx as nx

def maximum_flow(E: list[tuple[int, int, int]], s: int, t: int) -> int:
    G = nx.DiGraph()
    for u, v, capacity in E:
        G.add_edge(u, v, capacity=capacity)

    flow_value, _ = nx.maximum_flow(G, s, t)
    return flow_value

def main():
    from dimacs import loadWeightedGraph, readSolution
    from pathlib import Path

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "flow" / "clique100"

    V, E = loadWeightedGraph(str(file))
    solution = int(readSolution(str(file)))

    ans = maximum_flow(E, 1, V)

    print(f"Found that graph maximum flow from {1} to {V} is {ans} which is {"correct" if ans == solution else f"incorrect (correct is {solution})"}.")

if __name__ == "__main__":
    main()