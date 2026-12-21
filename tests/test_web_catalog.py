"""Coverage for the publication catalog's workbook declarations."""

# Standard Library
import pathlib

# PIP3 modules
import pytest

# Local modules
import tutorial_lib.web_catalog

FIRST_ROW = "| [First](../tutorial_data/series/first.md) | Mean | How much? |"
SECOND_ROW = "| [Second](../tutorial_data/series/second.md) | Median | How typical? |"
THIRD_ROW = "| [Third](../tutorial_data/series/third.md) | Mode | How common? |"
SHARED_BOOK = "Shared workbook: `Series_Starter.xlsx`"

#============================================
def _write_catalog(root: pathlib.Path, *lines: str) -> pathlib.Path:
	"""Write a small catalog under the same directory structure as the repository."""
	catalog = root / "docs" / "TUTORIAL_CATALOG.md"
	catalog.parent.mkdir()
	catalog.write_text("\n".join(lines), encoding="utf-8")
	return catalog

#============================================
def test_catalog_assigns_standalone_and_shared_workbooks(tmp_path: pathlib.Path) -> None:
	"""A declaration applies to its own section and preserves lesson order."""
	path = _write_catalog(tmp_path, "## Series", SHARED_BOOK, "",
		"| Source | Method | Scientific question |", "| --- | --- | --- |", FIRST_ROW, SECOND_ROW,
		"## Independent", THIRD_ROW)
	entries = tutorial_lib.web_catalog.catalog_entries(path)

	assert [entry.stem for entry in entries] == ["first", "second", "third"]
	assert [entry.workbook for entry in entries] == [
		"Series_Starter.xlsx", "Series_Starter.xlsx", "third.xlsx",
	]
	assert entries[0] == tutorial_lib.web_catalog.CatalogEntry(
		label="First", source=str((tmp_path / "tutorial_data/series/first.md").resolve()),
		method="Mean", question="How much?", stem="first", group="Series",
		workbook="Series_Starter.xlsx",
	)

#============================================
@pytest.mark.parametrize(("lines", "error"), [
	((SHARED_BOOK, "## Series", FIRST_ROW, SECOND_ROW), "once before"),
	(("## Series", FIRST_ROW, SHARED_BOOK, SECOND_ROW), "once before"),
	(("## Series", SHARED_BOOK, SHARED_BOOK, FIRST_ROW, SECOND_ROW), "once before"),
	(("## Series", SHARED_BOOK, FIRST_ROW), "at least two lessons"),
	(("## Series", SHARED_BOOK, "## Independent", THIRD_ROW), "at least two lessons"),
	(("## Series", "Shared workbook: `../Series.xlsx`", FIRST_ROW, SECOND_ROW),
		"invalid shared workbook"),
	(("## Series", "Shared workbook: `Series.pdf`", FIRST_ROW, SECOND_ROW),
		"invalid shared workbook"),
	(("## Series", "Shared workbook: `THIRD.xlsx`", FIRST_ROW, SECOND_ROW,
		"## Independent", THIRD_ROW), "multiple catalog sections"),
	(("## Series", SHARED_BOOK, FIRST_ROW, SECOND_ROW, "## Series"), "duplicate catalog section"),
])
def test_catalog_rejects_invalid_workbook_groups(
	tmp_path: pathlib.Path,
	lines: tuple[str, ...],
	error: str,
) -> None:
	"""Invalid shared declarations fail instead of publishing ambiguous workbook paths."""
	path = _write_catalog(tmp_path, *lines)
	with pytest.raises(ValueError, match=error):
		tutorial_lib.web_catalog.catalog_entries(path)

#============================================
@pytest.mark.parametrize(("row", "error"), [
	(FIRST_ROW, "duplicate source paths"),
	(FIRST_ROW.replace("/series/", "/other/"), "colliding page slugs"),
	(SECOND_ROW.replace(" | How typical?", ""), "three pipe-delimited fields"),
	(SECOND_ROW.replace("Median", ""), "method and question"),
	(SECOND_ROW.replace("[Second]", "[ ]"), "requires a label"),
	(SECOND_ROW.replace("second.md", "Second.md"), "safe page slug"),
	(SECOND_ROW.replace("/series/", "/../../"), "source link"),
])
def test_catalog_rejects_invalid_rows(tmp_path: pathlib.Path, row: str, error: str) -> None:
	"""A malformed row fails even when other lessons are valid."""
	path = _write_catalog(tmp_path, "## Series", FIRST_ROW, row)
	with pytest.raises(ValueError, match=error):
		tutorial_lib.web_catalog.catalog_entries(path)
