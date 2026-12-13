#!/usr/bin/env python3
"""Frontier stakes checker: positive, falsifier, boundary controls."""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
YAML = ROOT / "docs" / "frontier.yaml"
MD = ROOT / "docs" / "frontier.md"
ALLOWED = ("PURE", "CLAIM", "written", "computational", "conditional",
           "classical", "OPEN", "candidate-novel")
REQUIRED_IDS = ["erdos650-f3-threshold", "atlas426-coven-meyerowitz",
                "rota476-sixteen", "trifference399-reduction",
                "kleitman-e13-4", "econ-stable-contracts",
                "erdos373-hickerson-bound"]

def check(yaml_text, md_text):
    errors = []
    ids = re.findall(r"^\s+- id: (\S+)$", yaml_text, re.M)
    if ids != REQUIRED_IDS:
        errors.append(f"ids {ids} != required stakes")
    for field in ("title", "label", "evidence", "residual",
                  "next_flip", "priority", "packaging", "palomar"):
        n = len(re.findall(rf"^\s+{field}:", yaml_text, re.M))
        if n != len(REQUIRED_IDS):
            errors.append(f"field {field}: {n} != {len(REQUIRED_IDS)}")
    for lab in re.findall(r'^\s+label: "([^"]+)"$', yaml_text, re.M):
        if not any(a in lab for a in ALLOWED):
            errors.append(f"unlabelled stake: {lab}")
    if "priority" not in yaml_text or "provisional" not in yaml_text:
        errors.append("priority provisional missing")
    # Falsifier: no open stake may claim SOLVED / registered.
    for bad in ("SOLVED", "Palomar-registered", "PALOMAR-2026"):
        if bad in yaml_text:
            errors.append(f"overclaim token {bad}")
    if md_text.count("|") < 50 or "frontier.yaml" not in md_text:
        errors.append("frontier.md incomplete")
    return errors

def main():
    if not __debug__:
        pass  # explicit checks below, no bare asserts
    y, m = YAML.read_text(), MD.read_text()
    errs = check(y, m)
    # Negative controls must be rejected.
    mutants = [y.replace("OPEN", "SOLVED", 1),
               y.replace("residual:", "notes:", 1),
               y.replace(REQUIRED_IDS[0], "bogus", 1)]
    for i, mut in enumerate(mutants):
        if not check(mut, m):
            errs.append(f"mutant {i} not rejected")
    if errs:
        print("FAIL", *errs, sep="\n"); return 1
    print(f"PASS frontier stakes={len(REQUIRED_IDS)} mutants=3 rejected")
    return 0

if __name__ == "__main__":
    sys.exit(main())
