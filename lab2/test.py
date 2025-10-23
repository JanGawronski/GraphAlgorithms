from edmonds_karp import Edmonds_Karp
from ford_fulkerson import Ford_Fulkerson
from connectivity import solution as connectivity_solution
from dimacs import loadDirectedWeightedGraph, readSolution
from pathlib import Path

def test():
    print("flow:")
    for name, function in [("Ford-Fulkerson", Ford_Fulkerson), ("Edmonds-Karp", Edmonds_Karp)]:
        correct = {}
        incorrect = {}

        base = Path(__file__).resolve().parent
        file = base / "graphs" / "flow"
        for file in file.iterdir():
            if file.is_file():
                V, E = loadDirectedWeightedGraph(str(file))
                expected = int(readSolution(str(file)))
                result = function(V, E, 1, V)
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

    print("connectivity")

    correct = {}
    incorrect = {}

    base = Path(__file__).resolve().parent
    file = base / "graphs" / "connectivity"
    for file in file.iterdir():
        if file.is_file():
            V, E = loadDirectedWeightedGraph(str(file))
            expected = int(readSolution(str(file)))
            result = connectivity_solution(V, E)
            if result == expected:
                correct[file.name] = result
            else:
                incorrect[file.name] = (expected, result)

    if incorrect:
        print("Incorrect results:")
        for fname, (expected, result) in incorrect.items():
            print(f"{fname}: expected {expected}, got {result}")
        print(f"Total correct: {len(correct)}, Total incorrect: {len(incorrect)}")
    else:
        print(f"All tests passed! Total tests: {len(correct)}")


if __name__ == "__main__":
    test()