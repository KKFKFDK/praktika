import sqlite3
import json

conn = sqlite3.connect("test_people.db")
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

catalog = {"tables": []}

tables = cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

for (name,) in tables:
    columns = cursor.execute(f'PRAGMA table_info("{name}")').fetchall()
    count = cursor.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
    examples = cursor.execute(f'SELECT * FROM "{name}" LIMIT 5').fetchall()

    catalog["tables"].append({
        "name": name,
        "columns": [{"name": c["name"], "type": c["type"]} for c in columns],
        "rows": count,
        "examples": [dict(row) for row in examples]
    })
#json
with open("catalog.json", "w", encoding="utf-8") as f:
    json.dump(catalog, f, ensure_ascii=False, indent=4)

conn.close();