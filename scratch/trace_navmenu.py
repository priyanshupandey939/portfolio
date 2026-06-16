import re

with open("assets/css/main.css", "r", encoding="utf-8") as f:
    content = f.read()

# Let's find every occurrence of navmenu or header (case insensitive) and print 100 characters around it
for match in re.finditer(r'navmenu', content, re.IGNORECASE):
    start = max(0, match.start() - 50)
    end = min(len(content), match.end() + 100)
    print(f"Index {match.start()}:\n{content[start:end]}\n" + "="*40)
