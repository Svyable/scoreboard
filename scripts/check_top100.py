import re,sys
p='docs/top100.md'
t=open(p).read()
rows=re.findall(r'^\| (\d+) \|',t,re.M)
if rows!=[str(i) for i in range(1,101)]:
    print('FAIL ranks',rows[:5],len(rows)); sys.exit(1)
for bad in ['TODO','sorry interface']:
    if bad in t: print('FAIL',bad); sys.exit(1)
print('PASS top100: 100 ranked rows')
