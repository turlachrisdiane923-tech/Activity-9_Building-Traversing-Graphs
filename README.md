Turla, Chris Diane_Cascaño, Janelyn 

# Activity 9 – Building and Traversing Graphs

## Files
- `graph_traversal.py` – complete Python program.
- `sample_output.txt` – example output when the program runs.
- `written_answers.txt` – short explanations for the activity.

## How to run
1. Install Python 3 if it is not already installed.
2. Open this folder in Visual Studio Code.
3. Open `graph_traversal.py`.
4. Open the VS Code terminal.
5. Run: `python graph_traversal.py`

## Important note about the graph
The uploaded PDF says to build the target graph from Part 1, but Part 1 and its graph are missing from the uploaded copy. The program therefore uses a clearly labelled sample graph with 7 vertices. Replace the `edges` list in `main()` with the exact edges from your instructor's Part 1 graph if you have them.

## DFS neighbor order
The iterative DFS pushes neighbors in reverse order. This makes the smallest neighbor get popped first, matching the convention described in the activity.
