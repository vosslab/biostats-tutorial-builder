"""Regression coverage for safe Office-package XML parsing."""

# PIP modules
import pytest

# Local modules
import tutorial_lib.xml_io


#============================================
def test_parse_xml_rejects_dtd_declaration() -> None:
	"""Office package XML must not accept declarations that can define entities."""
	payload = b'<!DOCTYPE root [<!ENTITY value "untrusted">]><root>&value;</root>'
	with pytest.raises(ValueError, match="DTD declaration"):
		tutorial_lib.xml_io.parse_xml(payload)
