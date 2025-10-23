from queue import PriorityQueue

def Stoer_Wagner(V: int, E: list[tuple[int, int, int]]) -> int:

    G = [{} for _ in range(V + 1)]
    available = set(range(1, V + 1))

    for u, v, w in E:
        G[u][v] = w
        G[v][u] = w

    min_cut = float("inf")

    while len(available) > 1:
        first = next(iter(available))
        S = {first}
                
        Q = PriorityQueue()

        last = (0, 0)

        weight_to_S = {}

        for index in available:
            if index != first and index in G[first]:
                Q.put((-G[first][index], index))        
                weight_to_S[index] = G[first][index]
        
        while len(S) < len(available):
            v = Q.get()[1]
            while v in S:
                v = Q.get()[1]

            S.add(v)

            for index in available:
                if index not in S and index in G[v]:
                    weight_to_S[index] = weight_to_S.get(index, 0) + G[v][index]
                    Q.put((-weight_to_S[index], index))
            
            last = (last[1], v)
        

        min_cut = min(min_cut, weight_to_S[last[1]])

        for index in available:
            if last[1] in G[index]:
                if index in G[last[0]]:
                    G[last[0]][index] += G[index][last[1]]
                if last[0] in G[index]:
                    G[index][last[0]] += G[index][last[1]]
                G[index].pop(last[1])
            if index in G[last[1]]:
                G[last[1]].pop(index)

        available.remove(last[1])

    return min_cut
    

def main():
    from dimacs import loadWeightedGraph, readSolution
    from pathlib import Path

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "clique200"

    print(f"Correct answer: {readSolution(str(file))}")
    V, E = loadWeightedGraph(file)

    print(f"Got: {Stoer_Wagner(V, E)}")


if __name__== "__main__":
    main()