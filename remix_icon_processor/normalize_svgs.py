import os
import re

def normalize_svg(file_path):
    with open(file_path, 'r') as f:
        content = f.read()

    # Ensure the fill attribute is set to currentColor
    if 'fill=' not in content:
        content = content.replace('<svg', '<svg fill="currentColor"')
    else:
        content = re.sub(r'fill="[^"]*"', 'fill="currentColor"', content)

    # Remove stroke attributes
    content = re.sub(r'stroke="[^"]*"', '', content)

    with open(file_path, 'w') as f:
        f.write(content)

def main():
    icons_dir = 'remixicon'
    for root, _, files in os.walk(icons_dir):
        for file in files:
            if file.endswith('.svg'):
                normalize_svg(os.path.join(root, file))

if __name__ == '__main__':
    main()
