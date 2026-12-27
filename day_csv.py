import csv

rows = [
    ["name", "score", "city"],
    ["张三", 85, "广州"],
    ["李四", 58, "深圳"]
]

with open("students.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

with open("students.csv", "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)