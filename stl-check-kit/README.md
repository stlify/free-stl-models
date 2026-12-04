# STL mesh check worksheet

Use these three small files to check an STL before slicing. Allow about five minutes. All three models are original classroom examples.

## Exercise

1. Download the three files below. On GitHub, open each file and choose **Download raw file**.
2. On a phone or computer, open one file at a time in the free [Stlify STL Viewer](https://stlify.ai/stl-viewer?utm_source=github&utm_medium=referral&utm_campaign=free_stl_repository&utm_content=mesh_worksheet_viewer). Use the file picker and record the size and open-edge count. Rotate each model to look for a missing surface.
3. Compare your notes with the expected results. If you have a slicer, open the same files, inspect the layer preview and note any repair it offers or performs. You can complete this exercise without a printer.

## Expected results

STL coordinates carry no units. The sizes below assume the viewer interprets them as millimetres.

| File | X × Y × Z | Triangles | Open edges | What to look for |
| --- | --- | ---: | ---: | --- |
| [Closed box](closed-box.stl) | 20 × 15 × 10 mm | 12 | 0 | Six rectangular faces, each made from two triangles. |
| [Box with no top](open-top-box.stl) | 20 × 15 × 10 mm | 10 | 4 | The top face is gone. Its four rim edges each touch one triangle. |
| [Boxes touching along one edge](edge-contact-boxes.stl) | 30 × 25 × 10 mm | 24 | 0 | The boxes meet along a vertical edge at X = 20 mm and Y = 15 mm. Four triangles share that edge. |

**Why do the first two boxes have the same size?** Removing the top triangles leaves the top corners in the side faces, so the model's extents stay the same.

**Why does the third file show zero open edges?** An open edge has one incident triangle. The shared edge has four, so it is non-manifold and does not add to the open-edge count. A closed-edge result alone cannot predict how a model will slice or print.

## Recreate the files

The files are plain-text ASCII STL. This Python 3 script writes the same three files to the current directory. Run it in a clean directory to compare the outputs with the downloads.

<details>
<summary>Show the generation script</summary>

```python
from pathlib import Path


def box(x0, y0, x1, y1, include_top=True):
    vertices = (
        (x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0),
        (x0, y0, 10), (x1, y0, 10), (x1, y1, 10), (x0, y1, 10),
    )
    faces = [
        ((0, 0, -1), (0, 3, 2, 1)),
        ((0, -1, 0), (0, 1, 5, 4)),
        ((1, 0, 0), (1, 2, 6, 5)),
        ((0, 1, 0), (2, 3, 7, 6)),
        ((-1, 0, 0), (3, 0, 4, 7)),
    ]
    if include_top:
        faces.append(((0, 0, 1), (4, 5, 6, 7)))

    triangles = []
    for normal, (a, b, c, d) in faces:
        triangles.append((normal, (vertices[a], vertices[b], vertices[c])))
        triangles.append((normal, (vertices[a], vertices[c], vertices[d])))
    return triangles


def write_stl(name, triangles):
    lines = [f"solid {name}"]
    for (nx, ny, nz), vertices in triangles:
        lines.extend((f"  facet normal {nx} {ny} {nz}", "    outer loop"))
        for x, y, z in vertices:
            lines.append(f"      vertex {x} {y} {z}")
        lines.extend(("    endloop", "  endfacet"))
    lines.append(f"endsolid {name}")
    Path(f"{name}.stl").write_bytes(("\n".join(lines) + "\n").encode("ascii"))


closed_box = box(0, 0, 20, 15)
write_stl("closed-box", closed_box)
write_stl("open-top-box", box(0, 0, 20, 15, include_top=False))
write_stl("edge-contact-boxes", closed_box + box(20, 15, 30, 25))
```

</details>

The STL files use the repository's [CC BY-NC 4.0 license](../LICENSE). Please credit **Stlify AI (stlify.ai)** when sharing the meshes.
