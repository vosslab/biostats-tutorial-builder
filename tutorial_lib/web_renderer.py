"""Render compiled tutorial lessons for the web site."""

# Standard library
import re
import json
import copy
import html
import shutil
import hashlib
import pathlib
import unicodedata
import urllib.parse
import xml.etree.ElementTree

# Third party
import markdown_it.token
import latex2mathml.converter

# Local modules
import tutorial_lib.model
import tutorial_lib.validation

BLOCK_TAGS = frozenset(("ul", "ol", "li", "blockquote", "table", "thead", "tbody", "tr", "th", "td"))
INLINE_TAGS = {"strong": "strong", "em": "em", "s": "del"}


#============================================
def _checked_url(url: str) -> str:
	"""Escape a relative site URL or a link with an allowed protocol."""
	if (not url or url != url.strip() or url.startswith("//") or chr(92) in url
		or any(ord(character) < 32 or ord(character) == 127 for character in url)):
		raise ValueError(f"Unsafe tutorial URL: {url}")
	parsed = urllib.parse.urlsplit(url)
	if parsed.scheme not in ("", "https", "http", "mailto"):
		raise ValueError(f"Unsafe tutorial URL: {url}")
	if parsed.scheme in ("https", "http") and not parsed.hostname:
		raise ValueError(f"Unsafe tutorial URL: {url}")
	return html.escape(url, quote=True)


#============================================
def _asset_urls(document: tutorial_lib.model.Document, asset_dir: pathlib.Path) -> dict:
	"""Copy validated assets without flattening two sources onto the same name."""
	lesson_dir = document.path.parent.resolve()
	files = {}
	for source in document.assets:
		resolved = source.resolve()
		if not resolved.is_file() or not resolved.is_relative_to(lesson_dir):
			raise ValueError(f"Invalid tutorial asset outside its lesson directory: {source}")
		files[source] = resolved.name
	for index in document.content_token_indices:
		for child in document.tokens[index].children or []:
			if child.type != "image":
				continue
			asset = child.meta.get("asset")
			source = child.attrGet("src")
			if isinstance(asset, bytes) and source.startswith("data:"):
				extension = {"image/png": "png", "image/jpeg": "jpg"}[child.meta["asset_mime"]]
				files[asset] = f"embedded-{hashlib.sha256(asset).hexdigest()}.{extension}"
			else:
				url = urllib.parse.urlsplit(source)
				path = lesson_dir / urllib.parse.unquote(url.path)
				if url.scheme or url.netloc or path.resolve() != asset or asset not in files:
					raise ValueError(f"Unvalidated lesson image: {source}")
	names = [unicodedata.normalize("NFC", name).casefold() for name in files.values()]
	if len(set(names)) != len(names):
		raise ValueError(f"Tutorial asset names collide in {document.path}: {list(files.values())}")
	asset_dir.mkdir(parents=True, exist_ok=True)
	for source, name in files.items():
		destination = asset_dir / name
		if destination.is_symlink():
			raise ValueError(f"Tutorial asset destination is a symlink: {destination}")
		if isinstance(source, bytes):
			destination.write_bytes(source)
		else:
			shutil.copy2(source, destination)
	return {source: "assets/" + urllib.parse.quote(name) for source, name in files.items()}


#============================================
def _math(source: str, display: str = "inline") -> str:
	"""Serialize passive MathML. Converter commands can otherwise add href or style."""
	root = latex2mathml.converter.convert_to_element(source, display=display)
	for element in root.iter():
		if {"href", "class", "style"}.intersection(element.attrib):
			raise ValueError("Math expressions must use ordinary mathematical notation")
		if element.text:
			# The converter stores some symbols as entities. Decode before escaping as XML.
			element.text = html.unescape(element.text)
	return xml.etree.ElementTree.tostring(root, encoding="unicode", short_empty_elements=False)


#============================================
def _action_start(action: tutorial_lib.model.Action) -> str:
	"""Expose the compiler's destination on the action wrapper."""
	sheet = html.escape(action.target.sheet)
	address = html.escape(action.target.address)
	return f'<span class="worksheet-action" data-sheet="{sheet}" data-target="{address}">'


