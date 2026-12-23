"""Auto sync to GitHub. Runs from the Claude Code Stop hook after every turn, or by hand:

    python .claude/hooks/sync.py

What it does, in order:
1. Nothing changed and nothing unpushed: exit quietly.
2. Public repo gate (fails closed if the public repo has no evals/sanitization_scan.py): the private term list must be
   present, the sanitization scan must show 0 blocked hits, and the tests must pass. Any failure
   keeps the change local and says why. Nothing private or broken reaches GitHub.
   The gate also runs when there are only unpushed commits.
3. Commit everything (git add -A respects .gitignore). Pull with rebase and autostash only when
   GitHub has new commits, then push.

The same file lives in every repo. Prints one JSON line with a systemMessage so the result shows in Claude.
"""
import datetime as dt
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOCK = ROOT / ".git" / "auto-sync.lock"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))


def git(*args, check=True):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if check and r.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed: {(r.stderr or r.stdout).strip()[:300]}")
    return r.stdout.rstrip()


def say(msg, ok=True):
    print(json.dumps({"systemMessage": f"{'Synced' if ok else 'Not synced'} ({ROOT.name}): {msg}"}))


def python_exe():
    for p in (ROOT / ".venv" / "Scripts" / "python.exe", ROOT / ".venv" / "bin" / "python"):
        if p.exists():
            return str(p)
    return sys.executable


def public_gate():
    """Return None when it is safe to publish, else the reason it is not."""
    if not (ROOT / "evals" / "sanitization_scan.py").exists():
        url = subprocess.run(["git", "remote", "get-url", "origin"], cwd=ROOT, capture_output=True, text=True).stdout
        if "agentic-pm-os" in url.lower() or "agentic-pm-os" in ROOT.name.lower():
            return "public repo but evals/sanitization_scan.py is missing, so nothing can be checked before publishing"
        return None
    if not (ROOT / ".sanitize-terms").exists():
        return "private term list (.sanitize-terms) is missing on this machine, so the privacy scan cannot run"
    py = python_exe()
    scan = subprocess.run([py, "evals/sanitization_scan.py"], cwd=ROOT, capture_output=True, text=True)
    if scan.returncode:
        hits = [line.strip() for line in scan.stdout.splitlines() if "BLOCKED" in line][:3]
        return "privacy scan blocked: " + "; ".join(hits)
    tests = subprocess.run([py, "-m", "pytest", "-q", "-x"], cwd=ROOT, capture_output=True, text=True)
    if tests.returncode:
        tail = (tests.stdout.strip().splitlines() or ["tests failed"])[-1]
        return "tests failed: " + tail
    return None


def main():
    if not (ROOT / ".git").exists():
        return
    if LOCK.exists() and time.time() - LOCK.stat().st_mtime < 600:
        return  # another sync is running
    if (ROOT / ".git" / "MERGE_HEAD").exists() or (ROOT / ".git" / "rebase-merge").exists():
        say("a merge or rebase is in progress; resolve it first", ok=False)
        return
    LOCK.write_text(str(time.time()))
    try:
        changed = git("status", "--porcelain")
        branch = git("rev-parse", "--abbrev-ref", "HEAD")
        git("fetch", "-q", "origin", branch, check=False)
        ahead = git("rev-list", "--count", f"origin/{branch}..HEAD", check=False) or "0"
        if not changed and ahead == "0":
            return
        if changed or ahead != "0":
            reason = public_gate()
            if reason:
                say(f"{reason}. Changes kept locally.", ok=False)
                return
        if changed:
            files = [line[3:] for line in changed.splitlines()]
            stamp = dt.datetime.now(IST).strftime("%d %b %Y %H:%M IST")
            git("add", "-A")
            summary = ", ".join(files[:5]) + (f" and {len(files) - 5} more" if len(files) > 5 else "")
            git("commit", "-q", "-m", f"Auto sync {stamp}: {summary}")
        behind = git("rev-list", "--count", f"HEAD..origin/{branch}", check=False) or "0"
        if behind != "0":
            pull = subprocess.run(["git", "pull", "-q", "--rebase", "--autostash", "origin", branch], cwd=ROOT, capture_output=True, text=True, timeout=120)
            if pull.returncode:
                subprocess.run(["git", "rebase", "--abort"], cwd=ROOT, capture_output=True)
                why = (pull.stderr or pull.stdout).strip()[:300]
                say(f"pull from GitHub failed, commit kept locally: {why}", ok=False)
                return
        git("push", "-q", "origin", branch)
        say(f"{len(changed.splitlines()) if changed else 0} changed files pushed to GitHub")
    except Exception as e:  # report, never crash the session
        say(str(e), ok=False)
    finally:
        LOCK.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
