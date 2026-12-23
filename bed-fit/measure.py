"""Check the Stlify sneaker on a square bed. Python 3.8+, standard library only."""
import math
from pathlib import Path
import struct
from zipfile import ZipFile

BED = 180.0
FILE = Path(__file__).resolve().parents[1] / "models/sneaker-80mm-stl.zip"


def vertices(archive):
    with ZipFile(archive) as z:
        with z.open("stlify-sneaker-80mm.stl") as stream:
            header = stream.read(84)
            count, = struct.unpack_from("<I", header, 80)
            if count != 464588:
                raise ValueError("This check expects the original 464,588-triangle sneaker.")
            for _ in range(count):
                a = struct.unpack("<12x9f2x", stream.read(50))
                for i in (0, 3, 6):
                    yield a[i:i + 3]
            if stream.read(1):
                raise ValueError("Unexpected bytes after the last triangle.")


def extents(archive, degrees):
    c = math.cos(math.radians(degrees))
    s = math.sin(math.radians(degrees))
    lo, hi = [math.inf] * 3, [-math.inf] * 3
    for x, y, z in vertices(archive):
        for i, v in enumerate((x*c - y*s, x*s + y*c, z)):
            if not math.isfinite(v):
                raise ValueError("Invalid vertex.")
            if v < lo[i]:
                lo[i] = v
            if v > hi[i]:
                hi[i] = v
    return tuple(b - a for a, b in zip(lo, hi))


if __name__ == "__main__":
    print("Z rotation    X (mm)    Y (mm)    Z (mm)    nearest edge (mm)")
    for angle in (0, 45):
        x, y, z = extents(FILE, angle)
        gap = (BED - max(x, y)) / 2
        print(f"{angle:>8}° {x:9.2f} {y:9.2f} {z:9.2f} {gap:>19.2f}")
