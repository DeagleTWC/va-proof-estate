#!/usr/bin/env python3
"""Verify public KCD illustrations, not physical equipment or scientific claims."""
from pathlib import Path
from html.parser import HTMLParser
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_SHA256 = "a9cd2ff75a7f99728a4236b9ba2e3cd01ff5855511f1c7c24610f576470f3b1f"

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.images = []
        self.links = []
        self.ids = []
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "img": self.images.append(a)
        if tag == "a": self.links.append(a.get("href"))
        if "id" in a: self.ids.append(a["id"])

def require(condition, message):
    if not condition: raise AssertionError(message)

def audit(root=ROOT):
    root = Path(root)
    m = (root / "kcd/gallery-manifest.json").read_bytes()
    require(hashlib.sha256(m).hexdigest() == MANIFEST_SHA256, "Original gallery identity register changed")
    manifest = json.loads(m)
    require(manifest["status"] == "Illustrations only; no physical proof promotion", "Gallery claim standing changed")
    images = manifest["images"]
    require(len(images) == 10, "Expected ten original images")
    gallery_html = (root / "kcd/gallery.html").read_text()
    gallery = Page(gallery_html)
    exhibition = Page((root / "kcd/index.html").read_text())
    require("not evidence of fabrication, instrumented performance, safety certification or independent physical reproduction" in gallery_html, "Illustration evidence boundary missing")
    require(len(gallery.images) == len(images), "Gallery image count mismatch")
    require("gallery.html" in exhibition.links and "gallery-manifest.json" in exhibition.links, "Exhibition gallery/identity entrance missing")
    require("KCD-PROOF-REGISTER.json" in gallery.links and "gallery-manifest.json" in gallery.links, "Gallery proof/identity separation missing")
    expected = set()
    for i, (item, image) in enumerate(zip(images, gallery.images), 1):
        relative = Path(item["path"])
        require(relative.parent == Path("kcd/gallery"), "Image outside gallery")
        require(item["classification"] == "Engineering visualization; not a physical measurement or certification", "Image evidence classification changed")
        expected.add(relative.name)
        data = (root / relative).read_bytes()
        require(len(data) == item["bytes"] and hashlib.sha256(data).hexdigest() == item["sha256"], "Image identity mismatch: "+relative.name)
        require(image.get("src") == "gallery/"+relative.name and image.get("alt") and int(image.get("width", 0)) > 0 and int(image.get("height", 0)) > 0 and image.get("loading") == "lazy", "Image accessibility or source mismatch")
        require(gallery.ids.count("application-"+str(i)) == 1 and exhibition.ids.count("application-"+str(i)) == 1, "Application anchor missing")
        require("gallery.html#application-"+str(i) in exhibition.links and "index.html#application-"+str(i) in gallery.links, "Application reciprocal link missing")
    require({p.name for p in (root/"kcd/gallery").iterdir()} == expected, "Unexpected image or asset in gallery")
    print("PASS: 10 original illustration identities, evidence boundary, accessibility and reciprocal navigation.")
if __name__ == "__main__":
    audit()
