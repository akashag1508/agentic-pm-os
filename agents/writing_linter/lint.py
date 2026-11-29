"""Writing linter: checks any .md, .txt or .docx against the writing standard.

    python -m agents.writing_linter README.md docs/*.md
    python -m agents.writing_linter draft.docx --fix   # writes draft.fixed.txt with dashes replaced

Rules (from skills/writing-standard):
- dash        em dash, en dash or arrow anywhere
- hyphen      a hyphen used as punctuation (" - " or " -- " inside a sentence)
- phrase      AI phrasing, hype or filler
- opening     a negative or passive opening ("There is no", "Cannot", "X was improved")
- repeat      the same word 3+ times in one short block
- checkbox    tick boxes or "[ ]" style items

Fenced code blocks are skipped. Exit code 1 when anything is found.
"""
import re
import sys
from collections import Counter
from pathlib import Path

from agents.common.text import fix_dashes, read_text

PHRASES = {
    "i'd be happy to": "drop it and start with the answer",
    "certainly": "drop it",
    "great question": "drop it",
    "let me know if you'd like": "drop it, or ask one specific question",
    "excited to share": "state the news directly",
    "honoured to announce": "state the news directly",
    "honored to announce": "state the news directly",
    "game-changer": "say what changed, with a number",
    "game changer": "say what changed, with a number",
    "revolutionary": "say what changed, with a number",
    "disruptive": "say what changed, with a number",
    "transformative": "say what changed, with a number",
    "leveraging": "use",
    "leverage": "use",
    "synergies": "name the shared benefit",
    "deep dive": "review, analysis",
    "circle back": "follow up on <date>",
    "bandwidth": "time, capacity",
    "at the end of the day": "drop it",
    "hot take": "state the view",
    "unpopular opinion": "state the view",
    "we all know that": "drop it",
    "seamless": "say what the user no longer has to do",
    "seamlessly": "say what the user no longer has to do",
    "robust": "name the property (tested on X, handles Y)",
    "crucial": "important, or say why",
    "pivotal": "important, or say why",
    "delve": "look at, review",
    "in today's fast paced world": "drop it",
}

OPENINGS = [
    r"there (is|are) no\b", r"cannot\b", r"can't\b", r"has no\b", r"have no\b", r"does not\b",
    r"doesn't\b", r"is not able\b", r"unable to\b", r"lacks?\b", r"\w+ (was|were) (improved|done|made|built|fixed)\b",
]

STOP = set("""about above after again against all also and any are because been before being below between both
but can could did does doing down during each few for from further had has have having here how into itself just
more most not now off once only other our out over own same should some such than that the their them then there
these they this those through too under until very was were what when where which while who why will with would
your you yours them its it's per each every one two three four five into onto like make makes made using used use
run runs ran file files line lines""".split())

CHECKBOX = re.compile(r"^\s*(?:[-*]\s*)?\[[ xX]\]\s|☐|☑|☒|✅")
HYPHEN = re.compile(r"\S\s+--?\s+\S")


def _blocks(lines):
    """Group lines into blocks: a paragraph, or each list item or table row on its own."""
    block, start = [], 0
    for i, line in enumerate(lines, 1):
        s = line.strip()
        is_item = s.startswith(("- ", "* ", "|")) or re.match(r"\d+\. ", s)
        if not s or is_item:
            if block:
                yield start, " ".join(block)
                block = []
            if is_item and s.startswith("|"):
                for cell in s.strip("|").split("|"):
                    yield i, cell.strip()
            elif is_item:
                yield i, s
            continue
        if not block:
            start = i
        block.append(s)
    if block:
        yield start, " ".join(block)


def lint_text(text):
    hits = []
    lines = text.splitlines()
    in_code = False
    prose = []
    # YAML frontmatter (skill name and trigger description) is metadata, not prose
    front_end = 0
    if lines and lines[0].strip() == "---":
        front_end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), 0) + 1
    for n, raw in enumerate(lines, 1):
        if n <= front_end:
            prose.append("")
            continue
        if raw.strip().startswith("```"):
            in_code = not in_code
            prose.append("")
            continue
        if in_code:
            prose.append("")
            continue
        line = re.sub(r"`[^`]*`", "", raw)  # skip inline code
        line = re.sub(r"\(\S+\)|https?://\S+", "", line) if "](" in line else line
        prose.append(line)
        low = line.lower()
        for ch, name in (("—", "em dash"), ("–", "en dash"), ("→", "arrow")):
            if ch in line:
                hits.append((n, "dash", f"{name} found", "use a comma, a period, or 'to' for a range"))
        body = line.strip()
        if body.startswith(("- ", "* ")):
            body = body[2:]
        if not body.startswith("|") and HYPHEN.search(body):
            hits.append((n, "hyphen", "hyphen used as punctuation", "use a comma, colon or a new sentence"))
        for phrase, fix in PHRASES.items():
            if re.search(rf"(?<![\w-]){re.escape(phrase)}(?![\w-])", low):
                hits.append((n, "phrase", f"'{phrase}'", fix))
        for sentence in re.split(r"(?<=[.!?])\s+", body.lstrip("#*>| ").strip()):
            s = sentence.strip("*_ ").lower()
            for pat in OPENINGS:
                if re.match(pat, s):
                    hits.append((n, "opening", f"negative or passive opening: '{sentence[:40]}'",
                                 "reframe as a need or an action ('needs X', 'we improved X')"))
                    break
        if CHECKBOX.search(line):
            hits.append((n, "checkbox", "checkbox found", "use a plain '- ' bullet"))
    for start, block in _blocks(prose):
        words = [w for w in re.findall(r"[a-z][a-z'-]{3,}", block.lower()) if w not in STOP]
        if len(words) > 80:
            continue
        for word, count in Counter(words).items():
            if count >= 3:
                hits.append((start, "repeat", f"'{word}' appears {count} times in one short block",
                             "use a pronoun or a synonym, or merge the sentences"))
    return sorted(hits)


def lint_file(path):
    return lint_text(read_text(path))


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    fix = "--fix" in args
    files = [a for a in args if a != "--fix"]
    if not files:
        print(__doc__)
        return 2
    total = 0
    for f in files:
        hits = lint_file(f)
        total += len(hits)
        for n, rule, msg, fix_hint in hits:
            print(f"{f}:{n}: [{rule}] {msg}. Suggest: {fix_hint}")
        if fix:
            out = Path(f).with_suffix(".fixed.txt")
            out.write_text(fix_dashes(read_text(f)), encoding="utf8", newline="\n")
            print(f"Wrote {out}")
    print(f"{total} issues in {len(files)} files")
    return 1 if total else 0
