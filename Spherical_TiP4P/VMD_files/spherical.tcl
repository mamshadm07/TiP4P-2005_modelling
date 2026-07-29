# -----------------------------------------------------------
# TCL script to generate a spherical water block (radius=2.5 nm)
# from a 6 nm^3 solvated water box, compatible with VMD 1.9.2
# -----------------------------------------------------------

# Load initial cubic water box (solvated_box.psf/pdb)
mol new solvate.psf
mol addfile solvate.pdb

# Define sphere parameters (radius in Å)
set radius 25.0
# Change these if your box center differs
set center_x 25.0
set center_y 25.0
set center_z 25.0

# Select oxygen atoms within spherical radius
set oxy_sel [atomselect top "name OH2 and sqrt((x-$center_x)*(x-$center_x) + (y-$center_y)*(y-$center_y) + (z-$center_z)*(z-$center_z)) <= $radius"]

# Get unique residue IDs (to select entire water molecules)
set resids [lsort -unique [$oxy_sel get resid]]

# Select entire water molecules within sphere
set water_sphere [atomselect top "resid $resids"]

# Save spherical water block to PSF and PDB files
$water_sphere writepsf spherical_water.psf
$water_sphere writepdb spherical_water.pdb

# Clear previous loaded molecule
mol delete top

# Load the newly created spherical structure to verify
mol new spherical_water.psf
mol addfile spherical_water.pdb

# Prepare to export to LAMMPS data file using TopoTools
package require topotools

# Update topology information (important step)
topo retypebonds
topo guessangles

# Write final LAMMPS data file in full atom style
topo writelammpsdata spherical_water.data full

# Message upon successful completion
puts "Spherical water block (radius = 2.5 nm) successfully created and exported as spherical_water.data"
