"""Restore the archived CH340X PCB including KiCad's filled copper."""
import argparse
import hashlib
import lzma
import os
import tempfile
from pathlib import Path

folder = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("destination", type=Path, nargs="?", default=folder / "rebuilt-ch340.kicad_pcb")
target = parser.parse_args().destination.resolve()
if target == (folder.parent / "schematic.kicad_pcb").resolve():
    parser.error("Choose a separate destination for the restored board.")
if target.suffix.lower() != ".kicad_pcb":
    parser.error("Destination must be a .kicad_pcb file.")
data = lzma.decompress((folder / "ch340-board.kicad_pcb.xz").read_bytes())
if hashlib.sha256(data).hexdigest() != "c4a819f3ae01bde8b56a645f1dcd81f83c68a773ecdacb9df1947d58aa8cb38b":
    raise RuntimeError("CH340X PCB hash mismatch")
target.parent.mkdir(parents=True, exist_ok=True)
with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as out:
    temp = Path(out.name)
    out.write(data)
try:
    os.replace(temp, target)
finally:
    temp.unlink(missing_ok=True)
print(target, hashlib.sha256(data).hexdigest())
