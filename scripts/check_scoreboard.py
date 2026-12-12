import csv,sys
rows=list(csv.DictReader(open('data/scoreboard.csv')))
if not rows: raise SystemExit('empty')
for r in rows:
    x,y=float(r['x_formalization']),float(r['y_novelty'])
    if not (0<=x<=100 and 0<=y<=100): raise SystemExit(r)
    if r['label'] not in {'PURE','CLAIM','written','computational','conditional','port','classical'}: raise SystemExit(r)
print(f"PASS {len(rows)} rows")
