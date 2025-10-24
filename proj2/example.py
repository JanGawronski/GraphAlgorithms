from data import runtests
from collections import deque


def make_graph_of_positions(width, height, holes, pieces):
    pieces = [(name, x - 1, y - 1) for name, x, y in pieces if 0 < x <= width and 0 < y <= height]
    holes = [(x - 1, y - 1) for x, y in holes if 0 < x <= width and 0 < y <= height]

    starting_position = tuple(sum(1 << (x + y * width) for name, x, y in pieces if name == piece) for piece in ("k", "q", "r", "b", "n"))

    holes = sum(1 << (x + y * width) for x, y in holes)

    starting_position = tuple(position & ~holes for position in starting_position)

    stack = [starting_position]
    graph = {}

    while stack:
        position = stack.pop()
        if position in graph:
            continue
        graph[position] = set()

        occupied_positions = position[0] | position[1] | position[2] | position[3] | position[4] | holes

        for x in range(width):
            for y in range(height):
                #king
                if position[0] & (1 << (x + y * width)):
                    for dx in range(-1, 2):
                        for dy in range(-1, 2):
                            if 0 <= x + dx < width and 0 <= y + dy < height and not occupied_positions & (1 << (x + dx + (y + dy) * width)):
                                new_position = list(position)
                                new_position[0] &= ~(1 << (x + y * width))
                                new_position[0] |= 1 << (x + dx + (y + dy) * width)
                                stack.append(tuple(new_position))
                                graph[position].add(tuple(new_position))
                #queen
                if position[1] & (1 << (x + y * width)):
                    for dx in range(-1, 2):
                        for dy in range(-1, 2):
                            if dx or dy:
                                for d in range(1, max(width, height)):
                                    if 0 <= x + dx * d < width and 0 <= y + dy * d < height:
                                        if occupied_positions & (1 << (x + dx * d + (y + dy * d) * width)):
                                            break
                                        new_position = list(position)
                                        new_position[1] &= ~(1 << (x + y * width))
                                        new_position[1] |= 1 << (x + dx * d + (y + dy * d) * width)
                                        stack.append(tuple(new_position))
                                        graph[position].add(tuple(new_position))
                                    else:
                                        break
                #rook
                if position[2] & (1 << (x + y * width)):
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        for d in range(1, max(width, height)):
                            if 0 <= x + dx * d < width and 0 <= y + dy * d < height:
                                if occupied_positions & (1 << (x + dx * d + (y + dy * d) * width)):
                                    break
                                new_position = list(position)
                                new_position[2] &= ~(1 << (x + y * width))
                                new_position[2] |= 1 << (x + dx * d + (y + dy * d) * width)
                                stack.append(tuple(new_position))
                                graph[position].add(tuple(new_position))
                            else:
                                break
                #bishop
                if position[3] & (1 << (x + y * width)):
                    for dx, dy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
                        for d in range(1, max(width, height)):
                            if 0 <= x + dx * d < width and 0 <= y + dy * d < height:
                                if occupied_positions & (1 << (x + dx * d + (y + dy * d) * width)):
                                    break
                                new_position = list(position)
                                new_position[3] &= ~(1 << (x + y * width))
                                new_position[3] |= 1 << (x + dx * d + (y + dy * d) * width)
                                stack.append(tuple(new_position))
                                graph[position].add(tuple(new_position))
                            else:
                                break
                #knight
                if position[4] & (1 << (x + y * width)):
                    for dx, dy in ((1, 2), (-1, 2), (1, -2), (-1, -2), (2, 1), (-2, 1), (2, -1), (-2, -1)):
                        if 0 <= x + dx < width and 0 <= y + dy < height and not occupied_positions & (1 << (x + dx + (y + dy) * width)):
                            new_position = list(position)
                            new_position[4] &= ~(1 << (x + y * width))
                            new_position[4] |= 1 << (x + dx + (y + dy) * width)
                            stack.append(tuple(new_position))
                            graph[position].add(tuple(new_position))
    

    map_position_to_index = {position: len(graph) - 1 - index for index, position in enumerate(graph.keys())}
    new_graph = list(range(len(graph)))
    for position, neighbours in graph.items():
        new_graph[map_position_to_index[position]] = sorted([map_position_to_index[neighbour] for neighbour in neighbours])

    return new_graph


def maximum_matching(graph):
    n = len(graph)
    matching = [-1] * n
    p = [-1] * n
    base = list(range(n))
    used = [False] * n   

    def lca(a, b):
        visited = [False] * n
        while True:
            a = base[a]
            visited[a] = True
            if matching[a] != -1:
                a = p[matching[a]]
            else:
                break
        while True:
            b = base[b]
            if visited[b]:
                return b
            if matching[b] != -1:
                b = p[matching[b]]
            else:
                break
        return -1

    def mark_path(v, b, x, blossom_set):
        while base[v] != b:
            blossom_set.add(base[v])
            blossom_set.add(base[matching[v]])
            p[v] = x
            x = matching[v]
            v = p[x]

    def find_path(root):
        for i in range(n):
            p[i] = -1
            used[i] = False
            base[i] = i

        queue = deque()
        queue.append(root)
        used[root] = True

        while queue:
            v = queue.popleft()
            for u in graph[v]:
                if base[v] == base[u] or matching[v] == u:
                    continue

                if u == root or (matching[u] != -1 and p[matching[u]] != -1):
                    cur_base = lca(v, u)
                    blossom_set = set()
                    mark_path(v, cur_base, u, blossom_set)
                    mark_path(u, cur_base, v, blossom_set)
                    for w in range(n):
                        if base[w] in blossom_set:
                            base[w] = cur_base
                            if not used[w]:
                                used[w] = True
                                queue.append(w)
                elif p[u] == -1:
                    p[u] = v
                    if matching[u] == -1:
                        cur = u
                        while cur != -1:
                            prev = p[cur]
                            nxt = matching[prev] if prev != -1 else -1
                            matching[cur] = prev
                            matching[prev] = cur
                            cur = nxt
                        return True
                    else:
                        if not used[matching[u]]:
                            used[matching[u]] = True
                            queue.append(matching[u])
        return False

    for v in range(n):
        if matching[v] == -1:
            find_path(v)

    return matching

def my_solve(N, M, holes, pieces):
    
    graph = make_graph_of_positions(N, M, holes, pieces)

    full_graph_maximum_matching = maximum_matching(graph)

    if full_graph_maximum_matching[len(graph) - 1] == -1:
        return False

    neighbours_of_starting_position = graph.pop()

    for neighbour in neighbours_of_starting_position:
        graph[neighbour].pop()

    maximum_matching_without_starting_position = maximum_matching(graph)

    return sum(x != -1 for x in full_graph_maximum_matching) != sum(x != -1 for x in maximum_matching_without_starting_position)

runtests(my_solve)