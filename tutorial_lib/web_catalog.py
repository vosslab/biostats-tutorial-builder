"""Read catalog tables and render a student-facing landing page."""

# Standard Library
import re
import html
import pathlib
import collections
import dataclasses

SOURCE_LINK = re.compile(r"\[([^]]+)\]\((\.\./tutorial_data/[\w/-]+\.md)\)", re.ASCII)
PAGE_SLUG = re.compile(r"[a-z0-9][a-z0-9_-]*")
WORKBOOK_DECLARATION = re.compile(r"Shared workbook: `([A-Za-z0-9][A-Za-z0-9._-]*\.xlsx)`")
TABLE_DIVIDER = re.compile(r":?-{3,}:?")
TABLE_HEADER = ["Source", "Method", "Scientific question"]


@dataclasses.dataclass(frozen=True)
class CatalogEntry:
	"""A published lesson and its workbook assignment."""

	label: str
	source: str
	method: str
	question: str
	stem: str
	group: str
	workbook: str

#============================================
def catalog_entries(catalog_path: pathlib.Path) -> list[CatalogEntry]:
	"""Return validated catalog lessons in section and table order."""
	entries: list[CatalogEntry] = []
	groups: set[str] = set()
	groups_with_rows: set[str] = set()
	shared_workbooks: dict[str, str] = {}
	data_root = (catalog_path.parent.parent / "tutorial_data").resolve()
	group = ""
	for line_number, raw_line in enumerate(catalog_path.read_text(encoding="utf-8").splitlines(), 1):
		line = raw_line.strip()
		location = f"{catalog_path}:{line_number}"
		if line == "##" or line.startswith(("## ", "##\t")):
			group = line[3:].strip()
			if not group or group in groups:
				raise ValueError(f"{location}: empty or duplicate catalog section: {group!r}")
			groups.add(group)
		elif line.casefold().startswith("shared workbook"):
			match = WORKBOOK_DECLARATION.fullmatch(line)
			if match is None:
				raise ValueError(f"{location}: invalid shared workbook filename or declaration")
			if not group or group in shared_workbooks or group in groups_with_rows:
				raise ValueError(f"{location}: declare a shared workbook once before its section rows")
			shared_workbooks[group] = match[1]
		elif line.startswith("|") or ("|" in line and "../tutorial_data/" in line):
			entry = _parse_row(line, location, group, catalog_path.parent, data_root,
				shared_workbooks.get(group))
			if entry is not None:
				entries.append(entry)
				groups_with_rows.add(group)
	_validate_entries(entries, shared_workbooks)
	return entries

#============================================
def _parse_row(
	line: str,
	location: str,
	group: str,
	catalog_dir: pathlib.Path,
	data_root: pathlib.Path,
	shared_workbook: str | None,
) -> CatalogEntry | None:
	"""Parse one lesson row or recognize a table header or divider."""
	columns = [value.strip() for value in line.split("|")[1:-1]]
	if not line.startswith("|") or not line.endswith("|") or len(columns) != 3:
		raise ValueError(f"{location}: catalog rows require three pipe-delimited fields")
	if columns == TABLE_HEADER or all(TABLE_DIVIDER.fullmatch(value) for value in columns):
		return None
	match = SOURCE_LINK.fullmatch(columns[0])
	if not group or match is None or not all(columns[1:]):
		raise ValueError(f"{location}: catalog row requires a section, source link, method and question")
	label, source = match.groups()
	label = label.strip()
	path = (catalog_dir / source).resolve()
	if not path.is_relative_to(data_root):
		raise ValueError(f"{location}: catalog source is outside tutorial_data: {path}")
	stem = path.stem
	if (not label or not PAGE_SLUG.fullmatch(stem)
		or not PAGE_SLUG.fullmatch(pathlib.Path(source).stem)):
		raise ValueError(f"{location}: catalog source requires a label and a safe page slug: {source}")
	workbook = shared_workbook if shared_workbook is not None else f"{stem}.xlsx"
	entry = CatalogEntry(label, str(path), columns[1], columns[2], stem, group, workbook)
	return entry

#============================================
def _validate_entries(entries: list[CatalogEntry], shared_workbooks: dict[str, str]) -> None:
	"""Check workbook destinations and source routes across the catalog."""
	if not entries:
		raise ValueError("Tutorial catalog contains no source rows")
	if len({entry.source for entry in entries}) != len(entries):
		raise ValueError("Tutorial catalog contains duplicate source paths")
	if len({entry.stem for entry in entries}) != len(entries):
		raise ValueError("Tutorial catalog contains colliding page slugs")
	group_sizes = collections.Counter(entry.group for entry in entries)
	for group in shared_workbooks:
		if group_sizes[group] < 2:
			raise ValueError(f"Shared workbook section {group!r} requires at least two lessons")
	workbook_groups: dict[str, str] = {}
	for entry in entries:
		# Detect collisions on case-insensitive filesystems as well.
		key = entry.workbook.casefold()
		group = workbook_groups.setdefault(key, entry.group)
		if group != entry.group:
			raise ValueError(f"Workbook {entry.workbook!r} is used by multiple catalog sections: "
				f"{group!r} and {entry.group!r}")

#============================================
def render_catalog(entries: list[CatalogEntry], titles: dict[str, str]) -> str:
	"""Render catalog with compiled titles and catalog-authored question/method."""
	lines = ["# Biostatistics tutorials", "",
		"Choose a lesson to read its investigation and open the matching student workbook.", ""]
	lines.append('<div class="tutorial-catalog" markdown="1">')
	for group in dict.fromkeys(entry.group for entry in entries):
		lines.extend([f"## {group}", ""])
		lines.append('<div class="catalog-lessons" markdown="1">')
		for entry in entries:
			if entry.group == group:
				title = html.escape(titles[entry.stem], quote=False)
				title = re.sub(r"([\\`*_{}\[\]()#+.!|>~-])", r"\\\1", title)
				lines.extend(['<article class="catalog-lesson" markdown="1">',
					f"### [{title}]({entry.stem}/index.md)", "",
					f"**Scientific question:** {entry.question}", "{ .catalog-question }", "",
					f"**Method:** {entry.method}", "{ .catalog-method }", "",
					"</article>", ""])
		lines.extend(["</div>", ""])
	lines.append("</div>")
	return "\n".join(lines)
