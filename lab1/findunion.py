class Node:
    def __init__(self, value: int):
        self.value = value
        self.parent = self
        self.rank = 0
    
def find(node: Node) -> Node:
    if node.parent != node:
        node.parent = find(node.parent) 
    return node.parent

def union(node1: Node, node2: Node) -> None:
    node1 = find(node1)
    node2 = find(node2)

    if node1 == node2:
        return
    if node1.rank > node2.rank:
        node2.parent = node1
    else:
        node1.parent = node2
        if node1.rank == node2.rank:
            node2.rank += 1

def solution(E: list[tuple[int, int, int]], s: int, t: int) -> int | None:
    sorted_edges = sorted(E, key=lambda x: x[2], reverse=True)
    vertices = {u for u, _, _ in sorted_edges} | {v for _, v, _ in sorted_edges}
    nodes = {v: Node(v) for v in vertices}

    for u, v, w in sorted_edges:
        union(nodes[u], nodes[v])
        if find(nodes[s]) == find(nodes[t]):
            return w


def main():
    from dimacs import loadWeightedGraph, readSolution
    from pathlib import Path

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "clique5"
    _, E = loadWeightedGraph(str(file))
    s = 1
    t = 2

    print(readSolution(file))
    print(solution(E, s, t))

if __name__ == "__main__":
    main()