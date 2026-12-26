"""Checks the generated pages: every relative link, image, script and stylesheet must exist, and every #anchor must
point at an id on its page. External links aren't fetched, since sites like LinkedIn refuse automated requests.

    python tools/check_links.py
"""

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
SKIP = ("http://", "https://", "mailto:", "tel:", "data:", "javascript:")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs = set(), []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        for key in ("href", "src", "poster"):
            if a.get(key):
                self.refs.append((tag, a[key]))
        for part in (a.get("srcset") or "").split(","):
            if part.strip():
                self.refs.append((tag, part.split()[0]))


def main():
    pages = sorted(p for p in ROOT.rglob("*.html") if "tools" not in p.relative_to(ROOT).parts)
    parsed = {}
    for p in pages:
        page = Page()
        page.feed(p.read_text(encoding="utf-8"))
        parsed[p] = page
    problems = []
    for p, page in parsed.items():
        for tag, ref in page.refs:
            if ref.startswith(SKIP):
                continue
            parts = urlsplit(ref)
            if p.name == "404.html" and parts.path.startswith("/arnav-portfolio/"):
                target = ROOT / unquote(parts.path[len("/arnav-portfolio/"):])
            elif parts.path:
                target = (p.parent / unquote(parts.path)).resolve()
            else:
                target = p
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                problems.append(f"{p.relative_to(ROOT)}: <{tag}> {ref} is missing")
                continue
            if parts.fragment and target.suffix == ".html":
                ids = parsed[target].ids if target in parsed else set()
                if parts.fragment not in ids:
                    problems.append(f"{p.relative_to(ROOT)}: {ref} has no #{parts.fragment}")
    if problems:
        print(*problems, sep="\n")
        sys.exit(1)
    print(f"checked {sum(len(x.refs) for x in parsed.values())} links on {len(pages)} pages")


if __name__ == "__main__":
    main()
