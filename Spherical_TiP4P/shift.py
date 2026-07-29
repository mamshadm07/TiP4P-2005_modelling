import numpy as np

input_file = 'tip4p_spherical.data'   # your original data file
output_file = 'shifted.data' # shifted data file
water_atom_types = [1, 2]   # atom types for water (adjust if needed)
shift_vector = np.array([95.0, 95.0, 12.0])  # direct shift to apply

def main():
    with open(input_file, 'r') as f:
        lines = f.readlines()

    # Find number of atoms from header
    num_atoms = None
    for line in lines:
        if 'atoms' in line:
            try:
                num_atoms = int(line.strip().split()[0])
                break
            except Exception:
                pass
    if num_atoms is None:
        raise ValueError("Number of atoms not found in header.")

    # Find 'Atoms' section start line (flexible match)
    atoms_start = None
    for i, line in enumerate(lines):
        if line.strip().startswith('Atoms'):
            atoms_start = i + 2  # atoms data starts 2 lines below 'Atoms'
            break
    if atoms_start is None:
        raise ValueError("Could not find 'Atoms' section.")

    # Read exactly num_atoms lines of atoms
    atom_lines = lines[atoms_start : atoms_start + num_atoms]

    coords = []
    water_indices = []

    for i, line in enumerate(atom_lines):
        parts = line.split()
        if len(parts) < 7:
            raise ValueError(f"Atom line {i+1} does not have expected 7 fields: '{line.strip()}'")
        atom_type = int(parts[2])
        x, y, z = map(float, parts[4:7])
        coords.append([x, y, z])
        if atom_type in water_atom_types:
            water_indices.append(i)

    coords = np.array(coords)

    # Directly shift water atoms by shift_vector
    coords[water_indices] += shift_vector

    # Write new data file
    with open(output_file, 'w') as f:
        # Write header and everything before Atoms data
        for i in range(atoms_start):
            f.write(lines[i])

        # Write shifted atoms lines
        for i, line in enumerate(atom_lines):
            parts = line.split()
            parts[4] = f"{coords[i][0]:.6f}"
            parts[5] = f"{coords[i][1]:.6f}"
            parts[6] = f"{coords[i][2]:.6f}"
            f.write('  '.join(parts) + '\n')

        # Write the rest of the file
        for i in range(atoms_start + num_atoms, len(lines)):
            f.write(lines[i])

    print(f"Shift vector applied to water atoms: {shift_vector}")
    print(f"Output saved to {output_file}")

if __name__ == "__main__":
    main()
