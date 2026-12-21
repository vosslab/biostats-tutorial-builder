# Plan: Tutorials alongside Google Sheets

## Context

Students read tutorial prose in Google Docs and work in Google Sheets. The proposed GitHub
Pages site replaces the prose delivery step. The design test is what happens when a student
returns from Sheets halfway through a calculation. Can they find their place, explain what
the formula does, and use the result to answer a biological question?

## Objectives

- Give instructors one stable link per lesson and a link to any step worth discussing in class.
- Let students read, calculate, check their reasoning and resume in a half-width browser.
- Let a student author correct one source and rebuild the page and workbook together.
- Preserve the humor, illustrations, credit and scientific reasoning of student contributions.

## Design philosophy

Apply "Focus on important issues" from [REPO_STYLE.md](../../REPO_STYLE.md). Spend custom
design effort on the moment a learner switches between prose and spreadsheet. Try Material
for MkDocs for navigation and search. Keep the compiler responsible for teaching content.
A bespoke site shell earns its maintenance cost only if the theme obstructs student tasks
after ordinary layout adjustments.

## Scope

- Migrate every lesson in [TUTORIAL_CATALOG.md](../../TUTORIAL_CATALOG.md) in one release.
- Build 17 lesson pages and 15 student workbooks from the current collection. The three
  Dr. Caffeine pages share one seven-tab workbook. Every other lesson has its own starter.
- Reconcile catalog entries, source files, page routes and downloads on every build.
  Investigate new or unmatched sources before publication. Derive coverage from the catalog
  so future additions flow through the same checks.
- Prepare a reproducible Pages artifact and a reversible late-spring builder migration.

## Non-goals

- Automate Drive uploads, imports, sharing, grading or student account access.
- Collect answers, personal spreadsheet URLs or progress in the website.
- Retire existing office exports, fork the authoring language or automate course link changes.

## Current state summary

[compiler.py](../../../tutorial_lib/compiler.py) produces a document with source locations,
actions, headings and worksheets. [build.py](../../../tutorial_lib/build.py) already supports
shared workbooks. [TUTORIAL_SPEC.md](../../TUTORIAL_SPEC.md) explains optional Google mappings.
An instructor tab URL cannot identify a student's copy.

[build_github_pages.sh](../../../build_github_pages.sh) runs the Python generation step and builds
the static site and TypeScript bundle. The inactive workflow template installs Python and Node
dependencies and uses the same build script.

## User-facing contract

An instructor can share the catalog, a lesson or a step. The catalog groups related lessons
in teaching order and names the statistical question and method. Each page opens with the
scenario, the work students will submit and one clear way to start. Returning students can
jump straight to the steps. Keep one scrolling page per lesson, with a compact Part and Step
outline that yields space to prose when narrow. Preserve browser Find, Back and fragment links.

Use a reviewed Google template link when supplied for that release. Explain how to make a
personal copy once. Otherwise lead with the generated student XLSX and instructions for opening
it in Sheets. Always offer the XLSX. After setup, use visible worksheet names and cell addresses.
Resolve conflicting legacy setup prose in source before release, including the original
instructor link in Babies. Preserve a usable offline path for document readers.

### Worked acceptance examples

Use [babies_1_z_test.md](../../../tutorial_data/babies/babies_1_z_test.md) beside its starter.
The following sketch shows the reading order inside Calculate the Sample Values.

> **Part 1 National Z-Test**
>
> **E5 - Sample size**
> `=COUNT(B2:B40)`   Copy formula
>
> **E6 - Sample mean**
> `=AVERAGE(B2:B40)`   Copy formula
>
> Why continue to row 40 when there are only 24 weights? The range leaves space for
> the extra weights you will try in the practice task.

Keep the authored explanations adjacent to each formula. The sketch illustrates layout only.
At practice, add a weight in B26 and compare the count, mean and test result. Return to the
same step by link, then locate question 1 on the Reflection Questions tab. A reviewer should
be able to tell which observations the formula uses and why the result changed.

Use [brain_rot.md](../../../tutorial_data/brain_rot/brain_rot.md) to test the other direction.
Start with the students' plan to ban early classes. Show the unanswered board before F7.
After the estimate, calculate `=F3-G3`, compare the signed gap with the prediction and find
reflection 2. Preserve the transition from points to standardized units. End with the imagined
Senate victory and reflections 4 and 5. A reader should be able to explain why the 8 AM data
alone cannot predict an 11:30 AM result. Keep checkpoint answers out of preceding captions,
alt text and navigation. Preserve equivalent information for readers using assistive technology.

## Architecture boundaries and ownership

### Mapping (milestones -> components)

| Milestone | Component | Review boundary |
| --- | --- | --- |
| M1 | Compiler and workbook | Same validated inputs, student-visible content and blank work areas |
| M2 | Page shell and interaction | Readable lessons and accurate copying at split width |
| M3 | Catalog and release build | Shared files, public contents and stable links |
| M4 | Builder migration | Same classroom tasks and destinations across builders |

