#!/usr/bin/env python3
"""Draw the checked-in logical matrix map without inventing socket terminals."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[3]
source = root / "cad/routing/data/portajohn-firmware-netlist.json"
out = root / "docs/portajohn-e97/presentation/firmware-matrix-map.svg"
data = json.loads(source.read_text())
keys = {(k["row"], k["col"]): k for k in data["keys"]}
W, H = 1660, 780
x0, y0, dx, dy = 375, 185, 103, 118
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
    '<rect width="100%" height="100%" fill="#101a22"/>',
    '<style>text{font-family:Inter,Arial,sans-serif;fill:#eef4f3}.pin{font-size:16px;fill:#a8c8c6}.key{font-size:13px;font-weight:600}.small{font-size:14px;fill:#b8c5cc}.title{font-size:28px;font-weight:700}.label{font-size:17px;font-weight:700;fill:#78d4bd}</style>',
    '<text x="52" y="55" class="title">Porta John · firmware-derived 4 × 12 matrix</text>',
    '<text x="53" y="83" class="small">Logical key positions and GPIO labels from the exact-base netlist; col2row diode direction</text>',
]
for c, pin in enumerate(data["columns"]):
    x = x0 + c * dx
    parts.append(f'<text x="{x}" y="132" text-anchor="middle" class="pin">C{c}: {pin}</text>')
for r, pin in enumerate(data["rows"]):
    y = y0 + r * dy
    parts.append(f'<text x="60" y="{y+6}" class="label">R{r}</text>')
    parts.append(f'<text x="101" y="{y+6}" class="pin">{pin}</text>')
    parts.append(f'<path d="M 215 {y} H {x0+11*dx}" stroke="#35505b" stroke-width="2"/>')
for c in range(len(data["columns"])):
    x = x0 + c * dx
    parts.append(f'<path d="M {x} 155 V {y0+3*dy}" stroke="#35505b" stroke-width="2"/>')
for r in range(len(data["rows"])):
    for c in range(len(data["columns"])):
        k = keys.get((r, c))
        if not k:
            continue
        x, y = x0 + c * dx, y0 + r * dy
        parts.append(f'<circle cx="{x}" cy="{y}" r="32" fill="#19333a" stroke="#78d4bd" stroke-width="2"/>')
        parts.append(f'<text x="{x}" y="{y+5}" text-anchor="middle" class="key">{k["label"]}</text>')
parts.extend([
    '<path d="M 53 670 H 1605" stroke="#35505b" stroke-width="1"/>',
    f'<text x="55" y="705" class="small">Status: {data["status"]}</text>',
    '<text x="55" y="735" class="small">This map does not specify switch socket terminals, diode physical orientation, MCU pad locations, or a validated thumb electrical route.</text>',
    '</svg>',
])
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("\n".join(parts) + "\n")
print(out.relative_to(root))
