from planarity import is_planar
from flow import maximum_flow
from sat import is_sat
from dimacs import loadWeightedGraph, loadCNFFormula, readSolution
from pathlib import Path

def test():
    for name, function, loadfunction in [("planarity", lambda E, _: is_planar(E), loadWeightedGraph), 
                                         ("flow", lambda E, V: maximum_flow(E, 1, V), loadWeightedGraph), 
                                         ("sat", lambda E, _: is_sat(E), loadCNFFormula)]:
        correct = {}
        incorrect = {}

        base = Path(__file__).resolve().parent
        file = base / "graphs" / name
        for file in file.iterdir():
            if file.is_file():
                V, E = loadfunction(str(file))
                expected = readSolution(str(file))
                if expected == "solution=0":
                    expected = False
                elif expected == "solution=1":
                    expected = True
                else:
                    expected = int(expected)
                result = function(E, V)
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