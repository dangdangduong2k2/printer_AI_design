"""Restore the exact KiCad board, including native filled copper and original byte layout."""
import hashlib
import json
import sys
from pathlib import Path

directory = Path(__file__).resolve().parent
snapshot = json.loads((directory / 'power-copper.json').read_text(encoding='utf-8'))
template = (directory / 'placement-overlay-base.kicad_pcb').read_bytes()
assert hashlib.sha256(template).hexdigest() == snapshot['template_sha256']
result = bytearray()
previous = 0
for offset, copper in snapshot['insertions']:
    assert previous <= offset <= len(template)
    result.extend(template[previous:offset])
    result.extend(copper.encode('utf-8'))
    previous = offset
result.extend(template[previous:])
assert hashlib.sha256(result).hexdigest() == snapshot['board_sha256']
output = Path(sys.argv[1]) if len(sys.argv) > 1 else directory / 'rebuilt-power.kicad_pcb'
assert output.resolve() != (directory.parent / 'schematic.kicad_pcb').resolve()
output.write_bytes(result)
