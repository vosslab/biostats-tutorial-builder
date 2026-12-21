# Tutorial Pages release rehearsal

The December 21, 2026 preproduction build contains all 17 lessons and 15 student workbooks.
Every course link resolves under the GitHub Pages project prefix in the local rehearsal. The
release archive restores all 123 files byte-for-byte, including `.nojekyll`. Pages activation
and the course link switch remain pending.

## Release files

- `dist/` is the fresh GitHub Pages build.
- `tutorial_output/tutorial_pages_course_links.md` lists the catalog and 17 lesson and workbook
  pairs under `https://vosslab.github.io/biostats-tutorial-builder/`. The three Caffeine lessons
  share one workbook.
- `tutorial_output/tutorial_pages_release.zip` contains the contents of `dist/` at the archive
  root. It is 16,511,999 bytes with SHA-256
  `1462a6050c721d1fb6045455fc99fc752d12dfff5207813daee9bd5e3bcf4a0b`.
- `tutorial_output/pages_screens/final/` contains ten Chrome screenshots encoded as WebP at
  quality 90. The catalog, Babies 1 and E16 captures cover 320, 640 and 1280 CSS pixels.
  The additional 640-pixel E16 screenshot shows keyboard focus. All captures use the same
  `dist/` as the release package.

## Integration checks

The checker served `dist/` under `/biostats-tutorial-builder/`. It loaded 19 HTML documents,
including the catalog and error page. The 68 inventory URLs consist of one catalog, 17 lessons,
35 images and 15 workbooks. The 73 HTML-linked URLs count unique project-prefixed paths after
removing query strings and fragments, and include all 68 inventory URLs. Each HTTP response
matched its file in `dist/`. The standalone catalog URL and all 17 ordered lesson and workbook
pairs matched the rendered HTML and inventory. Each of the 378 unique internal HTML fragment
destinations and every inventoried lesson anchor resolved to exactly one element.

The downloaded Babies 3 workbook's `Reflection Questions!A2` matched the normalized source
prompt exactly. It asks students to interpret either a two-tailed difference or a right-tailed
increase in Joe's population mean birth weight, according to their choice before calculating
summaries. The built lesson puts the choice before any summary calculations, covers both
interpretations and directs students to answer reflection question 1.

The 21 HTML, JSON and XML files, including the search index, had no matches for the sampled
draft, answer key, teacher copy, staff-only, student-data or password markers. All 15 XLSX
files passed ZIP integrity checks. The release ZIP passed its integrity check and was extracted
into a fresh temporary directory. The restored path and SHA-256 map matched `dist/` exactly.
To recover the site, extract the entire verified ZIP and use its root as the Pages artifact.

Chrome measured no document-level horizontal overflow across the catalog and all 17 lessons
at 320, 640 and 1280 CSS pixels, and at 640 and 1280 pixels with 200 percent CSS zoom. It
also verified keyboard navigation from the Babies 1 outline, visible focus on the E16 copy
button, and keyboard scrolling and reflow with JavaScript disabled for the Microbes 5 table.
Chrome ran outside the shell sandbox. See the learner and workbook reviews for interaction
and worksheet evidence.
[tutorial_pages_walkthrough.md](tutorial_pages_walkthrough.md),
[tutorial_pages_workbooks.md](tutorial_pages_workbooks.md)

## Build and verification record

The source was the working tree at HEAD `ecf56009d26ddaeb431940cfbc2a64229e897041`, including
pending preproduction edits. The tool versions were Python 3.12.16, MkDocs 1.6.1, Node
v26.15.1, npm 11.21.3 and Chrome 159.0.8154.113. MkDocs reported the Material end-of-life
notice and listed the lessons omitted from the navigation configuration. The catalog links to
all 17 lesson routes.

```sh
source source_me.sh && ./build_github_pages.sh
source source_me.sh && python3 -m devel.package_tutorial_pages
source source_me.sh && python3 /tmp/biostats_release_refreeze.py
node /tmp/biostats-layout-review.cjs dist "$capture_dir"
node /tmp/biostats-layout-refreeze-keyboard.cjs dist
cwebp -quiet -q 90 "$capture" -o "tutorial_output/pages_screens/final/$name.webp"
```

The build, packager, one-off release checker and both browser passes exited with status 0.
The checker opened the packager's ZIP and extracted it for comparison. The conversion command
ran once per layout capture. Public GitHub Pages responses and live Google Sheets import
remain unverified.