#============================================
def _formula_target(action: tutorial_lib.model.Action) -> str:
	"""Label a formula block with its operation and destination."""
	verbs = {"enter": "Enter", "label": "Label", "replace": "Replace",
		"fill": "Fill down", "select": "Select"}
	sheet = html.escape(action.target.sheet)
	address = html.escape(action.target.address)
	return f'<span class="worksheet-target">{verbs[action.kind]} {address} &middot; {sheet}</span> '


#============================================
def _formula(value: str) -> str:
	return f'<code class="formula">{html.escape(value)}</code>'


#============================================
def _image(token: markdown_it.token.Token, assets: dict, *, linked: bool = False) -> str:
	url = _checked_url(assets[token.meta["asset"]])
	alt = html.escape("".join(child.content for child in token.children or []))
	title = token.attrGet("title")
	title_attr = f' title="{html.escape(title)}"' if title else ""
	image = f'<img src="{url}" alt="{alt}"{title_attr}>'
	return image if linked else f'<a href="{url}">{image}</a>'


#============================================
def _inline(children: list, assets: dict, legacy: tutorial_lib.model.Action | None = None) -> str:
	"""Keep inline markup and wrap each compiled action at its original position."""
	result = []
	link = None
	binding = None
	binding_formula = False
	absorbed = 0
	for index, child in enumerate(children):
		kind = child.type
		if kind == "link_open":
			binding = child.meta.get("binding_action")
			if binding is None:
				link = "a"
				result.append(f'<a href="{_checked_url(child.attrGet("href"))}">')
			else:
				link = "span"
				binding_formula = binding.scalar is not None and binding.scalar.kind == "formula"
				result.append(_action_start(binding) if binding.target is not None else "<span>")
				if binding_formula:
					if binding.target is not None:
						result.append(_formula_target(binding))
					result.append('<span class="formula-line">')
					result.append(_formula(binding.scalar.value))
		elif kind == "link_close":
			if binding_formula and index + 1 < len(children):
				following = children[index + 1]
				if following.type == "text":
					punctuation = re.match(r"[.,;:!?]+", following.content)
					if punctuation:
						result.append(f'<span class="formula-punctuation">{punctuation[0]}</span>')
						absorbed = len(punctuation[0])
			if binding_formula:
				result.append("</span>")
			elif binding is not None and binding.target is not None:
				sheet = html.escape(binding.target.sheet)
				address = html.escape(binding.target.address)
				result.append(f' <span class="worksheet-target">({sheet} &middot; {address})</span>')
			result.append(f"</{link}>")
			binding_formula = False
			binding = link = None
		elif binding_formula:
			continue
		elif kind == "text":
			result.append(html.escape(child.content[absorbed:]))
			absorbed = 0
		elif kind == "code_inline":
			if legacy is not None and binding is None and child.content.strip() == legacy.scalar.value:
				result.append(_formula(legacy.scalar.value))
			else:
				result.append(f"<code>{html.escape(child.content)}</code>")
		elif kind == "html_inline":
			tag = child.content.lower()
			if re.fullmatch(r"<br\s*/?>", tag):
				result.append("<br>\n")
			elif tag in ("<sub>", "</sub>", "<sup>", "</sup>"):
				result.append(tag)
			else:
				result.append(html.escape(child.content))
		elif kind in ("softbreak", "hardbreak"):
			result.append("<br>\n" if kind == "hardbreak" else "\n")
		elif kind == "image":
			result.append(_image(child, assets, linked=link == "a"))
		elif kind == "math_inline":
			result.append(_math(child.content))
		else:
			base, _, direction = kind.partition("_")
			if base not in INLINE_TAGS or direction not in ("open", "close"):
				raise ValueError(f"Unsupported tutorial inline token: {kind}")
			slash = "/" if direction == "close" else ""
			result.append(f"<{slash}{INLINE_TAGS[base]}>")
	return "".join(result)


