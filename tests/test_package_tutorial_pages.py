"""Protect the verified release archive and instructor course links."""

import sys
import json
import pathlib
import subprocess
import zipfile

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "devel" / "package_tutorial_pages.py"


def write_test_site(root: pathlib.Path) -> tuple[pathlib.Path, pathlib.Path]:
	"""Write a minimal site and inventory with a project-prefixed download."""
	base = "https://example.invalid/course-site/"
	dist = root / "dist"
	output = root / "tutorial_output"
	output.mkdir()
	(dist / "lesson").mkdir(parents=True)
	(dist / "workbooks").mkdir()
	(dist / ".nojekyll").touch()
	(dist / "main.js").write_text("// bundled app", encoding="utf-8")
	(dist / "index.html").write_text(
		f'<html><head><link rel="canonical" href="{base}"></head></html>', encoding="utf-8",
	)
	(dist / "lesson/index.html").write_text(
		f'<html><head><link rel="canonical" href="{base}lesson/"></head><body>'
		'<a class="download-workbook" href="../workbooks/starter.xlsx">Starter</a>'
		'</body></html>', encoding="utf-8",
	)
	(dist / "workbooks/starter.xlsx").write_bytes(b"workbook bytes")
	(output / "pages_inventory.json").write_text(json.dumps({"pages": [{
		"title": "An authored lesson | Part 1",
		"slug": "lesson",
		"assets": [],
		"workbook": "pages_input/workbooks/starter.xlsx",
	}]}), encoding="utf-8")
	return dist, output


def test_release_contains_the_built_site_and_prefixed_course_links(tmp_path: pathlib.Path) -> None:
	"""The recovery ZIP ships public files and the link map keeps authored titles."""
	dist, output = write_test_site(tmp_path)
	result = subprocess.run([sys.executable, str(SCRIPT)], cwd=tmp_path,
		capture_output=True, text=True)
	assert result.returncode == 0, result.stderr
	link_map = (output / "tutorial_pages_course_links.md").read_text(encoding="utf-8")
	assert "https://example.invalid/course-site/" in link_map
	assert r"An authored lesson \| Part 1" in link_map
	assert "https://example.invalid/course-site/lesson/" in link_map
	assert "https://example.invalid/course-site/workbooks/starter.xlsx" in link_map
	with zipfile.ZipFile(output / "tutorial_pages_release.zip") as archive:
		assert {name: archive.read(name) for name in archive.namelist()} == {
			path.relative_to(dist).as_posix(): path.read_bytes()
			for path in dist.rglob("*") if path.is_file()
		}


def test_missing_workbook_preserves_previous_release(tmp_path: pathlib.Path) -> None:
	"""A missing download cannot replace the last complete set of release artifacts."""
	dist, output = write_test_site(tmp_path)
	result = subprocess.run([sys.executable, str(SCRIPT)], cwd=tmp_path,
		capture_output=True, text=True)
	assert result.returncode == 0, result.stderr
	link_map = output / "tutorial_pages_course_links.md"
	archive = output / "tutorial_pages_release.zip"
	previous_links = link_map.read_bytes()
	previous_archive = archive.read_bytes()

	(dist / "workbooks/starter.xlsx").unlink()
	result = subprocess.run([sys.executable, str(SCRIPT)], cwd=tmp_path,
		capture_output=True, text=True)
	assert result.returncode != 0
	assert "Missing built file for inventory path: pages_input/workbooks/starter.xlsx" in result.stderr
	assert link_map.read_bytes() == previous_links
	assert archive.read_bytes() == previous_archive
