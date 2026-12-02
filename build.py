"""Builds the website into _site/.

Reads every Markdown file in notes/, turns it into HTML, and writes
_site/notes.json, which the page loads. Run automatically by GitHub
on every push (see .github/workflows/deploy.yml). To try it locally:

    pip install markdown
    python build.py
    python -m http.server -d _site
"""
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
OUT = ROOT / "_site"
REQUIRED = ("title", "date", "topic", "deck")


def parse(path: Path, topic_ids: set) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.S)
    if not m:
        sys.exit(f"{path.name}: missing the --- block at the top")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip().lower()] = value.strip().strip('"')
    missing = [k for k in REQUIRED if not meta.get(k)]
    if missing:
        sys.exit(f"{path.name}: missing {', '.join(missing)}")
    if meta["topic"] not in topic_ids:
        sys.exit(f"{path.name}: unknown topic '{meta['topic']}'. Use one of: {', '.join(sorted(topic_ids))}")
    try:
        date.fromisoformat(meta["date"])
    except ValueError:
        sys.exit(f"{path.name}: date must look like 2026-12-07")
    body = m.group(2).strip()
    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.stem)
    return {
        "slug": slug,
        "title": meta["title"],
        "date": meta["date"],
        "topic": meta["topic"],
        "deck": meta["deck"],
        "min": max(1, round(len(body.split()) / 220)),
        "html": markdown.markdown(body, extensions=["sane_lists"]),
    }


def main() -> None:
    topics = json.loads((ROOT / "topics.json").read_text(encoding="utf-8"))
    topic_ids = {t["id"] for t in topics}
    today = date.today().isoformat()
    notes = [parse(p, topic_ids) for p in sorted((ROOT / "notes").glob("*.md"))]
    # Notes dated in the future stay hidden until their day comes.
    notes = [n for n in notes if n["date"] <= today]
    notes.sort(key=lambda n: n["date"], reverse=True)

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copy(ROOT / "index.html", OUT / "index.html")
    if (ROOT / "CNAME").exists():
        shutil.copy(ROOT / "CNAME", OUT / "CNAME")
    data = {"topics": topics, "notes": notes}
    (OUT / "notes.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Built {len(notes)} notes into _site/")


if __name__ == "__main__":
    main()
