#!/usr/bin/env python3
"""Render the public diagram index from the pinned research snapshots."""
import argparse
from html import escape as e
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "docs" / "diagrams"
LABELS = ("PURE", "conditional", "classical", "CLAIM", "port")

def label(badge):
    return f'<span class="status" data-label="{e(badge)}">{e(badge)}</span>'

def card(row):
    slug = e(row["slug"])
    proof = "erdos-936.html" if slug == "erdos-936" else e(row["svg"])
    details = "".join(f"<dt>{name}</dt><dd>{e(row[key])}</dd>" for name, key in (
        ("Proved at this snapshot", "proved"), ("Mechanism", "mechanism"),
        ("Where it stops", "stops"), ("Falsifier", "falsifier"), ("Next flip", "next_flip")))
    title = e(row["title"].replace("Erdos", "Erdős"))
    return f'''<article class="card" data-label="{e(row["label"])}" id="{slug}">
<div class="card-top"><span class="meta">{e(row["motif"])}</span>{label(row["label"])}</div>
<h3>{title}</h3>
<p>{e(row["proved"])}</p>
<div class="card-links"><a href="{proof}">{"Read proof map" if slug == "erdos-936" else "Open SVG"} <span aria-hidden="true">↗</span></a><a href="{e(row["png"])}">PNG</a><a href="https://github.com/{e(row["repo"])}/commit/{e(row["head"])}">Pinned source</a></div>
<details><summary>Proof notes</summary>
<a href="{e(row["svg"])}"><img class="detail-image" src="{e(row["svg"])}" alt="Proof diagram for {title}" loading="lazy" decoding="async"></a>
<dl class="detail-dl">{details}<dt>Lean interface</dt><dd><code>{e(row["lean_interface"])}</code></dd></dl></details></article>'''

def render(rows):
    filters = "".join(f'<button type="button" data-filter="{key}" aria-pressed="{str(key == "all").lower()}">{name}</button>' for key, name in
        [("all", "All"), *((key, key.capitalize() if key.islower() else key) for key in LABELS if any(r["label"] == key for r in rows))])
    cards = "\n".join(card(row) for row in rows)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Proof Maps · Svyable Scoreboard</title>
<meta name="description" content="A visual index of mathematical proof mechanisms, checked reductions, and open obligations.">
<link rel="stylesheet" href="gallery.css"><script defer src="gallery.js"></script></head>
<body><a class="skip" href="#content">Skip to content</a>
<header class="sitehead"><nav class="wrap" aria-label="Site"><a class="brand" href="../"><strong>S/</strong>Svyable</a><a class="toplink" href="PYRAMID.md">Proof method ↗</a></nav></header>
<main id="content" class="wrap">
<section class="mast"><div><div class="eyebrow">Research index / {len(rows)} diagrams</div><h1>Proof <em>maps.</em></h1></div>
<p>Follow a mathematical argument from the piece that holds to the one that still needs a proof.</p></section>
<section class="feature" aria-labelledby="featured-title">
<div class="feature-copy"><div class="eyebrow">Featured / Erdős #936</div><h2 id="featured-title">Four variants.<br>One missing input.</h2>
<p>Follow the reduction from an abc-type bound to four statements about powers and factorials. The Lean bridge is checked; its input is still a hypothesis of this proof.</p>
<a class="action" href="erdos-936.html">Explore the proof map <span aria-hidden="true">↗</span></a></div>
<div class="feature-art"><div class="flow" aria-label="Erdős 936 dependency overview">
<div class="gate"><span class="step-label">01 / Assumed</span><strong>Weak abc</strong></div>
<div><span class="step-label">02 / Lean checked</span><strong>Radical bound → eventual non-powerfulness</strong></div>
<div><span class="step-label">03 / Four conditional outputs</span><strong>2<sup>n</sup> ± 1 and n! ± 1</strong></div>
</div></div></section>
<section class="library" aria-labelledby="all-diagrams"><div class="eyebrow">Diagram library</div><h2 id="all-diagrams">Browse by result or status</h2>
<div id="diagram-controls" class="toolbar" hidden><label class="meta" for="diagram-query">Search the diagrams<input type="search" id="diagram-query" placeholder="Try “936”, “Sidon” or “Hall”"></label>
<div class="filters" role="group" aria-label="Filter by proof status">{filters}</div></div>
<p class="count" role="status" id="diagram-count">{len(rows)} diagrams</p>
<div id="diagram-empty" hidden><p>No matching diagrams.</p><button id="diagram-reset" class="action" type="button">Clear filters</button></div>
<div class="cards">{cards}</div></section>
</main><footer class="sitefoot"><div class="wrap"><span>Status labels describe the pinned result, not the whole conjecture.</span><a href="https://github.com/Svyable/scoreboard">View repository ↗</a></div></footer>
</body></html>
'''

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if committed HTML is stale")
    args = parser.parse_args()
    rows = json.loads((BASE / "diagrams.json").read_text(encoding="utf-8"))
    result = render(rows)
    out = BASE / "index.html"
    if args.check:
        if out.read_text(encoding="utf-8") != result:
            parser.exit(1, "Stale HTML: run python3 scripts/render_diagram_gallery.py\n")
    else:
        out.write_text(result, encoding="utf-8")

if __name__ == "__main__":
    main()
