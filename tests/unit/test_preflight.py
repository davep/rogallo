"""Unit tests for the Preflight module."""

##############################################################################
# Python imports.
from pathlib import Path

##############################################################################
# Port70 imports.
from port70 import GopherURI

##############################################################################
# Port79 imports.
from port79 import FingerURI

##############################################################################
# Pytest imports.
from pytest import mark, raises

##############################################################################
# Sybaritic imports.
from sybaritic import SpartanURI

##############################################################################
# Wasat imports.
from wasat import GeminiURI

##############################################################################
# Local imports.
from rogallo.preflight import (
    is_finger_uri,
    is_gemini_uri,
    is_gopher_uri,
    is_likely_capsule,
    is_likely_page_relative,
    is_spartan_uri,
    make_location,
    path_from_uri,
)


##############################################################################
@mark.parametrize(
    "uri, result",
    [
        ("/", True),
        ("relative/path", True),
        ("http://example.com", False),
        ("gemini://example.com", False),
        ("ftp://example.com", False),
        ("", True),
        ("   ", True),
    ],
)
def test_is_likely_page_relative(uri: str, result: bool) -> None:
    """Test the is_likely_page_relative function."""
    assert is_likely_page_relative(uri) is result


##############################################################################
@mark.parametrize(
    "uri, result",
    [
        ("gemini://example.com", True),
        ("gemini://example.com/path", True),
        ("http://example.com", False),
        ("/", True),
        ("relative/path", True),
        ("ftp://example.com", False),
        ("not a uri", True),
        ("", True),
        ("   ", True),
    ],
)
def test_is_likely_capsule(uri: str, result: bool) -> None:
    """Test the is_likely_capsule function."""
    assert is_likely_capsule(uri) is result


##############################################################################
@mark.parametrize(
    "uri, result",
    [
        ("file:///tmp/test.gmi", Path("/tmp/test.gmi").resolve()),
        ("/tmp/test.gmi", Path("/tmp/test.gmi").resolve()),
    ],
)
def test_path_from_uri_file(uri: str, result: Path) -> None:
    """Test the path_from_uri function with a file URI."""
    assert path_from_uri(uri) == result


##############################################################################
@mark.parametrize(
    "uri",
    [
        "//example.com",
        "about:blank",
        "data:text/plain;base64,SGVsbG8sIFdvcmxkIQ==",
        "ftp://example.com",
        "http://example.com",
        "https://example.com",
        "mailto:name@example.com",
        "news://example.com",
        "steam://openurl/example.com",
    ],
)
def test_path_from_uri_invalid(uri: str) -> None:
    """Test the path_from_uri function with an invalid URI."""
    with raises(ValueError):
        _ = path_from_uri(uri)


##############################################################################
@mark.parametrize(
    "uri, expected",
    [
        ("finger://example.com", (True, False, False, False)),
        ("gopher://example.com", (False, True, False, False)),
        ("spartan://example.com", (False, False, True, False)),
        ("gemini://example.com", (False, False, False, True)),
        ("http://example.com", (False, False, False, False)),
        ("ftp://example.com", (False, False, False, False)),
        ("//example.com", (False, False, False, False)),
        ("example.com", (False, False, False, False)),
    ],
)
def test_is_uri_checkers(uri: str, expected: tuple[bool, bool, bool, bool]) -> None:
    """Test the URI checker functions."""
    assert (
        is_finger_uri(uri),
        is_gopher_uri(uri),
        is_spartan_uri(uri),
        is_gemini_uri(uri),
    ) == expected


##############################################################################
@mark.parametrize(
    "uri, expected_type",
    [
        ("finger://example.com", FingerURI),
        ("gopher://example.com", GopherURI),
        ("spartan://example.com", SpartanURI),
        ("gemini://example.com", GeminiURI),
        ("/tmp/test.gmi", Path),
        ("relative/path/to/file.txt", Path),
    ],
)
def test_make_location(
    uri: str,
    expected_type: type[GeminiURI]
    | type[FingerURI]
    | type[GopherURI]
    | type[SpartanURI]
    | type[Path],
) -> None:
    """Test the make_location function."""
    assert isinstance(make_location(uri), expected_type)


##############################################################################
@mark.parametrize(
    "uri",
    [
        "//example.com",
        "about:blank",
        "data:text/plain;base64,SGVsbG8sIFdvcmxkIQ==",
        "ftp://example.com",
        "http://example.com",
        "https://example.com",
        "mailto:name@example.com",
        "news://example.com",
        "steam://openurl/example.com",
    ],
)
def test_uri_checker_exception(uri: str) -> None:
    """Test that make_location raises ValueError for unknown URIs."""
    with raises(ValueError):
        make_location(uri)


### test_preflight.py ends here
