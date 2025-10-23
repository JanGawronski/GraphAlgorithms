from collections import deque

def binsearch(arr: list[int], function) -> int:
    left, right = 0, len(arr) - 1
    answer = -1

    while left <= right:
        mid = (left + right) // 2
        if function(arr[mid]):
            answer = arr[mid]
            left = mid + 1
        else:
            right = mid - 1

    return answer

def limited_bfs(graph: dict[int, tuple[int, int]], limit: int, s: int, t: int) -> bool:
        visited = set([s])
        queue = deque([s])

        while queue:
            node = queue.popleft()
            if node == t:
                return True
            for neighbor, weight in graph[node]:
                if neighbor not in visited and weight >= limit:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return False


def solution(E: list[tuple[int, int, int]], s: int, t: int) -> int:
    graph = {}

    for u, v, w in E:
        graph[u] = graph.get(u, []) + [(v, w)]
        graph[v] = graph.get(v, []) + [(u, w)]

    weights = sorted(set(w for _, _, w in E))

    return binsearch(weights, lambda limit: limited_bfs(graph, limit, s, t))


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