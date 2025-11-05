import os
import shutil

def package_icons(source_dir, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    for combo_name in os.listdir(source_dir):
        combo_path = os.path.join(source_dir, combo_name)
        if os.path.isdir(combo_path):
            shutil.make_archive(os.path.join(output_dir, combo_name), 'zip', combo_path)

def main():
    source_dir = 'remix_icon_processor/generated_icons'
    output_dir = 'remix_icon_processor/packages'
    package_icons(source_dir, output_dir)

if __name__ == '__main__':
    main()
