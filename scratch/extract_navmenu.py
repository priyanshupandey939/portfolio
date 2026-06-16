import re

with open("assets/css/main.css", "r", encoding="utf-8") as f:
    content = f.read()

# find all selector blocks and their content
# e.g., selector { content }
# We will find blocks that match .navmenu in their selectors
blocks = re.findall(r'([^{]*navmenu[^{]*\{[^}]*\})', content)
for block in blocks:
    print("-" * 40)
    print(block.strip())
