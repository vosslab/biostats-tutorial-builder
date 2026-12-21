# Tutorial Pages task list

Use [tutorial_pages.md](../active/tutorial_pages.md) for the walkthroughs and release criteria.
The initial implementation and the preproduction follow-up passed local integration review.
Public activation, rights and credits review, external link checks, and the late-spring builder
migration remain open.

## Compile the collection

- [x] **A. Lesson editor (editor D3; student XLSX with Caffeine continuity).** Reconcile the catalog with every tutorial source. Record each
  lesson path, workbook group, setup instructions, credits, assets and reviewed destinations.
  Resolve conflicting setup prose. Use XLSX delivery wherever template links are unverified.
  Evidence: [source inventory](../reports/tutorial_pages_sources.md).
- [x] **B. Compiler developer (renderer D1; generator D2).** D1 implements `render_lesson(document, workbook_url, asset_dir)` with Markdown and `article.tutorial`, and worksheet actions using `data-sheet` and `data-target`, plus `code.formula`. D2 generates without arguments under `tutorial_output/pages_input/<source_stem>/index.md` and workbooks, with private `pages_inventory.json`. Generate every lesson body and starter from validated inputs.
  Merge Caffeine sources in teaching order for its shared workbook. Hand off the page paths,
  anchors, downloads and assets. Demonstrate a temporary label correction in both outputs.
  Evidence: [workbook review](../reports/tutorial_pages_workbooks.md) and [release rehearsal](../reports/tutorial_pages_release.md).
- [x] **C. Site developer (fonts D2; dependent on A and B).** Use project prefix, `next.woff2` and `mono.woff2`. Build the complete catalog and all pages.
  Own the theme, assets, manifests and build script. Serve under the project prefix and
  verify that unlisted drafts stay out of pages, downloads and search.
  Evidence: [release rehearsal](../reports/tutorial_pages_release.md).

## Verify the collection

- [x] **D. Workbook reviewer (D1, after A and B).** Trace every action to its worksheet and target.
  Check blank student cells, reflection numbering and the family checks in the plan.
  Enter sample work in Caffeine Part 1 and locate it again from Part 3 in the same copy.
  Evidence: [workbook review](../reports/tutorial_pages_workbooks.md).
- [x] **E. Interaction developer (design browser D1 and D2; after C).** Add accessible copying, compact navigation and
  figure enlargement. Check every page at split width. Demonstrate clipboard success and
  denial with Babies E16. Report keyboard, zoom and fragment navigation results.
  Verification evidence: 18 LibreOffice cases and 11 Playwright cases, run using documented
  commands with LibreOffice outside the sandbox and `PW_CHROMIUM_PATH` set to system Chrome.
- [x] **F. Independent reader (after D and E).** Walk every lesson from setup to final task.
  Record confusion, assistance and worksheet outcomes per page. Return defects to their
  owners and retest. Distinguish local evidence from unverified live Sheets behavior.
  The retested Babies 3 reflection now follows either chosen alternative. See the
  [independent walkthrough](../reports/tutorial_pages_walkthrough.md) and
  [workbook review](../reports/tutorial_pages_workbooks.md). Classroom use and live Sheets
  behavior remain unverified.

## Release and migrate

- [x] **G. Release maintainer (local package accepted; after F).** Rebuild from clean inputs, inspect public files and
  verify all catalog routes and downloads. Deliver one complete artifact and a link map.
  Rehearse recovery. Keep the existing course links until the complete release is authorized.
  Evidence: the [release rehearsal](../reports/tutorial_pages_release.md).
- [x] **H. Build maintainer (initial local rehearsal accepted; after F).** Compare the whole collection with Zensical in an
  isolated directory before the late-spring switch. Record versions, compatibility issues
  and the recovery result. Repeat against current sources before switching. Evidence: the
  [Zensical rehearsal](../reports/tutorial_pages_zensical.md).

## Verify the preproduction follow-up

- [x] Verify that the typed catalog controls shared filenames and merge order, and that individual
  starter names follow their source stems. Check generic continuation guidance beside the
  Part-specific directions in the Caffeine lesson prose.
- [x] Build with `python3 -m tutorial_lib.web_build` through the Pages build script. Check the
  outline and inventory against the current generated heading IDs. Verify all lesson and workbook
  destinations under the project prefix.
- [x] Confirm the build leaves `dist/index.html`, `dist/main.js`, and `dist/.nojekyll` and
  the inactive template uses the default upload exclusions.
  [GITHUB_PAGES_STYLE.md](../../GITHUB_PAGES_STYLE.md)
- [x] Rehearse the optional local recovery package with
  `source source_me.sh && python3 -m devel.package_tutorial_pages`. Compare the ZIP contents
  with `dist/` and the course link map with the current inventory and HTML.
- [x] Accept the updated local integration and release review.

The clean, disposable checkout used freshly installed pip and npm dependencies on macOS with
Python 3.12.16 and Node 26.15.1, with `PYTHONPATH` unset. Under the project prefix, the follow-up
verified 17 lessons, 15 workbook downloads, 354 inventoried heading anchors and 897 local
`href` and `src` references. All 11 Playwright checks passed. The private inventory records
the current heading fragments. The course link map lists the catalog route and the ordered
lesson and workbook destinations. The optional ZIP restored all 123 local files byte-for-byte.
[tutorial_pages_release.md](../reports/tutorial_pages_release.md)

## Record review evidence

Copy this record into the review report for each walkthrough. Keep student identifiers,
private spreadsheet links and completed student work out of the evidence.

| Field | Record |
| --- | --- |
| Build | Source revision, builder version, lesson path and workbook |
| Conditions | Browser, viewport, zoom, keyboard and clipboard state |
| Task | Starting step, intended action and expected worksheet outcome |
| Observation | Actual outcome, assistance needed and evidence location |
| Decision | Pass, hold or unverified, with responsible owner and retest result |

## Coordination status

- A owns editor D3 and the student XLSX input contract. B owns renderer D1 and generator D2.
  C owns site/layout/font installation. D owns workbook/Calc verification. E owns design/browser/layout.
  F owns independent reader proof. G owns release. H owns compatibility and migration.
- A through E implementation and local integration quality were accepted in the initial review.
  The Zensical report supports H. The initial full suite reported 2,454 passed and one pre-existing
  failure in `tests/test_root_script_budget.py`; `git ls-tree --name-only HEAD` lists seven root
  scripts, while that test expects the older budget. `./check_codebase.sh` passed.
- The preproduction full suite reported 2,608 passes and the same root-script budget failure.
- Serialized reviews and codebase checks are recorded in the linked reports. The walkthrough
  passed 11 Playwright checks and the workbook review covered 18 Calc cases.
- The local release rehearsal verified 17 lessons and 15 workbooks, including one shared
  seven-tab Caffeine starter, along with 68 inventory URLs and 73 unique HTML-linked paths.
  See the [workbook review](../reports/tutorial_pages_workbooks.md) and
  [release rehearsal](../reports/tutorial_pages_release.md).
- Public activation remains pending authorization, rights and credits review, and external link
  checks. Keep current course links until authorization. The late-spring Zensical migration is
  future work; its initial local compatibility rehearsal passed. No existing published lesson
  fragments were identified in repository history. Hosted behavior and live Sheets behavior
  remain unverified.
