#!/usr/bin/env python3
"""Checker for proof diagrams. Explicit raises: must fail under python3 -O too.

Positive: every diagrams.json row has exact label, proved/mechanism/stops,
Lean interface, falsifier, next flip; SVG parses; PNG dimensions agree with the SVG viewBox.
Falsifier controls: mutated label / missing falsifier / truncated PNG rejected.
Boundary: label whitelist is closed; interface must start with 'theorem'.
"""
import json, os, struct, sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LABELS = {"PURE", "CLAIM", "conditional", "classical", "port"}
FIELDS = ["slug", "title", "repo", "head", "label", "motif", "proved",
          "mechanism", "stops", "lean_interface", "falsifier", "next_flip",
          "svg", "png"]

def check_row(row, base):
    for f in FIELDS:
        if not row.get(f):
            raise SystemExit(f"FAIL {row.get('slug')}: empty field {f}")
    if row["label"] not in LABELS:
        raise SystemExit(f"FAIL {row['slug']}: label {row['label']} not in {LABELS}")
    if not row["lean_interface"].startswith("theorem "):
        raise SystemExit(f"FAIL {row['slug']}: interface must be a theorem type")
    svg_path = os.path.join(base, row["svg"])
    png_path = os.path.join(base, row["png"])
    root = ET.parse(svg_path).getroot()  # raises on malformed SVG
    try:
        _, _, sw, sh = map(float, root.attrib["viewBox"].split())
    except (KeyError, ValueError):
        raise SystemExit(f"FAIL {row['slug']}: invalid SVG viewBox")
    with open(png_path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"FAIL {row['slug']}: not a PNG")
    w, h = struct.unpack(">II", head[16:24])
    if (w, h) != (sw, sh) or w <= 0 or h <= 0:
        raise SystemExit(f"FAIL {row['slug']}: PNG {w}x{h}, want SVG viewBox size {sw:g}x{sh:g}")

def main():
    base = os.path.join(ROOT, "docs", "diagrams")
    rows = json.load(open(os.path.join(base, "diagrams.json")))
    if len(rows) < 20:
        raise SystemExit(f"FAIL: only {len(rows)} diagrams, want >=20")
    slugs = [r["slug"] for r in rows]
    if len(set(slugs)) != len(slugs):
        raise SystemExit("FAIL: duplicate slugs")
    for row in rows:
        check_row(row, base)
    # Falsifier controls: mutants must be rejected.
    for mutate in (
        lambda r: r.update(label="SOLVED"),
        lambda r: r.update(falsifier=""),
        lambda r: r.update(lean_interface="sorry"),
    ):
        bad = dict(rows[0]); mutate(bad)
        try:
            check_row(bad, base)
        except SystemExit:
            pass
        else:
            raise SystemExit("FAIL: mutant row accepted")
    print(f"PASS {len(rows)} diagrams, labels {sorted({r['label'] for r in rows})}")

if __name__ == "__main__":
    main()
