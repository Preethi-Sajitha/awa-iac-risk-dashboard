import json
from pathlib import Path


file_path = Path("scan_results/TC01_results.json")

if not file_path.exists():
    print("The JSON file was not found.")
    raise SystemExit

with file_path.open("r", encoding="utf-8") as file:
    data = json.load(file)

print(type(data))
print(data.keys())