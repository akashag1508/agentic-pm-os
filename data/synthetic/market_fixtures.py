"""Synthetic feeds and article pages for the market brief demo.

Run:  python data/synthetic/market_fixtures.py
Every company, lab, firm and number here is invented. Item cases cover the
pipeline rules: an undated item (dropped), an out of window item (dropped),
the same story from two outlets (deduped), a tracking parameter URL
(canonicalized), a date found only in page metadata, and a source that is
missing on purpose (reported as not reachable).
"""
from pathlib import Path

OUT = Path(__file__).parent / "market"

ITEMS = {
    "industry_news": [
        ("Competitor A adds an AI reply assistant for support agents", "https://example.com/industry/a-assistant?utm_source=feed",
         "Mon, 23 Nov 2026 06:10:00 +0530",
         "Competitor A launched an AI reply assistant that drafts answers to customer tickets from past resolutions. The company says pilots cut handling time by 30 percent across 12 support teams."),
        ("Regulator proposes AI disclosure rule for customer service chatbots", "https://example.com/industry/disclosure-rule",
         "Fri, 20 Nov 2026 14:00:00 +0530",
         "A national consumer regulator proposed a rule that would require chatbots to disclose that they are automated from 2029. Comments are open for 90 days."),
        ("Consumer group reports rise in complaints about slow support", "https://example.com/industry/complaints",
         "Thu, 19 Nov 2026 11:30:00 +0530",
         "A consumer group counted 41 thousand complaints about slow customer support in the last year, up from 28 thousand the year before. Clear escalation paths featured in most well rated companies."),
        ("Competitor B raises a growth round to expand in two regions", "https://example.com/industry/b-round",
         "Wed, 18 Nov 2026 16:00:00 +0530",
         "Competitor B raised 60 million in a growth round to expand sales in Region 2 and Region 3. The company plans to double its field team."),
        ("Old story about help desk pricing changes", "https://example.com/industry/old-story",
         "Mon, 02 Nov 2026 09:00:00 +0530",
         "This item is outside the window and must be dropped."),
        ("Undated opinion piece on chat transcript privacy", "https://example.com/industry/undated", "",
         "This item has no machine readable date anywhere and must be dropped."),
    ],
    "trade_weekly": [
        ("Competitor A adds AI reply assistant for support agents", "https://example.org/news/competitor-a-assistant",
         "Mon, 23 Nov 2026 07:00:00 +0530",
         "Competitor A launched an AI reply assistant for support agents. Same story as another outlet, so it must be deduped."),
        ("Support ticket volumes rise for the third straight month", "https://example.org/news/ticket-volumes",
         "Sat, 21 Nov 2026 08:00:00 +0530",
         "Support ticket volumes rose 4 percent month on month, the third straight monthly rise. Teams expect hiring to tighten in the first quarter."),
    ],
    "competitor_a_newsroom": [
        ("Competitor A reports quarterly revenue growth", "https://example.com/newsroom/a-q3",
         "Thu, 19 Nov 2026 18:30:00 +0530",
         "Competitor A reported revenue of 310 million for the quarter, up 32 percent year on year, and raised full year guidance. AI features were named as a reason for new deals."),
    ],
    "ai_news": [
        ("Lab One releases a smaller vision language model for on-device use", "https://example.com/ai/lab-one-small",
         "Sun, 22 Nov 2026 10:00:00 +0530",
         "Lab One released a 3 billion parameter vision language model that runs on laptops and phones in real time. The model card reports gains on document question answering."),
        ("Lab Two cuts API prices for its fastest model", "https://example.com/ai/lab-two-pricing",
         "Fri, 20 Nov 2026 21:00:00 +0530",
         "Lab Two cut prices for its fastest model by 50 percent. Batch requests get a further discount."),
        ("Open source agent framework adds evaluation harness", "https://example.com/ai/agent-evals", "",
         "An open source agent framework added a built in evaluation harness with trace replay and regression tests for tool calls."),
    ],
    "pm_blog": [
        ("Writing evals before writing prompts", "https://example.com/pm/evals-first",
         "Thu, 19 Nov 2026 07:00:00 +0530",
         "The author argues product teams should write 20 to 30 golden examples before the first prompt. Teams that did this shipped with fewer regressions."),
    ],
    "vc_rotation_mon": [
        ("Firm One thesis: vertical agents beat horizontal copilots", "https://example.com/vc/firm-one-agents",
         "Tue, 17 Nov 2026 12:00:00 +0530",
         "Firm One argues vertical agents with proprietary workflow data win over horizontal copilots. The post cites 3 portfolio companies with net revenue retention above 130 percent."),
    ],
}

# Article pages: the agent reads publish dates from metadata when the feed has none.
PAGES = {
    "agent-evals": """<html><head><meta property="article:published_time" content="2026-11-21T09:00:00+05:30">
<title>Agent framework adds evals</title></head><body><article><p>An open source agent framework added a built in
evaluation harness with trace replay and regression tests for tool calls. Maintainers say 15 teams tested it in beta.</p>
</article></body></html>""",
    "undated": """<html><head><title>Opinion</title></head><body><p>No date here.</p></body></html>""",
}


def rss(items):
    parts = ['<?xml version="1.0" encoding="UTF-8"?>', "<rss version=\"2.0\"><channel><title>Synthetic feed</title>"]
    for title, link, date, desc in items:
        parts.append("<item>")
        parts.append(f"<title>{title}</title><link>{link.replace('&', '&amp;')}</link>")
        if date:
            parts.append(f"<pubDate>{date}</pubDate>")
        parts.append(f"<description>{desc}</description></item>")
    parts.append("</channel></rss>")
    return "\n".join(parts)


def main():
    (OUT / "feeds").mkdir(parents=True, exist_ok=True)
    (OUT / "pages").mkdir(parents=True, exist_ok=True)
    for name, items in ITEMS.items():
        (OUT / "feeds" / f"{name}.xml").write_text(rss(items), encoding="utf8", newline="\n")
    for slug, body in PAGES.items():
        (OUT / "pages" / f"{slug}.html").write_text(body, encoding="utf8", newline="\n")
    print(f"Wrote {len(ITEMS)} feeds and {len(PAGES)} pages to {OUT}")


if __name__ == "__main__":
    main()
