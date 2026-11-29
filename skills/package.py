"""Zip each skill folder into dist/ so it can be uploaded to Claude (claude.ai, Settings, Capabilities, Skills).

    python skills/package.py
"""
import zipfile
from pathlib import Path

HERE = Path(__file__).parent
DIST = HERE.parent / "dist"


def main():
    DIST.mkdir(exist_ok=True)
    for skill in sorted(p for p in HERE.iterdir() if (p / "SKILL.md").exists()):
        out = DIST / f"{skill.name}.zip"
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(skill.rglob("*")):
                if f.is_file():
                    z.write(f, f.relative_to(HERE))
        print(f"{out.relative_to(HERE.parent)}")


if __name__ == "__main__":
    main()
