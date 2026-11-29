"""Sanitization scan. Searches every tracked file for employer, customer, people and credential terms.

    python evals/sanitization_scan.py          # prints every hit and its verdict, exit 1 on any blocked hit

Long names match as case-insensitive substrings. Short codes match as whole words, so common words
like "calm" or "programming" do not count as hits. A few hits are allowed on purpose, each with a reason:
reserved documentation domains (example.com, example.org), the Atom XML namespace, code that checks
for https links, and the Claude API parameter name max_tokens.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".venv", "out", "dist", "__pycache__", ".pytest_cache"}

# Public defaults: credential and link markers. Private names (employer, customers, tenant codes,
# people) live in a local file that is never committed: .sanitize-terms, one term per line,
# prefix "word:" for short codes matched as whole words.
SUBSTRING = ["sharepoint", "atlassian.net", "token", "key=", "password", "@", "http"]
WORDS = []
PRIVATE = ROOT / ".sanitize-terms"
if PRIVATE.exists():
    for t in PRIVATE.read_text(encoding="utf8").splitlines():
        t = t.strip().lower()
        if t.startswith("word:"):
            WORDS.append(t[5:])
        elif t and not t.startswith("#"):
            SUBSTRING.append(t)
PATTERNS = {"ticket key": r"\b(?!DEMO-)[A-Z]{2,6}-\d{2,}\b", "phone number": r"\+\d[\d ]{9,}\d"}

ALLOWED = [
    (r"https?://example\.(com|org)", "reserved documentation domain"),
    (r"https://other\.example\.org", "reserved documentation domain"),
    (r"http://www\.w3\.org/2005/Atom", "Atom XML namespace"),
    (r"startswith\(\"https://\"\)|not https|https\?://|HTTP errors|https feed address|http://example\.com", "code that checks links"),
    (r"max_tokens", "Claude API parameter name"),
    (r"YYYY-MM-DD", "date format placeholder"),
    (r"uses: actions/[a-z-]+@v\d+", "public GitHub Actions version pin"),
]


def files():
    """Every file git would publish (tracked plus untracked, minus .gitignore). Falls back to a walk."""
    import subprocess

    r = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True)
    paths = [ROOT / line for line in r.stdout.splitlines()] if r.returncode == 0 else list(ROOT.rglob("*"))
    for p in paths:
        if p.is_file() and not (set(p.relative_to(ROOT).parts) & SKIP_DIRS) and p.name not in (".sanitize-terms", "sanitization_scan.py"):
            if p.suffix in (".docx", ".xlsx", ".zip", ".pyc"):
                continue
            yield p


def scan():
    hits = []
    for p in files():
        text = p.read_text(encoding="utf8", errors="replace")
        for n, line in enumerate(text.splitlines(), 1):
            low = line.lower()
            found = [t for t in SUBSTRING if t in low]
            found += [w for w in WORDS if re.search(rf"(?<![a-z0-9]){re.escape(w)}(?![a-z0-9])", low)]
            found += [name for name, rx in PATTERNS.items() if re.search(rx, line)]
            for term in found:
                reason = next((why for rx, why in ALLOWED if re.search(rx, line)), None)
                hits.append((str(p.relative_to(ROOT)).replace("\\", "/"), n, term, reason, line.strip()[:90]))
    return hits


def main():
    hits = scan()
    blocked = [h for h in hits if h[3] is None]
    allowed = [h for h in hits if h[3] is not None]
    print(f"Scanned {sum(1 for _ in files())} files for {len(SUBSTRING) + len(WORDS)} terms"
          f" ({'with' if PRIVATE.exists() else 'without'} the private term list).")
    print(f"Blocked hits: {len(blocked)}")
    for f, n, term, _, line in blocked:
        print(f"  BLOCKED {f}:{n} [{term}] {line}")
    print(f"Allowed hits: {len(allowed)}")
    reasons = {}
    for f, n, term, why, _ in allowed:
        reasons.setdefault(why, set()).add(f)
    for why, fs in reasons.items():
        print(f"  {why}: {', '.join(sorted(fs))}")
    return 1 if blocked else 0


if __name__ == "__main__":
    sys.exit(main())
