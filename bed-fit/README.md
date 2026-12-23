# Can a 187 mm STL fit on a 180 mm print bed?

**Yes, for this sneaker.** Rotate it 45° around Z and center it again. Its footprint drops from 69.77 × 186.85 mm to **147.31 × 146.51 mm** at the same scale. The height stays 80.58 mm. The “80 mm” in the filename refers to the approximate height of the shoe.

[Download the measured sneaker ZIP](../models/sneaker-80mm-stl.zip) · [Check the calculation](measure.py)

![Top view of a centered sneaker on two 180 mm square beds. At zero degrees it crosses the front and back edges by 3.42 mm each. At 45 degrees the nearest edge is 16.34 mm away.](bed-fit.svg)

## Try it in a slicer

1. Unzip the file and import `stlify-sneaker-80mm.stl` in millimetres. Keep the sole down and the scale at 100%. Decline any automatic scaling for this check.
2. Read the dimensions before rotating. The long axis should measure about 186.85 mm. If you see a much smaller shoe, check the file and scale.
3. Use the [rotation tool](https://help.prusa3d.com/article/move-rotate-scale-tools_1914?product=prusaslicer) to turn the model 45° around the vertical axis. Center its new bounding box. A turn in the opposite direction swaps the two horizontal dimensions.
4. Slice using your actual machine profile. Check the skirt, brim, supports, purge lines and any excluded areas in the preview before printing.

| Rotation around Z | X span | Y span | Z height | Closest bed edge when centered |
|---|---:|---:|---:|---:|
| 0° | 69.77 mm | 186.85 mm | 80.58 mm | 3.42 mm over |
| 45° | 147.31 mm | 146.51 mm | 80.58 mm | 16.34 mm clear |

These figures assume a fully usable 180 × 180 mm square. The [Original Prusa MINI+](https://www.prusa3d.com/en/product/original-prusa-mini/) is one example of a printer with a nominal 180 mm square bed. We checked the mesh digitally. We have not printed this arrangement or measured a finished part.

## Why the diagonal works here

The corners of a shoebox are empty around a rounded toe and heel. Rotating just the original bounding rectangle would predict a span of **181.46 mm** on both axes. That would rule out this layout. Rotating the actual vertices first gives a different answer. A rectangular part with the same original dimensions could still cross the bed edge.

For a 45° rotation, calculate `(x − y) / √2` and `(x + y) / √2` for every vertex. Subtract each axis minimum from its maximum. Half the difference between 180 mm and the larger span gives the closest edge clearance when centered. The drawing shows the convex outline of the projected vertices, including overhangs above the sole.

## Reproduce the measurements

Download this repository with its folder structure intact. From its root, run the following command with Python 3.8 or later. No packages, uploads or printer connection are required.

```sh
python3 bed-fit/measure.py
```

The script reads the 464,588 triangles in the original ZIP directly and reports the two orientations in millimetres. A negative edge distance means the mesh extends outside the square. This check makes no changes to your STL.

[Explore the sneaker in Stlify’s free 3D preview](https://stlify.ai/free-stl/sneaker?utm_source=github&utm_medium=referral&utm_campaign=stl_bed_fit&utm_content=sneaker_45). The web preview starts at 40 mm. Use the repository ZIP for the numbers above. You can download the sample for free. Generating a new model from your own photo uses paid credits.
