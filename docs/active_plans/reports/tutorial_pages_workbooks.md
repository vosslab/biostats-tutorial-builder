# Tutorial Pages workbook review

Date of review: 2026-12-21

## Inventory and student work areas

The generated `pages_inventory.json` matches all 17 tutorial sources, with one generated
lesson per source and 15 distinct workbook downloads. Each generated page links to its
inventory workbook under the output directory's `pages_input/workbooks/`. The 15 files were
reopened with openpyxl. For the final check, the generator wrote a fresh baseline into an
isolated output directory.

- Verified the sheet name and cell or range address for 359 directly targeted compiler actions.
- Confirmed 677 authored student entry cells were empty. Checked 333 generated fill targets
  explicitly and confirmed they were empty as well. These are two checks with overlapping cells.
- Checked all 56 compiled reflection questions against their workbook rows across 17 lessons.
  The expected identifier and question text match, with the editable `answer here` placeholder
  immediately below each question.
- Caffeine Part 3's tutorial places questions 3.4 and 3.5 before 3.3 beside their respective
  activities. The workbook associates all seven identifiers with the correct questions and orders
  them from 3.1 through 3.7.

## Caffeine continuity

All three parts download the same XLSX. The tab order is `Data`, `Sample Mean`,
`Part 1 Reflection`, `Linear Regression`, `Part 2 Reflection`, `Quadratic Regression`,
and `Part 3 Reflection`. In a disposable copy, entered a marker in the blank
`Sample Mean!E2` cell, saved and reopened the file, and confirmed it still held the marker and
both Part 3 tabs.

## Shared source rebuild

Copied the current catalog and full tutorial source tree to a temporary directory. In the
temporary Babies Part 1 source, changed the supplied `Statistical Names` header to
`Statistic Names` in the workbook seed table and the accompanying D1 instruction. The source
generator and strict MkDocs build ran once before the edit and once after it. The results were
checked in the final site directory in both runs.

| Output | Original source | Edited source |
| --- | --- | --- |
| Babies Part 1 HTML lesson text | Statistical Names | Statistic Names |
| Downloaded workbook `Part 1 National Z-Test!D1` | Statistical Names | Statistic Names |
| Downloaded workbook `Part 1 National Z-Test!D5` | Empty | Empty |

The D1 header is an already supplied label. D5 is a label students enter themselves. The test
checked that updating a supplied label surfaces in both products while the student entry
remains empty.

## Commands and scope

Ran `source source_me.sh && python3 /private/tmp/tutorial_pages_d_verify.py` from the repository.
The disposable script used `compile_document` and openpyxl for the inventory and saved-copy
checks. It called the normal Pages generator's `generate(catalog, output)` with the copied catalog
and temporary output paths, bundled the current interaction with esbuild, and ran
`python3 -m mkdocs build --clean --strict --config-file "$temp/mkdocs.yml"` for each source version.
Both builds returned zero. MkDocs reported that lessons are outside the theme navigation and
printed Material's end-of-life notice. The generated comparison files were removed with their
temporary directory.

This review establishes structural XLSX coverage and verifies file-level carryover. Formula
recalculation, walkthroughs by a new reader, and live Google Sheets import remain separate
verification.
