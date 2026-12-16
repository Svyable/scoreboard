import pathlib,sys
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '.')
need=['research-standard.md','impact-matrix.md','mathecon-index.md','proofatlas-matrix.md','discoverability-audit.md','profile-readme.md','achievements.md']
for n in need:
    p=root/'docs'/n
    if not p.exists() or p.stat().st_size<200: raise SystemExit(f'missing/small {n}')
text=' '.join((root/'docs'/n).read_text() for n in need)
for bad in ['TODO','sorry-free breakthrough claimed','proven novel']:
    if bad in text: raise SystemExit(f'overclaim marker {bad}')
for req in ['candidate-novel','standard axioms','donor','not peer review']:
    if req not in text: raise SystemExit(f'missing label {req}')
print('PASS next-phase docs',len(need))
