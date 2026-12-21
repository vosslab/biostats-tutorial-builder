"""Package an existing tutorial Pages build for offline release review."""

# Standard Library
import re
import json
import pathlib
import zipfile
import tempfile
import urllib.parse

# PIP3 modules
import lxml.html


def release_files(dist: pathlib.Path) -> set[str]:
	"""Collect regular site files with paths relative to the archive root."""
	if dist.is_symlink() or not dist.is_dir():
		raise ValueError(f"Expected a site directory at {dist}")
	files = set()
	for path in dist.rglob("*"):
		relative = path.relative_to(dist)
		name = relative.as_posix()
		if path.is_symlink() or "\\" in name:
			raise ValueError(f"Unsupported site path: {relative}")
		if any(part.startswith(".") for part in relative.parts) and name != ".nojekyll":
			continue
		if path.is_file():
			files.add(name)
		elif not path.is_dir():
			raise ValueError(f"Expected a regular file or directory: {relative}")
	for required in ("index.html", "main.js", ".nojekyll"):
		if required not in files:
			raise ValueError(f"Missing site file: {required}")
	return files


def canonical_url(document: lxml.html.HtmlElement, page: str) -> str:
	"""Read the sole canonical URL declared in the built document head."""
	links = document.xpath("/html/head/link[@rel='canonical']/@href")
	if len(links) != 1:
		raise ValueError(f"Expected one canonical URL in {page}")
	return links[0]


def site_url(dist: pathlib.Path) -> str:
	"""Read the deployment base URL from the built home page."""
	document = lxml.html.parse(str(dist / "index.html")).getroot()
	url = canonical_url(document, "index.html")
	parts = urllib.parse.urlsplit(url)
	if (parts.scheme not in {"http", "https"} or not parts.hostname
		or not parts.path.endswith("/") or parts.query or parts.fragment):
		raise ValueError(f"Expected an absolute canonical site URL ending in '/': {url}")
	return url


def inventory_file(source: str, files: set[str]) -> str:
	"""Resolve an exact inventory path into the built tree."""
	prefix = "pages_input/"
	name = source.removeprefix(prefix)
	if not source.startswith(prefix) or name not in files:
		raise ValueError(f"Missing built file for inventory path: {source}")
	return name


def course_links(dist: pathlib.Path, inventory: dict, files: set[str]) -> str:
	"""Validate the inventory's public routes and render an instructor link table."""
	base = site_url(dist)
	rows = [
		"# Course links",
		"",
		f"[Course catalog](<{base}>)",
		"",
		"| Lesson | Page | Student workbook |",
		"| --- | --- | --- |",
	]
	slugs = set()
	if not inventory["pages"]:
		raise ValueError("The Pages inventory has no lessons")
	for entry in inventory["pages"]:
		slug = entry["slug"]
		if not re.fullmatch(r"[A-Za-z0-9_-]+", slug) or slug in slugs:
			raise ValueError(f"Invalid or repeated lesson slug: {slug}")
		slugs.add(slug)
		page = f"{slug}/index.html"
		if page not in files:
			raise ValueError(f"Missing built lesson: {page}")
		workbook = inventory_file(entry["workbook"], files)
		if not workbook.startswith("workbooks/") or not workbook.endswith(".xlsx"):
			raise ValueError(f"Invalid workbook path for {slug}: {workbook}")
		for asset in entry["assets"]:
			inventory_file(asset, files)

		page_url = urllib.parse.urljoin(base, f"{slug}/")
		workbook_url = urllib.parse.urljoin(base, urllib.parse.quote(workbook))
		document = lxml.html.parse(str(dist / page)).getroot()
		if canonical_url(document, page) != page_url:
			raise ValueError(f"Canonical URL for {page} must be {page_url}")
		downloads = document.find_class("download-workbook")
		actual_urls = [urllib.parse.urljoin(page_url, link.get("href", ""))
			for link in downloads if link.tag == "a"]
		if not actual_urls or any(url != workbook_url for url in actual_urls):
			raise ValueError(f"Workbook download in {page} must link to {workbook_url}")

		title = " ".join(entry["title"].split())
		if not title:
			raise ValueError(f"Missing lesson title for {slug}")
		title = re.sub(r"([\\|`*_\[\]<>])", r"\\\1", title)
		rows.append(f"| {title} | [{slug}/](<{page_url}>) | [Download](<{workbook_url}>) |")
	markdown = "\n".join(rows) + "\n"
	return markdown


def write_archive(dist: pathlib.Path, files: set[str], path: pathlib.Path) -> None:
	"""Write a ZIP and compare its contents with the built site before it is used."""
	with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
		for name in sorted(files):
			archive.write(dist / name, name)
	with zipfile.ZipFile(path) as archive:
		if set(archive.namelist()) != files:
			raise ValueError("Release ZIP entries differ from the built site")
		for name in archive.namelist():
			if archive.read(name) != (dist / name).read_bytes():
				raise ValueError(f"Release ZIP contents differ from the built site: {name}")


def package_release(dist: pathlib.Path, output: pathlib.Path) -> None:
	"""Validate and stage both artifacts before replacing the previous release."""
	inventory = json.loads((output / "pages_inventory.json").read_text(encoding="utf-8"))
	files = release_files(dist)
	markdown = course_links(dist, inventory, files)
	with tempfile.TemporaryDirectory(dir=output) as staging:
		staged_links = pathlib.Path(staging) / "tutorial_pages_course_links.md"
		staged_archive = pathlib.Path(staging) / "tutorial_pages_release.zip"
		staged_links.write_text(markdown, encoding="utf-8")
		write_archive(dist, files, staged_archive)
		staged_links.replace(output / staged_links.name)
		staged_archive.replace(output / staged_archive.name)


def main() -> None:
	"""Package the repository's built site from the repository root."""
	package_release(pathlib.Path("dist"), pathlib.Path("tutorial_output"))


if __name__ == "__main__":
	main()
