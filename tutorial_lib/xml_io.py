"""Safe XML parsing and serialization for Office package contents."""

# PIP modules
import lxml.etree


#============================================
def parse_xml(content: bytes | str) -> lxml.etree._Element:
	"""Parse package XML while rejecting DTDs and blocking external entity access."""
	parser = lxml.etree.XMLParser(resolve_entities=False, load_dtd=False, no_network=True)
	root = lxml.etree.fromstring(content, parser=parser)
	if root.getroottree().docinfo.doctype:
		raise ValueError("XML with a DTD declaration is unsupported")
	return root


#============================================
def serialize_xml(root: lxml.etree._Element) -> bytes:
	"""Serialize an XML element as UTF-8 bytes for an Office package member."""
	content = lxml.etree.tostring(root, encoding="utf-8")
	return content