### File scope

- Keep `tutorial_data/` authoritative. Parse the catalog into typed groups and lesson entries for
  source paths, teaching order and shared workbook filenames. Derive titles, steps, formulas and
  reflection numbers from the compiler. Keep drafts out by default.
- Use `tutorial_lib/web_renderer.py` and `python3 -m tutorial_lib.web_build`. Reuse validation
  and workbook generation. Emit the introduction, tutorial body, figures and references.
  Translate bound actions into visible instructions and escape literal text. Reject unsafe
  links and assets outside the lesson. Omit workbook declarations and internal diagnostics.
- Generate a fresh, ignored input directory for `mkdocs.yml` containing only approved pages,
  referenced assets and student files. Use ordinary Markdown and semantic HTML. Keep
  `docs/` private to the build process. Use canonical source-backed section anchors. Check
  collisions before writing and regenerate course links when headings change before release.
- Use `src/style.css` for responsive layout and `src/main.ts` for optional copying. Bundle
  licensed Atkinson Hyperlegible Next and Mono. Use visible labels and keyboard focus.
  Configure the theme to load these assets relative to the project base on every page.
- Adapt the Pages script to generate the index and bundle enhancements, then verify
  `dist/index.html`, `dist/main.js`, and `dist/.nojekyll` after the site builder cleans its
  output. Use the standard GitHub Actions Pages upload and deployment steps. Keep dependencies
  in the project manifests and commit the npm lockfile. Follow
  [GITHUB_PAGES_STYLE.md](../../GITHUB_PAGES_STYLE.md).
- Use `tests/test_tutorial_web.py` and `tests/playwright/` for lasting behavior checks.
  Keep rehearsal notes in `docs/active_plans/reports/` and generated output out of Git.

## Milestone plan

| M | Title | Summary | Goal |
| --- | --- | --- | --- |
| M1 | Compile the collection | Pair every page with its starter | Complete coverage |
| M2 | Review every lesson | Read beside Sheets and trace actions | Accurate student work |
| M3 | Package one release | Verify the entire site from clean inputs | One course-wide switch |
| M4 | Rehearse migration | Compare both builders on the full site | Preserve course links |

Use [tutorial_pages_tasks.md](../workstreams/tutorial_pages_tasks.md) for dispatch and status.
M1 through M3 cover the entire collection. M4 is the separate late-spring builder change.

### Compile the collection

- Depends on: None.
- Deliverables: Complete generated pages, assets, starters and a source-to-output inventory.
- Workstreams: Source review, renderer, shared workbook integration.
- Entry criteria: Read the current catalog and enumerate tutorial sources.
- Exit criteria: Every catalog source resolves to exactly one page and the correct workbook.
  Report missing, duplicate or extra entries by path. Verify all Caffeine links resolve to
  the same workbook. A temporary label correction reaches both relevant outputs on rebuild.
- Workbook evidence is in [tutorial_pages_workbooks.md](../reports/tutorial_pages_workbooks.md).
  The local audit reconciles 17 lesson pages and 15 starters. Two disposable production builds
  traced a seeded Babies label correction into both the rendered HTML and the downloaded XLSX.
- Parallel-plan ready: yes. Content review and compiler work can start together.

### Review every lesson

- Depends on: M1 for generated content and workbook targets.
- Deliverables: Locally served Material site, screenshots and a review record per lesson.
- Workstreams: Layout, workbook verification and independent reading.
- Entry criteria: The inventory reconciles with the full catalog.
- Exit criteria: Every page passes the checks below. Parts 2 and 3 of Caffeine direct students
  to continue in the same copy. Verify that sample work from Part 1 remains available.
  If navigation still obscures instructions after collapsing sidebars, compare a plain HTML
  shell on the same body before adding theme overrides.
- Generated markup check across all 17 lessons found unique IDs and resolving outline
  fragments, 57 native MathML elements, and 35 images with source-matching alt text. Browser
  walkthroughs and the learner review cover the rendered result.
- Parallel-plan ready: yes. Review families independently against one build.

### Package one release

- Depends on: M2 for collection-wide acceptance.
- Deliverables: Clean Pages artifact, course link map, review report and recovery instructions.
- Use `source source_me.sh && python3 -m devel.package_tutorial_pages` when a local ZIP
  and course link map are needed.
- Workstreams: Artifact inspection and course link verification.
- Entry criteria: All lesson reviews pass with no unresolved release blockers.
- Exit criteria: A fresh build serves every mapped URL and download under the project prefix.
  Verify the recovery path. Hold the whole switch if any lesson is missing or broken.
- Parallel-plan ready: yes. Inspect public files and destinations independently.

### Rehearse migration

- Depends on: M2 for a verified baseline, independent of the initial release date.
- Deliverables: Full-site comparison, builder versions and a switch or hold recommendation.
- Workstreams: Build compatibility and classroom behavior.
- Entry criteria: Freeze one complete generated input for both builders.
- Exit criteria: Apply the compatibility policy below and demonstrate artifact restoration.
- Parallel-plan ready: yes. Write comparison outputs to separate directories.

