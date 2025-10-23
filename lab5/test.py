from coloring import coloring
from is_chordal import is_chordal
from max_clique import max_clique
from max_covering import max_covering
from dimacs import loadWeightedGraph, readSolution
from pathlib import Path

def test():
    for name, dir, function in [("coloring", "coloring", coloring), 
                           ("is_chordal", "chordal", is_chordal), 
                           ("max_clique", "maxclique", max_clique), 
                           ("max_covering", "vcover", max_covering)]:
        correct = {}
        incorrect = {}

        base = Path(__file__).resolve().parent
        file = base / "graphs" / dir
        for file in file.iterdir():
            if file.is_file():
                V, E = loadWeightedGraph(str(file))
                expected = int(readSolution(str(file)))
                result = function(V, E)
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