#============================================
def _paragraph(token: markdown_it.token.Token, assets: dict,
	legacy: tutorial_lib.model.Action | None) -> str:
	"""Keep standalone figures out of phrasing-only paragraphs."""
	children = token.children
	if legacy is not None and legacy.target is not None:
		formula = legacy if legacy.scalar is not None and legacy.scalar.kind == "formula" else None
		value = _inline(children, assets, formula)
		if formula is not None and not formula.payload.strip():
			# A formula fence is rendered at its own position after this action heading.
			return f"<p>{value}</p>"
		sheet = html.escape(legacy.target.sheet)
		return f'<p>{_action_start(legacy)}<span class="worksheet-target">{sheet}</span> {value}</span></p>'
	result = []
	start = 0
	depth = 0
	for index, child in enumerate(children):
		depth += child.nesting
		if child.type != "image" or depth:
			continue
		if index > start:
			text = _inline(children[start:index], assets).strip().removesuffix("<br>").rstrip()
			if text:
				result.append(f"<p>{text}</p>")
		result.append(f"<figure>{_image(child, assets)}</figure>")
		start = index + 1
		while start < len(children) and children[start].type in ("softbreak", "hardbreak"):
			start += 1
	if start < len(children):
		result.append(f"<p>{_inline(children[start:], assets)}</p>")
	return "".join(result)


#============================================
def lesson_anchors(document: tutorial_lib.model.Document) -> dict[int, str]:
	"""Allocate unique ids while preserving the first occurrence of each source slug."""
	slugs = {index: document.tokens[index].meta["heading"].slug or "heading"
		for index in document.content_token_indices if "heading" in document.tokens[index].meta}
	reserved = set(slugs.values())
	used = set()
	for index, slug in slugs.items():
		anchor = slug
		if anchor in used:
			suffix = 2
			while f"{slug}-{suffix}" in reserved | used:
				suffix += 1
			anchor = f"{slug}-{suffix}"
		slugs[index] = anchor
		used.add(anchor)
	return slugs


#============================================
def _setup_anchor(anchors: dict[int, str]) -> str:
	setup_id = "workbook-setup"
	while setup_id in anchors.values():
		setup_id += "-setup"
	return setup_id


#============================================
def _heading_content(token: markdown_it.token.Token, heading: tutorial_lib.model.Heading | None,
	assets: dict) -> str:
	if heading is None or not heading.number:
		return _inline(token.children, assets)
	prefix = f"{heading.kind.title()} {heading.number}: "
	if heading.kind == "substep":
		prefix = f"{heading.number}: "
	remaining = heading.prefix_length
	children = []
	for child in token.children:
		if remaining and child.type in ("text", "code_inline", "html_inline"):
			child = copy.copy(child)
			remaining, child.content = max(0, remaining - len(child.content)), child.content[remaining:]
		children.append(child)
	return html.escape(prefix) + _inline(children, assets)


#============================================
def _outline(document: tutorial_lib.model.Document, anchors: dict[int, str], setup_id: str) -> str:
	entries = [f'<li><a href="#{setup_id}">Set up your workbook</a></li>']
	for heading in document.headings:
		if heading.kind not in ("part", "step", "substep"):
			continue
		slug = urllib.parse.quote(anchors[heading.token_index])
		label = re.sub(r"</?(?:sup|sub)>|<br\s*/?>", "", heading.display, flags=re.IGNORECASE)
		entries.append(
			f'<li class="outline-{heading.kind}"><a href="#{slug}">{html.escape(label)}</a></li>')
	nav = '<details class="lesson-outline"><summary>On this page</summary><ul>'
	return nav + "".join(entries) + "</ul></details>"


#============================================
def _setup(document: tutorial_lib.model.Document, workbook_url: str, setup_id: str,
	continuation: str | None) -> str:
	sheet = next((sheet for sheet in document.worksheets if sheet.is_reflection), None)
	parts = [f'<section class="lesson-setup" id="{setup_id}" aria-label="Workbook setup">']
	if sheet is not None:
		submission = '<p><strong>What to submit</strong><br>Submit the workbook with your completed calculations '
		submission += f'and your written answers on the <strong>{html.escape(sheet.name)}</strong> tab.'
		parts.append(submission + "</p>")
	if continuation is not None:
		parts.append(f'<p><strong>Continue in your existing {html.escape(continuation)} workbook.</strong> '
			'If you are starting here, download the shared starter below.</p>')
	url = _checked_url(workbook_url)
	parts.append(f'<p><a class="download-workbook" href="{url}">Download the starter workbook</a> (.xlsx)</p>')
	parts.append('<p>To start a new copy, use <strong>New &rarr; File upload</strong> in Google Drive '
		'to upload the XLSX. Open the uploaded file in Google Sheets.</p></section>')
	return "".join(parts)


