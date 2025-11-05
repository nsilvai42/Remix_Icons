import os
import re

# Define color palette
COLORS = {
    'BLACK': '#000000',
    'WHITE': '#FFFFFF',
    'TEAL': '#166886',
    'YELLOW': '#FFF200',
    'SUCCESS_VIOLET': '#A632AE'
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

ICONS_TO_TEST = [
  'icons/Arrows/arrow-down-circle-fill.svg',
  'icons/Buildings/home-fill.svg',
  'icons/Business/pie-chart-fill.svg',
  'icons/System/settings-fill.svg'
]

def normalize_hex(color_str):
    if color_str.startswith('#') and len(color_str) == 4:
        return ('#' + color_str[1] * 2 + color_str[2] * 2 + color_str[3] * 2).upper()
    return color_str.upper()

def verify_svg_colors(base_dir):
    all_passed = True
    for combo_name, (icon_color, bg_color) in COLOR_COMBOS.items():
        print(f"Verifying combo: {combo_name}...")
        for icon_path in ICONS_TO_TEST:
            file_path = os.path.join(base_dir, combo_name, icon_path)

            with open(file_path, 'r') as f:
                content = f.read()

            fill_match = re.search(r'fill="([^"]+)"', content)
            actual_fill = fill_match.group(1) if fill_match else None

            bg_match = re.search(r'style="background-color:([^"]+)"', content)
            actual_bg = bg_match.group(1) if bg_match else None

            if not actual_fill or not actual_bg:
                print(f"  [FAIL] {icon_path} - Attribute not found")
                if not actual_fill: print(f"    - Fill attribute missing.")
                if not actual_bg: print(f"    - Background attribute missing.")
                all_passed = False
                continue

            normalized_actual_fill = normalize_hex(actual_fill)
            normalized_expected_fill = normalize_hex(icon_color)
            normalized_actual_bg = normalize_hex(actual_bg)
            normalized_expected_bg = normalize_hex(bg_color)

            if normalized_actual_fill != normalized_expected_fill or normalized_actual_bg != normalized_expected_bg:
                print(f"  [FAIL] {icon_path} - Color mismatch")
                print(f"    Expected fill: {icon_color}, Actual: {actual_fill}")
                print(f"    Expected bg:   {bg_color}, Actual: {actual_bg}")
                all_passed = False
            else:
                print(f"  [PASS] {icon_path}")

    return all_passed

def main():
    base_dir = 'remix_icon_processor/generated_icons'
    if verify_svg_colors(base_dir):
        print("\nAll color checks passed!")
    else:
        print("\nSome color checks failed.")
        exit(1)

if __name__ == '__main__':
    main()
