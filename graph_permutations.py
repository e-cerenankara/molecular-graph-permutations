# Creates a matrix based on the number of atoms in the molecule.
def create_matrix(atom_count):
    matrix = []
    for row_index in range(atom_count):
        row = []
        for column_index in range(atom_count):
            row.append(0)
        matrix.append(row)
    return matrix

# A"= P⁻¹A'P
# Swaps rows and columns based on the pairs.
def change_matrix(adjacency_matrix, atom_count, swap_list):
    new_matrix = create_matrix(atom_count)

    for row_index in range(atom_count):
        old_row = row_index
        for swap_pair in swap_list:
            first_atom = swap_pair[0]
            second_atom = swap_pair[1]
            if old_row == first_atom:
                old_row = second_atom
            elif old_row == second_atom:
                old_row = first_atom

        for column_index in range(atom_count):
            old_column = column_index
            for swap_pair in swap_list:
                first_atom = swap_pair[0]
                second_atom = swap_pair[1]
                if old_column == first_atom:
                    old_column = second_atom
                elif old_column == second_atom:
                    old_column = first_atom
            new_matrix[row_index][column_index] = adjacency_matrix[old_row][old_column]
    return new_matrix


def graph_permutations(file):
    # Mol file informations from the previous codes.
    with open(file) as f:
        lines = f.readlines()
    n_atoms = int(lines[3].split()[0])
    n_bonds = int(lines[3].split()[1])
    atom_symbol = []
    index = 4
    for atom_index in range(n_atoms):
        parts = lines[index].split()
        atom_symbol.append(parts[3])
        index += 1

    adjacency_matrix = []
    for number in range(n_atoms):
        row = []
        for number2 in range(n_atoms):
            row.append(0)
        adjacency_matrix.append(row)

    for b_index in range(n_bonds):
        line = lines[index + b_index]
        items = line.split()
        atom1 = int(items[0]) - 1
        atom2 = int(items[1]) - 1
        b_order = int(items[2])
        adjacency_matrix[atom1][atom2] = b_order
        adjacency_matrix[atom2][atom1] = b_order

    # Possible single atom pair swaps.
    single_swaps = []
    for first_atom_index in range(n_atoms):
        for second_atom_index in range(first_atom_index + 1, n_atoms):
            atom_pair = (first_atom_index, second_atom_index)
            single_swaps.append(atom_pair)

    # Possible double atom pair swaps.
    double_swaps = []
    for first_index in range(len(single_swaps)):
        for second_index in range(first_index + 1, len(single_swaps)):

            first_pair = single_swaps[first_index]
            second_pair = single_swaps[second_index]

            atom1 = first_pair[0]
            atom2 = first_pair[1]
            atom3 = second_pair[0]
            atom4 = second_pair[1]
            #Checks if atoms are different.
            if atom1 != atom3 and atom1 != atom4 and atom2 != atom3 and atom2 != atom4:
                double_swaps.append((first_pair, second_pair))

    total_matrices = []
    total_matrices.append(adjacency_matrix)

    for single_pair in single_swaps:
        new_matrix = change_matrix(adjacency_matrix, n_atoms, [single_pair])
        total_matrices.append(new_matrix)

    for double_pair in double_swaps:
        new_matrix = change_matrix(adjacency_matrix, n_atoms, [double_pair[0], double_pair[1]])
        total_matrices.append(new_matrix)

    # Removs duplicates and keeps the unique ones.
    unique_matrices = []
    for matrix in total_matrices:
        if matrix not in unique_matrices:
            unique_matrices.append(matrix)

    print("-" *45)
    print("Molecule file: ", file)
    print("-" *45)
    print("Original Adjacency Matrix:")
    for row in adjacency_matrix:
        print(row)
    print(" ")
    print("Generated Swaps:")
    print(f"- Single swaps: {len(single_swaps)}")
    print(f"- Double swaps: {len(double_swaps)}\n")
    print("Matrix Results:")
    print(f"- Total matrices generated: {len(total_matrices)}")
    print(f"- Unique matrices: {len(unique_matrices)}")
    print("-" *45)
    return unique_matrices

if __name__ == "__main__":
    graph_permutations("dimethyl_ether.mol")