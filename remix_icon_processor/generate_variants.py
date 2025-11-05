import os
import re
import shutil

# Define color palette
COLORS = {
    'BLACK': '#000000',
    'WHITE': '#FFFFFF',
    'TEAL': '#166886',
    'YELLOW': '#fff200',
    'SUCCESS_VIOLET': '#a632ae'
}

# Define color combinations (icon_color, background_color)
COLOR_COMBOS = {
    'black-yellow': (COLORS['BLACK'], COLORS['YELLOW']),
    'teal-yellow': (COLORS['TEAL'], COLORS['YELLOW']),
    'black-white': (COLORS['BLACK'], COLORS['WHITE']),
    'teal-white': (COLORS['TEAL'], COLORS['WHITE']),
    'yellow-black': (COLORS['YELLOW'], COLORS['BLACK']),
    'yellow-teal': (COLORS['YELLOW'], COLORS['TEAL']),
    'yellow-violet': (COLORS['YELLOW'], COLORS['SUCCESS_VIOLET']),
    'white-violet': (COLORS['WHITE'], COLORS['SUCCESS_VIOLET']),
    'violet-yellow': (COLORS['SUCCESS_VIOLET'], COLORS['YELLOW']),
    'violet-white': (COLORS['SUCCESS_VIOLET'], COLORS['WHITE'])
}

def generate_variants(source_dir, output_dir):
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    os.makedirs(output_dir, exist_ok=True)

    for combo_name, (icon_color, bg_color) in COLOR_COMBOS.items():
        combo_output_dir = os.path.join(output_dir, combo_name)
        os.makedirs(combo_output_dir, exist_ok=True)

        for root, _, files in os.walk(source_dir):
            for file in files:
                if file.endswith('.svg'):
                    source_file_path = os.path.join(root, file)

                    relative_path = os.path.relpath(source_file_path, source_dir)
                    dest_file_dir = os.path.join(combo_output_dir, os.path.dirname(relative_path))
                    os.makedirs(dest_file_dir, exist_ok=True)
                    dest_file_path = os.path.join(dest_file_dir, file)

                    with open(source_file_path, 'r') as f:
                        content = f.read()

                    content = content.replace('fill="currentColor"', f'fill="{icon_color}"')
                    content = content.replace('<svg', f'<svg style="background-color:{bg_color}"')

                    with open(dest_file_path, 'w') as f:
                        f.write(content)

def main():
    source_dir = 'remixicon'
    output_dir = 'remix_icon_processor/generated_icons'
    generate_variants(source_dir, output_dir)

if __name__ == '__main__':
    main()
