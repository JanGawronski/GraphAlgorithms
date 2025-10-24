from data import runtests
from heapq import heappop, heapify
from sys import setrecursionlimit
setrecursionlimit(10**6)

class Node:
    def __init__(self, value):
        self.value = value
        self.parent = self
        self.rank = 0

def find(node: Node) -> Node:
    if node.parent != node:
        node.parent = find(node.parent)
    return node.parent

def union(x: Node, y: Node):
    x = find(x)
    y = find(y)
    if x == y:
        return
    if x.rank < y.rank:
        x, y = y, x
    y.parent = x
    if x.rank == y.rank:
        x.rank += 1

def Kruskal(E: list[tuple[int, int, int]], V: int) -> list[tuple[int, int, int]]:
    heap = [(w, u, v) for u, v, w in E]
    heapify(heap)
    nodes = [Node(i) for i in range(V + 1)]
    MST = []
    while len(MST) < V - 1:
        w, u, v = heappop(heap)
        if find(nodes[u]) != find(nodes[v]):
            MST.append((u, v, w))
            union(nodes[u], nodes[v])
    return MST


class SetNode:
    def __init__(self, value):
        self.set = value
        self.next = None

    def append(self, set):
        new = SetNode(set)
        self.next, new.next = new, self.next
    
    def pop(self):
        if self.set:
            return self.set.pop()
        raise ValueError("pop from empty set")
        

def LexBFS(G: list[set[int]]) -> list[int]:
    
    O = []

    L = SetNode(set(range(len(G))))


    while L is not None:
        v = L.pop()
        if not L.set:
            L = L.next

        O.append(v)

        g = L

        neighbours = G[v].copy()

        while g is not None and neighbours:
            if (new_set := g.set - neighbours) and len(g.set) != len(new_set):
                g.append(new_set)
                g.set &= neighbours        
                neighbours -= g.set
                g = g.next
            g = g.next
    
    return O

def get_collision_graph(E: list[tuple[int, int, int]], V: int, L: list[list[int]]) -> tuple[set[int], list[int]]:
    G = [{} for _ in range(V + 1)]
    for u, v, w in E:
        G[u][v] = w
        G[v][u] = w

    vertex_lords = [set() for _ in range(V + 1)]
    og_vertex_lord = [None for _ in range(V + 1)]

    for i, lord in enumerate(L):
        for v in lord:
            vertex_lords[v].add(i)
            og_vertex_lord[v] = i
    
    collision_graph = [set() for _ in range(len(L))]
    lord_weights = [0 for _ in range(len(L))]

    for lord, forts in enumerate(L):
        visited = set()
        forts_found = 0
        def DFS(v):
            visited.add(v)
            found_link = lord == og_vertex_lord[v]
            nonlocal forts_found
            forts_found += found_link
            for neighbour, weight in G[v].items():
                if neighbour not in visited and forts_found < len(forts) and DFS(neighbour):
                    lord_weights[lord] += weight
                    vertex_lords[neighbour].add(lord)
                    collision_graph[lord] |= vertex_lords[neighbour]
                    found_link = True
            
            return found_link

        DFS(forts[0])
    
    for v, neighbours in enumerate(collision_graph):
        for neighbour in neighbours:
            collision_graph[neighbour].add(v)
    
    for i in range(len(L)):
        collision_graph[i].discard(i)

    return collision_graph, lord_weights

def get_maximum_independent_set(G: list[set[int]], weights: list[int], order: list[int]) -> set[int]:
    vertex_weights = weights.copy()
    reds = set()

    for v in reversed(order):
        if vertex_weights[v] > 0:
            reds.add(v)
            for neighbour in G[v]:
                vertex_weights[neighbour] -= vertex_weights[v]
    

    blues = set()
    for v in order:
        if v in reds and G[v].isdisjoint(blues):
            blues.add(v)

    return blues
            

def my_solve(N, streets, lords):
    MST = Kruskal(streets, N)

    collision_graph, lord_weights = get_collision_graph(MST, N, lords)

    order = LexBFS(collision_graph)

    maximum_independent_set = get_maximum_independent_set(collision_graph, lord_weights, order)

    return sum(lord_weights[v] for v in maximum_independent_set)

runtests(my_solve)
