# Molecular Graph Permutations

A Python implementation for analyzing molecular graph permutations using adjacency matrices and atom index swaps.

## What is a Molecular Graph?

A molecular graph is a representation of a molecule in which atoms are represented as nodes and chemical bonds as edges. An adjacency matrix describes the connectivity between atoms, with matrix elements representing bond orders.

## How It Works

- Reads molecular structure data from a MOL file.
- Constructs an adjacency matrix based on atomic connectivity and bond orders.
- Generates all possible single atom pair swaps and double swaps involving distinct atom pairs.
- Permutes the rows and columns of the adjacency matrix.
- Removes duplicate matrices and identifies unique adjacency matrices.
- Reports the number of generated swaps and unique matrices.

## Requirements

Python 3. No external libraries required.

## Installation

```bash
git clone https://github.com/e-cerenankara/molecular-graph-permutations.git
cd molecular-graph-permutations
```

## Usage

```bash
python graph_permutations.py
```

The repository includes `dimethyl_ether.mol` as an example input file.

## Example Output

```text
---------------------------------------------
Molecule file:  dimethyl_ether.mol
---------------------------------------------
Original Adjacency Matrix:
[0, 1, 0]
[1, 0, 1]
[0, 1, 0]

Generated Swaps:
- Single swaps: 3
- Double swaps: 0

Matrix Results:
- Total matrices generated: 4
- Unique matrices: 3
---------------------------------------------
```

## Limitations

- Supports MOL files in V2000 format.
- Considers only single and double disjoint atom pair swaps.
- Matrix comparisons are based on connectivity and bond orders rather than atom types.
- Does not perform a complete graph isomorphism analysis.

## License

This project is licensed under the MIT License.
