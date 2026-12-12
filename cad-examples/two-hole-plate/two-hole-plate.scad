// Parametric two-hole plate. All dimensions are in millimetres.
length_mm = 40;
width_mm = 20;
thickness_mm = 5;
hole_diameter_mm = 4.2;
hole_spacing_mm = 30; // centre to centre, along the long axis
$fn = 96;

assert(thickness_mm > 0 && hole_diameter_mm > 0);
assert(hole_spacing_mm > hole_diameter_mm, "The holes must be separate.");
assert(length_mm > hole_spacing_mm + hole_diameter_mm,
       "Leave material between each hole and the end of the plate.");
assert(width_mm > hole_diameter_mm, "Leave material along both sides.");

// The cutters extend beyond both faces to make clean through-holes.
difference() {
    cube([length_mm, width_mm, thickness_mm]);
    for (offset = [-hole_spacing_mm / 2, hole_spacing_mm / 2])
        translate([length_mm / 2 + offset, width_mm / 2, -0.1])
            cylinder(h = thickness_mm + 0.2, d = hole_diameter_mm);
}