## Test and verification strategy

For every lesson, trace the introduction, numbered steps, substeps, images, references,
worksheet actions and reflections to the compiled source. Verify each download from the
rendered page. Record the following additional checks by family.

| Lessons | Pages | Workbooks | Teaching detail to preserve |
| --- | --- | --- | --- |
| Babies | 3 | 3 | Distinguish known SD, estimated SD and two samples |
| Microbes | 5 | 5 | Check test direction and right-tail F probabilities |
| Dr. Caffeine | 3 | 1 | Carry work across Parts and preserve reflection numbering |
| PETase | 1 | 1 | Keep the synthetic data warning and dilution correction |
| Dog and cat photos | 1 | 1 | Check precision and recall denominators |
| Bacteria Battle | 1 | 1 | Compare identical counts at different axis baselines |
| Brain-Rot | 1 | 1 | Keep all six cartoons in order and the unanswered checkpoint |
| Glowing Patient | 1 | 1 | Preserve scientific notation for the small p-value |
| Rapid Test | 1 | 1 | Check 1,000 simulated patients, scatter plot and Alex case |

- Serve the build under the repository URL prefix. Use a 640 CSS pixel pane to represent
  half a 1280 pixel laptop and repeat at full width. Increase browser zoom to 200 percent.
  Check keyboard navigation, direct links, reload, focus and enlarged figures. The page
  must reflow without horizontal scrolling. Confine wide tables to their own scroll region.
- Copy Babies E16 and compare with the exact compiled IF expression including straight quotes,
  spaces and the comparison operator. Check that wrapping adds no characters. Deny clipboard
  access and disable scripts separately. Keep text selectable and never report a failed copy
  as successful. Follow every lesson and record any step requiring outside explanation.
- Reopen starter files locally. Check target cells, blank student work areas and question
  associations. Exercise calculations in disposable copies using existing local verification.
  Distinguish local evidence from instructor observations in Sheets. Keep live imports outside
  this workflow. A walkthrough by a new reader provides stronger evidence than a screenshot.
- Retain tests for wrong targets, broken copying, leaked private inputs and broken shared
  downloads. Use temporary checks under `tests/_temp/` for counts, screenshots and builder
  comparisons. Avoid assertions on theme markup, inventory sizes or current dates.
- A missing step, unusable control, exposed draft or mismatched workbook holds that release.
  Correct the owning source, renderer or build and repeat the affected path. Keep the prior
  working artifact available until replacement passes.

## Migration and compatibility policy

Start with a pinned Material build and shared `mkdocs.yml`. Run generation before either
builder, avoiding plugin dependencies for lesson semantics. Rehearse in April 2027 ahead of
[Material maintenance ending May 5](https://squidfunk.github.io/mkdocs-material/changelog/).
Target late spring for the switch following the
[Zensical migration guide](https://zensical.org/docs/compatibility/mkdocs/migration/).
Compare published URLs, fragments, search for Cohen's d, workbook downloads, illustrations
and every lesson walkthrough. If parity fails, preserve the last verified static site, document
the failing behavior and reassess the builder before further production builds.

## Risk register

| Trigger | Impact | Owner | Response |
| --- | --- | --- | --- |
| Template differs from starter | Work lands in wrong cells | Lesson editor | Withdraw link and use XLSX |
| Search indexes drafts | Unreviewed material becomes public | Build owner | Restrict inputs and rebuild cleanly |
| Theme changes anchors | Course links break | Web owner | Restore canonical fragments and replay links |
| Compiler changes actions | Page drifts from worksheet | Renderer owner | Compare compiled targets again |
| Optional features delay release | No usable release | Coordinator | Defer features until all lessons pass |

## Rollout and release checklist

- [ ] Record the source revision, browser, viewport, paths tested, failures and retest results.
- [ ] Review public artwork permissions, credits, outbound links, search index and downloads.
- [ ] Run local type, lint, relevant pytest, production build and browser checks before pushing.
      Use `source source_me.sh && python3` for Python. Run any LibreOffice work outside the
      macOS sandbox through repository scripts. Keep Pages generation independent of PDF export.
- [ ] Keep deployment inactive during review. On authorized release, activate the adapted
      workflow, verify the public lesson and workbook links, and retain the previous artifact.
- [ ] Switch all course links together on authorized release. If any required page or workbook
      fails, restore the prior collection or the existing Docs links for the first release.

## Documentation close-out requirements

Update [USAGE.md](../../USAGE.md), [TUTORIAL_SPEC.md](../../TUTORIAL_SPEC.md) and
[README.md](../../../README.md) with verified build, author preview and release instructions.
Record settled choices in [DESIGN_DECISIONS.md](../../DESIGN_DECISIONS.md) and changes in
[CHANGELOG.md](../../CHANGELOG.md). Close temporary checks, link evidence from the task list
and archive the completed plan with working relative links.
