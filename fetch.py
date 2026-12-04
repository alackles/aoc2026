#!/usr/bin/env python3
"""Fetch puzzle text and input for one day.

    ./fetch.py 7          # writes days/07/puzzle.md and days/07/input.txt

Needs your adventofcode.com session cookie in .aoc/cookie (just the value).
Input is fetched once and cached. The puzzle text is re-fetched every time,
so after the part 1 star, run it again to get part 2.
"""
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).resolve().parent
# AoC asks automated tools to identify themselves; add contact info if you like.
UA = "aoc2026-personal-fetch (python urllib; one request per file)"


class ArticleText(HTMLParser):
    """Pull the <article> elements out as rough Markdown."""

    def __init__(self):
        super().__init__()
        self.depth = 0          # >0 while inside an <article>
        self.out = []
        self.pre = False

    def handle_starttag(self, tag, attrs):
        if tag == "article":
            self.depth += 1
            return
        if not self.depth:
            return
        if tag == "h2":
            self.out.append("\n## ")
        elif tag == "p":
            self.out.append("\n\n")
        elif tag == "li":
            self.out.append("\n- ")
        elif tag == "pre":
            self.pre = True
            self.out.append("\n\n```\n")
        elif tag == "code" and not self.pre:
            self.out.append("`")
        elif tag == "em" and not self.pre:
            self.out.append("**")

    def handle_endtag(self, tag):
        if tag == "article":
            self.depth -= 1
            self.out.append("\n\n---\n")
            return
        if not self.depth:
            return
        if tag == "pre":
            self.pre = False
            # a closing fence only counts on its own line; some <pre> blocks
            # don't end in a newline
            if not self.out[-1].endswith("\n"):
                self.out.append("\n")
            self.out.append("```\n")
        elif tag == "code" and not self.pre:
            self.out.append("`")
        elif tag == "em" and not self.pre:
            self.out.append("**")

    def handle_data(self, data):
        if self.depth:
            self.out.append(data)

    def text(self):
        return "".join(self.out).strip() + "\n"


def get(url, cookie):
    req = urllib.request.Request(url, headers={"Cookie": f"session={cookie}", "User-Agent": UA})
    with urllib.request.urlopen(req) as r:
        return r.read().decode()


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    day = int(sys.argv[1])
    cookie_file = ROOT / ".aoc" / "cookie"
    if not cookie_file.exists():
        sys.exit(f"put your session cookie in {cookie_file}")
    cookie = cookie_file.read_text().strip()

    d = ROOT / "days" / f"{day:02d}"
    d.mkdir(parents=True, exist_ok=True)

    p = ArticleText()
    p.feed(get(f"https://adventofcode.com/{YEAR}/day/{day}", cookie))
    (d / "puzzle.md").write_text(f"# Day {day}\n\n" + p.text())
    parts = p.text().count("\n---\n")
    print(f"puzzle.md: {parts} part(s)")

    inp = d / "input.txt"
    if inp.exists():
        print("input.txt: cached")
    else:
        inp.write_text(get(f"https://adventofcode.com/{YEAR}/day/{day}/input", cookie))
        print(f"input.txt: {len(inp.read_text().splitlines())} lines")


if __name__ == "__main__":
    main()
