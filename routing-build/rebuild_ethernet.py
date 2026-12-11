"""Restore the archived Ethernet PCB including KiCad's filled copper."""
import argparse
import hashlib
import lzma
import os
import tempfile
from pathlib import Path

folder = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("destination", type=Path, nargs="?", default=folder / "rebuilt-ethernet.kicad_pcb")
target = parser.parse_args().destination.resolve()
if target == (folder.parent / "schematic.kicad_pcb").resolve():
    parser.error("Choose a separate destination for the restored board.")
if target.suffix.lower() != ".kicad_pcb":
    parser.error("Destination must be a .kicad_pcb file.")
data = lzma.decompress((folder / "ethernet-board.kicad_pcb.xz").read_bytes())
if hashlib.sha256(data).hexdigest() != "ac049ce8a2bb2d0a10054bfa90fd028b0239f6ec2a9ac1975875b40af6ca9d0d":
    raise RuntimeError("Ethernet PCB hash mismatch")
target.parent.mkdir(parents=True, exist_ok=True)
with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as out:
    temp = Path(out.name)
    out.write(data)
try:
    os.replace(temp, target)
finally:
    temp.unlink(missing_ok=True)
print(target, hashlib.sha256(data).hexdigest())
