#!/usr/bin/env python3
"""Check social cards for live presentation pages; preserve research source archives."""
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://deagletwc.github.io/va-proof-estate/"
REQUIRED = (
    "description", "og:type", "og:site_name", "og:title", "og:description",
    "og:url", "og:image", "og:image:secure_url", "og:image:type",
    "og:image:width", "og:image:height", "og:image:alt",
    "twitter:card", "twitter:title", "twitter:description",
    "twitter:image", "twitter:image:alt",
)

class Head(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_head = False
        self.meta = defaultdict(list)
        self.canonical = []
        self.order = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "head":
            self.in_head = True
        if not self.in_head:
            return
        if tag == "meta":
            key = (a.get("property") or a.get("name") or "").lower()
            if key:
                self.meta[key].append(a.get("content") or "")
                self.order.append(key)
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical.append(a.get("href") or "")

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False

def check(root=ROOT):
    faults = []
    count = 0
    for page in sorted(root.rglob("*.html")):
        rel = page.relative_to(root)
        # Research documents are evidence carriers; their HTML landing pages
        # are checked separately, without rewriting frozen originals.
        if rel.parts[0] == "research" or any(x.startswith(".") or x == "node_modules" for x in rel.parts):
            continue
        count += 1
        name = rel.as_posix()
        h = Head()
        h.feed(page.read_text(encoding="utf-8"))
        def problem(msg):
            faults.append(f"{name}: {msg}")
        for key in REQUIRED:
            if len(h.meta[key]) != 1 or not h.meta[key][0].strip():
                problem(f"missing, empty, or duplicate {key}")
        if any(len(h.meta[k]) != 1 or not h.meta[k][0].strip() for k in REQUIRED):
            continue
        values = {k: h.meta[k][0] for k in REQUIRED}
        expected = {BASE + name}
        if rel.name == "index.html":
            expected.add(BASE + name[:-len("index.html")])
        if len(h.canonical) != 1 or h.canonical[0] not in expected or values["og:url"] != h.canonical[0]:
            problem("canonical and Open Graph URL must identify this presentation")
        image = values["og:image"]
        if not (image.startswith(BASE) and (root / image[len(BASE):]).is_file()):
            problem("share artwork does not resolve to a repository file")
        if values["og:image:secure_url"] != image or values["twitter:image"] != image:
            problem("share image references disagree")
        if (values["og:image:width"], values["og:image:height"]) != ("1200", "630"):
            problem("expected 1200 x 630 preview dimensions")
        if values["og:image:type"] != ("image/png" if image.endswith(".png") else "image/jpeg"):
            problem("share image type mismatch")
        if values["twitter:card"] != "summary_large_image":
            problem("X card must use the large image format")
        if any(h.order.index(k) < h.order.index("og:image") for k in REQUIRED if k.startswith("og:image:")):
            problem("Open Graph image structured properties precede their image")
    return count, faults

if __name__ == "__main__":
    count, faults = check()
    for fault in faults:
        print("SOCIAL PREVIEW ERROR:", fault)
    print(f"SOCIAL PREVIEW AUDIT: {count} public presentation pages; {len(faults)} error(s)")
    sys.exit(1 if faults or not count else 0)
