import re

def check_placeholders():
    files = ["index.html", "portfolio-details.html"]
    patterns = [
        (r'lorem\s+ipsum', "Lorem Ipsum"),
        (r'placeholder', "Placeholder"),
        (r'client\s+', "Client"),
        (r'bootstrapmade', "BootstrapMade (user-facing)"),
    ]
    
    for f_name in files:
        print(f"Checking {f_name}...")
        with open(f_name, "r", encoding="utf-8") as f:
            content = f.read()
            
        # Strip comments to avoid checking template credits
        content_no_comments = re.sub(r'<!--.*?-->', '', content, flags=re.DOTALL)
        content_no_comments = re.sub(r'/\*.*?\*/', '', content_no_comments, flags=re.DOTALL)
        
        for pat, desc in patterns:
            matches = list(re.finditer(pat, content_no_comments, re.IGNORECASE))
            if matches:
                print(f"  - Found {len(matches)} matches for '{desc}':")
                for match in matches:
                    start = max(0, match.start() - 30)
                    end = min(len(content_no_comments), match.end() + 30)
                    snippet = content_no_comments[start:end].replace('\n', ' ')
                    print(f"    ... {snippet.strip()} ...")

if __name__ == "__main__":
    check_placeholders()
