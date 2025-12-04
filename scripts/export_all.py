from pathlib import Path
from parts.cup import base_plate

def main():
    exports = Path("exports")
    exports.mkdir(exist_ok=True)
    part = base_plate()
    # Write directly to files (no string-based export to avoid API mismatch)
    part.export_stl(exports / "base_plate.stl")
    part.export_step(exports / "base_plate.step")
    print("Exported: exports/base_plate.stl, exports/base_plate.step")

if __name__ == "__main__":
    main()
