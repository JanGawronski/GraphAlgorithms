import networkx as nx

def is_sat(E: list[tuple[int, int]]) -> bool:
    graph = nx.DiGraph()
    for u, v in E:
        graph.add_edge(-u, v)
        graph.add_edge(-v, u)
    
    SCC = nx.strongly_connected_components(graph)

    for component in SCC:
        if component & set(-node for node in component):
            return False

    return True

def main():
    from dimacs import loadCNFFormula, readSolution
    from pathlib import Path

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "sat" / "sat5_10"

    _, E = loadCNFFormula(str(file))
    solution = readSolution(str(file)) == "solution=1"

    ans = is_sat(E)

    print(f"Found that formula is {"not " if ans else ""}satisfiable which is {"correct" if ans == solution else f"incorrect"}")

if __name__ == "__main__":
    main()