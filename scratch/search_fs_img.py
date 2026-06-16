import re

def search_text():
    files = ["index.html", "portfolio-details.html"]
    
    # Search for full stack variations
    pattern_fs = re.compile(r'full\s*stack|full-stack', re.IGNORECASE)
    # Search for old profile photo
    pattern_img = re.compile(r'profile-square-1\.webp', re.IGNORECASE)
    
    for f_name in files:
        print(f"\n--- Searching in {f_name} ---")
        with open(f_name, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        for idx, line in enumerate(lines):
            line_num = idx + 1
            if pattern_fs.search(line):
                print(f"Line {line_num} [FS]: {line.strip()}")
            if pattern_img.search(line):
                print(f"Line {line_num} [IMG]: {line.strip()}")

if __name__ == "__main__":
    search_text()
