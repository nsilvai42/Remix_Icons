# Remix Icon Processor

This toolset provides a series of scripts to automatically fetch, recolor, optimize, and package SVG icons from the Remix Icon library.

## Prerequisites

Before running the scripts, ensure you have the following installed:

*   **Git:** For cloning the icon repository.
*   **Bash:** For running the setup script.
*   **Python 3:** For running the processing scripts.
*   **Node.js and npm:** For installing the SVG optimization tool.
*   **SVGO:** The SVG optimization tool. Install it globally by running:
    ```bash
    npm install -g svgo
    ```

## Usage

All commands should be run from the root of this repository. The scripts are designed to be run in the following order:

**1. Setup**

This script clones the official Remix Icon repository and checks out a specific version to ensure consistency.

```bash
bash remix_icon_processor/setup.sh
```

**2. Normalize SVGs**

This script prepares all SVGs for recoloring by ensuring they use `fill="currentColor"` and removing any conflicting attributes.

```bash
python3 remix_icon_processor/normalize_svgs.py
```

**3. Generate Color Variants**

This script generates all the defined color combinations for each icon. The output is placed in the `remix_icon_processor/generated_icons/` directory, which is ignored by Git.

```bash
python3 remix_icon_processor/generate_variants.py
```

**4. Optimize Generated SVGs**

This step uses SVGO to perform a lossless optimization on all the newly generated icons to reduce their file size.

```bash
find remix_icon_processor/generated_icons -name "*.svg" -exec svgo {} +
```

**5. Package Icons**

This script takes the generated and optimized icons and packages them into `.zip` files for each color combination.

```bash
python3 remix_icon_processor/package_icons.py
```

**6. Verify Colors (Optional)**

This script programmatically checks a sample of the generated icons to ensure the colors were applied correctly. It's a useful QA step to confirm the output is as expected.

```bash
python3 remix_icon_processor/verify_colors.py
```

## Output

After running all the steps, you will find the final zipped icon packages in the `remix_icon_processor/packages/` directory.
