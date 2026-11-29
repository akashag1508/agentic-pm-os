"""Render sections to allowlisted HTML and to plain text. Links come only from collected data."""
import html

TITLES = [
    ("top3", "Top 3"), ("industry", "Industry news"), ("competitors", "Competitor watch"),
    ("regulation", "Regulation and market signals"), ("newsletters", "Industry newsletters roundup"),
    ("ai", "AI and LLM"), ("physical_ai", "Physical AI and edge"), ("agents", "Agents and AI product"),
    ("pm_craft", "PM craft"), ("vc_research", "VC and research lens"), ("ideas", "Ideas worth stealing"),
    ("linkedin", "LinkedIn angles"),
]


def _e(s):
    return html.escape(s or "", quote=True)


def _links(ids, by_id):
    return " ".join(f'<a href="{_e(by_id[i]["url"])}">{_e(by_id[i]["source_name"])}</a>' for i in ids)


def to_html(title, covers, banner, sections, items, unreachable):
    by_id = {i["id"]: i for i in items}
    h = [f"<h1>{_e(title)}</h1>", f"<p>{_e(covers)}</p>"]
    if banner:
        h.append(f"<p><b>{_e(banner)}</b></p>")
    for key, label in TITLES:
        h.append(f"<h2>{label}</h2>")
        blocks = sections.get(key, [])
        if key == "competitors":
            if blocks:
                h.append("<table><tr><th>Company</th><th>Move</th><th>Implication</th></tr>")
                for b in blocks:
                    h.append(f"<tr><td>{_e(b['company'])}</td><td>{_e(b['move'])} {_links(b['cite'], by_id)}</td>"
                             f"<td>{_e(b['implication'])}</td></tr>")
                h.append("</table>")
            quiet = sections.get("quiet_competitors", [])
            if quiet:
                h.append(f"<p>Quiet this edition: {_e(', '.join(quiet))}.</p>")
            if not blocks and not quiet:
                h.append("<p>Quiet this edition.</p>")
            continue
        if not blocks:
            h.append("<p>Quiet this edition.</p>")
            continue
        h.append("<ul>")
        for b in blocks:
            head = f"<b>{_e(b['headline'])}</b> " if b.get("headline") else ""
            extra = f" {_e(b['so_what'])}" if b.get("so_what") else ""
            h.append(f"<li>{head}{_e(b.get('text'))}{extra} {_links(b['cite'], by_id)}</li>")
        h.append("</ul>")
    h.append("<h2>Sources</h2><ul>")
    for it in items:
        h.append(f'<li>{_e(it["id"])}: <a href="{_e(it["url"])}">{_e(it["title"])}</a></li>')
    h.append("</ul>")
    if unreachable:
        h.append(f"<p>Not reachable this run: {_e(', '.join(u['name'] for u in unreachable))}.</p>")
    return "\n".join(h)


def to_text(title, covers, banner, sections, items, unreachable):
    by_id = {i["id"]: i for i in items}
    t = [title, covers]
    if banner:
        t.append(banner)
    for key, label in TITLES:
        t += ["", label.upper()]
        blocks = sections.get(key, [])
        if not blocks:
            t.append("Quiet this edition.")
        for b in blocks:
            line = b.get("headline") or b.get("company") or ""
            body = b.get("text") or b.get("move") or ""
            joined = f"{line}. {body}" if line and body else line or body
            t.append(f"- {joined} ({', '.join(by_id[i]['url'] for i in b['cite'])})")
    if unreachable:
        t += ["", "Not reachable: " + ", ".join(u["name"] for u in unreachable)]
    return "\n".join(t)
