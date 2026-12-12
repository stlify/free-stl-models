# Two-hole plate: a dimensioned OpenSCAD example

Use this part to check a dimensioned CAD prompt against the file it produces. The [editable OpenSCAD source](two-hole-plate.scad) and [STL download](https://github.com/stlify/free-stl-models/raw/refs/heads/main/cad-examples/two-hole-plate/two-hole-plate.stl) describe the same plate. Open the STL in millimetres at 100% scale.

| What to measure | Expected value |
| --- | --- |
| Overall length × width × thickness | 40 × 20 × 5 mm |
| Through-holes | Two, each 4.2 mm nominal diameter |
| Hole centres from the lower-left corner, viewed from above | (5, 10) and (35, 10) mm |
| Hole spacing | 30 mm centre to centre |

To change the part, edit the five dimensions at the top of the source file in OpenSCAD. Press **F6** to render, then export as STL. In your slicer, lay the broad face flat and preview a middle layer to see both holes. Hole diameters in a physical print depend on your printer and material.

**File check.** The STL was exported from the included source using OpenSCAD 2026.12.12. It has 788 triangular faces in one connected, closed mesh. A check of the exported vertices confirmed the outer dimensions, both hole centres and the 4.2 mm diameter across opposite vertices of each 96-sided opening. These are digital measurements.

For the original prompt and the steps to go from a dimensioned request to a slicer preview, read [Stlify’s ChatGPT-to-STL workflow](https://stlify.ai/blog/can-chatgpt-make-stl-files?utm_source=github&utm_medium=referral&utm_campaign=two_hole_plate).
