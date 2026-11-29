"""Repeatable workbook checks for openpyxl workflows.

Usage:
  python -m agents.model_check errors   <book.xlsx>                 # formula errors (needs a recalculated file)
  python -m agents.model_check snapshot <book.xlsx> <out.json>      # save every calculated value
  python -m agents.model_check diff     <before.json> <after.json>  # list changed cells
  python -m agents.model_check names    <book.xlsx> "old1" "old2"   # find stale sheet names in text, comments, validations
  python -m agents.model_check literals <book.xlsx> [min_value]     # numeric literals inside formulas (possible buried constants)

Sheets whose names start with "Backup" or equal "Change Log" are skipped by snapshot, names and literals,
because history is meant to keep old wording. Dependency: openpyxl (third-party).
"""
import json, re, sys
import openpyxl

SKIP = lambda n: n.startswith("Backup") or n == "Change Log"
UNIT = {7.0, 12.0, 24.0, 30.0, 52.0, 60.0, 100.0, 365.0, 1000.0, 1024.0}  # unit conversions, not business constants
ERRS = ("#REF!", "#VALUE!", "#DIV/0!", "#NAME?", "#N/A", "#NUM!", "#NULL!")


def errors(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    hits = [(ws.title, c.coordinate, c.value) for ws in wb for row in ws.iter_rows() for c in row
            if isinstance(c.value, str) and c.value.strip() in ERRS]
    empty = sum(1 for ws in openpyxl.load_workbook(path) for row in ws.iter_rows() for c in row
                if isinstance(c.value, str) and c.value.startswith("="))
    vals = sum(1 for ws in wb for row in ws.iter_rows() for c in row if c.value is not None)
    for h in hits:
        print("ERROR", *h)
    print(f"{len(hits)} formula errors; {empty} formulas; {vals} non-empty calculated cells")
    if vals == 0:
        print("WARNING: no cached values. Recalculate (LibreOffice) before trusting this check.")


def snapshot(path, out):
    wb = openpyxl.load_workbook(path, data_only=True)
    snap = {f"{ws.title}!{c.coordinate}": c.value for ws in wb if not SKIP(ws.title)
            for row in ws.iter_rows() for c in row if c.value is not None}
    json.dump(snap, open(out, "w"), default=str)
    print(f"{len(snap)} cells saved to {out}")


def diff(a, b, tol=1e-9):
    A, B = json.load(open(a)), json.load(open(b))
    changed = []
    for k in sorted(set(A) | set(B)):
        x, y = A.get(k), B.get(k)
        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            if abs(x - y) > tol * max(1, abs(x)):
                changed.append((k, x, y))
        elif x != y:
            changed.append((k, x, y))
    for k, x, y in changed:
        print(f"{k}: {x!r} -> {y!r}")
    print(f"{len(changed)} cells differ")


def names(path, *olds):
    wb = openpyxl.load_workbook(path)
    pats = [re.compile(re.escape(o)) for o in olds]
    n = 0
    for ws in wb:
        if SKIP(ws.title):
            continue
        for row in ws.iter_rows():
            for c in row:
                texts = []
                if isinstance(c.value, str) and not c.value.startswith("="):
                    texts.append(("text", c.value))
                elif isinstance(c.value, str):
                    texts.append(("formula string", " ".join(re.findall(r'"([^"]*)"', c.value))))
                if c.comment:
                    texts.append(("comment", c.comment.text))
                for kind, t in texts:
                    for p in pats:
                        if p.search(t):
                            n += 1
                            print(f"{ws.title}!{c.coordinate} [{kind}] {p.pattern}: {t[:100]}")
        for dv in ws.data_validations.dataValidation:
            for t in (dv.error, dv.prompt):
                for p in pats:
                    if t and p.search(t):
                        n += 1
                        print(f"{ws.title} validation {dv.sqref}: {t[:100]}")
    print(f"{n} possible stale mentions (check each; some may be false matches)")


def literals(path, min_value=2.0):
    wb = openpyxl.load_workbook(path)
    num = re.compile(r'(?<![A-Za-z$\d.])(\d+\.?\d*)(?![\d.]*[A-Za-z(!])')
    n = 0
    for ws in wb:
        if SKIP(ws.title):
            continue
        for row in ws.iter_rows():
            for c in row:
                v = c.value
                if isinstance(v, str) and v.startswith("="):
                    body = re.sub(r"'[^']*'!|\"[^\"]*\"", "", v)
                    hits = [h for h in num.findall(body) if float(h) >= min_value and float(h) not in UNIT]
                    if hits:
                        n += 1
                        if n <= 200:
                            print(f"{ws.title}!{c.coordinate}: {hits} in {v[:90]}")
    print(f"{n} formulas contain numeric literals >= {min_value}; review for constants that belong on Inputs")


COMMANDS = {"errors": errors, "snapshot": snapshot, "diff": diff, "names": names,
            "literals": lambda p, m=2.0: literals(p, float(m))}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] not in COMMANDS:
        print(__doc__)
        return 2
    cmd, *args = argv
    COMMANDS[cmd](*args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
