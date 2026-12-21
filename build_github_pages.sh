#!/usr/bin/env bash
# Generate tutorial pages, bundle the optional interaction, and build Pages output.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

if [ ! -f tutorial_lib/web_build.py ]; then
	echo "ERROR: missing tutorial_lib/web_build.py" >&2
	exit 1
fi
if [ ! -f src/main.ts ] || [ ! -f src/style.css ] || [ ! -s src/fonts/next.woff2 ] || [ ! -s src/fonts/mono.woff2 ]; then
	echo "ERROR: expected src/main.ts, src/style.css, and the bundled font files in src/fonts" >&2
	exit 1
fi
if [ ! -x node_modules/.bin/esbuild ]; then
	echo "ERROR: install project dependencies with npm ci and pip before building" >&2
	exit 1
fi

# Run as a module from the repository root so Python resolves project packages
# without environment-specific PYTHONPATH additions.
python3 -m tutorial_lib.web_build

PAGES_INPUT="tutorial_output/pages_input"
test -f "$PAGES_INPUT/index.md" || { echo "ERROR: generator did not create $PAGES_INPUT/index.md" >&2; exit 1; }
if [ ! -d "$PAGES_INPUT/workbooks" ] || [ -z "$(find "$PAGES_INPUT/workbooks" -type f -name '*.xlsx' -print -quit)" ]; then
	echo "ERROR: generator did not place workbook downloads in $PAGES_INPUT/workbooks" >&2
	exit 1
fi
cp src/style.css "$PAGES_INPUT/style.css"
./node_modules/.bin/esbuild src/main.ts --bundle --format=esm --target=es2020 --platform=browser --minify --outfile="$PAGES_INPUT/main.js"
rm -rf "$PAGES_INPUT/fonts"
cp -R src/fonts "$PAGES_INPUT/fonts"

python3 -m mkdocs build --clean --strict
touch dist/.nojekyll
for required in dist/index.html dist/main.js dist/.nojekyll; do
	if [ ! -f "$required" ]; then
		echo "ERROR: Pages build did not produce $required" >&2
		exit 1
	fi
done
echo "Built dist/ (GitHub Pages-ready)."
