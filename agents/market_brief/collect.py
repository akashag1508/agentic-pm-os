"""Collect candidates from RSS or Atom feeds, then verify dates and dedupe.

Offline sources use "fixture:<name>" and read data/synthetic/market. Live sources
use an https feed address and are fetched with the standard library. A failed
source is retried once, then marked "not reachable". The agent never searches
around a blocked site.
"""
import difflib
import email.utils
import json
import re
import time
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

FIXTURES = Path(__file__).resolve().parents[2] / "data" / "synthetic" / "market"
TRACKING = re.compile(r"^(utm_\w+|fbclid|gclid|mc_cid|mc_eid|ref)$")


class Unreachable(Exception):
    pass


def fetch(feed, retries=1):
    if feed.startswith("fixture:"):
        path = FIXTURES / "feeds" / f"{feed.split(':', 1)[1]}.xml"
        if not path.exists():
            raise Unreachable(f"fixture {path.name} missing")
        return path.read_text(encoding="utf8")
    last = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(feed, headers={"User-Agent": "market-brief-agent"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf8", "replace")
        except Exception as e:  # network errors, HTTP errors, blocks
            last = e
            time.sleep(2 * (attempt + 1))
    raise Unreachable(str(last))


def parse_feed(xml_text, source):
    root = ET.fromstring(xml_text)
    items = []
    for it in root.iter("item"):
        items.append({"title": (it.findtext("title") or "").strip(), "url": (it.findtext("link") or "").strip(),
                      "raw_date": (it.findtext("pubDate") or "").strip(),
                      "text": (it.findtext("description") or "").strip()})
    atom = "{http://www.w3.org/2005/Atom}"
    for it in root.iter(f"{atom}entry"):
        link = it.find(f"{atom}link")
        items.append({"title": (it.findtext(f"{atom}title") or "").strip(),
                      "url": link.get("href", "") if link is not None else "",
                      "raw_date": (it.findtext(f"{atom}published") or it.findtext(f"{atom}updated") or "").strip(),
                      "text": (it.findtext(f"{atom}summary") or "").strip()})
    for i in items:
        i.update({"source": source["id"], "source_name": source["name"], "domain": source["domain"],
                  "kind": source["kind"], "cadence": source["cadence"]})
    return items


def collect(sources, edition):
    active = [s for s in sources if s["enabled"] and (
        s["cadence"] == "core" or s["cadence"] == {"mon": "monday_rotation", "wed": "wednesday_rotation"}.get(edition))]
    items, unreachable = [], []
    for s in active:
        try:
            items += parse_feed(fetch(s["feed"]), s)
        except (Unreachable, ET.ParseError) as e:
            unreachable.append({"id": s["id"], "name": s["name"], "reason": str(e)})
    return active, items, unreachable


# ---------- dates ----------

def parse_date(raw):
    if not raw:
        return None
    try:
        return email.utils.parsedate_to_datetime(raw)
    except (TypeError, ValueError):
        pass
    try:
        import datetime as dt
        return dt.datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError:
        return None


def page_for(url):
    slug = urlsplit(url).path.rstrip("/").split("/")[-1]
    p = FIXTURES / "pages" / f"{slug}.html"
    return p.read_text(encoding="utf8") if p.exists() else None


def date_from_page(html_text):
    if not html_text:
        return None
    m = re.search(r'property="article:published_time"\s+content="([^"]+)"', html_text)
    if m:
        return parse_date(m.group(1))
    m = re.search(r'"datePublished"\s*:\s*"([^"]+)"', html_text)
    if m:
        return parse_date(m.group(1))
    return None


def text_from_page(html_text):
    body = re.sub(r"(?s)<head>.*?</head>", " ", html_text)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip()


def verify_dates(items, core_window, rotation_window):
    kept, dropped = [], []
    for it in items:
        d = parse_date(it["raw_date"])
        how = "feed"
        page = None
        if d is None:
            page = page_for(it["url"])
            d = date_from_page(page)
            how = "page metadata"
        if d is None:
            dropped.append({**it, "why": "no machine readable date"})
            continue
        start, end = core_window if it["cadence"] == "core" else rotation_window
        if not (start <= d <= end):
            dropped.append({**it, "why": "outside window"})
            continue
        if page:
            it["text"] = text_from_page(page)
        kept.append({**it, "date": d.isoformat(), "date_from": how})
    return kept, dropped


# ---------- dedupe ----------

def canonical(url):
    parts = urlsplit(url)
    q = urlencode([(k, v) for k, v in parse_qsl(parts.query) if not TRACKING.match(k)])
    return urlunsplit((parts.scheme, parts.netloc.lower(), parts.path.rstrip("/"), q, ""))


def _norm(title):
    return re.sub(r"[^a-z0-9 ]", "", title.lower())


def dedupe(items, seen_urls, threshold):
    out, dropped = [], []
    for it in items:
        it["url"] = canonical(it["url"])
        if it["url"] in seen_urls:
            dropped.append({**it, "why": "sent in an earlier edition"})
            continue
        dup = next((o for o in out if o["url"] == it["url"] or
                    difflib.SequenceMatcher(None, _norm(o["title"]), _norm(it["title"])).ratio() >= threshold), None)
        if dup:
            dup.setdefault("also_in", []).append(it["source_name"])
            dropped.append({**it, "why": f"duplicate of {dup['title']}"})
            continue
        out.append(it)
    for n, it in enumerate(out, 1):
        it["id"] = f"I{n}"
    return out, dropped


def load_json(path, default):
    p = Path(path)
    return json.loads(p.read_text(encoding="utf8")) if p.exists() else default
