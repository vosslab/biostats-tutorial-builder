#!/usr/bin/env python3
"""Generate complete private page inputs and student workbooks from the catalog."""

# Standard Library
import json
import pathlib
import shutil
import subprocess

# Local modules
import tutorial_lib.build
import tutorial_lib.compiler
import tutorial_lib.model
import tutorial_lib.reflections
import tutorial_lib.web_catalog
import tutorial_lib.web_renderer
import tutorial_lib.workbook

#============================================
def generate(catalog_path: pathlib.Path, output_root: pathlib.Path) -> dict:
	"""Generate pages, workbook downloads, and inventory under output_root."""
	entries = tutorial_lib.web_catalog.catalog_entries(catalog_path)
	data_root = catalog_path.parent.parent / "tutorial_data"
	catalog_sources = {pathlib.Path(entry.source) for entry in entries}
	available_sources = {path.resolve() for path in data_root.rglob("*.md")}
	missing = sorted(str(path) for path in available_sources - catalog_sources)
	extra = sorted(str(path) for path in catalog_sources - available_sources)
	if missing or extra:
		raise ValueError(f"Catalog coverage mismatch; missing={missing}, extra={extra}")
	groups: dict[str, list[tutorial_lib.model.Document]] = {}
	for entry in entries:
		document = tutorial_lib.compiler.compile_document(entry.source)
		if document.has_errors:
			messages = [item.message for item in document.diagnostics if item.severity == "error"]
			raise ValueError(f"{entry.source}: {'; '.join(messages)}")
		groups.setdefault(entry.workbook, []).append(document)
	workbooks = {}
	documents = {}
	continuing_lessons = set()
	for filename, group in groups.items():
		workbooks[filename] = tutorial_lib.build.merge_documents(group) if len(group) > 1 else group[0]
		resolved = tutorial_lib.reflections.resolve_documents(group)
		documents.update((document.path.stem, document) for document in resolved)
		continuing_lessons.update(document.path.stem for document in resolved[1:])
	page_anchors = {stem: list(tutorial_lib.web_renderer.lesson_anchors(document).values())
		for stem, document in documents.items()}
	page_dir = output_root / "pages_input"
	book_dir = page_dir / "workbooks"
	if page_dir.exists():
		shutil.rmtree(page_dir)
	book_dir.mkdir(parents=True)
	for filename, workbook in workbooks.items():
		book_path = book_dir / filename
		tutorial_lib.workbook.write_workbook(workbook, book_path)
		tutorial_lib.workbook.verify_workbook(workbook, book_path)
	titles = {stem: document.title for stem, document in documents.items()}
	(page_dir / "index.md").write_text(tutorial_lib.web_catalog.render_catalog(entries, titles),
		encoding="utf-8")
	records = []
	for entry in entries:
		stem = entry.stem
		document = documents[stem]
		asset_dir = page_dir / stem / "assets"
		asset_dir.mkdir(parents=True)
		continuation = entry.group if stem in continuing_lessons else None
		markdown = tutorial_lib.web_renderer.render_lesson(document,
			f"../workbooks/{entry.workbook}", asset_dir,
			page_title=f"{document.title} - {entry.method}", continuation=continuation)
		(page_dir / stem / "index.md").write_text(markdown, encoding="utf-8")
		assets = sorted(path.relative_to(page_dir).as_posix() for path in asset_dir.iterdir())
		records.append({"source": entry.source, "page": f"pages_input/{stem}/index.md",
			"slug": stem, "title": document.title, "anchors": page_anchors[stem],
			"assets": [f"pages_input/{path}" for path in assets],
			"workbook": f"pages_input/workbooks/{entry.workbook}"})
	inventory = {"catalog": str(catalog_path.resolve()), "pages": records}
	(output_root / "pages_inventory.json").write_text(
		json.dumps(inventory, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
	return inventory

#============================================
def main() -> None:
	"""Generate the repository's full page collection with no command options."""
	root = pathlib.Path(subprocess.check_output(
		["git", "rev-parse", "--show-toplevel"], text=True).strip())
	generate(root / "docs/TUTORIAL_CATALOG.md", root / "tutorial_output")

if __name__ == "__main__":
	main()
