with open("assets/css/main.css", "r", encoding="utf-8") as f:
    lines = f.readlines()

for idx, line in enumerate(lines):
    if "index-page" in line or "header" in line.lower() and "fixed" in line.lower():
        print(f"Line {idx+1}: {line.strip()}")
