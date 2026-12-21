"""Protect safe rendering and catalog-bounded publication of tutorial pages."""

import pathlib
import lxml.html

import pytest

import tutorial_lib.compiler
import tutorial_lib.web_build
import tutorial_lib.web_catalog
import tutorial_lib.web_renderer


def test_renderer_emits_exact_formula_text_with_matching_worksheet_target(
	tmp_path: pathlib.Path,
) -> None:
	"""A copied formula stays exact while lesson assets remain local."""
	source = pathlib.Path("tutorial_data/babies/babies_1_z_test.md").resolve()
	document = tutorial_lib.compiler.compile_document(source)
	page = tutorial_lib.web_renderer.render_lesson(
		document, "https://docs.google.com/spreadsheets/d/template", tmp_path / "assets",
	)
	assert '<article class="tutorial">' in page
	assert 'class="worksheet-action"' in page
	formula_actions = [item for item in document.actions
		if item.scalar is not None and item.scalar.kind == "formula"]
	assert formula_actions
	root = lxml.html.fragment_fromstring(page, create_parent="div")
	formula_nodes = root.xpath('.//code[contains(concat(" ", normalize-space(@class), " "), " formula ")]')
	assert len(formula_nodes) == len(formula_actions)
	rendered = set()
	for formula_node in formula_nodes:
		owner = formula_node.getparent()
		while owner is not None and "worksheet-action" not in owner.get("class", "").split():
			owner = owner.getparent()
		assert owner is not None
		rendered.add((formula_node.text_content(), owner.get("data-sheet"),
			owner.get("data-target")))
	expected = {(action.scalar.value, action.target.sheet, action.target.address)
		for action in formula_actions}
	assert rendered == expected
	assert list((tmp_path / "assets").iterdir())


def test_renderer_rejects_unsafe_links_and_assets_outside_lesson(
	tmp_path: pathlib.Path,
) -> None:
	"""Page links and copied files cannot escape the safe lesson boundary."""
	source = pathlib.Path("tutorial_data/babies/babies_1_z_test.md").resolve()
	document = tutorial_lib.compiler.compile_document(source)
	links = [child for token in document.tokens for child in token.children or []
		if child.type == "link_open" and child.meta.get("binding_payload") is None]
	links[0].attrSet("href", "javascript:alert(1)")
	with pytest.raises(ValueError, match="Unsafe"):
		tutorial_lib.web_renderer.render_lesson(document, "", tmp_path / "assets")

	outside = tmp_path / "outside.png"
	outside.write_bytes(b"not an image")
	image_doc = tutorial_lib.compiler.compile_document(source)
	image_doc.assets.append(outside)
	with pytest.raises(ValueError, match="asset"):
		tutorial_lib.web_renderer.render_lesson(image_doc, "", tmp_path / "assets")


