from findunion import solution as union_solution
from binbfs import solution as bfs_solution
from bindfs import solution as dfs_solution
from dijkstra import solution as dijkstra_solution
from dimacs import loadWeightedGraph, readSolution
from pathlib import Path

def test():
    s = 1
    t = 2

    for name, function in [("union-find", union_solution), ("binary-search-bfs", bfs_solution), ("binary-search-dfs", dfs_solution), ("dijkstra", dijkstra_solution)]:
        correct = {}
        incorrect = {}

        base = Path(__file__).resolve().parent
        file = base / "graphs"
        for file in file.iterdir():
            if file.is_file():
                _, E = loadWeightedGraph(str(file))
                expected = int(readSolution(str(file)))
                result = function(E, s, t)
                if result == expected:
                    correct[file.name] = result
                else:
                    incorrect[file.name] = (expected, result)

        if incorrect:
            print(f"{name}:")
            print("Incorrect results:")
            for fname, (expected, result) in incorrect.items():
                print(f"{fname}: expected {expected}, got {result}")
            print(f"Total correct: {len(correct)}, Total incorrect: {len(incorrect)}")
        else:
            print(f"All tests passed for {name}! Total tests: {len(correct)}")



if __name__ == "__main__":
    test()