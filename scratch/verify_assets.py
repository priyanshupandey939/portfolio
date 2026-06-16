import os
import re

def verify_files():
    workspace = r"c:\Users\kingk\Downloads\New folder\Style"
    html_files = ["index.html", "portfolio-details.html"]
    
    missing_assets = []
    checked_count = 0
    
    for html_file in html_files:
        path = os.path.join(workspace, html_file)
        if not os.path.exists(path):
            print(f"Error: {html_file} does not exist!")
            continue
            
        print(f"\nVerifying {html_file}...")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
            
        # Regex to find src="..." and href="..." references
        links = re.findall(r'(?:src|href)=["\'](.*?)["\']', content)
        for link in links:
            # Clean up query params if present, e.g. "portfolio-details.html?project=..."
            link_clean = link.split('?')[0]
            # Clean up hashes, e.g. "index.html#portfolio"
            link_clean = link_clean.split('#')[0]
            
            # Ignore external protocols, empty links, and self-links
            if not link_clean or link_clean.startswith(('http://', 'https://', 'mailto:', 'tel:', '//', '#')):
                continue
                
            checked_count += 1
            full_path = os.path.normpath(os.path.join(workspace, link_clean))
            if not os.path.exists(full_path):
                missing_assets.append((html_file, link, full_path))
                        
        # Check swiper images and other images hardcoded in dynamic loader scripts in portfolio-details.html
        if html_file == "portfolio-details.html":
            img_matches = re.findall(r'\"assets/img/portfolio/portfolio-\d+\.webp\"', content)
            for img in img_matches:
                img_path = img.strip('"')
                checked_count += 1
                full_path = os.path.normpath(os.path.join(workspace, img_path))
                if not os.path.exists(full_path):
                    missing_assets.append((html_file, img_path, full_path))

    print(f"\nChecked {checked_count} file references.")
    if missing_assets:
        print(f"WARNING: Found {len(missing_assets)} missing asset links:")
        for file, ref, full in missing_assets:
            print(f"  - In {file}: '{ref}' -> file not found at {full}")
    else:
        print("SUCCESS: All referenced local assets exist!")

if __name__ == "__main__":
    verify_files()
