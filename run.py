"""Reproduce the analysis using the included synthetic event data."""
import csv
import math
import sqlite3
from pathlib import Path

base = Path(__file__).resolve().parent
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE experiment (uid INTEGER, variant TEXT, paid INTEGER)")
with (base / "data.csv").open(newline="", encoding="utf-8") as source:
    reader = csv.reader(source)
    assert next(reader) == ['uid', 'variant', 'paid']
    db.executemany("INSERT INTO experiment VALUES (?, ?, ?)", reader)

query = (base / "analysis.sql").read_text(encoding="utf-8")
cursor = db.execute(query)
rows = cursor.fetchall()
with (base / "result.csv").open("w", newline="", encoding="utf-8") as dest:
    writer = csv.writer(dest)
    writer.writerow([col[0] for col in cursor.description])
    writer.writerows(rows)
for row in rows:
    print(*row)
db.close()

a, b = rows
assert a[1]==b[1]==10000
delta=b[3]-a[3]
se=math.sqrt(sum(r[3]*(1-r[3])/r[1] for r in (a,b)))
stats=f'Difference B-A (pp): {100*delta:.2f}\n95% CI (pp): [{100*(delta-1.96*se):.2f}, {100*(delta+1.96*se):.2f}]'
print(stats)
(base/'interval.txt').write_text(stats,encoding='utf8')

