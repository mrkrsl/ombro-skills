#!/usr/bin/env python3
"""Write dist/skills.json: one entry per skill, for Ombro's list of skills to add.

Run by build_zips.sh after the zips are made. Attach skills.json to each release with the zips,
so the app can show every skill (its title and one-line summary) from one small download, then
fetch only the zip someone picks and check it against its sha256.

Standard library only. It reads the front matter this repository's skills use: `name` and
`description` at the top, and `source`, `summary` and `version` under `metadata`.
"""

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"


def value(raw: str) -> str:
    raw = raw.strip()
    if raw.startswith('"'):
        return json.loads(raw)
    if raw.startswith("'") and raw.endswith("'"):
        return raw[1:-1].replace("''", "'")
    return raw


def front_matter(text: str) -> tuple[dict, str]:
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        raise ValueError("no front matter")
    top, meta, inside = {}, {}, False
    for line in m.group(1).splitlines():
        if not line.strip():
            continue
        if line.startswith("  ") and inside:
            k, _, v = line.strip().partition(":")
            meta[k] = value(v)
            continue
        inside = False
        k, _, v = line.partition(":")
        if k == "metadata" and not v.strip():
            inside = True
        else:
            top[k] = value(v)
    top["metadata"] = meta
    return top, m.group(2)


def entry(folder: Path) -> dict:
    fm, body = front_matter((folder / "SKILL.md").read_text(encoding="utf-8"))
    meta = fm["metadata"]
    name = fm["name"]
    if name != folder.name:
        raise ValueError(f"{folder.name}: front matter says name {name!r}")
    for k in ("summary", "version", "source"):
        if not meta.get(k):
            raise ValueError(f"{name}: metadata.{k} is missing")
    heading = re.search(r"^# (.+)$", body, re.M)
    zip_path = DIST / f"{name}.zip"
    data = zip_path.read_bytes()
    return {
        "name": name,
        "title": heading.group(1).strip() if heading else name.replace("-", " ").capitalize(),
        "summary": meta["summary"],
        "description": " ".join(fm["description"].split()),
        "version": meta["version"],
        "use_case": meta["source"],
        "zip": zip_path.name,
        "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
    }


def main() -> int:
    skills = [entry(d) for d in sorted(SKILLS.iterdir()) if (d / "SKILL.md").is_file()]
    out = {"format": 1, "skills": skills}
    path = DIST / "skills.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"dist/skills.json ({len(skills)} skills)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
