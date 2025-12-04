from pathlib import Path
import sys
from build123d import *
from ocp_vscode import show_object
from parts.cup import cup

def build():
    output_dir = Path("exports")
    output_dir.mkdir(exist_ok=True)
    part = cup()
    # Write directly to files (no string-based export to avoid API mismatch)
    exporter = Mesher()
    exporter.add_shape(part)
    path = output_dir / "cup.stl"
    exporter.write(path)

def show():
    part = cup()
    show_object(part)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "export":
        build()
    else:
        show()