def test_generator_publishes_only_catalog_lessons_with_shared_workbook(
	tmp_path: pathlib.Path,
) -> None:
	"""Catalog pages preserve fragment links and share workbooks as intended."""
	catalog = pathlib.Path("docs/TUTORIAL_CATALOG.md").resolve()
	output = tmp_path / "generated"
	stem = "babies_1_z_test"
	current = "step-set-up-the-known-population-values"
	inventory = tutorial_lib.web_build.generate(catalog, output)
	entries = inventory["pages"]
	sources = [entry["source"] for entry in entries]
	catalog_entries = tutorial_lib.web_catalog.catalog_entries(catalog)
	assert sources == [entry.source for entry in catalog_entries]
	assert len(sources) == len(set(sources))
	assert all(pathlib.Path(source).is_file() for source in sources)
	assert all((output / entry["page"]).is_file() for entry in entries)
	assert (output / "pages_input/index.md").is_file()
	assert (output / "pages_inventory.json").is_file()
	caffeine = [entry for entry in entries if entry["slug"].startswith("caffeine_")]
	assert len(caffeine) > 1
	assert len({entry["workbook"] for entry in caffeine}) == 1
	page_root = (output / "pages_input").resolve()
	assert {path.name for path in (page_root / "workbooks").glob("*.xlsx")} == {
		entry.workbook for entry in catalog_entries}
	seen_workbooks = set()
	for entry, catalog_entry in zip(entries, catalog_entries, strict=True):
		page_path = output / entry["page"]
		root = lxml.html.fragment_fromstring(page_path.read_text(encoding="utf-8"),
			create_parent="div")
		workbook_link = root.xpath('.//a[@class="download-workbook"]')
		assert len(workbook_link) == 1
		href = workbook_link[0].get("href")
		resolved = (page_path.parent / href).resolve()
		assert resolved.is_relative_to(page_root)
		assert resolved == (output / entry["workbook"]).resolve()
		assert resolved.name == catalog_entry.workbook
		continuation = f"Continue in your existing {catalog_entry.group} workbook."
		assert (continuation in root.text_content()) == (resolved in seen_workbooks)
		seen_workbooks.add(resolved)
		ids = root.xpath(".//@id")
		assert len(ids) == len(set(ids))
		assert set(entry["anchors"]).issubset(ids)
		if entry["slug"] == stem:
			assert current in entry["anchors"]
			assert root.xpath(".//*[@id=$id]", id=current)
			assert root.xpath(".//a[@href=$href]", href=f"#{current}")


def test_generator_accepts_catalog_with_only_one_standalone_lesson(tmp_path: pathlib.Path) -> None:
	"""A standalone-only collection builds without any shared workbook declarations."""
	docs = tmp_path / "docs"
	docs.mkdir()
	source_path = tmp_path / "tutorial_data/group/listed.md"
	source_path.parent.mkdir(parents=True)
	source_path.write_text(
		"# Listed lesson\n\n## Workbook\n\n### Sheet: Data\n\n"
		"| Sample | Result |\n| --- | --- |\n| 1 | |\n\n"
		"- **Region A1:A2:** source\n- **Region B1:B2:** calculation\n\n"
		"### Reflection Questions\n\n1. What is the result?\n\n"
		"## Tutorial\n\n### Part: Calculate\n\n- **Worksheet:** Data\n\n"
		"#### Step: Fill result\n\n- **Enter B2:** `=A2+1`\n",
		encoding="utf-8")
	catalog = docs / "TUTORIAL_CATALOG.md"
	catalog.write_text(
		"## Group\n\n| Source | Method | Scientific question |\n| --- | --- | --- |\n"
		"| [Listed](../tutorial_data/group/listed.md) | Addition | What is the result? |\n",
		encoding="utf-8")
	output = tmp_path / "out"
	inventory = tutorial_lib.web_build.generate(catalog, output)
	(entry,) = inventory["pages"]
	assert entry["title"] == "Listed lesson"
	assert entry["workbook"] == "pages_input/workbooks/listed.xlsx"
	assert (output / entry["workbook"]).is_file()
	assert (output / entry["page"]).is_file()


def test_generator_rejects_unlisted_source_in_isolated_catalog(tmp_path: pathlib.Path) -> None:
	"""Every tutorial source must be listed before publication can proceed."""
	docs = tmp_path / "docs"
	data = tmp_path / "tutorial_data"
	(docs).mkdir()
	(data / "group").mkdir(parents=True)
	listed = data / "group" / "listed.md"
	draft = data / "group" / "unlisted_draft.md"
	listed.write_text("# Listed lesson\n", encoding="utf-8")
	draft.write_text("# Draft lesson\n", encoding="utf-8")
	catalog = docs / "TUTORIAL_CATALOG.md"
	catalog.write_text(
		"## Group\n\n| Source | Method | Scientific question |\n| --- | --- | --- |\n"
		"| [Listed](../tutorial_data/group/listed.md) | test | question |\n",
		encoding="utf-8")
	with pytest.raises(ValueError, match="Catalog coverage mismatch") as error:
		tutorial_lib.web_build.generate(catalog, tmp_path / "out")
	assert str(draft.resolve()) in str(error.value)
