with open("assets/css/main.css", "r", encoding="utf-8") as f:
    lines = f.readlines()

for idx, line in enumerate(lines):
    if ".navmenu" in line or ".header" in line:
        print(f"Line {idx+1}: {line.strip()}")
