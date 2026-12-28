"""Equation, figure, and table numbers continue across the pages of each week.

Every page of a week shares the enumerator ``WNN.%s``, so each later page sets
``numbering.<kind>.start`` to one more than the count on the pages before it. This test
reads the built site (``myst build --html``) and checks that no number appears twice in a
week. When it fails, fix the ``start`` values in the frontmatter of the later pages.
"""

import collections
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "_build" / "site" / "content"


def numbered(node, out):
    if isinstance(node, dict):
        if node.get("enumerator"):
            if node.get("type") == "math":
                out.append(("equation", node["enumerator"]))
            elif node.get("type") == "container":
                out.append((node.get("kind"), node["enumerator"]))
        for value in node.values():
            numbered(value, out)
    elif isinstance(node, list):
        for value in node:
            numbered(value, out)
    return out


WEEKS = sorted(p for p in ROOT.glob("w[0-9][0-9]-*") if p.is_dir())


@pytest.mark.skipif(not CONTENT.exists(), reason="build the site first with myst build --html")
@pytest.mark.parametrize("week", WEEKS, ids=[w.name for w in WEEKS])
def test_numbers_are_unique_within_a_week(week):
    seen = collections.defaultdict(list)
    for page in sorted(week.glob("[0-9][0-9]-*.md")):
        slug = re.sub(r"^\d+-", "", page.stem)
        built = json.loads((CONTENT / f"{slug}.json").read_text())
        for key in numbered(built["mdast"], []):
            seen[key].append(page.name)
    repeated = {f"{kind} {number}": pages for (kind, number), pages in seen.items() if len(pages) > 1}
    assert not repeated, f"numbers used twice: {repeated}"
