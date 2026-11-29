"""QA gate. Code, not a model. Runs on the written sections and on the final HTML.

- Dashes: em and en dashes auto replaced, then checked again
- Citations: every cited item ID exists
- Numbers: every number in a block appears in its cited source text; failing blocks are removed
- Dates: every cited item sits inside its window
- Section counts: never above the configured maximum; below the minimum marks the edition [Light]
- HTML: only allowlisted tags, only href attributes; the gate fails if sanitizing changes anything
"""
import re
from html.parser import HTMLParser

from agents.common.text import fix_dashes

ALLOWED = {"p", "br", "a", "b", "strong", "i", "em", "ul", "ol", "li", "h1", "h2", "h3", "h4", "h5", "h6",
           "table", "tr", "th", "td", "code", "pre", "hr", "div"}
NUM = re.compile(r"\d+(?:[.,]\d+)?")
CITE = re.compile(r"\[(I\d+)\]")


class QAError(AssertionError):
    pass


def _blocks(sections):
    for name, blocks in sections.items():
        if isinstance(blocks, list):
            for b in blocks:
                if isinstance(b, dict):
                    yield name, b


def _numbers(text):
    return {n.replace(",", "") for n in NUM.findall(CITE.sub("", text))}


def check_sections(sections, items, limits):
    by_id = {i["id"]: i for i in items}
    report = {"dashes_fixed": 0, "removed_blocks": [], "unknown_ids": [], "light": False, "over_limit": []}
    for name, b in _blocks(sections):
        for k in ("text", "headline", "so_what", "move", "implication"):
            if isinstance(b.get(k), str) and re.search("[–—]", b[k]):
                b[k] = fix_dashes(b[k])
                report["dashes_fixed"] += 1
    for name in list(sections):
        blocks = sections[name]
        if not isinstance(blocks, list):
            continue
        keep = []
        for b in blocks:
            if not isinstance(b, dict):
                keep.append(b)
                continue
            ids = b.get("cite", [])
            missing = [i for i in ids if i not in by_id]
            if missing or not ids:
                report["unknown_ids"] += missing or ["(none)"]
                continue
            source = " ".join(f"{by_id[i]['title']} {by_id[i]['text']}" for i in ids)
            src_nums = _numbers(source)
            written = " ".join(str(b.get(k, "")) for k in ("text", "headline", "so_what", "move", "implication"))
            bad = [n for n in _numbers(written) if n not in src_nums]
            if bad:
                report["removed_blocks"].append({"section": name, "cite": ids, "numbers_not_in_source": bad})
                continue
            keep.append(b)
        sections[name] = keep
    for name, (lo, hi) in limits.items():
        n = len(sections.get(name, []))
        if n > hi:
            sections[name] = sections[name][:hi]
            report["over_limit"].append(name)
        if n < lo:
            report["light"] = True
    for name, b in _blocks(sections):
        for k in ("text", "headline", "so_what", "move", "implication"):
            if isinstance(b.get(k), str) and re.search("[–—]", b[k]):
                raise QAError(f"Dash survived the fix in section {name}")
    return report


def check_dates(items, core_window, rotation_window):
    bad = []
    for it in items:
        import datetime as dt
        d = dt.datetime.fromisoformat(it["date"])
        start, end = core_window if it["cadence"] == "core" else rotation_window
        if not (start <= d <= end):
            bad.append(it["id"])
    if bad:
        raise QAError(f"Items outside their window: {bad}")


class _Sanitizer(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.out = []

    def handle_starttag(self, tag, attrs):
        if tag not in ALLOWED:
            return
        keep = [(k, v) for k, v in attrs if tag == "a" and k == "href"]
        self.out.append(f"<{tag}" + "".join(f' {k}="{v}"' for k, v in keep) + ">")

    def handle_endtag(self, tag):
        if tag in ALLOWED and tag != "br":
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        self.out.append(data)

    def handle_entityref(self, name):
        self.out.append(f"&{name};")

    def handle_charref(self, name):
        self.out.append(f"&#{name};")


def sanitize(html_text):
    s = _Sanitizer()
    s.feed(html_text)
    return "".join(s.out)


def check_html(html_text):
    problems = []
    if re.search("[–—]", html_text):
        problems.append("dash in HTML")
    if "<!--" in html_text:
        problems.append("HTML comment present")
    if sanitize(html_text) != html_text:
        problems.append("sanitizer changed the HTML (tag or attribute outside the allowlist)")
    hrefs = re.findall(r'href="([^"]*)"', html_text)
    if any(not h.startswith("https://") for h in hrefs):
        problems.append("link that is not https")
    if problems:
        raise QAError("HTML gate failed: " + "; ".join(problems))
    return True
