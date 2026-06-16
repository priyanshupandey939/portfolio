with open("assets/css/main.css", "r", encoding="utf-8") as f:
    content = f.read()

# Let's search for lines containing navmenu within a media query
# We can search by reading the file and keeping track of curly braces
import re

media_blocks = re.findall(r'@media[^{]*\{[^{}]*\}', content)
# Wait, media queries can have nested blocks, so let's parse it character by character
media_queries = []
current_media = None
brace_count = 0
current_block = []

for line in content.splitlines():
    if "@media" in line:
        current_media = line
        brace_count = 0
        current_block = [line]
        continue
    if current_media is not None:
        current_block.append(line)
        brace_count += line.count('{') - line.count('}')
        if brace_count <= 0:
            media_queries.append("\n".join(current_block))
            current_media = None

for mq in media_queries:
    if "navmenu" in mq or "header" in mq:
        print("="*50)
        print(mq)
