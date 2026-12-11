"""Restore the archived TB6600HG PCB including KiCad's filled copper."""
import argparse
import hashlib
import lzma
import os
import tempfile
from pathlib import Path

folder = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("destination", type=Path, nargs="?", default=folder / "rebuilt-motor.kicad_pcb")
target = parser.parse_args().destination.resolve()
if target == (folder.parent / "schematic.kicad_pcb").resolve():
    parser.error("Choose a separate destination for the restored board.")
if target.suffix.lower() != ".kicad_pcb":
    parser.error("Destination must be a .kicad_pcb file.")
data = lzma.decompress((folder / "motor-board.kicad_pcb.xz").read_bytes())
if hashlib.sha256(data).hexdigest() != "3cbe6ead6b32a6726944dd49b20fddad1a0c8bd48fb331ac232b0abb62a2ffc7":
    raise RuntimeError("TB6600HG PCB hash mismatch")
target.parent.mkdir(parents=True, exist_ok=True)
with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as out:
    temp = Path(out.name)
    out.write(data)
try:
    os.replace(temp, target)
finally:
    temp.unlink(missing_ok=True)
print(target, hashlib.sha256(data).hexdigest())
