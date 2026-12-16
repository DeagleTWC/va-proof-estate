#!/usr/bin/env python3
"""Check internal public-site and Markdown links, without fetching remote content.

Validates published navigation, not native True Zero/NEW-K mathematics.
"""
from __future__ import annotations

import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOC_EXTENSIONS = {".md", ".html"}
HTTP_SCHEMES = {"http", "https", "mailto", "tel", "data", "javascript", "blob"}
INLINE_LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\((<[^>\n]+>|[^\s)]+)(?:\s+[^)]+)?\)")
REFERENCE_LINK = re.compile(r"^\s*\[[^\]]+\]:\s*(<[^>]+>|\S+)", re.MULTILINE)
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        for attr in ("href", "src"):
            if attrs.get(attr):
                self.links.append(attrs[attr])


def remove_fenced_code(text):
    result = []
    fence = None
    indented_code = False
    list_context = False
    previous_blank = True
    for line in text.splitlines():
        match = FENCE.match(line)
        if match:
            delim = match.group(1)
            if fence is None:
                fence = (delim[0], len(delim))
            elif delim[0] == fence[0] and len(delim) >= fence[1]:
                fence = None
            result.append("")
            previous_blank = False
            continue
        if fence:
            result.append("")
            continue
        # A four-space/tab code block starts after a blank line (or at the
        # start of a document). Preserve indented list content: indentation
        # there can be legitimate Markdown links rather than literal code.
        blank = not line.strip()
        indented = line.startswith(("    ", "\t"))
        if indented_code and not blank and not indented:
            indented_code = False
        if not blank and not indented:
            if re.match(r"^ {0,3}(?:[-+*]|\d+[.)])\s+", line):
                list_context = True
            elif previous_blank and not line.startswith(" "):
                list_context = False
        if indented and previous_blank and not list_context:
            indented_code = True
        result.append("" if indented_code else line)
        previous_blank = blank
    return "\n".join(result)


def documentation_files(root):
    try:
        raw = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"])
        paths = [root / x.decode("utf-8") for x in raw.split(b"\0") if x]
    except (OSError, subprocess.CalledProcessError):
        paths = list(root.rglob("*"))
    return sorted(p for p in paths if p.is_file() and p.suffix.lower() in DOC_EXTENSIONS
                  and not any(x in {".git", "node_modules"} for x in p.parts))


def inspect(root=ROOT, scope=None):
    root = Path(root).resolve()
    errors = []
    cache = {}
    docs = scope if scope is not None else documentation_files(root)
    for path in docs:
        path = Path(path)
        try:
            raw = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            errors.append(f"{path}: unreadable document: {exc}")
            continue
        if path.suffix.lower() == ".html":
            parser = LinkParser()
            parser.feed(raw)
            links = parser.links
        else:
            clean = remove_fenced_code(raw)
            links = [x.group(1).strip("<>") for x in INLINE_LINK.finditer(clean)]
            links += [x.group(1).strip("<>") for x in REFERENCE_LINK.finditer(clean)]
        for ref in links:
            if not ref or ref.startswith(("{{", "{%", "${")):
                continue
            try:
                url = urlsplit(ref)
            except ValueError:
                errors.append(f"{path.relative_to(root)}: malformed URL {ref!r}")
                continue
            if url.scheme.lower() in HTTP_SCHEMES or url.netloc or ref.startswith("//"):
                continue
            if url.scheme:
                continue
            if url.path:
                decoded = unquote(url.path)
                if "\x00" in decoded:
                    errors.append(f"{path.relative_to(root)}: null byte in URL")
                    continue
                if decoded.startswith("/va-proof-estate/"):
                    target = root / decoded[len("/va-proof-estate/"):]
                elif decoded == "/va-proof-estate/" or decoded == "/":
                    target = root / "index.html"
                elif decoded.startswith("/"):
                    # Repository is served at /va-proof-estate; other absolute paths are external-root.
                    continue
                else:
                    target = path.parent / decoded
                target = target.resolve()
                if not target.is_relative_to(root):
                    errors.append(f"{path.relative_to(root)}: link escapes repository: {ref}")
                    continue
                if target.is_dir():
                    target = target / "index.html"
                if not target.is_file():
                    errors.append(f"{path.relative_to(root)}: missing linked file: {ref}")
                    continue
            else:
                target = path
            if url.fragment and target.suffix.lower() == ".html":
                if target not in cache:
                    try:
                        dest = LinkParser()
                        dest.feed(target.read_text(encoding="utf-8"))
                        cache[target] = dest.ids
                    except (OSError, UnicodeDecodeError) as exc:
                        errors.append(f"{path.relative_to(root)}: unreadable linked HTML: {exc}")
                        continue
                if unquote(url.fragment) not in cache[target]:
                    errors.append(f"{path.relative_to(root)}: missing HTML anchor: {ref}")
    return errors



def regression_checks():
    """Keep literal math/code out of link parsing; retain actual links."""
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as directory:
        root = Path(directory)
        doc = root / "proof.md"
        (root / "present.md").write_text("# Existing\n", encoding="utf-8")
        doc.write_text("Equation:\n\n    E = Σ ([h_S](P−Q))².\n\n[real](present.md)\n\n- List item\n\n    [nested](present.md)\n\nEnd.\n\n```\n[fenced](missing.md)\n```\n", encoding="utf-8")
        if inspect(root, [doc]):
            raise AssertionError("Literal code or valid links rejected")
        doc.write_text(doc.read_text(encoding="utf-8").replace("[nested](present.md)", "[nested](missing-nested.md)") + "\n[broken](missing.md)\n", encoding="utf-8")
        errors = inspect(root, [doc])
        if len(errors) != 2 or not all(any(name in error for error in errors) for name in ("missing-nested.md", "missing.md")):
            raise AssertionError(f"Real broken links missed: {errors}")
        html = root / "page.html"
        html.write_text('<a href="#missing">bad anchor</a>', encoding="utf-8")
        if not any("missing HTML anchor" in x for x in inspect(root, [html])):
            raise AssertionError("Missing HTML anchor not rejected")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=ROOT)
    args = p.parse_args()
    regression_checks()
    print("PASS: indented equation, nested-link, missing-file and anchor controls")
    faults = inspect(args.root)
    for fault in faults:
        print("LINK ERROR:", fault)
    print(f"PUBLIC LINK AUDIT: {len(faults)} error(s)")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
