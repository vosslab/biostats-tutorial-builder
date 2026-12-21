# Zensical compatibility rehearsal

Keep Material for the current release and repeat the comparison on the final late-spring
migration candidate. The frozen release input built successfully with Zensical, but its
undelimited lesson title metadata appeared as visible text and changed all 17 lesson
browser titles. A second build with delimited YAML fixed both problems and preserved
the lesson walkthroughs. [tutorial_pages.md](../active/tutorial_pages.md)

## Snapshot and tools

- Snapshot from the December 21, 2026 local release build at approximately 2:02 p.m.
  Central time. The worktree used base commit `ecf56009d26ddaeb431940cfbc2a64229e897041`
  with uncommitted release changes. Later CSS refinements fall outside the snapshot.
- Both builds used the same copied `mkdocs.yml` and generated `tutorial_output/pages_input/`.
  The MkDocs baseline was the copied production `dist/`. The candidate used Zensical's
  default modern theme with the shared configuration.
- Python 3.12.16, MkDocs 1.6.1, Material 9.8.2, Zensical 0.1.6, Zensical UI 0.0.45,
  Node 26.15.1, Playwright 1.66.1, and Chromium 160.0.8195.19 on Apple silicon macOS.
- Local snapshots, scripts and logs are under the ignored `tutorial_output/zensical_review/`.
  The input manifest is a sorted list of relative paths and file SHA-256 digests.
  Its SHA-256 is `aeb1d76b15a7e6f59f2b7d99735d2f8167f8b33368ed5f3f1d0c817c27781790`.
  The config SHA-256 is `1f4efa3f54ca8548f269a2912a82c734e390b89fa8886479956cdd2d353fce8d`.

## Results

| Check | Result |
| --- | --- |
| Public routes | Same catalog and 17 lesson directory URLs, with matching canonicals and sitemap URL sets |
| Walkthroughs | All 17 parsed lesson articles match, including steps, worksheet targets, native MathML, captions and alternative text |
| Links and fragments | Same sequence of 395 authored IDs, 693 link references and 35 image references. Both resolve 722 internal URL references and 601 fragment references |
| Formula text | All 210 formula strings match exactly |
| Published asset bytes | All 15 XLSX workbooks and all 35 illustrations match the input bytes, as do custom CSS, JavaScript, fonts and accompanying text files |
| Lesson titles | 17 changed browser titles and 17 visible `title:` preambles with the original Markdown. Zero title mismatches and zero preambles with delimited YAML |
| Browser interactions | All 13 browser checks pass for each of the four artifacts. They cover the catalog and all lesson routes at 640px, formula copy, clipboard denial, script-free formula text, keyboard outline links, workbook links, the figure dialog, and image decoding |
| Pages marker | The production snapshot contained `.nojekyll`. Both builders omitted it when run directly. The production build script provides the marker under [GITHUB_PAGES_STYLE.md](../../GITHUB_PAGES_STYLE.md). |

Search uses different browser controls across the two builders. A query for `Cohen's d`
returns the Brain Rot tutorial in both. Zensical presents **Step 4: Unleash Cohen's d**
as a search option and opens its `#step-unleash-cohens-d` fragment. MkDocs links to the
lesson. The rehearsal covers this query and destination under the project prefix. Search
ranking across other queries and live Pages
deployment fall outside this comparison.

## Title metadata follow-up

The generated lesson Markdown began with a bare `title: ...` line. Zensical treats it as a
paragraph above the lesson body. In a second copy of the same generated input, replacing each
bare title with a delimited YAML front matter block and a JSON-quoted string restored the page
title in both builders. It handled titles containing colons, apostrophes and embedded double
quotes. Both builders preserved the route, lesson content, formula, fragment, and asset counts.
The second input manifest SHA-256 is
`0879ef1b03ec2597b483043ac65aa594867da5efb5774d7e97114dd27caa6bf0`.

## Local reproduction

The following commands assume a freshly built `dist/` and a fresh review directory. Zensical
runs with dependencies installed only under the review directory.

```bash
source source_me.sh
review="$PWD/tutorial_output/zensical_review"
mkdir -p "$review/tutorial_output"
cp -R tutorial_output/pages_input "$review/tutorial_output/"
cp -R dist "$review/mkdocs_dist"
cp mkdocs.yml "$review/"
python3 -m pip install --disable-pip-version-check --target "$review/packages" zensical==0.1.6
(
  cd "$review" &&
  PYTHONPATH="$review/packages" python3 "$review/packages/bin/zensical" build --clean
)
python3 "$review/compare.py"
```

For the delimited trial, copy `mkdocs.yml` and the review's `tutorial_output/` to
`$review/delimited/`. Rewrite each leading title as shown below. Preserve the rest of each
page. From the trial directory, run `python3 -m mkdocs build --clean --strict`, move its
`dist/` to `mkdocs_dist/`, and rerun the isolated Zensical command. Run the same comparator
from a copy in the trial directory.

```python
front_matter = f'---\ntitle: {json.dumps(title, ensure_ascii=False)}\n---\n\n'
```

The local browser harness copies the repository smoke suite and serves each artifact at
`http://127.0.0.1:4265/biostats-tutorial-builder/`. It adds tests for search and image decode
and runs with `bash test_pair.sh` from the review directory. Chromium requires an
outside-sandbox launch on this Mac.

The comparison follows the official migration guide's approach of running both builders
against a common MkDocs configuration. [Zensical migration guide](https://zensical.org/docs/compatibility/mkdocs/migration/)
