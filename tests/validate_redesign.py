#!/usr/bin/env python3
"""Validate redesign SVG assets, documentation, and prototype links."""

from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
SVG_DIR = ROOT / "assets" / "svg"

EXPECTED_SVGS = [
    ("01-before-legacy-desktop.svg", "0 0 1280 800"),
    ("02-moodboard-style-guide.svg", "0 0 1280 760"),
    ("03-hifi-desktop-redesign.svg", "0 0 1280 800"),
    ("04-hifi-mobile-redesign.svg", "0 0 390 844"),
    ("05-responsive-comparison.svg", "0 0 1280 640"),
]


def test_svg_assets_valid() -> None:
    for name, expected_vb in EXPECTED_SVGS:
        path = SVG_DIR / name
        assert path.exists(), f"Missing SVG asset: {path}"
        tree = ET.parse(path)
        root = tree.getroot()
        assert root.tag.endswith("svg"), f"Invalid SVG root in {name}"
        assert root.attrib.get("viewBox") == expected_vb, (
            f"Unexpected viewBox in {name}: {root.attrib.get('viewBox')}"
        )


def test_readme_links_resolve() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", readme)
    for rel in links:
        if rel.startswith("http://") or rel.startswith("https://"):
            continue
        assert (ROOT / rel).exists(), f"Broken link in README.md: {rel}"


def test_prototype_responsive_and_auth() -> None:
    css = (ROOT / "prototype" / "styles.css").read_text(encoding="utf-8")
    js = (ROOT / "prototype" / "app.js").read_text(encoding="utf-8")
    assert ".viewport-frame.mobile" in css, "Missing mobile responsive rules"
    assert ".viewport-frame.tablet" in css, "Missing tablet responsive rules"
    assert "openSignInModal" in js, "Missing auth-gated reservation flow"


if __name__ == "__main__":
    test_svg_assets_valid()
    test_readme_links_resolve()
    test_prototype_responsive_and_auth()
    print("All website redesign validation checks passed!")