#============================================
def _legacy_fences(document: tutorial_lib.model.Document) -> dict[int, tutorial_lib.model.Action]:
	"""Resolve formula fences at the same nesting depth used by the compiler."""
	fences = {}
	for index in document.content_token_indices:
		token = document.tokens[index]
		action = token.meta.get("action")
		if action is None or action.scalar is None or action.scalar.kind != "formula" or action.payload.strip():
			continue
		for position in range(index + 1, len(document.tokens)):
			following = document.tokens[position]
			if following.level < token.level - 1:
				break
			if following.type == "fence" and following.level == token.level - 1:
				fences[position] = action
				break
	return fences


#============================================
def render_lesson(document: tutorial_lib.model.Document, workbook_url: str,
	asset_dir: pathlib.Path, *, page_title: str | None = None, continuation: str | None = None) -> str:
	"""Return a MkDocs Markdown file with semantic lesson HTML."""
	if document.has_errors:
		raise ValueError("Cannot render a tutorial with compiler errors")
	anchors = lesson_anchors(document)
	assets = _asset_urls(document, asset_dir)
	setup_id = _setup_anchor(anchors)
	outline = _outline(document, anchors, setup_id)
	setup = _setup(document, workbook_url, setup_id, continuation)
	legacy_fences = _legacy_fences(document)
	title = document.title if page_title is None else page_title
	title = " ".join(title.splitlines())
	body = [f'---\ntitle: {json.dumps(title, ensure_ascii=False)}\n---\n\n<article class="tutorial">']
	previous = None
	heading_open = None
	for index in document.content_token_indices:
		token = document.tokens[index]
		kind = token.type
		if kind == "heading_open":
			heading_open = token
			heading = token.meta.get("heading")
			if setup and heading is not None and heading.kind == "step":
				body.append(setup)
				setup = ""
			level = max(1, int(token.tag[1:]) - 1)
			slug = anchors.get(index)
			anchor = f' id="{html.escape(slug)}"' if slug is not None else ""
			body.append(f"<h{level}{anchor}>")
		elif kind == "heading_close":
			level = max(1, int(token.tag[1:]) - 1)
			if level > 1 and index - 2 in anchors:
				slug = urllib.parse.quote(anchors[index - 2])
				body.append(
					f'<a class="headerlink" href="#{slug}" aria-label="Link to this section">&para;</a>')
			body.append(f"</h{level}>\n")
			heading_open = None
			if level == 1:
				body.append('<p class="lesson-catalog-link"><a href="../">All tutorials</a></p>')
				body.append(outline)
		elif kind == "inline" and heading_open is not None:
			body.append(_heading_content(token, heading_open.meta.get("heading"), assets))
		elif kind == "inline" and previous == "paragraph_open":
			body.append(_paragraph(token, assets, token.meta.get("action")))
		elif kind == "inline":
			body.append(_inline(token.children, assets))
		elif kind.endswith("_close") and token.tag in BLOCK_TAGS:
			body.append(f"</{token.tag}>\n")
			if token.tag == "table":
				body.append("</div>")
		elif kind.endswith("_open") and token.tag in BLOCK_TAGS:
			start = token.attrGet("start") if token.tag == "ol" else None
			attribute = f' start="{int(start)}"' if start is not None else ""
			if token.tag == "table":
				body.append(
					'<div class="lesson-table" role="region" aria-label="Lesson table" tabindex="0">')
			if token.tag == "th":
				attribute = ' scope="col"'
			body.append(f"<{token.tag}{attribute}>")
		elif kind == "hr":
			body.append("<hr>")
		elif kind in ("fence", "code_block"):
			if index in legacy_fences:
				action = legacy_fences[index]
				body.append(f"<p>{_action_start(action)}{_formula_target(action)}"
					f"{_formula(action.scalar.value)}</span></p>")
			else:
				body.append(f"<pre><code>{html.escape(token.content)}</code></pre>")
		elif kind == "math_block":
			body.append(_math(token.content, display="block"))
		elif kind not in ("paragraph_open", "paragraph_close") and not (
			kind == "html_block" and tutorial_lib.validation.is_managed_screenshot_comment(token)
		):
			raise ValueError(f"Unsupported tutorial block token: {kind}")
		previous = kind
	body.append(setup)
	body.append("</article>\n")
	return "".join(body)
