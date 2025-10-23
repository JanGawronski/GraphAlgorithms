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
        

def lex_bfs(V: int, E: list[tuple[int, int, int]]) -> list[int]:
    
    O = []

    G = [set() for _ in range(V + 1)]

    for u, v, _ in E:
        G[u].add(v)
        G[v].add(u)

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